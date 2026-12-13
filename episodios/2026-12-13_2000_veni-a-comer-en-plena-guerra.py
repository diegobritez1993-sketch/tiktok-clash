"""TikTok (humor, domingo 20:00): "¡vení a comer!" justo en plena guerra.
Humor sin datos (solo situaciones de jugador). Ataque de 3 minutos = duración normal de una batalla.
No repite: #6 (tipos de jugadores en la CWL), #10 (fases de que te roben), #26 (vos también hiciste esto),
#99 (volver después de un año). Tema nuevo: la familia vs la guerra.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="EN PLENA GUERRA...", lines=[("¡VENÍ A COMER,", "w"), ("QUE SE", "y"), ("ENFRÍA!", "r")],
         sizes=(125, 150, 160), card=K + "dibujo_manga_mirada.jpg", card_y=1600, dur=4.0, color=0,
         sticker=K + "estatua_aldeana_corazon.png", sticker_h=360, sticker_x=870, sticker_y=1740, sticker_t=1.0,
         vo="Estás en plena guerra y desde la cocina se escucha: ¡vení a comer, que se enfría!"),
    dict(type="list", title="TUS EXCUSAS", icon="check", step=0.8,
         items=["¡YA VOY, MA!", "NO SE PUEDE PAUSAR", "ES PARA EL CLAN", "ME QUEDA UN SOLO ATAQUE"],
         dur=5.0, color=1, bg="capturas/guerra_desde_chat.jpg",
         vo="Ya voy, ma. No se puede pausar. Es para el clan. Me queda un solo ataque."),
    dict(type="versus", title="¿CUÁNTO FALTA?", left=("DIJISTE (MIN)", "3"), right=("PASARON (MIN)", "60"),
         dur=4.0, color=4, card=K + "humor_barbaro_duerme_con_trofeo.jpg", card_y=1500,
         vo="Vos dijiste tres minutos. Pasó una hora y la comida ya está fría."),
    dict(type="alert", lines=[("Y AL FINAL...", "w"), ("UNA ESTRELLA", "r")], sizes=(110, 130),
         sub="COMIDA FRÍA Y GUERRA PERDIDA", dur=4.0, color=2,
         card=K + "humor_barbaro_rey_asustados.jpg", card_y=1450,
         vo="Y al final: una estrella, comida fría y guerra perdida."),
    dict(type="question", q=["¿QUÉ EXCUSA", "USÁS VOS?"], options=["¡YA VOY!", "ES PARA EL CLAN", "NI CONTESTO"],
         dur=4.5, color=5,
         vo="¿Y vos? ¿Qué excusa usás cuando te llaman en plena guerra? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="Vení a comer en plena guerra",
   bg_pool=["capturas/guerra_desde_chat.jpg", K + "arte_aniversario_paisaje.jpg",
            "capturas/aldea_nueva_interfaz.jpg", K + "arte_batalla_esqueletos_bruja.jpg"])

if __name__ == "__main__":
    main(EP)
