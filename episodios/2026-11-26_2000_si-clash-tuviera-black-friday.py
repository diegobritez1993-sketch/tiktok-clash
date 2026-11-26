"""TikTok (humor / ¿qué pasaría si...?, jueves 20:00): si Clash tuviera Black Friday.
Ofertas IMAGINARIAS (humor, no son reales; se aclara en pantalla). Black Friday 2026 = viernes 27/11.
Único dato: la mejora al Ayuntamiento 19 cuesta 27 millones de oro (GamingonPhone 13/11/2026, ya usado en el historial #34).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="MAÑANA ES BLACK FRIDAY", lines=[("¿Y SI CLASH", "w"), ("TUVIERA", "w"), ("BLACK FRIDAY?", "y")],
         sizes=(140, 140, 130), card=K + "arte_aniversario_fiesta.jpg", card_y=1420, dur=3.5, color=4,
         sticker=K + "duende_con_bolsa.png", sticker_h=340, sticker_x=870, sticker_y=1720, sticker_t=1.0,
         vo="Mañana es Black Friday. ¿Y si Clash también tuviera?"),
    dict(type="list", title="OFERTAS SOÑADAS", icon="star", step=0.7,
         items=["MUROS AL 2x1", "CONSTRUCTOR DE REGALO", "ESCUDO POR UN MES", "REINA QUE NO SE PIERDE"],
         source="Humor: ofertas imaginarias, no son reales", dur=4.5, color=1,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=320, sticker_x=870, sticker_y=1650, sticker_t=3.0,
         vo="Muros dos por uno, un constructor de regalo, y una Reina que no se pierde."),
    dict(type="change", name="MEJORA AL TH19", label="«SUPER OFERTA»", before="27 MILLONES", after="27 MILLONES",
         up=False, note="ahora con 0% de descuento", source="Humor · costo real: 27 M de oro (GamingonPhone)",
         dur=4.5, color=0,
         vo="La mejora al Ayuntamiento diecinueve: antes, veintisiete millones. Ahora... veintisiete millones."),
    dict(type="versus", title="VOS EN BLACK FRIDAY", left=("EL PLAN", "AHORRAR GEMAS"), right=("LA REALIDAD", "TODO EN SKINS"),
         dur=4.0, color=2,
         sticker=K + "icono_diamante.png", sticker_h=240, sticker_x=880, sticker_y=1650, sticker_t=2.0,
         vo="El plan: ahorrar gemas. La realidad: todo en skins."),
    dict(type="question", q=["¿QUÉ OFERTA", "QUERÉS VOS?"], options=["MUROS 2x1", "CONSTRUCTOR GRATIS", "ESCUDO ETERNO"],
         dur=4.0, color=3,
         vo="¿Qué oferta querrías vos? Comentá."),
    dict(type="outro", dur=2.5, color=4),
], title="Si Clash tuviera Black Friday",
   bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/lista_mejoras.jpg", "capturas/aldea_nueva_interfaz.jpg",
            K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
