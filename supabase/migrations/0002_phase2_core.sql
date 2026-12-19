-- Phase 2+ core tables (normalized). Still NEW Supabase project only.

create table if not exists public.scenes (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  scene_index int not null,
  start_ms bigint not null default 0,
  end_ms bigint not null default 0,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);
create index if not exists idx_scenes_project on public.scenes(project_id);

create table if not exists public.characters (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  display_name text not null,
  speaker_label text,
  voice_profile jsonb not null default '{}'::jsonb,
  consent_status text not null default 'unverified',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists idx_characters_project on public.characters(project_id);

create table if not exists public.dialogue_segments (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  scene_id uuid references public.scenes(id) on delete set null,
  character_id uuid references public.characters(id) on delete set null,
  start_ms bigint not null,
  end_ms bigint not null,
  source_text text,
  translated_text text,
  emotion jsonb not null default '{}'::jsonb,
  status text not null default 'pending',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists idx_dialogue_project on public.dialogue_segments(project_id);

create table if not exists public.model_registry (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  kind text not null, -- asr|diarization|translation|tts|separation|lipsync
  repo_url text,
  version text,
  license text,
  commercial_use text,
  hardware_requirements jsonb not null default '{}'::jsonb,
  enabled boolean not null default false,
  benchmark jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create table if not exists public.quality_reports (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  job_id uuid references public.processing_jobs(id) on delete set null,
  segment_id uuid references public.dialogue_segments(id) on delete set null,
  severity text not null default 'info',
  issue text not null,
  suggestion text,
  metric jsonb not null default '{}'::jsonb,
  human_review_status text not null default 'pending',
  created_at timestamptz not null default now()
);

alter table public.scenes enable row level security;
alter table public.characters enable row level security;
alter table public.dialogue_segments enable row level security;
alter table public.quality_reports enable row level security;

-- Owner-only via project ownership
create policy "scenes_owner" on public.scenes for all
using (exists (select 1 from public.projects p where p.id = scenes.project_id and p.owner_id = auth.uid()))
with check (exists (select 1 from public.projects p where p.id = scenes.project_id and p.owner_id = auth.uid()));

create policy "characters_owner" on public.characters for all
using (exists (select 1 from public.projects p where p.id = characters.project_id and p.owner_id = auth.uid()))
with check (exists (select 1 from public.projects p where p.id = characters.project_id and p.owner_id = auth.uid()));

create policy "dialogue_owner" on public.dialogue_segments for all
using (exists (select 1 from public.projects p where p.id = dialogue_segments.project_id and p.owner_id = auth.uid()))
with check (exists (select 1 from public.projects p where p.id = dialogue_segments.project_id and p.owner_id = auth.uid()));

create policy "quality_owner" on public.quality_reports for all
using (exists (select 1 from public.projects p where p.id = quality_reports.project_id and p.owner_id = auth.uid()))
with check (exists (select 1 from public.projects p where p.id = quality_reports.project_id and p.owner_id = auth.uid()));
