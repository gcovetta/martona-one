-- Contactos de Martona United (email y teléfono)
-- Se guardan en una tabla aparte que NO se puede leer con la clave pública de la app.
-- Cualquiera puede cargar o actualizar su contacto; solo quien sabe el PIN de admin puede verlos.
-- Supabase → SQL Editor → New query → pegar todo → Run

create table if not exists public.contactos (
  jugador_id  text primary key,
  email       text,
  telefono    text,
  actualizado timestamptz not null default now()
);

-- Sin políticas: con la clave de la app no se puede leer ni escribir directo.
alter table public.contactos enable row level security;

-- Guardar o actualizar el contacto de un jugador (lo usa el formulario de la ficha)
create or replace function public.guardar_contacto(p_id text, p_email text, p_tel text)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not exists (select 1 from public.jugadores where id = p_id) then
    raise exception 'jugador inexistente';
  end if;
  insert into public.contactos (jugador_id, email, telefono)
  values (p_id, nullif(trim(p_email), ''), nullif(trim(p_tel), ''))
  on conflict (jugador_id) do update set
    email       = coalesce(nullif(trim(excluded.email), ''), public.contactos.email),
    telefono    = coalesce(nullif(trim(excluded.telefono), ''), public.contactos.telefono),
    actualizado = now();
end $$;

-- Ver todos los contactos: solo con el PIN de admin
create or replace function public.ver_contactos(p_pin text)
returns table (jugador_id text, email text, telefono text)
language plpgsql security definer set search_path = public, extensions as $$
begin
  if encode(extensions.digest('martona-admin:' || coalesce(p_pin, ''), 'sha256'), 'hex')
     <> '83e8822b33be4a6c7cb88716a92d38fd481b79f991ca5d5f8e6fdf908c3c1a9e' then
    raise exception 'PIN incorrecto';
  end if;
  return query select c.jugador_id, c.email, c.telefono from public.contactos c;
end $$;

revoke all on function public.guardar_contacto(text, text, text) from public;
revoke all on function public.ver_contactos(text) from public;
grant execute on function public.guardar_contacto(text, text, text) to anon, authenticated;
grant execute on function public.ver_contactos(text) to anon, authenticated;

-- Control: tiene que decir 0 filas (o las que ya haya) sin error
select count(*) as contactos_cargados from public.contactos;
