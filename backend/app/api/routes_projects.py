from fastapi import APIRouter, Depends, HTTPException

from app.core.auth import get_current_user_id
from app.schemas.project import ProjectCreate
from app.services.supabase_client import get_supabase

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("")
def create_project(payload: ProjectCreate, user_id: str = Depends(get_current_user_id)):
    sb = get_supabase()
    data = {
        "owner_id": user_id,
        "title": payload.title,
        "description": payload.description,
        "source_language": payload.source_language,
        "target_language": payload.target_language,
        "status": "draft",
    }
    res = sb.table("projects").insert(data).execute()
    if not res.data:
        raise HTTPException(status_code=500, detail="Project creation failed.")
    return res.data[0]


@router.get("")
def list_projects(user_id: str = Depends(get_current_user_id)):
    sb = get_supabase()
    res = sb.table("projects").select("*").eq("owner_id", user_id).order("created_at", desc=True).execute()
    return res.data or []

@router.get("/{project_id}")
def get_project(project_id: str, user_id: str = Depends(get_current_user_id)):
    sb = get_supabase()
    res = sb.table("projects").select("*").eq("id", project_id).eq("owner_id", user_id).limit(1).execute()
    if not res.data:
        raise HTTPException(status_code=404, detail="Project not found.")
    return res.data[0]

