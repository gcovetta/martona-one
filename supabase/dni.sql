-- DNI de los jugadores (para autorizar en partidos de visitante)
-- Se guarda en la tabla protegida de contactos: solo se ve con el PIN de admin.
-- Supabase → SQL Editor → New query → pegar todo → Run

alter table public.contactos add column if not exists dni text;

drop function if exists public.guardar_contacto(text, text, text);
drop function if exists public.guardar_contacto(text, text, text, text);
create function public.guardar_contacto(p_id text, p_email text, p_tel text, p_dni text default null)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not exists (select 1 from public.jugadores where id = p_id) then
    raise exception 'jugador inexistente';
  end if;
  insert into public.contactos (jugador_id, email, telefono, dni)
  values (p_id, nullif(trim(p_email), ''), nullif(trim(p_tel), ''), nullif(regexp_replace(coalesce(p_dni, ''), '\D', '', 'g'), ''))
  on conflict (jugador_id) do update set
    email       = coalesce(nullif(trim(excluded.email), ''), public.contactos.email),
    telefono    = coalesce(nullif(trim(excluded.telefono), ''), public.contactos.telefono),
    dni         = coalesce(excluded.dni, public.contactos.dni),
    actualizado = now();
end $$;

drop function if exists public.ver_contactos(text);
create function public.ver_contactos(p_pin text)
returns table (jugador_id text, email text, telefono text, dni text)
language plpgsql security definer set search_path = public, extensions as $$
begin
  if encode(extensions.digest('martona-admin:' || coalesce(p_pin, ''), 'sha256'), 'hex')
     <> '83e8822b33be4a6c7cb88716a92d38fd481b79f991ca5d5f8e6fdf908c3c1a9e' then
    raise exception 'PIN incorrecto';
  end if;
  return query select c.jugador_id, c.email, c.telefono, c.dni from public.contactos c;
end $$;

revoke all on function public.guardar_contacto(text, text, text, text) from public;
revoke all on function public.ver_contactos(text) from public;
grant execute on function public.guardar_contacto(text, text, text, text) to anon, authenticated;
grant execute on function public.ver_contactos(text) to anon, authenticated;

notify pgrst, 'reload schema';
select count(*) as contactos_cargados, count(dni) as con_dni from public.contactos;
