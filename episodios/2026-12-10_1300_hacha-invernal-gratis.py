"""TikTok (tips / eventos, jueves 13:00): ¿el Hacha invernal GRATIS? Cómo sumar puntos en el evento de forja.
Datos (consultados el 10/12/2026):
- GamingonPhone, "Clash of Clans Craft Event December 2026: How to collect Craft materials, unlock Blizzard Axe...":
  * Desde Ayuntamiento 8. 4 pedidos gratis por día; los que no hacés se acumulan (no se pierden).
  * 3 materiales comunes + 1 raro. Tu aldea produce 1 común (se recolecta del edificio del evento); los demás en
    batallas o cambiando con el clan (de a 50/100/150/200, uno por uno). El raro: con 3 estrellas o por intercambio.
  * Camino de 10.000 puntos de forja; el Hacha invernal gratis (nivel 1) a los 4.500 puntos.
- Supercell, blog oficial (17/11/2026): gratis desde TH8, pase opcional. Calendario: forjado 9-23/12 (blog 01/12/2026).
No repite: #49 (anuncio + pase), #84 (cuánta mena cuesta), #90 (humor). Acá: cómo se juega el evento.
Nombres de los materiales en español sin verificar: no se nombran.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "GamingonPhone, guía del evento de forja (dic. 2026)"
EP = Episode([
    dict(type="hook", kicker="YA EMPEZÓ LA FORJA", lines=[("¿EL HACHA", "w"), ("INVERNAL", "y"), ("GRATIS?", "y")],
         sizes=(130, 160, 170), card="capturas/menu_eventos_1.jpg", card_y=1450, dur=4.0, color=1,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=380, sticker_x=880, sticker_y=1700, sticker_t=1.0,
         vo="¿Querés el Hacha invernal del Rey gratis? Te digo cómo."),
    dict(type="stat", title="TE ALCANZA CON", value=4500, prefix="", suffix="", label="PUNTOS DE FORJA",
         sub="DE 10.000 DEL CAMINO · NIVEL 1", source=SRC, dur=4.5, color=4,
         sticker=K + "runa_naranja_brillante.png", sticker_h=260, sticker_x=540, sticker_y=1560, sticker_t=1.4,
         vo="Con cuatro mil quinientos puntos de forja el hacha es tuya. Desde Ayuntamiento ocho."),
    dict(type="list", title="CÓMO SUMAR PUNTOS", icon="check", step=0.8,
         items=["4 PEDIDOS GRATIS POR DÍA", "TU ALDEA DA 1 MATERIAL", "LOS OTROS: EN BATALLAS",
                "EL RARO: CON 3 ESTRELLAS", "CAMBIALOS CON TU CLAN"],
         source=SRC, dur=7.0, color=3,
         sticker=K + "duende_con_bolsa.png", sticker_h=260, sticker_x=880, sticker_y=1500, sticker_t=4.0,
         vo="Cuatro pedidos gratis por día. Tu aldea da un material, los demás salen peleando, el raro con tres estrellas, o cambiando con tu clan."),
    dict(type="alert", lines=[("¿UN DÍA", "w"), ("NO ENTRASTE?", "y")], sizes=(120, 120),
         sub="TRANQUI: LOS PEDIDOS SE ACUMULAN", source=SRC, dur=4.0, color=0,
         vo="¿Un día no entraste? Tranqui: los pedidos que no hiciste se acumulan."),
    dict(type="question", q=["¿YA ARRANCASTE", "LOS PEDIDOS?"], options=["SÍ, A FULL", "RECIÉN EMPIEZO", "NI SABÍA"],
         dur=4.5, color=2,
         vo="¿Y vos? ¿Ya arrancaste con los pedidos? Contame en los comentarios."),
    dict(type="outro", dur=2.5, color=5),
], title="Hacha invernal gratis: cómo sumar puntos",
   bg_pool=["capturas/menu_eventos_2.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            "capturas/aldea_nueva_interfaz.jpg", "capturas/equipo_flecha_congelada.jpg"])

if __name__ == "__main__":
    main(EP)
