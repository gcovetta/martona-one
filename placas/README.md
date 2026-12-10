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

## Esquema aprobado (dic 2026)

Para partidos, fotos del plantel y cualquier placa nueva:

1. Arriba: escudo + "MARTONA UNITED" con líneas doradas.
2. Medio: el contenido principal (partido, camisetas, foto del plantel).
3. Abajo, bajo "NOS BANCAN":
   - The One y Dr. Maya juntos, en crema y sin recuadro (The One el más grande).
   - Con aire debajo, los de $350.000 todos del mismo tamaño: Factumplast, Nuevo Rumbo y MiaCargo en recuadro claro con sus colores; Studio P (cuadrado lima) y NP (versión negra) sin recuadro.
4. Banda final con la frase ("¡Vamos Martona!", "¡United es familia!").

Sponsors sin repetir. Cuando haya foto del plantel, achicar un poco los sponsors para darle lugar.
La función `wall1()` de `fuente/backdrop2.py` dibuja la franja de sponsors.
