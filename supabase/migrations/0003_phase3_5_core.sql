-- Phase 3-6 core tables (NEW Supabase project only)

create table if not exists public.voice_consents (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  character_id uuid references public.characters(id) on delete set null,
  owner_id uuid not null references auth.users(id) on delete cascade,
  person_name text not null,
  consent_text text not null,
  consent_granted boolean not null default false,
  evidence_asset_id uuid references public.media_assets(id) on delete set null,
  created_at timestamptz not null default now()
);

create table if not exists public.voice_profiles (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  character_id uuid references public.characters(id) on delete set null,
  owner_id uuid not null references auth.users(id) on delete cascade,
  name text not null,
  provider text not null default 'pending',
  model_name text,
  reference_media_asset_id uuid references public.media_assets(id) on delete set null,
  consent_id uuid references public.voice_consents(id) on delete set null,
  config jsonb not null default '{}'::jsonb,
  status text not null default 'draft', -- draft|approved|disabled
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.translations (
  id uuid primary key default gen_random_uuid(),
  dialogue_segment_id uuid not null references public.dialogue_segments(id) on delete cascade,
  target_language text not null,
  text text not null,
  is_selected boolean not null default false,
  confidence numeric(5,4),
  model_name text,
  created_at timestamptz not null default now()
);

create table if not exists public.exports (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  owner_id uuid not null references auth.users(id) on delete cascade,
  job_id uuid references public.processing_jobs(id) on delete set null,
  kind text not null default 'dubbed_video',
  storage_bucket text,
  storage_key text,
  status text not null default 'pending',
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create table if not exists public.audit_logs (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid references auth.users(id) on delete set null,
  project_id uuid references public.projects(id) on delete set null,
  action text not null,
  detail jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

alter table public.voice_consents enable row level security;
alter table public.voice_profiles enable row level security;
alter table public.translations enable row level security;
alter table public.exports enable row level security;
alter table public.audit_logs enable row level security;

create policy "voice_consents_owner" on public.voice_consents for all
using (auth.uid() = owner_id) with check (auth.uid() = owner_id);
create policy "voice_profiles_owner" on public.voice_profiles for all
using (auth.uid() = owner_id) with check (auth.uid() = owner_id);
create policy "translations_owner" on public.translations for all
using (exists (select 1 from public.dialogue_segments d join public.projects p on p.id=d.project_id where d.id=translations.dialogue_segment_id and p.owner_id=auth.uid()))
with check (exists (select 1 from public.dialogue_segments d join public.projects p on p.id=d.project_id where d.id=translations.dialogue_segment_id and p.owner_id=auth.uid()));
create policy "exports_owner" on public.exports for all
using (auth.uid() = owner_id) with check (auth.uid() = owner_id);
create policy "audit_owner" on public.audit_logs for all
using (auth.uid() = owner_id) with check (auth.uid() = owner_id);
