"""TikTok (novedades confirmadas, miércoles 20:00): chat global con los rivales de la Liga de guerras.
Fuente (consultada el 02/12/2026): Supercell, blog oficial "Meet Your Clan War League Rivals in Global Chat!"
(29/11/2026, versión china leída en supercell.com):
- Desde el 1 de diciembre: grupo de chat temporal con los 8 clanes de tu grupo de Liga de guerras, hasta 400 jugadores.
- Invitación arriba en la pantalla principal tras el emparejamiento; opcional ("whether to join is entirely up to you"),
  podés salir cuando quieras. Solo los de la alineación al emparejar; los menores no reciben invitación.
- Privado, sin búsqueda, sin invitar a otros; traducción automática; compartir repeticiones, diseños, ejércitos y
  hacer desafíos amistosos. Queda abierto toda la liga + 14 días después.
- Liga de guerras de diciembre: 1-11/12 (Supercell, "Winter Hunt Has Begun!", 01/12/2026).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (29/11/2026)"
EP = Episode([
    dict(type="hook", kicker="LIGA DE GUERRAS", lines=[("¿CHATEAR", "w"), ("CON TU", "w"), ("RIVAL?", "y")],
         sizes=(150, 150, 180), card="capturas/guerra_desde_chat.jpg", card_y=1420, dur=3.5, color=0,
         sticker=K + "barbaro_realista_espada.png", sticker_h=340, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Chatear con tus rivales de la Liga de guerras? Desde ayer, se puede."),
    dict(type="stat", value=400, label="JUGADORES POR CHAT", sub="LOS 8 CLANES DE TU GRUPO",
         source=SRC, dur=4.0, color=1,
         sticker=K + "boton_clan.png", sticker_h=220, sticker_x=880, sticker_y=1740, sticker_t=1.5,
         vo="Un chat con los ocho clanes de tu grupo: hasta cuatrocientos jugadores."),
    dict(type="list", title="CÓMO FUNCIONA", icon="check", step=0.8,
         items=["TE LLEGA UNA INVITACIÓN", "ES OPCIONAL", "SOLO LOS DE LA ALINEACIÓN", "TRADUCE SOLO",
                "REPES, BASES Y AMISTOSOS"],
         source=SRC, dur=6.0, color=2,
         vo="Te llega una invitación, es opcional, y traduce solo. Podés pasar repes y hacer amistosos."),
    dict(type="alert", lines=[("QUEDA ABIERTO", "w"), ("14 DÍAS MÁS", "y")], sizes=(110, 120),
         sub="DESPUÉS DE LA LIGA (1 AL 11/12)", source=SRC, dur=4.0, color=4,
         sticker=K + "estatua_barbaro_estrella.png", sticker_h=300, sticker_x=880, sticker_y=1740, sticker_t=1.2,
         vo="Ojo: el chat sigue abierto catorce días después de la liga."),
    dict(type="question", q=["¿ENTRÁS O", "LO IGNORÁS?"], options=["ENTRO A PROVOCAR", "ENTRO A APRENDER", "LO IGNORO"],
         dur=3.5, color=5, vo="¿Vos entrás a ese chat o lo ignorás? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="Chat con rivales de la Liga de guerras",
   bg_pool=["capturas/guerra_desde_chat.jpg", "capturas/base_guerra_th18_armada.jpg",
            K + "humor_barbaro_cine_palomitas.jpg", "capturas/base_th18_antidos_1.jpg"])

if __name__ == "__main__":
    main(EP)
