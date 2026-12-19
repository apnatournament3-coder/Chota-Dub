-- Chota Dub initial schema (Phase 1 foundation)
-- Separate Supabase project from any old project. Run via Supabase migrations.

create extension if not exists "pgcrypto";

-- USERS / PROFILES (Supabase Auth owns auth.users)
create table if not exists public.user_profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  display_name text,
  role text not null default 'owner',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

-- PROJECTS
create table if not exists public.projects (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null references auth.users(id) on delete cascade,
  title text not null,
  description text,
  source_language text,
  target_language text,
  status text not null default 'draft',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists idx_projects_owner on public.projects(owner_id);

-- MEDIA ASSETS (original media never overwritten)
create table if not exists public.media_assets (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  owner_id uuid not null references auth.users(id) on delete cascade,
  kind text not null, -- source_video | extracted_audio | stem | export | subtitle
  storage_bucket text not null,
  storage_key text not null,
  original_filename text,
  mime_type text,
  size_bytes bigint,
  duration_ms bigint,
  checksum_sha256 text,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);
create index if not exists idx_media_assets_project on public.media_assets(project_id);

-- PROCESSING JOBS (DB-backed queue, resumable)
create table if not exists public.processing_jobs (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  owner_id uuid not null references auth.users(id) on delete cascade,
  job_type text not null, -- dub_pipeline | transcribe | translate | tts | export
  status text not null default 'UPLOADED',
  progress numeric(5,2) not null default 0,
  current_step text,
  error_message text,
  error_detail jsonb,
  started_at timestamptz,
  finished_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists idx_jobs_project on public.processing_jobs(project_id);
create index if not exists idx_jobs_status on public.processing_jobs(status);

create table if not exists public.job_steps (
  id uuid primary key default gen_random_uuid(),
  job_id uuid not null references public.processing_jobs(id) on delete cascade,
  step_name text not null,
  status text not null default 'PENDING', -- PENDING|RUNNING|COMPLETED|FAILED|SKIPPED
  attempt int not null default 0,
  checkpoint jsonb not null default '{}'::jsonb,
  metrics jsonb not null default '{}'::jsonb,
  error_message text,
  started_at timestamptz,
  finished_at timestamptz,
  created_at timestamptz not null default now()
);
create index if not exists idx_job_steps_job on public.job_steps(job_id);

-- Minimal RLS (owner-only). Extend for collaborators in later phases.
alter table public.user_profiles enable row level security;
alter table public.projects enable row level security;
alter table public.media_assets enable row level security;
alter table public.processing_jobs enable row level security;
alter table public.job_steps enable row level security;

create policy "profiles_self" on public.user_profiles
  for all using (auth.uid() = id) with check (auth.uid() = id);

create policy "projects_owner" on public.projects
  for all using (auth.uid() = owner_id) with check (auth.uid() = owner_id);

create policy "media_owner" on public.media_assets
  for all using (auth.uid() = owner_id) with check (auth.uid() = owner_id);

create policy "jobs_owner" on public.processing_jobs
  for all using (auth.uid() = owner_id) with check (auth.uid() = owner_id);

create policy "job_steps_owner" on public.job_steps
  for all using (
    exists (
      select 1 from public.processing_jobs j
      where j.id = job_steps.job_id and j.owner_id = auth.uid()
    )
  ) with check (
    exists (
      select 1 from public.processing_jobs j
      where j.id = job_steps.job_id and j.owner_id = auth.uid()
    )
  );
