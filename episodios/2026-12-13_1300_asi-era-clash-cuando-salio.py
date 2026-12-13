"""TikTok (historia de Clash, domingo 13:00): así era Clash cuando salió (agosto 2012).
Datos (consultados el 13/12/2026):
- Clash Ninja, "History of Updates - What has changed?": agosto 2012 lanzamiento mundial, "Maximum Town Hall Level: 8";
  septiembre 2012 "Spells introduced"; octubre 2012 TH9 + Ballesta + hechizo de Salto; enero 2013 héroes (Rey y Reina)
  y elixir oscuro; abril 2014 guerras de clanes.
- clasher.us, "Clash of Clans game - Release, History, Timeline": 02/08/2012 iOS, "The last Town Hall was level 8";
  18/09/2012 Fábrica de hechizos; 10/01/2013 héroes y elixir oscuro; 09/04/2014 guerras; 07/10/2013 Android.
- Wikipedia "Clash of Clans": iOS 2/8/2012, Android 7/10/2013 (ya usado en #7).
No repite: #9 (antes esto no existía: 2016-2025), #7/#11 (trivias de año de salida). Tema nuevo: el juego en su lanzamiento.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Clash Ninja, historial de actualizaciones; clasher.us"
EP = Episode([
    dict(type="hook", kicker="AGOSTO DE 2012", lines=[("ASÍ ERA", "w"), ("CLASH CUANDO", "y"), ("SALIÓ", "y")],
         sizes=(150, 140, 170), card=K + "arte_aniversario_fiesta.jpg", card_y=1430, dur=4.0, color=4,
         sticker=K + "estatua_barbaro_estrella.png", sticker_h=360, sticker_x=870, sticker_y=1730, sticker_t=1.0,
         vo="Así era Clash of Clans el día que salió, en agosto de dos mil doce."),
    dict(type="stat", value=8, label="AYUNTAMIENTO MÁXIMO", sub="HOY YA VAMOS POR EL 19",
         source=SRC, dur=4.0, color=1,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=360, sticker_x=820, sticker_y=1500, sticker_t=1.4,
         vo="El Ayuntamiento máximo era el ocho. Hoy ya vamos por el diecinueve."),
    dict(type="list", title="NO HABÍA... HASTA", icon="down", step=0.8,
         items=["HECHIZOS (SEPT. 2012)", "HÉROES (ENERO 2013)", "ELIXIR OSCURO (2013)", "GUERRAS (ABRIL 2014)"],
         source=SRC, dur=5.5, color=2,
         vo="No había hechizos, ni héroes, ni elixir oscuro. Y las guerras llegaron recién en dos mil catorce."),
    dict(type="versus", title="¿DÓNDE SE JUGABA?", left=("SOLO IPHONE", "2012"), right=("ANDROID", "2013"),
         source="Wikipedia; clasher.us", dur=4.5, color=5, card=K + "arte_aniversario_paisaje.jpg", card_y=1500,
         vo="Y solo se jugaba en iPhone: a Android llegó recién en octubre de dos mil trece."),
    dict(type="question", q=["¿CON QUÉ AYUNTAMIENTO", "EMPEZASTE VOS?"],
         options=["TH1 A TH8: VETERANO", "TH9 A TH13", "TH14 O MÁS"], dur=4.5, color=3,
         vo="¿Y vos? ¿Con qué Ayuntamiento empezaste a jugar? Comentá."),
    dict(type="outro", dur=2.5, color=0),
], title="Así era Clash cuando salió",
   bg_pool=["capturas/aldea_nueva_interfaz.jpg", K + "arte_aniversario_paisaje.jpg",
            "capturas/lista_mejoras.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
