"""TikTok (Humor, miércoles 20:00): los tipos de donadores que hay en todo clan.
Humor (sin datos). No repite: #6 (tipos de jugadores en la Liga de guerras), #26 (cosas que todos hicimos),
#81 (amigo invisible del clan).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="HUMOR · TU CLAN", lines=[("¿QUÉ TIPO DE", "w"), ("DONADOR", "y"), ("SOS?", "r")],
         sizes=(125, 175, 180), card=K + "arte_aniversario_fiesta.jpg", card_y=1430, dur=3.5, color=2,
         sticker=K + "duende_con_bolsa.png", sticker_h=330, sticker_x=870, sticker_y=1740, sticker_t=1.0,
         vo="En todo clan hay distintos tipos de donadores. ¿Vos cuál sos?"),
    dict(type="list", title="LOS DONADORES", icon="star", step=0.8,
         items=["EL QUE DONA SOLO BÁRBAROS", "EL QUE PIDE Y NUNCA DONA", "EL QUE DONA EN 0,1 SEGUNDOS",
                "EL QUE DONA LO QUE QUIERE"],
         dur=5.5, color=1, bg="capturas/guerra_desde_chat.jpg",
         vo="El que dona solo bárbaros. El que pide y nunca dona. El que dona al instante. Y el que dona lo que se le canta."),
    dict(type="versus", title="PEDISTE VS TE LLEGÓ", left=("DRAGONES", "5"), right=("DUENDES", "5"),
         dur=4.0, color=4, card=K + "humor_barbaro_cine_palomitas.jpg", card_y=1500,
         vo="Pediste cinco dragones para la guerra... y te llegaron cinco duendes."),
    dict(type="alert", lines=[("EL LÍDER TE", "w"), ("ESTÁ MIRANDO", "r")], sizes=(120, 130),
         sub="DONASTE 0 · RECIBISTE 2.000", dur=4.0, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=320, sticker_x=540, sticker_y=1420, sticker_t=1.0,
         vo="Y ojo: donaste cero, recibiste dos mil. El líder te está mirando."),
    dict(type="question", q=["¿CUÁL SOS", "VOS?"], options=["EL QUE DONA TODO", "EL QUE SOLO PIDE", "EL DE LOS BÁRBAROS"],
         dur=4.5, color=5,
         vo="¿Y vos qué tipo de donador sos? Etiquetá al de tu clan en los comentarios."),
    dict(type="outro", dur=2.5, color=3),
], title="Tipos de donadores",
   bg_pool=["capturas/guerra_desde_chat.jpg", K + "arte_aniversario_paisaje.jpg",
            "capturas/aldea_nueva_interfaz.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
