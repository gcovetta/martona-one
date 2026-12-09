-- Estado de contactos: dice SI cada jugador ya cargó email, teléfono y DNI, sin mostrar los datos.
-- Sirve para que la app avise "DNI ya cargado ✓" a cualquiera, sin exponer el número.
-- Supabase → SQL Editor → New query → pegar todo → Run

drop function if exists public.contactos_estado();
create function public.contactos_estado()
returns table (jugador_id text, tiene_email boolean, tiene_tel boolean, tiene_dni boolean)
language sql security definer set search_path = public as $$
  select c.jugador_id, c.email is not null, c.telefono is not null, c.dni is not null from public.contactos c;
$$;

revoke all on function public.contactos_estado() from public;
grant execute on function public.contactos_estado() to anon, authenticated;

notify pgrst, 'reload schema';
select count(*) filter (where tiene_dni) as con_dni from public.contactos_estado();
