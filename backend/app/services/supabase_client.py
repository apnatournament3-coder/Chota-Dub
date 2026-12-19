from functools import lru_cache

from supabase import create_client, Client

from app.core.config import settings


def supabase_configured() -> bool:
    return bool(settings.supabase_url and settings.supabase_service_role_key)


@lru_cache(maxsize=1)
def get_supabase() -> Client:
    if not supabase_configured():
        raise RuntimeError("Supabase is not configured. Set NEW project SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in .env (server-side only).")
    return create_client(settings.supabase_url, settings.supabase_service_role_key)
