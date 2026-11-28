"""TikTok (humor / ¿qué pasaría si...?, sábado 20:00): si Clash fuera la vida real.
Humor sin datos (situaciones imaginarias). Único guiño real: la mejora al Ayuntamiento 19 tarda 13 días
(GamingonPhone 13/11/2026, ya usado en el historial #34).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿QUÉ PASARÍA SI...?", lines=[("¿Y SI CLASH", "w"), ("FUERA LA", "w"), ("VIDA REAL?", "y")],
         sizes=(140, 140, 150), card=K + "humor_barbaro_cine_palomitas.jpg", card_y=1420, dur=3.5, color=3,
         sticker=K + "barbaro_realista_espada.png", sticker_h=400, sticker_x=860, sticker_y=1680, sticker_t=1.0,
         vo="¿Qué pasaría si Clash fuera la vida real?"),
    dict(type="list", title="TU BARRIO EN CLASH", icon="star", step=0.8,
         items=["EL VECINO TE ROBA EL ORO", "PEDÍS SAL, LLEGA UN P.E.K.K.A", "TU SUEGRA PIDE TROPAS"],
         source="Humor: situaciones imaginarias", dur=5.0, color=4,
         sticker=K + "duende_con_bolsa.png", sticker_h=300, sticker_x=880, sticker_y=1700, sticker_t=3.0,
         vo="El vecino te roba el oro, pedís sal y te mandan un Peka, y tu suegra te pide tropas."),
    dict(type="change", name="ARREGLAR TU CASA", label="TIEMPO DE OBRA", before="UNA TARDE", after="13 DÍAS",
         up=True, note="y el constructor duerme en la obra", source="Humor · el TH19 tarda 13 días de verdad",
         dur=4.5, color=1,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=300, sticker_x=880, sticker_y=1700, sticker_t=2.0,
         vo="¿Arreglar la casa? Trece días. Y el constructor durmiendo en la obra."),
    dict(type="versus", title="CUANDO TE ROBAN", left=("EN CLASH", "VENGANZA"), right=("EN LA VIDA", "LA DENUNCIA"),
         dur=4.0, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=300, sticker_x=540, sticker_y=1450, sticker_t=1.8,
         vo="Si te roban en Clash, venganza. En la vida real, a hacer la denuncia."),
    dict(type="question", q=["¿CUÁL SERÍA", "LA PEOR?"], options=["EL VECINO LADRÓN", "LA SUEGRA", "EL CONSTRUCTOR"],
         dur=4.0, color=2,
         vo="¿Cuál sería la peor? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="Si Clash fuera la vida real",
   bg_pool=["capturas/aldea_nueva_interfaz.jpg", K + "arte_aniversario_fiesta.jpg", "capturas/lista_mejoras.jpg",
            K + "arte_aniversario_paisaje.jpg"])

if __name__ == "__main__":
    main(EP)
