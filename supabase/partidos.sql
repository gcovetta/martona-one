-- Partidos de Martona United
create table if not exists public.partidos (
  id            text primary key,
  fecha         date not null,
  tipo          text not null default 'Amistoso',
  rival         text not null,
  goles_favor   int,
  goles_contra  int,
  lugar         text,
  notas         text,
  logo_rival    text,             -- escudo del rival (imagen chica)
  foto          text,             -- foto del partido
  creado        timestamptz not null default now()
);

alter table public.partidos add column if not exists logo_rival text;
alter table public.partidos add column if not exists foto text;
alter table public.partidos enable row level security;
drop policy if exists "leer"   on public.partidos;
drop policy if exists "crear"  on public.partidos;
drop policy if exists "editar" on public.partidos;
drop policy if exists "borrar" on public.partidos;
create policy "leer"   on public.partidos for select to anon using (true);
create policy "crear"  on public.partidos for insert to anon with check (true);
create policy "editar" on public.partidos for update to anon using (true) with check (true);
create policy "borrar" on public.partidos for delete to anon using (true);

do $$ begin
  alter publication supabase_realtime add table public.partidos;
exception when duplicate_object then null; end $$;

insert into public.partidos (id, fecha, tipo, rival, goles_favor, goles_contra, foto, logo_rival)
values ('m1', '2026-12-05', 'Amistoso', 'Martona Selección', 0, 2, 'fotos/partido-2026-12-05.webp', 'logos/la-martona.webp')
on conflict (id) do update set foto = coalesce(public.partidos.foto, excluded.foto),
                               logo_rival = coalesce(public.partidos.logo_rival, excluded.logo_rival);

-- Próximo amistoso (sábado 12/12, 16:30 a confirmar, buscando rival)
insert into public.partidos (id, fecha, tipo, rival, notas)
values ('m2', '2026-12-12', 'Amistoso', 'Rival a confirmar', 'Sábado 16:30 (a confirmar) · Estamos buscando rival')
on conflict (id) do nothing;
