import subprocess
from pathlib import Path

from app.services.media_probe import ffprobe_available


class MediaExtractError(RuntimeError):
    pass


def extract_audio(source_path: str, out_dir: str) -> str:
    """Extract audio to WAV (16k mono) for ASR pipeline. Original is never modified."""
    src = Path(source_path)
    if not src.exists():
        raise MediaExtractError(f"Source not found: {source_path}")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    out_path = out / (src.stem + ".audio.wav")
    cmd = [
        "ffmpeg", "-y", "-i", str(src),
        "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le",
        str(out_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    if proc.returncode != 0:
        raise MediaExtractError((proc.stderr or "ffmpeg extract failed").strip()[-1000:])
    if not out_path.exists() or out_path.stat().st_size == 0:
        raise MediaExtractError("Audio extraction produced no output.")
    return str(out_path)
