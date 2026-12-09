-- Estado de contactos: dice si cada jugador ya cargó email, teléfono y DNI, y muestra solo los
-- últimos 3 números del DNI (••.•••.789) para que cada uno confirme que está bien, sin exponerlo entero.
-- Supabase → SQL Editor → New query → pegar todo → Run

drop function if exists public.contactos_estado();
create function public.contactos_estado()
returns table (jugador_id text, tiene_email boolean, tiene_tel boolean, tiene_dni boolean, dni_fin text)
language sql security definer set search_path = public as $$
  select c.jugador_id, c.email is not null, c.telefono is not null, c.dni is not null, right(c.dni, 3) from public.contactos c;
$$;

revoke all on function public.contactos_estado() from public;
grant execute on function public.contactos_estado() to anon, authenticated;

notify pgrst, 'reload schema';
select count(*) filter (where tiene_dni) as con_dni from public.contactos_estado();
