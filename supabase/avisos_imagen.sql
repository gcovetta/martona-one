-- Avisos con imagen (correr una vez)
alter table public.avisos add column if not exists imagen text;
notify pgrst, 'reload schema';
