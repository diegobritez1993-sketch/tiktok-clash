"""TikTok (trivia, miércoles 13:00): mascotas de héroes.
Datos (consultados el 02/12/2026), todo del blog oficial de Supercell en español "Conocé a las mascotas"
(supercell.com/en/games/clashofclans/es/blog/game-updates/meet-the-hero-pets-1-3):
- Unicornio: "Los héroes que reciben su resplandor regenerativo recuperarán daño" (cura a su héroe).
- Yak: "usa sus cuernos para abrir camino a su compañero héroe al infligir daño adicional a los muros".
- Búho eléctrico: "dispara un ataque a distancia que rebota una vez hacia un objetivo cercano"; objetivo favorito:
  "objetivo del héroe".
No repite la trivia larga #37 (ayuntamiento de las mascotas / cuántas había al estreno).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial \"Conocé a las mascotas\""
EP = Episode([
    dict(type="hook", kicker="TRIVIA DE MASCOTAS", lines=[("¿CONOCÉS", "w"), ("A TUS", "w"), ("MASCOTAS?", "y")],
         sizes=(140, 140, 160), card="capturas/heroe_reina_stats.jpg", card_y=1420, dur=3.5, color=3,
         sticker=K + "oso_marron_azul.png", sticker_h=320, sticker_x=870, sticker_y=1720, sticker_t=1.0,
         vo="Trivia de mascotas. Casi nadie acierta las tres."),
    dict(type="trivia", q=["¿QUÉ MASCOTA", "CURA A", "SU HÉROE?"],
         options=["A) L.A.S.S.I", "B) UNICORNIO", "C) YAK"], answer=1,
         source=SRC, dur=6.5, color=2,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=300, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Qué mascota cura a su héroe?"),
    dict(type="trivia", q=["¿PARA QUÉ", "SIRVE", "EL YAK?"],
         options=["A) CURAR TROPAS", "B) ROMPER MUROS", "C) VOLAR"], answer=1,
         source=SRC, dur=6.5, color=4,
         sticker=K + "elefante_enojado.png", sticker_h=300, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Para qué sirve el Yak?"),
    dict(type="trivia", q=["¿A QUÉ LE DISPARA", "EL BÚHO", "ELÉCTRICO?"],
         options=["A) A LOS MUROS", "B) A LAS TRAMPAS", "C) AL OBJETIVO DEL HÉROE"], answer=2,
         source=SRC, dur=6.5, color=1,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=320, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿A qué le dispara el Búho eléctrico?"),
    dict(type="outro", dur=3.0, color=5, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de mascotas", bg_pool=["capturas/heroe_reina_stats.jpg", K + "arte_aniversario_paisaje.jpg",
                                        "capturas/aldea_nueva_interfaz.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
