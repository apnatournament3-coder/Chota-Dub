from fastapi import Header, HTTPException

from app.services.supabase_client import get_supabase, supabase_configured


def get_current_user_id(authorization: str | None = Header(default=None)) -> str:
    """Validate Supabase JWT (server-side) and return user id.
    Requires NEW Supabase project configuration. No secrets are logged.
    """
    if not supabase_configured():
        raise HTTPException(status_code=503, detail="Supabase not configured (NEW project required).")
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="Missing Bearer token.")
    token = authorization.split(" ", 1)[1].strip()
    try:
        sb = get_supabase()
        res = sb.auth.get_user(token)
        user = getattr(res, "user", None)
        if not user or not getattr(user, "id", None):
            raise HTTPException(status_code=401, detail="Invalid session.")
        return user.id
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=401, detail="Session validation failed.")
