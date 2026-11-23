"""TikTok (historia de Clash, lunes 20:00): así eran los primeros Juegos del clan.
Fuentes oficiales (Supercell, blog de Clash of Clans, consultadas el 23/11/2026):
- "Clan Games Are Back!" (21/12/2017): "increasing each player's personal point cap from 500 to 2000 points";
  el evento "will last four days"; 6 niveles, el último a los 30.000 puntos.
- "Clan Games Info (March 23)" (22/03/2018): "Maximum Points per Player: 3000"; "Seven Reward Tiers in total!",
  el 7º a los 50.000.
- "Clan Games Changes" (14/10/2021): tareas para completar en 1-5 ataques; revivir una tarea cuesta 5-20 gemas
  "instead of 10-60".
- Juegos del clan actuales: 22 al 28/11 (calendario oficial de noviembre 2026 y blog oficial 01/11/2026).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="HISTORIA DE CLASH", lines=[("ASÍ ERAN", "w"), ("LOS JUEGOS", "y"), ("DEL CLAN", "y")],
         sizes=(140, 150, 150), dur=3.5, color=2,
         card=K + "arte_aniversario_fiesta.jpg", card_y=1420,
         sticker=K + "carta_dorada_q.png", sticker_h=260, sticker_x=900, sticker_y=1720, sticker_t=1.2,
         vo="Ya están los Juegos del clan. Pero mirá cómo eran antes."),
    dict(type="change", name="TOPE POR JUGADOR", label="DICIEMBRE 2017", before="500", after="2.000", up=True,
         note="PUNTOS", source="Supercell, blog oficial (21/12/2017)", dur=4.5, color=1,
         vo="En diciembre de dos mil diecisiete, el tope por jugador subió de quinientos a dos mil puntos."),
    dict(type="stat", title="PREMIO MÁXIMO", value=30000, label="PUNTOS DEL CLAN", sub="Y DURABAN SOLO 4 DÍAS",
         source="Supercell, blog oficial (21/12/2017)", dur=3.5, color=4,
         vo="El último premio pedía treinta mil puntos, en solo cuatro días."),
    dict(type="list", title="MARZO 2018", icon="star", step=0.7,
         items=["TOPE: 3.000 PUNTOS", "7 NIVELES DE PREMIOS", "EL 7º: 50.000 PUNTOS"],
         source="Supercell, blog oficial (22/03/2018)", dur=4.5, color=3,
         sticker=K + "cofre_madera_hierro.png", sticker_h=260, sticker_x=900, sticker_y=1520, sticker_t=2.4,
         vo="En marzo de dos mil dieciocho: tope de tres mil y un séptimo premio a los cincuenta mil."),
    dict(type="versus", title="GEMAS POR REVIVIR TAREA", left=("ANTES", "10-60"), right=("DESDE 2021", "5-20"),
         source="Supercell, blog oficial (14/10/2021)", dur=4.0, color=0,
         sticker=K + "icono_diamante.png", sticker_h=180, sticker_x=540, sticker_y=1400, sticker_t=1.5,
         vo="Y en dos mil veintiuno, revivir una tarea bajó de hasta sesenta gemas a veinte."),
    dict(type="question", q=["¿CUÁNTOS PUNTOS", "HICISTE YA?"], options=["NI UNO", "MÁS DE 1.000", "YA ESTOY AL TOPE"],
         source="Juegos del clan: 22 al 28/11", dur=3.5, color=5,
         vo="Van hasta el veintiocho. ¿Cuántos puntos hiciste ya? Comentá."),
    dict(type="outro", dur=2.5, color=2),
], title="Así eran los Juegos del clan", bg_pool=[K + "arte_coliseo_en_las_nubes.jpg", "capturas/menu_eventos_1.jpg",
                                                   K + "arte_aniversario_paisaje.jpg", "capturas/evento_racha_premios_1.jpg"])

if __name__ == "__main__":
    main(EP)
