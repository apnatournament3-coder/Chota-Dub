# Chota Dub — Setup (Phase 1 foundation)

This project is **separate** from any old project. Use NEW GitHub/Supabase/Cloudflare resources.

## Current environment (inspected on Android/Termux)
- Python 3.14 + pip: available
- FFmpeg: installed via `pkg`
- Git/gh: available (`apnatournament3-coder`)
- Node/npm/pnpm: available
- Flutter/Dart: **NOT installed** on this device
- No Supabase/Cloudflare credentials found in environment

## What this means
- Backend (FastAPI) and DB migrations can be developed here.
- Flutter source can be authored here, but **Flutter build (web/apk) must run on a machine/CI with Flutter + Android SDK**. GitHub Actions workflow is included as the build path.
- Heavy AI models (Whisper/PyTorch/TTS) should NOT run on this phone for real workloads; use a remote worker (CPU/GPU) later.

## Backend (local)
```sh
cd backend
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example ../.env   # fill NEW project values
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Health check: `GET /api/health`

## Supabase (NEW project only)
1. Create a NEW Supabase project (do not reuse old project).
2. Apply migrations from `supabase/migrations/` in order.
3. Keep service-role key server-side only.

## Cloudflare R2 (NEW bucket only)
1. Create a NEW R2 bucket (e.g. `chota-dub-media`).
2. Create scoped access keys; keep secret key server-side only.
3. Use signed upload/download URLs; bucket private by default.

## Flutter (when SDK available / CI)
```sh
flutter pub get
flutter run -d chrome        # web dev
flutter build web            # web
flutter build apk --release  # android (needs Android SDK)
```

## Safety
- No secrets committed. Use `.env` locally only.
- No paid services/auto-upgrades.
- Original media is never overwritten.

## Local Phase 2 test (no cloud, no AI models)
```sh
TMP="${TMPDIR:-/data/user/0/ai.antigem/files/usr/tmp/opencode}"
# create a tiny test video (ffmpeg required)
ffmpeg -y -f lavfi -i testsrc=duration=1:size=320x240:rate=24 -f lavfi -i sine=frequency=440:duration=1 -shortest "$TMP/test.mp4"
# run local media-prep worker (probe + audio extract). Original untouched.
PYTHONPATH=backend python3 -m app.workers.run_local "$TMP/test.mp4" "$TMP/out"
# outputs: probe.json, <name>.audio.wav, checkpoint.json
```
