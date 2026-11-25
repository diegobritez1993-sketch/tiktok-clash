"""TikTok (trivia, miércoles 13:00): constructores y gemas.
Datos (consultados el 25/11/2026):
- Pocket Gamer, "Builder's Hut" building breakdown: "1st (Free), 2nd ..., 3rd ..., 4th ..., 5th ..." (5 cabañas en total).
  Sportskeeda, "How to unlock 6th Builder": "you can buy up to five Builder Huts from the in-game shop".
- Sportskeeda, "How to unlock 6th Builder": el sexto constructor se consigue en la Base del constructor
  (Sala del constructor 9 -> edificio de B.O.B, subirlo a nivel 5 con tareas); viaja entre las dos aldeas.
- Clash of Clans Wiki, "Gems": "the Gem Box, which always yields 25 gems when cleared".
(No se usan los precios en gemas de las cabañas: las fuentes no coinciden.)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="TRIVIA DE CONSTRUCTORES", lines=[("NADIE", "w"), ("ACIERTA", "y"), ("LA SEGUNDA", "y")],
         sizes=(150, 150, 140), card="capturas/lista_mejoras.jpg", card_y=1420, dur=3.5, color=4,
         sticker=K + "edificio_cabana_constructor_dorada.png", sticker_h=320, sticker_x=870, sticker_y=1700, sticker_t=1.0,
         vo="Trivia de constructores. Casi nadie acierta la segunda."),
    dict(type="trivia", q=["¿CUÁNTAS CABAÑAS", "DE CONSTRUCTOR", "HAY EN LA TIENDA?"],
         options=["A) CUATRO", "B) CINCO", "C) SEIS"], answer=1,
         source="Sportskeeda; Pocket Gamer (guía de la cabaña)", dur=6.5, color=1,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=280, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Cuántas cabañas de constructor podés tener desde la tienda?"),
    dict(type="trivia", q=["¿DÓNDE SE CONSIGUE", "EL SEXTO", "CONSTRUCTOR?"],
         options=["A) CON GEMAS", "B) CON EL PASE DE ORO", "C) BASE DEL CONSTRUCTOR"], answer=2,
         source="Sportskeeda, cómo desbloquear el 6º constructor", dur=6.5, color=2,
         sticker=K + "estatua_maestro_constructor.png", sticker_h=280, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Y dónde se consigue el sexto constructor?"),
    dict(type="trivia", q=["¿CUÁNTAS GEMAS", "TE DA LA", "CAJA DE GEMAS?"],
         options=["A) DIEZ", "B) VEINTICINCO", "C) CINCUENTA"], answer=1,
         source="Clash of Clans Wiki, \"Gems\"", dur=6.5, color=5,
         sticker=K + "icono_diamante.png", sticker_h=240, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Cuántas gemas te da la caja de gemas cuando la sacás?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? ¡Seguime para más de Clash!"),
], title="Trivia: constructores y gemas", bg_pool=["capturas/aldea_nueva_interfaz.jpg", K + "arte_aniversario_paisaje.jpg",
                                                    "capturas/base_guerra_th18_armada.jpg", "capturas/lista_mejoras_filtro.jpg"])

if __name__ == "__main__":
    main(EP)
