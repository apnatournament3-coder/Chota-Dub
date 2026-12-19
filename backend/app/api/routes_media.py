from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Any

from app.core.auth import get_current_user_id
from app.services.r2_storage import presign_put, r2_configured
from app.services.supabase_client import get_supabase
from app.core.config import settings

router = APIRouter(prefix="/media", tags=["media"])


class SignUploadRequest(BaseModel):
    project_id: str
    filename: str = Field(min_length=1, max_length=255)
    content_type: str = Field(default="video/mp4", min_length=1, max_length=100)
    size_bytes: Optional[int] = Field(default=None, ge=1)


class RegisterMediaRequest(BaseModel):
    project_id: str
    object_key: str = Field(min_length=1, max_length=1024)
    original_filename: str
    mime_type: str = "video/mp4"
    size_bytes: Optional[int] = None
    kind: str = "source_video"


@router.post("/sign-upload")
def sign_upload(payload: SignUploadRequest, user_id: str = Depends(get_current_user_id)):
    if not r2_configured():
        raise HTTPException(status_code=503, detail="Cloudflare R2 not configured (NEW bucket/keys required).")
    if payload.size_bytes and payload.size_bytes > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(status_code=413, detail=f"File exceeds MAX_UPLOAD_MB ({settings.max_upload_mb}).")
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
        "expires_in_seconds": settings.r2_signed_url_ttl_seconds,
        "next": "Upload file to signed URL, then call /api/media/register.",
    }


@router.post("/register")
def register_media(payload: RegisterMediaRequest, user_id: str = Depends(get_current_user_id)):
    sb = get_supabase()
    proj = sb.table("projects").select("id,owner_id").eq("id", payload.project_id).eq("owner_id", user_id).limit(1).execute()
    if not proj.data:
        raise HTTPException(status_code=404, detail="Project not found.")
    row = {
        "project_id": payload.project_id,
        "owner_id": user_id,
        "kind": payload.kind,
        "storage_bucket": settings.r2_bucket_name,
        "storage_key": payload.object_key,
        "original_filename": payload.original_filename,
        "mime_type": payload.mime_type,
        "size_bytes": payload.size_bytes,
        "metadata": {"registered_via": "api"},
    }
    res = sb.table("media_assets").insert(row).execute()
    if not res.data:
        raise HTTPException(status_code=500, detail="Media registration failed.")
    return res.data[0]
