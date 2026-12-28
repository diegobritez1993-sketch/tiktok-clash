"""TikTok + Short (trivia corta, lunes 28/12 18:00): Minero, Gigante y Valquiria (tropas clásicas).
Datos (consultados el 28/12/2026):
- El Minero va bajo tierra, pasa por debajo de los muros y sale al lado de su objetivo (bajo tierra no recibe daño):
  clasher.us, ficha "Miner". Nombre en español "Minero": Supercell, blog en español "Actualización de diciembre" (Superminero).
- El Gigante prioriza las defensas antes que cualquier otro objetivo: Clash of Clans Wiki "Giant".
  Nombre en español "Gigante": Supercell, blog en español "La actualización de diciembre ya está aquí" (tabla de balance).
- La Valquiria ocupa 8 espacios: Pocket Gamer, "Valkyrie soldier stats and troop tactics". Nombre en español:
  Supercell, blog en español "The spring update is here" ("Valquiria nivel 8").
No repite: #69 preguntó los espacios del Gigante (5), no su objetivo; #55 preguntó objetivos de Duende, Globo y Esbirro;
ninguna trivia anterior del Minero ni de la Valquiria.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="TROPAS CLÁSICAS", lines=[("¿LAS CONOCÉS", "w"), ("DE VERDAD?", "w"), ("SOLO EL 1% ACIERTA", "y")],
         sizes=(150, 170, 120), card=K + "arte_batalla_esqueletos_bruja.jpg", card_y=1430, dur=4.5, color=2,
         sticker=K + "estatua_valquiria_espada.png", sticker_h=320, sticker_x=850, sticker_y=1740, sticker_t=1.0,
         vo="¿Conocés de verdad a las tropas de siempre? Solo el uno por ciento acierta estas tres."),
    dict(type="trivia", q=["¿QUÉ TROPA PASA", "POR DEBAJO", "DE LOS MUROS?"],
         options=["A) LA VALQUIRIA", "B) EL MINERO", "C) EL GIGANTE"], answer=1,
         source="clasher.us, ficha del Minero", dur=6.5, color=0,
         sticker=K + "maquina_taladro_calavera.png", sticker_h=240, sticker_x=880, sticker_y=1770, sticker_t=1.0,
         vo="Primera: ¿qué tropa pasa por debajo de los muros?"),
    dict(type="trivia", q=["¿A QUÉ ATACA", "PRIMERO", "EL GIGANTE?"],
         options=["A) A LOS RECURSOS", "B) A LO MÁS CERCANO", "C) A LAS DEFENSAS"], answer=2,
         source="Clash of Clans Wiki, Giant", dur=6.5, color=4,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=240, sticker_x=880, sticker_y=1770, sticker_t=1.0,
         vo="Segunda: ¿a qué ataca primero el Gigante?"),
    dict(type="trivia", q=["¿CUÁNTOS ESPACIOS", "OCUPA LA", "VALQUIRIA?"],
         options=["A) 5", "B) 8", "C) 12"], answer=1,
         source="Pocket Gamer, guía de la Valquiria", dur=6.5, color=1,
         sticker=K + "barbaro_realista_espada.png", sticker_h=260, sticker_x=870, sticker_y=1760, sticker_t=1.0,
         vo="Última: ¿cuántos espacios del ejército ocupa la Valquiria?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de tropas clásicas",
   bg_pool=[K + "arte_coliseo_en_las_nubes.jpg", K + "arte_aniversario_paisaje.jpg",
            "capturas/aldea_nueva_interfaz.jpg", "capturas/base_guerra_th18_armada.jpg"])

if __name__ == "__main__":
    main(EP)
