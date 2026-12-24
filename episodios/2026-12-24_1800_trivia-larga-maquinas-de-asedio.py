"""TRIVIA LARGA (YouTube 16:9) — Máquinas de asedio. Jueves 24/12/2026 18:00.
Fuentes:
- Supercell, blog oficial "Wall Wrecker & Battle Blimp" (05/06/2018): el Destrozamuros va al Ayuntamiento enemigo y al
  llegar se autodestruye y suelta las tropas del castillo del clan; el Dirigible bélico VUELA directo al Ayuntamiento
  tirando bombas. Las máquinas se entrenan en el taller (Ayuntamiento 12).
- Nombres en español verificados en Supercell, "Notas de la actualización" en español (12/06/2023): Destrozamuros,
  Arrojapiedras, Dirigible bélico, Lanzatroncos, Cuartel de asedio.
- Cuartel de asedio: cae en paracaídas y suelta un P.E.K.K.A y magos, después las tropas del castillo
  (Sportskeeda, "Siege Machines in Clash of Clans: All you need to know"; MobileMatters, "All siege machines explained").
- Excavadora de batalla: Ayuntamiento 15 / taller nivel 7; va bajo tierra y al salir a la superficie aturde a su
  objetivo 2 segundos (Supercell, blog en español "Hechizo de invocación y la excavadora de batalla", 08/10/2022).
- Lanzatropas: llegó en feb. 2025, se desbloquea con el Ayuntamiento 16; es inmóvil y lanza barriles con tropas
  (Supercell, blog en español "Equípate para la nueva actualización", 10/02/2025).
No repite preguntas anteriores (la única previa de asedio fue "con qué ayuntamiento llegó el Taller de asedio", #85).
El nombre en español de la máquina "Flame Flinger" no está verificado: no se nombra.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
SC18 = "Supercell, blog oficial \"Wall Wrecker & Battle Blimp\" (05/06/2018)"
EP = TriviaLarga(
    title="Trivia larga: máquinas de asedio",
    intro=dict(kicker="TRIVIA DE CLASH", lines=[("¿CUÁNTO SABÉS", "w"), ("DE LAS MÁQUINAS", "y"), ("DE ASEDIO?", "y")],
               vo="Trivia de Clash. Cinco preguntas sobre las máquinas de asedio. Solo los que atacan en serio aciertan todas.",
               sticker=K + "maquina_taladro_calavera.png", bg=K + "arte_coliseo_en_las_nubes.jpg"),
    preguntas=[
        dict(q="¿QUÉ HACE EL DESTROZAMUROS CUANDO LLEGA AL AYUNTAMIENTO ENEMIGO?",
             options=["SE QUEDA PELEANDO", "EXPLOTA Y SUELTA TROPAS", "VUELVE A TU CAMPAMENTO"], answer=1,
             vo="Pregunta uno. ¿Qué hace el Destrozamuros cuando llega al Ayuntamiento enemigo? ¿Se queda peleando, explota y suelta las tropas del castillo, o vuelve a tu campamento?",
             dato="Se autodestruye y libera las tropas del castillo del clan",
             vo_dato="¡La be! Se autodestruye y libera las tropas del castillo del clan.",
             source=SC18, sticker=K + "edificio_taller_madera_oscura.png",
             bg=K + "arte_batalla_esqueletos_bruja.jpg"),
        dict(q="¿CUÁL DE ESTAS MÁQUINAS DE ASEDIO VA VOLANDO?",
             options=["DESTROZAMUROS", "LANZATRONCOS", "DIRIGIBLE BÉLICO"], answer=2,
             vo="Pregunta dos. ¿Cuál de estas máquinas de asedio va volando? ¿El Destrozamuros, el Lanzatroncos o el Dirigible bélico?",
             dato="El Dirigible bélico vuela directo al Ayuntamiento tirando bombas",
             vo_dato="¡La ce! El Dirigible bélico. Vuela directo al Ayuntamiento tirando bombas.",
             source=SC18, sticker=K + "maquina_dirigible_barril_rojo.png",
             bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="¿QUÉ TROPAS SUELTA EL CUARTEL DE ASEDIO AL CAER?",
             options=["UN P.E.K.K.A Y MAGOS", "GIGANTES Y ARQUERAS", "DRAGONES"], answer=0,
             vo="Pregunta tres. ¿Qué tropas suelta el Cuartel de asedio cuando cae en paracaídas? ¿Un pekka y magos, gigantes y arqueras, o dragones?",
             dato="Un P.E.K.K.A y magos, y después las tropas del castillo",
             vo_dato="¡La a! Un pekka y magos, y después salen las tropas del castillo.",
             source="Sportskeeda; MobileMatters (guías de máquinas de asedio)", sticker=K + "skin_mago_comic_capa.png",
             bg=K + "arte_aniversario_fiesta.jpg"),
        dict(q="¿QUÉ LE HACE LA EXCAVADORA DE BATALLA A SU OBJETIVO AL SALIR DE ABAJO DE LA TIERRA?",
             options=["LO CONGELA 5 SEGUNDOS", "LO ATURDE 2 SEGUNDOS", "LE ROBA RECURSOS"], answer=1,
             vo="Pregunta cuatro. ¿Qué le hace la Excavadora de batalla a su objetivo cuando sale de abajo de la tierra? ¿Lo congela, lo aturde o le roba recursos?",
             dato="Lo aturde 2 segundos (llegó con el Ayuntamiento 15)",
             vo_dato="¡La be! Lo aturde dos segundos. Llegó con el Ayuntamiento quince.",
             source="Supercell, blog oficial en español (08/10/2022)", sticker=K + "maquina_taladro_calavera.png",
             bg=K + "humor_barbaro_rey_asustados.jpg"),
        dict(q="LA LANZATROPAS LLEGÓ EN 2025. ¿CON QUÉ AYUNTAMIENTO SE DESBLOQUEA?",
             options=["NIVEL 14", "NIVEL 15", "NIVEL 16"], answer=2,
             vo="Pregunta cinco, la última. La Lanzatropas llegó en dos mil veinticinco. ¿Con qué Ayuntamiento se desbloquea? ¿El catorce, el quince o el dieciséis?",
             dato="Con el Ayuntamiento 16: es inmóvil y lanza barriles con tropas",
             vo_dato="¡La ce! Con el Ayuntamiento dieciséis. No se mueve: lanza barriles llenos de tropas.",
             source="Supercell, blog oficial en español (10/02/2025)", sticker=K + "maquina_helice_barriles_globos.png",
             bg=K + "humor_barbaro_cine_palomitas.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje y suscribite para más trivias de Clash. ¡Feliz Navidad!",
    thumb=dict(lines=[("¿CUÁNTO SABÉS DE LAS", "w"), ("MÁQUINAS DE ASEDIO?", "y")], sticker=K + "maquina_taladro_calavera.png",
               bg=K + "arte_coliseo_en_las_nubes.jpg"),
)

if __name__ == "__main__":
    main(EP)
