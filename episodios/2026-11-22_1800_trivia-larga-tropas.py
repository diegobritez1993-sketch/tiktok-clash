"""TRIVIA LARGA (YouTube 16:9) — Tropas. Domingo 22/11/2026 18:00.
Fuentes (consultadas el 22/11/2026):
- Pocket Gamer, "P.E.K.K.A - soldier stats and troop tactics" (30/06/2014): "Housing Space: 25".
- Pocket Gamer, "Golem - soldier stats and troop tactics" (04/07/2014): al ser destruido "will also split in two smaller
  Golemites".
- Pocket Gamer, "Witch - soldier stats and troop tactics" (08/07/2014): "summons a small army of fast-moving skeletons".
- Sportskeeda, "Lava Pup in Clash of Clans": al ser derrotado el Sabueso de lava "bursts and spawns ... Lava Pups"
  (16 en nivel máximo).
- Android Central / iMore, "Clash of Clans update summons Lava Hound and increases upgrade caps" (16/09/2014).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
PG = "Pocket Gamer, guías de tropas (2014)"
EP = TriviaLarga(
    title="Trivia larga: Tropas",
    intro=dict(kicker="SOLO EL 1% ACIERTA LAS 5", lines=[("¿CUÁNTO SABÉS", "w"), ("DE LAS", "w"), ("TROPAS?", "y")],
               vo="Trivia de Clash. Cinco preguntas sobre las tropas. Treinta segundos para cada una. ¿Te animás?",
               sticker=K + "barbaro_realista_espada.png", bg=K + "arte_batalla_esqueletos_bruja.jpg"),
    preguntas=[
        dict(q="¿CUÁNTOS ESPACIOS DE TROPA OCUPA UN P.E.K.K.A?",
             options=["20 ESPACIOS", "25 ESPACIOS", "30 ESPACIOS"], answer=1,
             vo="Pregunta uno. ¿Cuántos espacios de tropa ocupa un P.E.K.K.A? ¿Veinte, veinticinco o treinta?",
             dato="Un P.E.K.K.A ocupa 25 espacios en tu ejército",
             vo_dato="¡La be! Veinticinco espacios. Pesado el muchacho.",
             source=PG, sticker=K + "jinete_mangual_de_pie.png", bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="¿QUÉ TROPA SE PARTE EN DOS CUANDO LA DESTRUYEN?",
             options=["GIGANTE", "VALQUIRIA", "GÓLEM"], answer=2,
             vo="Pregunta dos. ¿Qué tropa se parte en dos cuando la destruyen? ¿El Gigante, la Valquiria o el Gólem?",
             dato="El Gólem explota y se divide en dos golemitas más chicos",
             vo_dato="¡La ce! El Gólem: explota y salen dos golemitas.",
             source=PG, sticker=K + "roca_cabeza_ojos_azules.png", bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="¿QUÉ INVOCA LA BRUJA DURANTE EL ATAQUE?",
             options=["ESQUELETOS", "MURCIÉLAGOS", "DUENDES"], answer=0,
             vo="Pregunta tres. ¿Qué invoca la Bruja durante el ataque? ¿Esqueletos, murciélagos o duendes?",
             dato="La Bruja invoca un pequeño ejército de esqueletos rápidos",
             vo_dato="¡La a! Esqueletos, cada pocos segundos.",
             source=PG, sticker=K + "bruja_con_calavera.png", bg=K + "arte_batalla_esqueletos_bruja.jpg"),
        dict(q="¿QUÉ SUELTA EL SABUESO DE LAVA CUANDO LO DERRIBAN?",
             options=["UNA BOMBA", "CACHORROS DE LAVA", "ESBIRROS"], answer=1,
             vo="Pregunta cuatro. ¿Qué suelta el Sabueso de lava cuando lo derriban? ¿Una bomba, cachorros de lava o esbirros?",
             dato="Revienta y suelta cachorros de lava: 16 en su nivel máximo",
             vo_dato="¡La be! Cachorros de lava. Al máximo, suelta dieciséis.",
             source="Sportskeeda, \"Lava Pup in Clash of Clans\"",
             sticker=K + "demonio_rojo_volador.png", bg=K + "humor_barbaro_rey_asustados.jpg"),
        dict(q="¿EN QUÉ AÑO LLEGÓ EL SABUESO DE LAVA AL JUEGO?",
             options=["2012", "2014", "2016"], answer=1,
             vo="Pregunta cinco, la última. ¿En qué año llegó el Sabueso de lava? ¿Dos mil doce, dos mil catorce o dos mil dieciséis?",
             dato="Llegó con la actualización de septiembre de 2014",
             vo_dato="¡La be! En septiembre de dos mil catorce.",
             source="Android Central / iMore (16/09/2014)",
             sticker=K + "dragon_gris_volando.png", bg=K + "arte_aniversario_fiesta.jpg"),
    ],
    thumb=dict(lines=[("¿ACERTÁS", "w"), ("LAS 5?", "y")], sticker=K + "barbaro_realista_espada.png",
               bg=K + "arte_batalla_esqueletos_bruja.jpg"),
)

if __name__ == "__main__":
    main(EP)
