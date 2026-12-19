from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    app_name: str = "Chota Dub"
    app_base_url: str = "http://localhost:8000"

    supabase_url: str = ""
    supabase_anon_key: str = ""
    supabase_service_role_key: str = ""

    r2_account_id: str = ""
    r2_access_key_id: str = ""
    r2_secret_access_key: str = ""
    r2_bucket_name: str = "chota-dub-media"
    r2_endpoint: str = ""
    r2_signed_url_ttl_seconds: int = 3600

    worker_mode: str = "local_cpu"  # local_cpu | remote
    worker_poll_interval_seconds: int = 5
    max_upload_mb: int = 512
    max_concurrent_jobs: int = 1
    storage_quota_mb_per_user: int = 2048

    model_cache_dir: str = "./.cache/models"
    default_asr_model: str = "small"
    default_translation_model: str = "indictrans2-indic-en-1B"
    default_tts_model: str = "indicf5"

    enable_lipsync: bool = False
    enable_voice_cloning: bool = False


settings = Settings()
