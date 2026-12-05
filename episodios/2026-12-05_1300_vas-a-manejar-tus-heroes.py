"""TikTok (novedades del mes, sábado 13:00): ¿vas a manejar a tus héroes?
Datos (Supercell, blog oficial en español "Empieza la caza invernal", 01/12/2026):
- Desafío "Controla la caza": del 23/12 al 1/1. "Toma el control de tus héroes en este desafío especial a través de
  varios niveles."
- "Opciones de batalla": del 9 al 23/12. "Al destruir aldeas enemigas, podrás invocar tropas de Clashvidad para que
  te ayuden o desbloquear recursos adicionales".
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (01/12/2026)"
EP = Episode([
    dict(type="hook", kicker="NOVEDAD DE DICIEMBRE", lines=[("¿VAS A", "w"), ("MANEJAR A", "w"), ("TUS HÉROES?", "y")],
         sizes=(150, 150, 150), card="capturas/heroe_reina_stats.jpg", card_y=1420, dur=4.0, color=2,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=340, sticker_x=880, sticker_y=1730, sticker_t=1.0,
         vo="¿Manejar a tus héroes vos mismo? Supercell lo confirmó."),
    dict(type="alert", lines=[("DESAFÍO", "w"), ("CONTROLA LA CAZA", "y")], sizes=(110, 100),
         sub="DEL 23/12 AL 1/1 · VARIOS NIVELES", source=SRC, dur=5.0, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=360, sticker_x=540, sticker_y=1560, sticker_t=1.4,
         vo="Se llama Controla la caza: del veintitrés de diciembre al uno de enero, con varios niveles."),
    dict(type="list", title="ANTES: OPCIONES DE BATALLA", icon="star", step=0.9,
         items=["DEL 9 AL 23 DE DICIEMBRE", "DESTRUÍS ALDEAS ENEMIGAS", "INVOCÁS TROPAS NAVIDEÑAS", "O RECURSOS EXTRA"],
         source=SRC, dur=7.0, color=5,
         vo="Y antes, del nueve al veintitrés: al destruir aldeas, invocás tropas de Clashvidad o ganás recursos extra."),
    dict(type="question", q=["¿TE GUSTA MANEJAR", "A LOS HÉROES?"], options=["¡SÍ, POR FIN!", "PREFIERO LO DE SIEMPRE", "DEPENDE"],
         dur=4.0, color=1, sticker=K + "yeti_azul_con_canasta.png", sticker_h=240, sticker_x=900, sticker_y=1800,
         sticker_t=1.5, vo="¿Te gusta la idea de manejar a tus héroes? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="¿Vas a manejar a tus héroes?",
   bg_pool=["capturas/heroe_reina_stats.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            "capturas/menu_eventos_1.jpg", K + "arte_batalla_esqueletos_bruja.jpg"])

if __name__ == "__main__":
    main(EP)
