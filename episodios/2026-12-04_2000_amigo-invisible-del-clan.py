"""TikTok (humor / ¿qué pasaría si...?, viernes 20:00): si tu clan hiciera amigo invisible.
Humor sin datos. Contexto real (no usado como dato en pantalla): temporada navideña "The Winter Hunt"
(Supercell, blog oficial 01/12/2026).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿QUÉ PASARÍA SI...?", lines=[("AMIGO", "w"), ("INVISIBLE", "y"), ("DEL CLAN", "w")],
         sizes=(150, 170, 140), card=K + "arte_aniversario_fiesta.jpg", card_y=1420, dur=3.6, color=2,
         sticker=K + "cofre_rosa_hexagono.png", sticker_h=260, sticker_x=880, sticker_y=1730, sticker_t=1.0,
         vo="¿Y si tu clan hiciera amigo invisible? Mirá lo que le toca a cada uno."),
    dict(type="list", title="LOS REGALOS", icon="star", step=0.9,
         items=["NO ATACA: ALARMA", "NO DONA: ESPEJO", "PIDE TODO: 1 BÁRBARO", "LÍDER: VACACIONES"],
         dur=7.5, color=0,
         vo="Al que no ataca, una alarma. Al que no dona, un espejo. Al que pide, un bárbaro. Y al líder, vacaciones."),
    dict(type="versus", title="¿QUÉ TE TOCÓ?", left=("PEDISTE", "SKIN"), right=("TE LLEGÓ", "UN MURO"),
         dur=4.5, color=4,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=360, sticker_x=540, sticker_y=1600, sticker_t=1.6,
         vo="Vos pediste un aspecto nuevo... y te llegó un muro nivel uno."),
    dict(type="alert", lines=[("EL QUE ORGANIZÓ", "w"), ("SE FUE DEL CLAN", "y")], sizes=(100, 110),
         sub="CON TODOS LOS REGALOS", dur=4.0, color=5,
         sticker=K + "duende_con_bolsa.png", sticker_h=320, sticker_x=860, sticker_y=1650, sticker_t=1.6,
         vo="Y el que organizó todo se fue del clan con los regalos."),
    dict(type="question", q=["¿QUÉ LE REGALÁS", "A TU CLAN?"], options=["UNA ALARMA", "TROPAS", "UN ESCUDO"],
         dur=4.0, color=1, vo="¿Y vos qué le regalarías a tu clan? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="Amigo invisible del clan",
   bg_pool=[K + "humor_barbaro_rey_asustados.jpg", "capturas/aldea_nueva_interfaz.jpg",
            K + "arte_coliseo_en_las_nubes.jpg", "capturas/guerra_desde_chat.jpg"])

if __name__ == "__main__":
    main(EP)
