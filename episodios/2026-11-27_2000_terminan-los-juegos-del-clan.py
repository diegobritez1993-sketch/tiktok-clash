"""TikTok (tips / eventos, viernes 20:00): mañana 28/11 terminan los Juegos del clan.
Datos (consultados el 27/11/2026):
- Juegos del clan 22 al 28/11: calendario oficial de Supercell nov. 2026 y blog oficial 01/11/2026.
- MobileMatters, "All Rewards in May's Clan Games" (mayo 2026): "six tiers", nivel 6 a "50,000 Clan Game points";
  "you can choose only one reward from each reward tier for which your Clan qualifies";
  "Once the Clan Games end, you will have 7 days to collect your rewards." / "your reward will disappear".
- Sportskeeda (sept. 2025): 6 niveles, nivel VI a 50.000 puntos.
- TheGamer: "you always have the option to trash a challenge" (descartar tareas).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="alert", lines=[("MAÑANA SE", "w"), ("TERMINAN LOS", "w"), ("JUEGOS DEL CLAN", "y")], sizes=(110, 110, 110),
         sub="SÁBADO 28 DE NOVIEMBRE", source="Calendario oficial de Supercell, noviembre 2026", dur=4.0, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=340, sticker_x=870, sticker_y=1720, sticker_t=1.2,
         vo="¡Ojo! Mañana sábado se terminan los Juegos del clan."),
    dict(type="stat", title="EL ÚLTIMO PREMIO", value=50000, label="PUNTOS DEL CLAN", sub="SON 6 NIVELES DE PREMIOS",
         source="MobileMatters (mayo 2026); Sportskeeda", dur=4.0, color=4,
         sticker=K + "cofre_madera_hierro.png", sticker_h=240, sticker_x=880, sticker_y=1790, sticker_t=1.6,
         vo="El último nivel de premios pide cincuenta mil puntos entre todo el clan."),
    dict(type="list", title="ANTES DE QUE TERMINE", icon="check", step=0.7,
         items=["¿TAREA LARGA? DESCARTALA", "ELEGÍ UNA FÁCIL Y RÁPIDA", "HACÉ TUS PUNTOS HOY"],
         source="TheGamer (descartar tareas)", dur=4.5, color=3,
         sticker=K + "estatua_barbaro_estrella.png", sticker_h=280, sticker_x=900, sticker_y=1780, sticker_t=2.4,
         vo="Si te tocó una tarea larga, descartala y agarrá una rápida. Hacé tus puntos hoy."),
    dict(type="versus", title="DESPUÉS DE LOS JUEGOS", left=("PREMIOS", "ELEGÍS"), right=("PLAZO", "7 DÍAS"),
         source="MobileMatters, Clan Games (mayo 2026)", dur=4.0, color=1,
         sticker=K + "carta_dorada_q.png", sticker_h=220, sticker_x=540, sticker_y=1420, sticker_t=1.5,
         vo="Después elegís un premio por cada nivel que alcanzó tu clan. Tenés siete días."),
    dict(type="alert", lines=[("SI NO LOS ELEGÍS", "w"), ("SE PIERDEN", "r")], sizes=(100, 140),
         sub="¡NO TE OLVIDES!", source="MobileMatters, Clan Games (mayo 2026)", dur=3.5, color=0,
         vo="Si no los elegís a tiempo, los premios se pierden."),
    dict(type="question", q=["¿TU CLAN LLEGÓ", "AL MÁXIMO?"], options=["SÍ, 50.000", "NI CERCA", "¿QUÉ JUEGOS?"],
         source="Juegos del clan: 22 al 28/11", dur=3.5, color=2,
         vo="¿Tu clan llegó al máximo? Contame en los comentarios."),
    dict(type="outro", dur=2.5, color=5),
], title="Mañana terminan los Juegos del clan", bg_pool=["capturas/evento_racha_premios_1.jpg", K + "arte_aniversario_fiesta.jpg",
                                                          "capturas/menu_eventos_1.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
