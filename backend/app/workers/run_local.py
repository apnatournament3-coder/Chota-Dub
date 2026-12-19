"""Local worker runner (Phase 2 dev mode).
Usage: PYTHONPATH=backend python3 -m app.workers.run_local /path/to/video.mp4 /tmp/outdir
No DB required. No fake AI. Original media untouched.
"""
import json
import sys
from pathlib import Path

from app.services.media_probe import probe_media
from app.services.media_extract import extract_audio


def main():
    if len(sys.argv) < 3:
        print("Usage: run_local.py <source_video> <out_dir>")
        sys.exit(2)
    source = sys.argv[1]
    out_dir = sys.argv[2]
    Path(out_dir).mkdir(parents=True, exist_ok=True)

    print("[1/3] VALIDATING/ANALYZING (ffprobe)...")
    meta = probe_media(source)
    (Path(out_dir) / "probe.json").write_text(json.dumps(meta, indent=2))

    print("[2/3] EXTRACTING_AUDIO (ffmpeg, original untouched)...")
    audio_path = extract_audio(source, out_dir)

    checkpoint = {
        "status": "EXTRACTING_AUDIO_COMPLETED",
        "source": source,
        "probe": meta,
        "extracted_audio": audio_path,
        "next_steps": ["SEPARATING_AUDIO","TRANSCRIBING","DIARIZATION","TRANSLATING","DIALOGUE_ADAPTATION","VOICE_GENERATION","ALIGNMENT","MIXING","QUALITY_CHECK","EXPORTING"],
        "note": "No AI models run. This is a real local media-prep checkpoint."
    }
    (Path(out_dir) / "checkpoint.json").write_text(json.dumps(checkpoint, indent=2))
    print("[3/3] DONE")
    print(json.dumps({"audio": audio_path, "probe": str(Path(out_dir)/'probe.json')}, indent=2))


if __name__ == "__main__":
    main()
