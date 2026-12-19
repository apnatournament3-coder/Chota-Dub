"""Dubbing pipeline state machine (Phase 2 skeleton).
Real steps will be implemented incrementally. No fake outputs.
"""
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from app.services.media_probe import probe_media

PIPELINE_STEPS = [
    "UPLOADED","VALIDATING","ANALYZING","EXTRACTING_AUDIO","SEPARATING_AUDIO",
    "TRANSCRIBING","DIARIZATION","CHARACTER_ANALYSIS","TRANSLATING","DIALOGUE_ADAPTATION",
    "VOICE_GENERATION","ALIGNMENT","MIXING","QUALITY_CHECK","EXPORTING","COMPLETED"
]

TERMINAL = {"COMPLETED","FAILED","CANCELLED"}


@dataclass
class JobContext:
    job_id: str
    project_id: str
    source_path: Optional[str] = None
    checkpoint: Dict[str, Any] = field(default_factory=dict)
    logs: List[str] = field(default_factory=list)


def run_validation_step(ctx: JobContext) -> Dict[str, Any]:
    """Real validation step: ffprobe metadata. Does not overwrite source."""
    if not ctx.source_path:
        raise ValueError("source_path is required for validation")
    meta = probe_media(ctx.source_path)
    if not meta.get("video") and not meta.get("audio"):
        raise ValueError("No audio/video streams found")
    ctx.checkpoint["probe"] = meta
    ctx.logs.append("VALIDATING: ffprobe ok")
    return meta
