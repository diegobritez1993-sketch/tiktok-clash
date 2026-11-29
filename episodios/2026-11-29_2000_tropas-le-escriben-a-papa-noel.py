"""TikTok (humor / ¿qué pasaría si...?, domingo 20:00): si las tropas le escribieran a Papá Noel. Sin datos (humor).
Diciembre arranca el martes 1/12."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿QUÉ PASARÍA SI...?", lines=[("LAS TROPAS", "w"), ("LE ESCRIBIERAN", "y"), ("A PAPÁ NOEL", "w")],
         sizes=(140, 120, 130), card=K + "humor_mago_bana_bebe_dragon.jpg", card_y=1420, dur=3.5, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=320, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Y si las tropas le escribieran una carta a Papá Noel?"),
    dict(type="list", title="QUERIDO PAPÁ NOEL...", icon="chat", step=0.9,
         items=["ROMPEMUROS: LLEGAR AL MURO", "CURANDERA: QUE ME CUREN A MÍ", "DUENDE: MÁS ORO. MUCHO MÁS"],
         dur=5.0, color=3,
         sticker=K + "duende_con_bolsa.png", sticker_h=320, sticker_x=860, sticker_y=1540, sticker_t=3.2,
         vo="Rompemuros: llegar al muro. Curandera: que alguien me cure a mí. Duende: más oro."),
    dict(type="hook", kicker="EL BÁRBARO PIDE", lines=[("\"UNA REMERA,", "w"), ("QUE HACE", "y"), ("FRÍO\"", "w")],
         sizes=(130, 150, 170), dur=3.5, color=1,
         sticker=K + "barbaro_realista_espada.png", sticker_h=420, sticker_x=820, sticker_y=1500, sticker_t=0.8,
         vo="El Bárbaro pide una remera. Hace frío y anda sin nada."),
    dict(type="versus", title="LA CARTA DEL CONSTRUCTOR", left=("PIDIÓ", "VACACIONES"), right=("LE DIERON", "OBRAS"),
         dur=4.0, color=4,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=320, sticker_x=860, sticker_y=1600, sticker_t=1.5,
         vo="El constructor pidió vacaciones. Le regalaron más obras."),
    dict(type="alert", lines=[("\"QUERIDO", "w"), ("PAPÁ NOEL:", "y"), ("UN ESCUDO\"", "w")], sub="FIRMA: TU ALDEA, A LAS 3 AM",
         dur=4.0, color=2, bg=K + "humor_barbaro_rey_asustados.jpg",
         vo="Y tu aldea pide un escudo, porque a las tres de la mañana la atacan."),
    dict(type="question", q=["¿Y VOS QUÉ", "LE PEDÍS?"], options=["GEMAS", "UN CONSTRUCTOR", "EL TH19 AL MÁXIMO"],
         dur=3.5, color=5, vo="¿Y vos qué le pedís a Papá Noel? Comentá."),
    dict(type="outro", dur=2.5, color=0),
], title="Si las tropas le escribieran a Papá Noel",
   bg_pool=["capturas/aldea_nueva_interfaz.jpg", K + "arte_aniversario_fiesta.jpg",
            K + "humor_barbaro_cine_palomitas.jpg", "capturas/base_guerra_th18_armada.jpg"])

if __name__ == "__main__":
    main(EP)
