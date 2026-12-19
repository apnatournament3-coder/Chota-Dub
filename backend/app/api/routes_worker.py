from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.core.config import settings
from app.services.media_probe import probe_media, MediaProbeError, ffprobe_available

router = APIRouter(prefix="/worker", tags=["worker"])


class ProbeRequest(BaseModel):
    path: str


@router.get("/tools")
def worker_tools():
    return {
        "ffprobe_available": ffprobe_available(),
        "worker_mode": settings.worker_mode,
        "note": "No AI models downloaded. No fake processing.",
    }


@router.post("/probe")
def probe(req: ProbeRequest):
    # Dev/local-worker helper. Do not expose publicly without auth+path allowlist.
    if settings.app_env not in {"development", "local", "test"}:
        raise HTTPException(status_code=403, detail="Probe endpoint disabled outside development.")
    try:
        return probe_media(req.path)
    except MediaProbeError as e:
        raise HTTPException(status_code=400, detail=str(e))
