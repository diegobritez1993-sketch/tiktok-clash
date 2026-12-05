"""TikTok (humor, sábado 20:00): Navidad en Clash vs Navidad acá (diciembre con calor en Sudamérica).
Único dato: la nieve llega a la aldea el 8/12 y el aspecto Rey lobo sale el 5/12
(Supercell, blog oficial en español "Empieza la caza invernal", 01/12/2026). El resto es humor.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Nieve el 8/12: Supercell, blog oficial (01/12/2026)"
EP = Episode([
    dict(type="hook", kicker="HUMOR", lines=[("NAVIDAD EN", "w"), ("CLASH", "y"), ("VS ACÁ", "r")],
         sizes=(140, 190, 160), card="capturas/aldea_nueva_interfaz.jpg", card_y=1420, dur=3.3, color=4,
         sticker=K + "yeti_azul_con_canasta.png", sticker_h=330, sticker_x=870, sticker_y=1730, sticker_t=1.0,
         vo="Navidad en Clash contra Navidad acá. No es lo mismo."),
    dict(type="versus", title="LA ALDEA", left=("EN CLASH", "NIEVE"), right=("ACÁ", "40 GRADOS"),
         source=SRC, dur=4.0, color=5,
         vo="El ocho de diciembre a la aldea le cae nieve. Acá, cuarenta grados a la sombra."),
    dict(type="versus", title="EL REY", left=("EN CLASH", "REY LOBO"), right=("VOS EN", "CHINELAS"),
         dur=4.0, color=0,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=330, sticker_x=540, sticker_y=1600, sticker_t=1.4,
         vo="El Rey se pone su aspecto de lobo. Vos, en chinelas."),
    dict(type="list", title="DICIEMBRE ACÁ", icon="check", step=0.85,
         items=["TERERÉ BIEN HELADO", "EL CELU QUE QUEMA", "ATACAR CON VENTILADOR", "LIGA DE GUERRAS EN LA PILETA"],
         dur=5.3, color=3,
         vo="Acá es tereré bien helado, el celu que quema, y la Liga de guerras desde la pileta."),
    dict(type="alert", lines=[("EL ÚNICO HIELO", "w"), ("ESTÁ EN EL TERERÉ", "y")], sizes=(110, 95),
         sub="NI UN COPO DE NIEVE", dur=3.2, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=340, sticker_x=860, sticker_y=1660, sticker_t=1.2,
         vo="Y el único hielo que vas a ver, es el del tereré."),
    dict(type="question", q=["¿TU NAVIDAD ES", "CON NIEVE O CALOR?"], options=["NIEVE", "CALOR", "AIRE Y CLASH"],
         dur=3.8, color=1, vo="¿Y vos? ¿Navidad con nieve o con calor? Comentá de dónde sos."),
    dict(type="outro", dur=2.5, color=3),
], title="Navidad en Clash vs acá",
   bg_pool=[K + "humor_barbaro_duerme_con_trofeo.jpg", "capturas/aldea_nueva_interfaz.jpg",
            K + "arte_aniversario_paisaje.jpg", K + "humor_barbaro_rey_asustados.jpg"])

if __name__ == "__main__":
    main(EP)
