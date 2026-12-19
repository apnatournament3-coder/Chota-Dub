from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional

from app.core.auth import get_current_user_id
from app.services.supabase_client import get_supabase

router = APIRouter(prefix="/jobs", tags=["jobs"])


class CreateJobRequest(BaseModel):
    project_id: str
    job_type: str = "dub_pipeline"
    source_media_asset_id: Optional[str] = None


@router.post("")
def create_job(payload: CreateJobRequest, user_id: str = Depends(get_current_user_id)):
    sb = get_supabase()
    proj = sb.table("projects").select("id,owner_id").eq("id", payload.project_id).eq("owner_id", user_id).limit(1).execute()
    if not proj.data:
        raise HTTPException(status_code=404, detail="Project not found.")
    row = {
        "project_id": payload.project_id,
        "owner_id": user_id,
        "job_type": payload.job_type,
        "status": "UPLOADED",
        "progress": 0,
        "current_step": "UPLOADED",
    }
    res = sb.table("processing_jobs").insert(row).execute()
    if not res.data:
        raise HTTPException(status_code=500, detail="Job creation failed.")
    job = res.data[0]
    # Create initial step rows for visibility (real state machine, no fake processing)
    steps = [
        {"job_id": job["id"], "step_name": s, "status": "PENDING"}
        for s in [
            "VALIDATING","ANALYZING","EXTRACTING_AUDIO","SEPARATING_AUDIO","TRANSCRIBING",
            "DIARIZATION","CHARACTER_ANALYSIS","TRANSLATING","DIALOGUE_ADAPTATION",
            "VOICE_GENERATION","ALIGNMENT","MIXING","QUALITY_CHECK","EXPORTING"
        ]
    ]
    sb.table("job_steps").insert(steps).execute()
    return job


@router.get("/{job_id}")
def get_job(job_id: str, user_id: str = Depends(get_current_user_id)):
    sb = get_supabase()
    res = sb.table("processing_jobs").select("*").eq("id", job_id).eq("owner_id", user_id).limit(1).execute()
    if not res.data:
        raise HTTPException(status_code=404, detail="Job not found.")
    steps = sb.table("job_steps").select("*").eq("job_id", job_id).order("created_at").execute()
    return {"job": res.data[0], "steps": steps.data or []}


@router.get("/project/{project_id}")
def list_project_jobs(project_id: str, user_id: str = Depends(get_current_user_id)):
    sb = get_supabase()
    res = sb.table("processing_jobs").select("*").eq("project_id", project_id).eq("owner_id", user_id).order("created_at", desc=True).execute()
    return res.data or []
