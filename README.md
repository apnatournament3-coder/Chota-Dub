# Chota Dub (AI Dubbing Studio) — Phase 1 foundation

New project (separate from old projects). Goal: professional AI dubbing studio (Flutter Android + Web + FastAPI + Supabase + Cloudflare R2 + replaceable AI workers).

## Status
**Phase 1 (foundation) — in progress / scaffolded on mobile environment.**
- [x] Repo initialized and linked to `apnatournament3-coder/Chota-Dub` (empty repo)
- [x] Environment inspected (see `docs/SETUP.md`)
- [x] FastAPI backend skeleton (`/api/health`)
- [x] Supabase initial migration (projects/media/jobs + RLS)
- [x] `.env.example` (new-project placeholders only)
- [ ] Flutter SDK not installed on this device (source/CI path planned)
- [ ] Supabase/Cloudflare NEW credentials not configured yet
- [ ] Upload + real job pipeline (next)

## Important constraints (honest)
- Development is happening on an Android (aarch64, ~3.6GB RAM) Termux environment.
- Flutter/Dart SDK and Android SDK are **not installed** here, so web/apk builds cannot be executed locally on this device yet. CI config will be added for builds.
- Heavy AI models (PyTorch/Whisper/TTS) must run on a remote worker; this phone is not a production AI worker.

## Repo layout
- `backend/` — FastAPI API + worker interfaces (Python)
- `app/` — Flutter app (Android + Web) source (to be built on Flutter-capable env/CI)
- `supabase/migrations/` — DB migrations (NEW Supabase project)
- `docs/` — setup/architecture
- `.github/workflows/` — CI

## Security
No secrets committed. Original media never overwritten. No paid services/auto-upgrades.
