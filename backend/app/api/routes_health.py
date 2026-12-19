from fastapi import APIRouter

from app.core.config import settings

router = APIRouter(tags=["health"])


@router.get("/health")
def health():
    # Intentionally does not expose secrets or credential values.
    return {
        "status": "ok",
        "app": settings.app_name,
        "env": settings.app_env,
        "worker_mode": settings.worker_mode,
        "supabase_configured": bool(settings.supabase_url and settings.supabase_anon_key),
        "r2_configured": bool(settings.r2_endpoint and settings.r2_access_key_id and settings.r2_bucket_name),
    }
