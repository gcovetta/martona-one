-- Avisos importantes + notificaciones al celular (push)
-- Supabase → SQL Editor → New query → pegar todo → Run

-- 1) Avisos: los ve todo el plantel en Inicio
create table if not exists public.avisos (
  id      bigserial primary key,
  titulo  text not null,
  texto   text,
  creado  timestamptz not null default now()
);
alter table public.avisos add column if not exists imagen text;
alter table public.avisos enable row level security;
drop policy if exists "avisos lectura" on public.avisos;
create policy "avisos lectura" on public.avisos for select to anon, authenticated using (true);
-- (solo se publican desde la función enviar-aviso, que pide el PIN de admin)

-- 2) Celulares que activaron las notificaciones (nadie los lee directo)
create table if not exists public.push_subs (
  endpoint   text primary key,
  p256dh     text not null,
  auth       text not null,
  jugador_id text,
  plataforma text,
  creado     timestamptz not null default now(),
  ultimo     timestamptz not null default now()
);
alter table public.push_subs enable row level security;

drop function if exists public.guardar_sub(text, text, text, text, text);
create function public.guardar_sub(p_endpoint text, p_p256dh text, p_auth text, p_jugador text, p_plat text)
returns void language plpgsql security definer set search_path = public as $$
begin
  if p_endpoint is null or p_endpoint !~ '^https://' or length(p_endpoint) > 1000 then return; end if;
  insert into public.push_subs (endpoint, p256dh, auth, jugador_id, plataforma)
  values (p_endpoint, left(p_p256dh, 200), left(p_auth, 100), nullif(left(p_jugador, 40), ''), left(p_plat, 12))
  on conflict (endpoint) do update set p256dh = excluded.p256dh, auth = excluded.auth,
    jugador_id = coalesce(excluded.jugador_id, push_subs.jugador_id), plataforma = excluded.plataforma, ultimo = now();
end $$;

drop function if exists public.borrar_sub(text);
create function public.borrar_sub(p_endpoint text)
returns void language sql security definer set search_path = public as $$
  delete from public.push_subs where endpoint = p_endpoint;
$$;

-- 3) Para el admin: quién tiene activadas las notificaciones (sin datos técnicos)
drop function if exists public.ver_subs(text);
create function public.ver_subs(p_pin text)
returns table (jugador_id text, plataforma text, creado timestamptz)
language plpgsql security definer set search_path = public, extensions as $$
begin
  if encode(extensions.digest('martona-admin:' || coalesce(p_pin, ''), 'sha256'), 'hex')
     <> '83e8822b33be4a6c7cb88716a92d38fd481b79f991ca5d5f8e6fdf908c3c1a9e' then
    raise exception 'PIN incorrecto';
  end if;
  return query select s.jugador_id, s.plataforma, s.creado from public.push_subs s order by s.creado desc;
end $$;

revoke all on function public.guardar_sub(text, text, text, text, text) from public;
revoke all on function public.borrar_sub(text) from public;
revoke all on function public.ver_subs(text) from public;
grant execute on function public.guardar_sub(text, text, text, text, text) to anon, authenticated;
grant execute on function public.borrar_sub(text) to anon, authenticated;
grant execute on function public.ver_subs(text) to anon, authenticated;

notify pgrst, 'reload schema';
select 'listo' as estado;
