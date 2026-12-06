"""TRIVIA LARGA (YouTube 16:9) — Edificios de la aldea. Domingo 06/12/2026 18:00.
Fuentes (consultadas el 06/12/2026):
- Pocket Gamer, "Town Hall - Clash of Clans building breakdown": "Size Requirement: 4x4 tiles."
- Pocket Gamer, "Laboratory - Clash of Clans building breakdown": se obtiene desde el Ayuntamiento nivel 3.
- Wiki de Clash of Clans en español (clashofclans.wiki.gg/es, "Castillo del clan"): aparece en ruinas al empezar, se
  repara desde Ayuntamiento 3 y es el único edificio de la aldea principal que se puede reconstruir.
- Pocket Gamer, "Army Camp - Clash of Clans building breakdown": máximo 4 campamentos (el 4º con Ayuntamiento 7).
- Supercell, "Town Hall 12 Patch Notes" (2018): el Taller de asedio es un edificio nuevo, solo para Ayuntamiento 12.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
PG = "Pocket Gamer, guías de edificios"
EP = TriviaLarga(
    title="Trivia larga: Edificios",
    intro=dict(kicker="SOLO EL 1% ACIERTA LAS 5", lines=[("¿CONOCÉS", "w"), ("TU ALDEA", "y"), ("DE VERDAD?", "w")],
               vo="Trivia de Clash. Cinco preguntas sobre los edificios de tu aldea. ¿Te animás?",
               sticker=K + "estatua_constructor_martillo.png", bg=K + "arte_aniversario_paisaje.jpg"),
    preguntas=[
        dict(q="¿CUÁNTAS CASILLAS OCUPA EL AYUNTAMIENTO?",
             options=["3 x 3", "4 x 4", "5 x 5"], answer=1,
             vo="Pregunta uno. ¿Cuántas casillas ocupa el Ayuntamiento? ¿Tres por tres, cuatro por cuatro o cinco por cinco?",
             dato="Ocupa 4 x 4 casillas: es uno de los edificios más grandes",
             vo_dato="¡La be! Cuatro por cuatro.",
             source=PG + " (Town Hall)", sticker=K + "estatua_maestro_constructor.png",
             bg="capturas/aldea_nueva_interfaz.jpg"),
        dict(q="¿DESDE QUÉ AYUNTAMIENTO TENÉS LABORATORIO?",
             options=["EL 3", "EL 5", "EL 7"], answer=0,
             vo="Pregunta dos. ¿Desde qué Ayuntamiento tenés Laboratorio? ¿El tres, el cinco o el siete?",
             dato="Desde el Ayuntamiento 3 ya podés mejorar tropas",
             vo_dato="¡La a! Desde el Ayuntamiento tres.",
             source=PG + " (Laboratory)", sticker=K + "hechizo_pocion_rosa_pulpo.png",
             bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="¿CUÁL ES EL ÚNICO EDIFICIO DE LA ALDEA QUE SE RECONSTRUYE?",
             options=["EL AYUNTAMIENTO", "EL CASTILLO DEL CLAN", "LA CABAÑA DEL CONSTRUCTOR"], answer=1,
             vo="Pregunta tres. ¿Cuál es el único edificio de la aldea que se reconstruye? ¿El Ayuntamiento, el Castillo del clan o la Cabaña del constructor?",
             dato="El Castillo del clan: arrancás con él en ruinas y lo reparás",
             vo_dato="¡La be! El Castillo del clan: empieza en ruinas y lo tenés que reparar.",
             source="Wiki de Clash of Clans en español (Castillo del clan)", sticker=K + "edificio_rojo_dorado_espadas.png",
             bg=K + "arte_aniversario_fiesta.jpg"),
        dict(q="¿CUÁNTOS CAMPAMENTOS PODÉS TENER COMO MÁXIMO?",
             options=["3", "4", "5"], answer=1,
             vo="Pregunta cuatro. ¿Cuántos campamentos podés tener como máximo? ¿Tres, cuatro o cinco?",
             dato="Son 4 como máximo: el cuarto llega con el Ayuntamiento 7",
             vo_dato="¡La be! Cuatro. El cuarto llega con el Ayuntamiento siete.",
             source=PG + " (Army Camp)", sticker=K + "barbaro_realista_espada.png",
             bg="capturas/base_guerra_th18_armada.jpg"),
        dict(q="¿CON QUÉ AYUNTAMIENTO LLEGÓ EL TALLER DE ASEDIO?",
             options=["EL 10", "EL 12", "EL 14"], answer=1,
             vo="Pregunta cinco, la última. ¿Con qué Ayuntamiento llegó el Taller de asedio? ¿El diez, el doce o el catorce?",
             dato="Llegó con el Ayuntamiento 12, junto a las primeras máquinas de asedio",
             vo_dato="¡La be! Con el Ayuntamiento doce, junto a las primeras máquinas de asedio.",
             source="Supercell, notas del Ayuntamiento 12 (2018)", sticker=K + "maquina_taladro_calavera.png",
             bg=K + "arte_batalla_esqueletos_bruja.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje y suscribite para más trivias de Clash.",
    thumb=dict(lines=[("¿CONOCÉS", "w"), ("TU ALDEA?", "y")], sticker=K + "estatua_constructor_martillo.png",
               bg=K + "arte_aniversario_paisaje.jpg"),
)

if __name__ == "__main__":
    main(EP)
