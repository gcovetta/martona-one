-- Año de nacimiento de cada jugador (opcional, se carga en la ficha)
-- Supabase → SQL Editor → New query → pegar todo → Run
alter table public.jugadores add column if not exists anio_nac int;
notify pgrst, 'reload schema';
