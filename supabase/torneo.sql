-- Torneo: fixture, tabla de posiciones y rivales (con la dirección del predio)
-- Supabase → SQL Editor → New query → pegar todo → Run

create table if not exists public.torneo (
  id          text primary key,           -- 'fixture' | 'tabla' | 'rivales'
  data        jsonb not null default '[]'::jsonb,
  actualizado timestamptz not null default now()
);

alter table public.torneo enable row level security;
drop policy if exists "torneo lectura" on public.torneo;
create policy "torneo lectura" on public.torneo for select to anon using (true);
drop policy if exists "torneo escritura" on public.torneo;
create policy "torneo escritura" on public.torneo for all to anon using (true) with check (true);

do $$ begin
  alter publication supabase_realtime add table public.torneo;
exception when duplicate_object then null; end $$;

select 'ok' as torneo_listo;
