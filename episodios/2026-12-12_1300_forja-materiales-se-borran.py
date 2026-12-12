"""TikTok (tips / eventos, sábado 13:00): ¡OJO! Tus materiales de forja se borran.
Datos (consultados el 12/12/2026):
- Supercell, blog oficial "Fire Up The Forge: It's Time For The Craft Event!" (09/12/2026):
  * Evento de forja del 10/12/2026 08:00 UTC al 22/12/2026 08:00 UTC (= 05:00 de Paraguay, UTC-3), desde Ayuntamiento 8.
  * Los materiales de forja NO pasan al próximo evento.
  * Pase de la fragua (opcional): +1 pedido extra por día, más mena en el camino, trae el hacha en el nivel 15 del camino,
    pero NO la desbloquea al instante: igual hacen falta los puntos de forja. Si lo comprás más tarde, los pedidos
    extra de los días anteriores te quedan esperando.
No repite: #49 (anuncio y precio del pase), #84 (mena), #93 (cómo sumar puntos: 4.500/10.000, 4 pedidos, materiales),
#97 (qué hace el hacha). Acá: el cierre del evento y las trampas (materiales que se pierden, pase tarde, pase ≠ hacha).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (09/12/2026)"
EP = Episode([
    dict(type="hook", kicker="EVENTO DE FORJA", lines=[("¡OJO! TUS", "w"), ("MATERIALES", "y"), ("SE BORRAN", "r")],
         sizes=(140, 165, 165), card=K + "humor_barbaro_rey_asustados.jpg", card_y=1430, dur=4.0, color=0,
         sticker=K + "runa_naranja_brillante.png", sticker_h=260, sticker_x=880, sticker_y=1740, sticker_t=1.0,
         vo="Ojo con el evento de forja del Hacha invernal: tus materiales se pueden borrar."),
    dict(type="alert", lines=[("TERMINA EL", "w"), ("22 DE DICIEMBRE", "y")], sizes=(120, 110),
         sub="05:00 DE PARAGUAY (08:00 UTC)", source=SRC, dur=4.5, color=4,
         sticker=K + "boton_eventos_calendario.png", sticker_h=220, sticker_x=540, sticker_y=1500, sticker_t=1.2,
         vo="El evento termina el veintidós de diciembre a las cinco de la mañana de Paraguay."),
    dict(type="list", title="LO QUE POCOS SABEN", icon="check", step=0.8,
         items=["MATERIALES: NO SE GUARDAN", "NO PASAN AL OTRO EVENTO", "EL PASE NO TE DA EL HACHA",
                "IGUAL NECESITÁS PUNTOS"],
         source=SRC, dur=5.5, color=2,
         vo="Los materiales no pasan al próximo evento. Y el pase no te da el hacha al toque: igual necesitás los puntos."),
    dict(type="versus", title="¿COMPRÁS EL PASE TARDE?", left=("¿PERDÉS PEDIDOS?", "NO"),
         right=("¿TE ESPERAN?", "SÍ"), source=SRC, dur=4.5, color=1,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=300, sticker_x=540, sticker_y=1560, sticker_t=1.4,
         vo="Si comprás el pase tarde, no perdés nada: los pedidos extra de los otros días te esperan."),
    dict(type="question", q=["¿YA TENÉS", "EL HACHA?"], options=["SÍ, YA LA FORJÉ", "ME FALTAN PUNTOS", "NI EMPECÉ"],
         dur=4.5, color=3,
         vo="¿Y vos? ¿Ya forjaste el hacha o te faltan puntos? Comentá."),
    dict(type="outro", dur=2.5, color=5),
], title="Materiales de forja se borran",
   bg_pool=["capturas/menu_eventos_2.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            "capturas/menu_eventos_1.jpg", K + "arte_aniversario_paisaje.jpg"])

if __name__ == "__main__":
    main(EP)
