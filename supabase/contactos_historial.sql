-- Historial de cambios de contactos (DNI, mail, teléfono)
-- Cada vez que alguien cambia un dato queda anotado: cuándo, qué cambió,
-- qué jugador tenía elegido en la app ("quién soy") y desde qué celular.
-- No es una identificación segura (cualquiera puede elegir otro jugador), pero sirve para rastrear.
-- Supabase → SQL Editor → New query → pegar todo → Run

create table if not exists public.contactos_historial (
  hid          bigint generated always as identity primary key,
  jugador_id   text not null,          -- ficha que se cambió
  campo        text not null,          -- 'dni', 'email' o 'telefono'
  antes        text,
  despues      text,
  quien        text,                   -- jugador elegido en la app al guardar
  dispositivo  text,                   -- id del celular (anónimo)
  plataforma   text,
  cuando       timestamptz not null default now()
);
-- Sin políticas: con la clave de la app no se puede leer ni escribir directo.
alter table public.contactos_historial enable row level security;

drop function if exists public.guardar_contacto(text, text, text);
drop function if exists public.guardar_contacto(text, text, text, text);
drop function if exists public.guardar_contacto(text, text, text, text, text, text, text);
create function public.guardar_contacto(p_id text, p_email text, p_tel text, p_dni text default null,
                                        p_quien text default null, p_disp text default null, p_plat text default null)
returns void language plpgsql security definer set search_path = public as $$
declare
  v_old public.contactos%rowtype;
  v_email text := nullif(trim(p_email), '');
  v_tel   text := nullif(trim(p_tel), '');
  v_dni   text := nullif(regexp_replace(coalesce(p_dni, ''), '\D', '', 'g'), '');
begin
  if not exists (select 1 from public.jugadores where id = p_id) then
    raise exception 'jugador inexistente';
  end if;
  select * into v_old from public.contactos where jugador_id = p_id;

  insert into public.contactos (jugador_id, email, telefono, dni)
  values (p_id, v_email, v_tel, v_dni)
  on conflict (jugador_id) do update set
    email       = coalesce(excluded.email, public.contactos.email),
    telefono    = coalesce(excluded.telefono, public.contactos.telefono),
    dni         = coalesce(excluded.dni, public.contactos.dni),
    actualizado = now();

  if v_dni is not null and v_dni is distinct from v_old.dni then
    insert into public.contactos_historial (jugador_id, campo, antes, despues, quien, dispositivo, plataforma)
    values (p_id, 'dni', v_old.dni, v_dni, p_quien, p_disp, p_plat);
  end if;
  if v_email is not null and v_email is distinct from v_old.email then
    insert into public.contactos_historial (jugador_id, campo, antes, despues, quien, dispositivo, plataforma)
    values (p_id, 'email', v_old.email, v_email, p_quien, p_disp, p_plat);
  end if;
  if v_tel is not null and v_tel is distinct from v_old.telefono then
    insert into public.contactos_historial (jugador_id, campo, antes, despues, quien, dispositivo, plataforma)
    values (p_id, 'telefono', v_old.telefono, v_tel, p_quien, p_disp, p_plat);
  end if;
end $$;

-- Ver el historial: solo con el PIN de admin
drop function if exists public.ver_historial_contactos(text);
create function public.ver_historial_contactos(p_pin text)
returns table (hid bigint, jugador_id text, campo text, antes text, despues text,
               quien text, dispositivo text, plataforma text, cuando timestamptz)
language plpgsql security definer set search_path = public, extensions as $$
begin
  if encode(extensions.digest('martona-admin:' || coalesce(p_pin, ''), 'sha256'), 'hex')
     <> '83e8822b33be4a6c7cb88716a92d38fd481b79f991ca5d5f8e6fdf908c3c1a9e' then
    raise exception 'PIN incorrecto';
  end if;
  return query select h.hid, h.jugador_id, h.campo, h.antes, h.despues, h.quien, h.dispositivo, h.plataforma, h.cuando
    from public.contactos_historial h order by h.cuando desc limit 100;
end $$;

revoke all on function public.guardar_contacto(text, text, text, text, text, text, text) from public;
revoke all on function public.ver_historial_contactos(text) from public;
grant execute on function public.guardar_contacto(text, text, text, text, text, text, text) to anon, authenticated;
grant execute on function public.ver_historial_contactos(text) to anon, authenticated;

notify pgrst, 'reload schema';
select count(*) as cambios_registrados from public.contactos_historial;
