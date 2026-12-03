"""TikTok (tips / ¿sabías que?, jueves 13:00): mañana llueven yetis + lo que pocos saben de los miniyetis.
Fuentes (consultadas el 03/12/2026):
- Supercell, blog oficial "The Winter Hunt Has Begun!" (01/12/2026): "Mass Troop: Frost Yeti" 4-5/12, se suma a tu
  ejército por tiempo limitado (no da cantidad ni ayuntamiento: no se dice en pantalla). Confirmado por clashscout.gg y
  GamingonPhone (2 días).
- Supercell, blog oficial en español "Notas completas de la actualización de junio" (18/06/2024): "Anteriormente, los yetis
  solo generaban 1 miniyeti cuando recibían 600 de daño acumulado. Sin embargo, si recibían 1800 de daño en un solo ataque,
  solo generaban 1 miniyeti. Esto se ha cambiado para que generen 1 miniyeti por cada 600 de daño recibido. Es decir, si un
  yeti recibe 1800 de daño, generará 3 miniyetis a la vez."
(Ojo: cocbasedrop.com fecha ese cambio en "junio 2026"; las notas oficiales son de junio de 2024: se usa 2024.)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
NOTAS = "Supercell, notas oficiales de junio (18/06/2024)"
EP = Episode([
    dict(type="hook", kicker="MAÑANA EN CLASH", lines=[("¡MAÑANA", "w"), ("LLUEVEN", "w"), ("YETIS!", "y")],
         sizes=(130, 150, 190), card="capturas/menu_eventos_2.jpg", card_y=1430, dur=3.5, color=5,
         sticker=K + "yeti_azul_con_canasta.png", sticker_h=400, sticker_x=850, sticker_y=1680, sticker_t=0.9,
         vo="Mañana llueven yetis en Clash. Y hay algo que pocos saben."),
    dict(type="alert", lines=[("TROPAS MASIVAS", "w"), ("DE YETI", "y")], sizes=(110, 140),
         sub="VIERNES 4 Y SÁBADO 5 DE DICIEMBRE", source="Supercell, blog oficial (01/12/2026)", dur=4.0, color=1,
         vo="Viernes cuatro y sábado cinco, el Yeti se suma a tu ejército por dos días."),
    dict(type="stat", title="¿SABÍAS QUE...?", value=600, prefix="", suffix="", label="DE DAÑO = 1 MINIYETI",
         sub="CADA VEZ QUE LE PEGAN AL YETI", source=NOTAS, dur=4.5, color=3,
         sticker=K + "oso_marron_azul.png", sticker_h=210, sticker_x=880, sticker_y=1470, sticker_t=2.0,
         vo="Cada seiscientos de daño que recibe el Yeti, suelta un miniyeti."),
    dict(type="change", name="UN GOLPE DE 1.800", label="MINIYETIS QUE SUELTA", before="1", after="3",
         note="Desde junio de 2024: salen todos de una", up=True, source=NOTAS, dur=4.5, color=2,
         vo="Antes, un golpe de mil ochocientos daba uno solo. Desde junio de dos mil veinticuatro, da tres de una."),
    dict(type="list", title="O SEA...", icon="check", step=0.7,
         items=["GOLPE MÁS FUERTE", "= MÁS MINIYETIS", "¡QUE LE PEGUEN!"], dur=3.8, color=4,
         card=K + "humor_barbaro_rey_asustados.jpg", card_y=1450, card_t=1.8,
         vo="O sea: cuanto más fuerte le pegan, más miniyetis te regala."),
    dict(type="question", q=["¿VAS A USAR", "LOS YETIS?"], options=["¡OBVIO!", "NI LOCO"],
         dur=3.5, color=0, vo="¿Los vas a usar mañana? Comentá."),
    dict(type="outro", dur=2.5, color=5),
], title="Mañana llueven yetis",
   bg_pool=["capturas/menu_eventos_1.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            "capturas/base_guerra_th18_armada.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
