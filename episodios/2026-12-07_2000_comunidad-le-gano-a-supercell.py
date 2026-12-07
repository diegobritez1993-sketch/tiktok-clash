"""TikTok (historia de Clash / lo que dice la comunidad, lunes 20:00): la vez que la comunidad le ganó a Supercell.
Datos (consultados el 07/12/2026):
- 01/09/2024: el Pase de oro de septiembre cambia el aspecto de héroe por una decoración de dados
  ("Decisive Dice"), según Supercell para que sea "accesible y usable por todos".
- Queja masiva en Reddit; 04/09/2024 Supercell publica "Changes to Gold Pass - Important Message" en r/ClashOfClans:
  vuelve el aspecto de héroe (un aspecto del Gran centinela al final del pase), 20 menas estelares gratis para todos
  en el camino gratis, los próximos pases mantienen aspectos exclusivos y los cambios se avisarán antes.
  Fuente: GamingonPhone (04/09/2024); Sportskeeda ("Clash of Clans fixes Gold Pass following community backlash").
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "GamingonPhone (04/09/2024)"
EP = Episode([
    dict(type="hook", kicker="HISTORIA DE CLASH", lines=[("LA VEZ QUE", "w"), ("LA COMUNIDAD", "w"), ("LE GANÓ A", "y"), ("SUPERCELL", "y")],
         sizes=(130, 130, 140, 150), card=K + "humor_barbaro_rey_asustados.jpg", card_y=1450, dur=4.0, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=330, sticker_x=880, sticker_y=1750, sticker_t=1.0,
         vo="¿Sabías que una vez los jugadores le ganaron a Supercell? Te cuento."),
    dict(type="versus", title="PASE DE ORO SEPT. 2024", left=("ANTES", "SKIN"), right=("EL CAMBIO", "DADOS"),
         source="GamingonPhone (04/09/2024)", dur=4.5, color=4,
         sticker=K + "carta_dorada_q.png", sticker_h=260, sticker_x=880, sticker_y=1700, sticker_t=1.6,
         vo="En septiembre de dos mil veinticuatro, el pase de oro cambió el aspecto de héroe por una decoración de dados."),
    dict(type="alert", lines=[("REDDIT", "w"), ("EXPLOTÓ", "r")], sizes=(140, 150),
         sub="QUEJAS POR TODOS LADOS", dur=3.5, color=1,
         sticker=K + "humor_barbaro_cine_palomitas.jpg", sticker_h=560, sticker_x=540, sticker_y=1560, sticker_t=1.0,
         vo="Y Reddit explotó. Quejas por todos lados."),
    dict(type="list", title="EN 4 DÍAS SUPERCELL...", icon="check", step=0.8,
         items=["DEVOLVIÓ EL ASPECTO", "SUMÓ UNO DEL CENTINELA", "20 MENAS ESTELARES", "PROMETIÓ AVISAR ANTES"],
         source=SRC, dur=6.0, color=3,
         sticker=K + "medalla_dorada_rombo.png", sticker_h=230, sticker_x=880, sticker_y=1640, sticker_t=3.2,
         vo="A los cuatro días dio marcha atrás: volvió el aspecto de héroe, regaló veinte menas estelares y prometió avisar antes."),
    dict(type="question", q=["¿QUÉ CAMBIO", "DEBERÍAN", "REVERTIR HOY?"], options=["EL PASE DE ORO", "LAS LIGAS", "OTRO (COMENTÁ)"],
         dur=4.0, color=2, sticker=K + "estatua_barbaro_estrella.png", sticker_h=260, sticker_x=900, sticker_y=1800,
         sticker_t=1.4, vo="¿Y hoy qué cambio deberían revertir? Comentá."),
    dict(type="outro", dur=2.5, color=5),
], title="La comunidad le ganó a Supercell",
   bg_pool=[K + "arte_aniversario_fiesta.jpg", "capturas/menu_eventos_2.jpg",
            K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
