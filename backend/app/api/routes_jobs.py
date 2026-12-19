from fastapi import APIRouter, Depends, HTTPException

from app.core.auth import get_current_user_id
from app.services.supabase_client import get_supabase

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/{job_id}")
def get_job(job_id: str, user_id: str = Depends(get_current_user_id)):
    sb = get_supabase()
    res = sb.table("processing_jobs").select("*").eq("id", job_id).eq("owner_id", user_id).limit(1).execute()
    if not res.data:
        raise HTTPException(status_code=404, detail="Job not found.")
    return res.data[0]
