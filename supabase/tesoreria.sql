-- Tesorería (etapa de prueba): montos, cuotas pagadas y gastos.
-- Correlo una sola vez en Supabase → SQL Editor → New query.

create table if not exists public.teso_config (
  id   text primary key,
  data jsonb not null default '{}'::jsonb
);

create table if not exists public.teso_pagos (
  id             text primary key,
  jugador_id     text not null,
  mes            text not null,            -- '2026-12'
  monto          int  not null,
  estado         text not null default 'revisar',  -- 'revisar' | 'ok'
  comprobante    text,                     -- imagen comprimida
  nota           text,
  creado         bigint,
  confirmado_por text
);

create table if not exists public.teso_movs (
  id          text primary key,
  fecha       date not null,
  tipo        text not null,               -- 'gasto' | 'ingreso'
  categoria   text not null,
  detalle     text,
  monto       int  not null,
  comprobante text,
  fondo       text not null default 'caja'  -- 'caja' (cuotas del mes) | 'sponsors' (fondo aparte)
);
-- si ya habías creado la tabla antes, esto le agrega la columna:
alter table public.teso_movs add column if not exists fondo text not null default 'caja';

alter table public.teso_config enable row level security;
alter table public.teso_pagos  enable row level security;
alter table public.teso_movs   enable row level security;

-- Para la prueba, la app puede leer y escribir. Antes de abrirla al plantel lo cerramos con PIN de tesorero.
drop policy if exists "teso_config abierta en prueba" on public.teso_config;
create policy "teso_config abierta en prueba" on public.teso_config for all to anon using (true) with check (true);
drop policy if exists "teso_pagos abierta en prueba" on public.teso_pagos;
create policy "teso_pagos abierta en prueba" on public.teso_pagos for all to anon using (true) with check (true);
drop policy if exists "teso_movs abierta en prueba" on public.teso_movs;
create policy "teso_movs abierta en prueba" on public.teso_movs for all to anon using (true) with check (true);

do $$ begin
  alter publication supabase_realtime add table public.teso_config, public.teso_pagos, public.teso_movs;
exception when duplicate_object then null; end $$;
