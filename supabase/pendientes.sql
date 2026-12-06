-- ============================================================
-- Martona United · TODO lo pendiente de Supabase en un solo script
-- Se puede correr entero, una sola vez o varias: no rompe nada
-- si alguna parte ya estaba hecha.
-- Supabase → SQL Editor → New query → pegar todo → Run
-- ============================================================

-- 1) Campos nuevos de la ficha del jugador
alter table public.jugadores add column if not exists nick       text;     -- apodo
alter table public.jugadores add column if not exists foot       text;     -- pierna hábil
alter table public.jugadores add column if not exists cumple     text;     -- cumpleaños 'MM-DD'
alter table public.jugadores add column if not exists uf         text;     -- unidad funcional
alter table public.jugadores add column if not exists invitado   boolean not null default false;
alter table public.jugadores add column if not exists talle      text;     -- camiseta
alter table public.jugadores add column if not exists dorso      text;     -- nombre en la espalda
alter table public.jugadores add column if not exists hijo       boolean not null default false;
alter table public.jugadores add column if not exists hijo_talle text;

-- 2) Arreglos de datos (solo si todavía hacen falta)
do $$ begin
  -- Fernando Areán vuelve a su fila y Esteban Agusti pasa a una propia
  if exists (select 1 from public.jugadores where id = 'p14' and name = 'Esteban Agusti') then
    insert into public.jugadores (id, name, nick, num, ideal, alt1, alt2, photo, foot, inj, inj_weeks, inj_since)
    select 'p16', 'Esteban Agusti', nick, num, ideal, alt1, alt2, photo, foot, inj, inj_weeks, inj_since
    from public.jugadores where id = 'p14'
    on conflict (id) do nothing;
    update public.jugadores
    set name = 'Fernando Areán', nick = null, num = null, ideal = null, alt1 = null, alt2 = null,
        photo = null, foot = null, inj = false, inj_weeks = null, inj_since = null
    where id = 'p14';
  end if;
  -- Martín "Pela" es Martín Prat
  update public.jugadores set name = 'Martín Prat' where id = 'pmwuwijl2' and name = 'Martín';
end $$;

-- 3) Historial de cambios (copia de cada ficha antes de editarla o borrarla)
create table if not exists public.jugadores_historial (
  hid         bigint generated always as identity primary key,
  jugador_id  text not null,
  accion      text not null,
  antes       jsonb not null,
  cuando      timestamptz not null default now()
);
alter table public.jugadores_historial enable row level security;

create or replace function public.guardar_historial() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.jugadores_historial (jugador_id, accion, antes)
  values (old.id, case when tg_op = 'DELETE' then 'borrado' else 'editado' end, to_jsonb(old));
  return coalesce(new, old);
end $$;

drop trigger if exists jugadores_historial_trg on public.jugadores;
create trigger jugadores_historial_trg
after update or delete on public.jugadores
for each row execute function public.guardar_historial();

-- 4) Temas varios (lista de tareas)
create table if not exists public.tareas (
  id           text primary key,
  titulo       text not null,
  descripcion  text,
  responsable  text,
  hecha        boolean not null default false,
  hecha_at     timestamptz,
  creada       timestamptz not null default now()
);
alter table public.tareas enable row level security;
drop policy if exists "leer"   on public.tareas;
drop policy if exists "crear"  on public.tareas;
drop policy if exists "editar" on public.tareas;
drop policy if exists "borrar" on public.tareas;
create policy "leer"   on public.tareas for select to anon using (true);
create policy "crear"  on public.tareas for insert to anon with check (true);
create policy "editar" on public.tareas for update to anon using (true) with check (true);
create policy "borrar" on public.tareas for delete to anon using (true);

-- 5) Partidos (con el amistoso del 5/12 cargado)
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

insert into public.partidos (id, fecha, tipo, rival, goles_favor, goles_contra, foto, logo_rival)
values ('m1', '2026-12-05', 'Amistoso', 'Martona Selección', 0, 2, 'fotos/partido-2026-12-05.webp', 'logos/la-martona.webp')
on conflict (id) do update set foto = coalesce(public.partidos.foto, excluded.foto),
                               logo_rival = coalesce(public.partidos.logo_rival, excluded.logo_rival);

-- Próximo amistoso (sábado 12/12, 16:30 a confirmar, buscando rival)
insert into public.partidos (id, fecha, tipo, rival, notas)
values ('m2', '2026-12-12', 'Amistoso', 'Rival a confirmar', 'Sábado 16:30 (a confirmar) · Estamos buscando rival')
on conflict (id) do nothing;

-- 6) Cambios en vivo para temas y partidos
do $$ begin alter publication supabase_realtime add table public.tareas;   exception when duplicate_object then null; end $$;
do $$ begin alter publication supabase_realtime add table public.partidos; exception when duplicate_object then null; end $$;

-- 7) Control: tiene que mostrar las 3 tablas y los campos nuevos
select 'tablas' as que, string_agg(table_name, ', ' order by table_name) as detalle
from information_schema.tables
where table_schema = 'public' and table_name in ('jugadores_historial', 'tareas', 'partidos')
union all
select 'campos jugadores', string_agg(column_name, ', ' order by column_name)
from information_schema.columns
where table_schema = 'public' and table_name = 'jugadores'
  and column_name in ('nick','foot','cumple','uf','invitado','talle','dorso','hijo','hijo_talle');
