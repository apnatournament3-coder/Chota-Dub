import json
import shutil
import subprocess
from pathlib import Path


class MediaProbeError(RuntimeError):
    pass


def ffprobe_available() -> bool:
    return shutil.which("ffprobe") is not None


def probe_media(path: str) -> dict:
    if not ffprobe_available():
        raise MediaProbeError("ffprobe is not installed on worker.")
    p = Path(path)
    if not p.exists() or not p.is_file():
        raise MediaProbeError(f"File not found: {path}")

    cmd = [
        "ffprobe", "-v", "error",
        "-show_format", "-show_streams",
        "-of", "json",
        str(p),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if proc.returncode != 0:
        raise MediaProbeError((proc.stderr or "ffprobe failed").strip()[:1000])
    data = json.loads(proc.stdout or "{}")

    fmt = data.get("format", {})
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)

    return {
        "filename": p.name,
        "format_name": fmt.get("format_name"),
        "duration_sec": float(fmt["duration"]) if fmt.get("duration") else None,
        "size_bytes": int(fmt["size"]) if fmt.get("size") else p.stat().st_size,
        "bit_rate": int(fmt["bit_rate"]) if fmt.get("bit_rate") else None,
        "video": {
            "codec": video.get("codec_name"),
            "width": video.get("width"),
            "height": video.get("height"),
            "fps": video.get("r_frame_rate"),
        } if video else None,
        "audio": {
            "codec": audio.get("codec_name"),
            "sample_rate": int(audio["sample_rate"]) if audio and audio.get("sample_rate") else None,
            "channels": audio.get("channels"),
        } if audio else None,
        "streams_count": len(streams),
    }
