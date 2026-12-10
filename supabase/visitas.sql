-- Uso de la app: cuántos la abren instalada (app) y cuántos desde el navegador (web).
-- Cada celular/compu cuenta una vez (id al azar guardado en ese dispositivo). Solo los admin con PIN ven los datos.
-- Supabase → SQL Editor → New query → pegar todo → Run

create table if not exists public.visitas (
  dispositivo text primary key,
  jugador_id  text,
  modo        text,          -- 'app' (instalada) o 'web' (navegador)
  plataforma  text,          -- 'iPhone', 'Android', 'Compu'
  version     text,
  aperturas   int not null default 1,
  primera     timestamptz not null default now(),
  ultima      timestamptz not null default now()
);
alter table public.visitas enable row level security;   -- sin políticas: nadie la lee ni escribe directo

drop function if exists public.registrar_visita(text, text, text, text, text);
create function public.registrar_visita(p_disp text, p_jugador text, p_modo text, p_plat text, p_ver text)
returns void language plpgsql security definer set search_path = public as $$
begin
  if p_disp is null or length(p_disp) < 8 or length(p_disp) > 64 then return; end if;
  insert into public.visitas (dispositivo, jugador_id, modo, plataforma, version)
  values (p_disp, nullif(left(p_jugador, 40), ''), left(p_modo, 8), left(p_plat, 12), left(p_ver, 12))
  on conflict (dispositivo) do update set
    jugador_id = coalesce(excluded.jugador_id, visitas.jugador_id),
    modo = excluded.modo, plataforma = excluded.plataforma, version = excluded.version,
    aperturas = visitas.aperturas + 1, ultima = now();
end $$;

drop function if exists public.ver_visitas(text);
create function public.ver_visitas(p_pin text)
returns table (dispositivo text, jugador_id text, modo text, plataforma text, version text, aperturas int, primera timestamptz, ultima timestamptz)
language plpgsql security definer set search_path = public, extensions as $$
begin
  if encode(extensions.digest('martona-admin:' || coalesce(p_pin, ''), 'sha256'), 'hex')
     <> '83e8822b33be4a6c7cb88716a92d38fd481b79f991ca5d5f8e6fdf908c3c1a9e' then
    raise exception 'PIN incorrecto';
  end if;
  return query select v.dispositivo, v.jugador_id, v.modo, v.plataforma, v.version, v.aperturas, v.primera, v.ultima
    from public.visitas v order by v.ultima desc;
end $$;

revoke all on function public.registrar_visita(text, text, text, text, text) from public;
revoke all on function public.ver_visitas(text) from public;
grant execute on function public.registrar_visita(text, text, text, text, text) to anon, authenticated;
grant execute on function public.ver_visitas(text) to anon, authenticated;

notify pgrst, 'reload schema';
select 'listo' as estado;
