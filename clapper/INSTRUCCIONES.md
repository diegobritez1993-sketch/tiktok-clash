# Clapper — versión diaria con TEXTOS EN INGLÉS (voz en español)

Tarea APARTE de la producción diaria. NO toca Metricool, ni TikTok, ni YouTube, ni historial.md. Solo arma las versiones
para Clapper de los videos verticales del día y se las manda a Diego para que las suba él a mano.

1. `git pull` en /home/claude/tiktok-clash. Tomar los episodios verticales de HOY: `episodios/AAAA-MM-DD_HHMM_*.py`
   (13:00 y 20:00). NO incluir la trivia larga (`*trivia-larga*`, es horizontal para YouTube). Si todavía no están
   (la tarea principal corre a las 09:10), hacer `git pull` cada 5 minutos hasta 60 minutos; si siguen sin aparecer,
   avisarle a Diego y terminar.
2. Por cada uno, crear `clapper/episodios/<mismo-nombre>_en.py` copiando el original y cambiando SOLO:
   - arriba, antes del import del motor: `os.environ["CLASH_LANG"] = "en"` y la ruta `"..", "..", "motor"`.
   - TODO el texto en pantalla al **inglés** (kicker, lines, title, label, sub, items, q, options, left/right, source,
     etc.), natural y con gancho, en MAYÚSCULAS y corto (ítems ≤ ~28 caracteres). Nombres del juego como en la versión en
     inglés del juego (Raid Weekend, Capital Gold, Clan Games, Hog Rider, Town Hall 19...). Números en formato inglés.
   - Los `vo` (voz en off) quedan **en español, iguales al original**. Los textos fijos del motor (outro, "Source:",
     "DROP IT IN THE COMMENTS!", trivia) salen solos en inglés con CLASH_LANG=en.
   - Mismas imágenes, stickers, colores y duraciones. Referencia: `clapper/episodios/2026-11-27_*_en.py`.
3. `python clapper/episodios/X_en.py preview /tmp/prev_X` y MIRAR hoja.jpg (textos encimados o cortados → corregir).
   Luego `build clapper/publicados/X_en.mp4`.
4. Commit + push a main de `clapper/` (episodios y mp4).
5. Mandar a Diego: `SendUserFile` con cada mp4 (display "attach", status "proactive") y `SendUserMessage` con, por
   video, un bloque listo para copiar EN INGLÉS: **Title** (máx ~60 caracteres, 1-2 emojis), **Description** (1-2 frases
   + pregunta para comentar + "Source: ..." si hay datos) y **EXACTAMENTE 3 hashtags** con `#clashofclans` primero.
   Decirle a qué hora sale el original (13:00 / 20:00) para que lo suba cuando quiera.
