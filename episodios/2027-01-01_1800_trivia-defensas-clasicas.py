"""TikTok + Short (trivia corta, viernes 01/01/2027 18:00): defensas clásicas (Cañón, Torre bombardera, Torre de arqueras).
Datos (consultados el 01/01/2027):
- El Cañón se construye desde el Ayuntamiento 1 y solo apunta a tropas terrestres:
  Pocket Gamer, "Cannon - Clash of Clans complete guide to defenses" ("Targets: Ground").
- La Torre bombardera (desde el TH8) suelta una bomba que explota al ser destruida y solo pega a tierra:
  theriagames.com, "Clash of Clans Home Village Bomb Tower"; clasher.us ("go up in a big BOOM").
  Nombre en español "Torre bombardera": Supercell, blog en español "Lo nuevo del Ayuntamiento 16".
- La Torre de arqueras (desde el TH2) ataca tropas terrestres Y aéreas:
  Pocket Gamer, "Archer Tower - Clash of Clans complete guide to defenses" ("Targets: Ground & Air").
  Nombres "cañón" y "torres de arqueras": Supercell, blog en español "Fusión de defensas" (07/12/2023).
No repite: la trivia de defensas #19 preguntó Torre infernal, punto ciego del Mortero y Defensa aérea; la larga
"Defensas" preguntó Monolito, Águila, Ballesta y Mortero. Ninguna preguntó Cañón, Torre bombardera ni Torre de arqueras.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="DEFENSAS", lines=[("¿CONOCÉS TUS", "w"), ("DEFENSAS DE", "w"), ("SIEMPRE?", "y")],
         sizes=(130, 130, 150), card="capturas/base_guerra_th18_armada.jpg", card_y=1430, dur=4.5, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=300, sticker_x=850, sticker_y=1740, sticker_t=1.0,
         vo="Arrancamos el año con tres preguntas de defensas. Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿A QUÉ NO LE", "PUEDE PEGAR", "EL CAÑÓN?"],
         options=["A) A LOS GIGANTES", "B) A LOS VOLADORES", "C) A LOS BÁRBAROS"], answer=1,
         source="Pocket Gamer, guía del Cañón", dur=6.5, color=0,
         sticker=K + "personaje_capucha_violeta_canon.png", sticker_h=260, sticker_x=870, sticker_y=1760, sticker_t=1.0,
         vo="Primera: ¿a qué no le puede pegar el cañón?"),
    dict(type="trivia", q=["¿QUÉ HACE LA", "TORRE BOMBARDERA", "AL DESTRUIRLA?"],
         options=["A) SE RECONSTRUYE", "B) CURA DEFENSAS", "C) EXPLOTA"], answer=2,
         source="theriagames.com y clasher.us, Torre bombardera", dur=6.5, color=4,
         sticker=K + "globo_calavera.png", sticker_h=260, sticker_x=870, sticker_y=1760, sticker_t=1.0,
         vo="Segunda: ¿qué hace la torre bombardera cuando la destruís?"),
    dict(type="trivia", q=["¿A QUIÉN LE", "DISPARA LA TORRE", "DE ARQUERAS?"],
         options=["A) SOLO A TIERRA", "B) TIERRA Y AIRE", "C) SOLO A AIRE"], answer=1,
         source="Pocket Gamer, guía de la Torre de arqueras", dur=6.5, color=1,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=260, sticker_x=870, sticker_y=1760, sticker_t=1.0,
         vo="Última: ¿a quién le dispara la torre de arqueras?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de defensas clásicas",
   bg_pool=["capturas/base_guerra_th17_armada.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            "capturas/aldea_nueva_interfaz.jpg", K + "arte_aniversario_paisaje.jpg"])

if __name__ == "__main__":
    main(EP)
