"""TikTok (filtraciones / novedades, sábado 13:00): ¿ya se filtraron los aspectos de diciembre?
FILTRACIÓN NO CONFIRMADA: video de YouTube "NEW December Skins LEAKED!" del canal Clash With Rithik (27/11/2026). Dice que
aparecieron en la Supercell Store: aspecto del Duque dragón para el Pase de oro de diciembre, aspecto GRATIS del Rey bárbaro
(misión de Black Friday) y un aspecto nuevo de la Reina arquera. No hay confirmación de Supercell (ggseason.com: tema del
Pase de diciembre "not announced yet"). No se dan los nombres de los aspectos (sin nombre en español verificado).
Confirmado: Desafío de la forja feroz 24/11-1/12 (Supercell, blog oficial 01/11/2026; trophycoach/ggseason);
inscripción a la Liga de guerras abre el 1 de cada mes, próxima martes 1/12 (clashscout.gg).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="SE TERMINA NOVIEMBRE", lines=[("¿SKINS DE", "w"), ("DICIEMBRE", "y"), ("FILTRADAS?", "r")],
         sizes=(140, 150, 140), card=K + "humor_barbaro_rey_asustados.jpg", card_y=1400, dur=4.0, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=360, sticker_x=870, sticker_y=1700, sticker_t=1.0,
         vo="¿Ya se filtraron los aspectos de diciembre? Mirá esto."),
    dict(type="hook", kicker="NO CONFIRMADO", lines=[("FILTRACIÓN", "r"), ("DE YOUTUBE", "w")],
         sizes=(150, 130), dur=3.5, color=0, card="capturas/boton_tienda.jpg", card_y=1400,
         vo="Ojo: es una filtración, no está confirmada. La publicó un creador en YouTube."),
    dict(type="list", title="RUMOR: LO QUE SE FILTRÓ", icon="star", step=0.8,
         items=["DUQUE DRAGÓN: PASE DE ORO", "REY BÁRBARO: GRATIS", "REINA ARQUERA: SKIN NUEVA"],
         source="RUMOR: Clash With Rithik (YouTube)", dur=5.0, color=4,
         sticker=K + "icono_diamante.png", sticker_h=240, sticker_x=880, sticker_y=1700, sticker_t=3.0,
         vo="Dicen que el Pase de oro trae un aspecto del Duque dragón, uno gratis del Rey y uno nuevo de la Reina."),
    dict(type="versus", title="LO QUE SÍ ES SEGURO", left=("FORJA FEROZ", "TERMINA 1/12"),
         right=("LIGA DE GUERRAS", "INSCRIPCIÓN 1/12"),
         source="Supercell, blog oficial (01/11/2026); clashscout.gg", dur=4.5, color=1,
         sticker=K + "medalla_dorada_rombo.png", sticker_h=220, sticker_x=540, sticker_y=1450, sticker_t=1.8,
         vo="Lo seguro: la forja feroz termina el uno de diciembre, y ese día abre la inscripción a la Liga de guerras."),
    dict(type="question", q=["¿QUÉ SKIN", "QUERÉS VOS?"], options=["DUQUE DRAGÓN", "REY BÁRBARO", "REINA ARQUERA"],
         source="Filtración no confirmada por Supercell", dur=4.0, color=3,
         vo="¿Cuál querés vos? Dejalo en los comentarios."),
    dict(type="outro", dur=2.5, color=2),
], title="Filtración skins de diciembre",
   bg_pool=["capturas/heroe_reina_stats.jpg", K + "arte_coliseo_en_las_nubes.jpg", "capturas/menu_eventos_2.jpg",
            K + "arte_aniversario_paisaje.jpg"])

if __name__ == "__main__":
    main(EP)
