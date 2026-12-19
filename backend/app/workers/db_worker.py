"""DB-backed worker loop (Phase 2 foundation).
- Polls processing_jobs when Supabase is configured.
- Runs only real implemented steps (VALIDATING/EXTRACTING_AUDIO) when local source_path is available.
- No fake AI outputs. Resumable via job_steps.checkpoint.
"""
import time
import traceback
from typing import Optional

from app.core.config import settings
from app.services.supabase_client import get_supabase, supabase_configured
from app.workers.pipeline import run_validation_step, JobContext
from app.services.media_extract import extract_audio


def _update_job(sb, job_id: str, **fields):
    sb.table("processing_jobs").update(fields).eq("id", job_id).execute()


def _update_step(sb, job_id: str, step: str, **fields):
    sb.table("job_steps").update(fields).eq("job_id", job_id).eq("step_name", step).execute()


def process_one(job: dict) -> None:
    sb = get_supabase()
    job_id = job["id"]
    source_path = (job.get("error_detail") or {}).get("local_source_path")  # dev-only hint
    ctx = JobContext(job_id=job_id, project_id=job["project_id"], source_path=source_path)
    try:
        _update_job(sb, job_id, status="VALIDATING", current_step="VALIDATING")
        _update_step(sb, job_id, "VALIDATING", status="RUNNING")
        if not source_path:
            raise RuntimeError("No local_source_path available for worker. Upload/remote fetch pipeline not configured yet.")
        meta = run_validation_step(ctx)
        _update_step(sb, job_id, "VALIDATING", status="COMPLETED", checkpoint={"probe": meta})
        _update_job(sb, job_id, status="EXTRACTING_AUDIO", current_step="EXTRACTING_AUDIO", progress=10)
        _update_step(sb, job_id, "EXTRACTING_AUDIO", status="RUNNING")
        out_dir = str((settings.model_cache_dir.rstrip('/') + f"/jobs/{job_id}"))
        audio = extract_audio(source_path, out_dir)
        _update_step(sb, job_id, "EXTRACTING_AUDIO", status="COMPLETED", checkpoint={"audio": audio})
        _update_job(sb, job_id, status="WAITING_FOR_WORKER", current_step="SEPARATING_AUDIO", progress=20,
                    error_message="Media prep done. AI stages require configured models/remote worker.")
    except Exception as e:
        _update_job(sb, job_id, status="FAILED", error_message=str(e)[:1000], error_detail={"trace": traceback.format_exc()[-2000:]})
        _update_step(sb, job_id, job.get("current_step") or "VALIDATING", status="FAILED", error_message=str(e)[:1000])


def run_loop(poll_seconds: Optional[int] = None):
    if not supabase_configured():
        raise RuntimeError("Supabase not configured.")
    sb = get_supabase()
    poll = poll_seconds or settings.worker_poll_interval_seconds
    while True:
        res = sb.table("processing_jobs").select("*").eq("status", "UPLOADED").order("created_at").limit(1).execute()
        jobs = res.data or []
        if jobs:
            process_one(jobs[0])
        else:
            time.sleep(poll)
