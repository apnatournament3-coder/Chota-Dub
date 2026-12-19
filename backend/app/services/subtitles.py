from typing import Iterable, Dict

def _fmt_ts(ms: int) -> str:
    if ms < 0: ms = 0
    h = ms // 3600000
    m = (ms % 3600000) // 60000
    s = (ms % 60000) // 1000
    ms_rem = ms % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms_rem:03d}"

def to_srt(segments: Iterable[Dict]) -> str:
    """segments: [{start_ms,end_ms,text}]"""
    lines = []
    for i, seg in enumerate(segments, start=1):
        start = int(seg.get("start_ms", 0))
        end = int(seg.get("end_ms", start))
        text = (seg.get("text") or "").strip()
        if not text:
            continue
        lines.append(str(i))
        lines.append(f"{_fmt_ts(start)} --> {_fmt_ts(end)}")
        lines.append(text)
        lines.append("")
    return "\n".join(lines).strip() + ("\n" if lines else "")
