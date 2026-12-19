# Architecture (Phase 1 foundation)

## Components
- **Flutter app (`app/`)**: Android + Web UI. Uses Supabase Auth + backend APIs.
- **FastAPI backend (`backend/`)**: auth validation, project/job APIs, signed upload URLs, worker orchestration.
- **Supabase (NEW project)**: Auth, Postgres, RLS, job metadata.
- **Cloudflare R2 (NEW bucket)**: private media storage (originals/exports/stems) via signed URLs.
- **AI Worker (separate service)**: FFmpeg/PyTorch models, resumable pipeline. Not run on mobile device.

## Key rules
- Original media never overwritten.
- No secrets in Flutter/web client.
- No paid services / no auto-upgrades.
- Provider interfaces (Storage/Auth/DB/Queue/AIWorker/ModelProvider) to keep system replaceable.
- Job states are resumable with checkpoints.
