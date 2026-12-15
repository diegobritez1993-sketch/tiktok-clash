"""TikTok (¿Sabías que? / historia de Clash + novedad, martes 13:00): ¡vuelve la galleta asesina! (J.E.N.G.I.)
Datos (consultados el 15/12/2026):
- Supercell, blog oficial en español "¡Con las manos en la masa!" (18/12/2023): evento del 18/12/2023 al 01/01/2024;
  tropa J.E.N.G.I. (versión galleta del Mini P.E.K.K.A): "se arremolina en acción con un pretzel mortal e inflige daño
  por salpicadura a todo lo que le rodea"; espacio en viviendas 10; recurso Elixir dulce; aspecto Rey de Jengibre.
  (Versión en inglés "Welcome to Cookie Rumble": C.O.O.K.I.E, objetivo cualquiera, solo tierra.)
- Supercell, blog oficial en español "Empieza la caza invernal" (01/12/2026): "28-29 de diciembre: tropas en masa
  [GRAN J.E.N.G.I.]", refuerzos por tiempo limitado.
No repite: #77 (tropas masivas de Yeti), #74 (La sorpresa de Papá Noel).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿TE ACORDÁS?", lines=[("¡VUELVE", "w"), ("LA GALLETA", "y"), ("ASESINA!", "r")],
         sizes=(150, 160, 170), card=K + "arte_aniversario_fiesta.jpg", card_y=1430, dur=3.5, color=4,
         sticker=K + "yeti_azul_con_canasta.png", sticker_h=360, sticker_x=870, sticker_y=1730, sticker_t=1.0,
         vo="¿Te acordás de la galleta que destrozaba todo? Vuelve esta Navidad."),
    dict(type="stat", value=2023, nosep=True, label="LLEGÓ EL J.E.N.G.I.", sub="EVENTO \"¡CON LAS MANOS EN LA MASA!\"",
         source="Supercell, blog oficial (18/12/2023)", dur=4.0, color=0,
         vo="Llegó en la Navidad de dos mil veintitrés, con el evento Con las manos en la masa."),
    dict(type="list", title="¿QUÉ ERA EL J.E.N.G.I.?", icon="star", step=0.8,
         items=["UN MINI P.E.K.K.A DE GALLETA", "ATACA CON UN PRETZEL", "DAÑO EN ÁREA", "OCUPA 10 ESPACIOS"],
         source="Supercell, blog oficial (18/12/2023)", dur=5.5, color=2,
         sticker=K + "defensa_tarta_dorada_chispas.png", sticker_h=190, sticker_x=880, sticker_y=1450, sticker_t=3.2,
         vo="Era un mini Peka de galleta, con un pretzel mortal, daño en área y diez espacios."),
    dict(type="alert", lines=[("28 Y 29", "y"), ("DE DICIEMBRE", "w")], sizes=(170, 120),
         sub="TROPAS EN MASA: GRAN J.E.N.G.I.", source="Supercell, blog oficial (01/12/2026)",
         dur=4.5, color=1,
         vo="Y vuelve en grande: el veintiocho y veintinueve de diciembre hay tropas en masa de Gran Jengui."),
    dict(type="question", q=["¿GALLETA O", "P.E.K.K.A?"], options=["¡GALLETA!", "EL P.E.K.K.A DE SIEMPRE"],
         dur=4.0, color=3,
         vo="¿Qué preferís? ¿La galleta o el Peka de siempre? Comentá."),
    dict(type="outro", dur=2.5, color=5),
], title="Vuelve la galleta asesina",
   bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/menu_eventos_1.jpg",
            K + "arte_coliseo_en_las_nubes.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
