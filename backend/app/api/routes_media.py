from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.auth import get_current_user_id
from app.services.r2_storage import presign_put, r2_configured
from app.services.supabase_client import get_supabase

router = APIRouter(prefix="/media", tags=["media"])


class SignUploadRequest(BaseModel):
    project_id: str
    filename: str = Field(min_length=1, max_length=255)
    content_type: str = Field(default="video/mp4", min_length=1, max_length=100)


@router.post("/sign-upload")
def sign_upload(payload: SignUploadRequest, user_id: str = Depends(get_current_user_id)):
    if not r2_configured():
        raise HTTPException(status_code=503, detail="Cloudflare R2 not configured (NEW bucket/keys required).")
    sb = get_supabase()
    proj = sb.table("projects").select("id,owner_id").eq("id", payload.project_id).eq("owner_id", user_id).limit(1).execute()
    if not proj.data:
        raise HTTPException(status_code=404, detail="Project not found.")

    safe_name = payload.filename.replace("/", "_").replace("\\", "_")
    object_key = f"users/{user_id}/projects/{payload.project_id}/source/{safe_name}"
    url = presign_put(object_key, payload.content_type)
    return {
        "upload_url": url,
        "object_key": object_key,
        "bucket": "configured",  # do not expose bucket name unnecessarily
        "expires_in_seconds": 3600,
        "next": "After upload, register media asset and create processing job (Phase 1 next step).",
    }
