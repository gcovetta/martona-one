# Martona United · Más 40

App del plantel: cada jugador carga su posición ideal y dos alternativas, si está lesionado y cuántas semanas le faltan. La cancha muestra a todos en su posición ideal para ver dónde sobran o faltan jugadores, y la tabla lo resume por puesto.

## Puesta en marcha
1. **Supabase:** crear un proyecto, abrir *SQL Editor*, pegar `supabase/schema.sql` y ejecutar.
2. En *Project Settings → API* copiar la **Project URL** y la **publishable key** (o la anon key en Legacy API Keys), y pegarlas en `index.html` (`SUPABASE_URL` y `SUPABASE_ANON_KEY`).
3. **GitHub Pages:** *Settings → Pages → Deploy from a branch → main / root*. Queda en `https://gcovetta.github.io/martona-one/`.

Sin las claves de Supabase, la app funciona igual pero guarda solo en el navegador de cada uno.

**Ojo:** no hay login. Cualquiera que tenga el link puede ver y editar el plantel.

## App instalable y versiones
- Es una app web instalable (PWA): en iPhone, Safari → Compartir → *Agregar a inicio*; en Android, Chrome → *Instalar app*.
- **En cada publicación**, subí el número en `APP_VERSION` (index.html) y en `VERSION` (sw.js), los dos iguales. Así la app instalada muestra "Hay una versión nueva · Actualizar".

## Pendientes

- **Tesorería · confirmación automática con Mercado Pago:** que la app lea las transferencias que entran a la cuenta del equipo y marque sola quién pagó (por nombre y monto). Necesita primero la cuenta de Mercado Pago del equipo; después se conecta con un servicio en Supabase.
- **Ideas guardadas (dic 2026):**
  - Historia del equipo: línea de tiempo con fundación, primer partido, cambios de nombre, camisetas y torneos.
  - Vidriera de sponsors: cada logo lleva a su web o WhatsApp y la app cuenta los clics, para mostrarles el retorno.
  - Racha del equipo: partidos seguidos sin perder, último gol, mayor goleada.
  - Premios de fin de año votados: goleador, mejor compañero, revelación, el que nunca faltó.
  - Ficha del rival antes del partido: cómo juegan, figuras, cancha, resultado anterior.
  - Modo "día de partido": desde la mañana del partido, Inicio muestra hora, cancha, convocados, quién lleva la pelota, clima y un botón "llegué".
  - Penales: lista de pateadores con historial de convertidos y errados para decidir el orden.
- **Para cuando estemos anotados en el torneo:**
  - Placa del próximo partido con el backdrop de sponsors y el rival adelante (plantilla en `placas/`). Para el primer amistoso, usar el escudo redondo.
  - Notificaciones al celular: quién cumple años hoy, y el día del partido contra quién jugamos, a qué hora y, si es de visitante, la ubicación con Waze. Necesita avisos push (en iPhone, con la app instalada en la pantalla de inicio) y un envío programado desde Supabase.
  - Próximo partido en Inicio: tarjeta con rival, escudo, día, hora, local o visitante y botón de Waze, sacada del fixture.
  - Cuenta regresiva al debut y después a la próxima fecha.
  - Tabla automática: cargar los resultados de cada fecha y que la tabla de posiciones se arme sola.
  - Sancionados: cruzar la lista de sancionados de ADUES con el plantel y avisar si alguno está suspendido para la próxima fecha.
