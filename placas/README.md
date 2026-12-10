# Placas de Martona United

Imágenes 1080×1350 (Instagram / WhatsApp) con el backdrop de sponsors tipo conferencia de prensa.

- `plantilla-backdrop.jpg` — fondo vacío con los sponsors (para el próximo partido, con el rival adelante).
- `ejemplo-proximo-partido.jpg` — ejemplo de "Próximo partido" (escudo, VS, rival, día, hora y cancha).
- `united-es-familia.webp` — las 25 camisetas de los chicos (publicada en Inicio).

Regla de sponsors: se ven más los que aportaron más. Orden: The One ($1.300.000), Dr. Maya ($1.100.000),
y después Factumplast, Nuevo Rumbo, Studio P, MiaCargo y NP ($350.000 cada uno).

`fuente/` tiene los scripts (Python + Pillow) y los logos usados para regenerarlas:
`mk.py` (fondo, encabezado, recuadros), `fam.py` (camisetas), `optb3.py` (United es Familia),
`backdrop.py` (plantilla y próximo partido). Correr desde `placas/fuente/` con los logos en `logos/`.
