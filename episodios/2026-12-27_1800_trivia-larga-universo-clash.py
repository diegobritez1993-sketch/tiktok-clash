"""TRIVIA LARGA (YouTube 16:9) — El universo Clash (fuera de la aldea). Domingo 27/12/2026 18:00.
Fuentes:
- Boom Beach salió en todo el mundo el 26/03/2014, juego de Supercell siguiente a Clash of Clans (Wikipedia "Boom Beach";
  Pocket Gamer "Clash of Clans follow-up Boom Beach will hit the App Store on Thursday"). Orden: Hay Day 2012, Clash 2012,
  Boom Beach 2014, Clash Royale 2016, Brawl Stars 2018.
- Clash-A-Rama!: serie animada de Clash of Clans estrenada el 09/12/2016, hecha por tres guionistas/productores de
  Los Simpson (TouchArcade 05/12/2016 y 18/11/2016).
- Primer Mundial de Clash of Clans (2019): Barclaycard Arena de Hamburgo, Alemania, dentro de ESL One, US$1 M en premios;
  ganó Nova contra MCES (Supercell, "Nova Win Clash World Championship", 29/10/2019; PocketGamer.biz).
- Squad Busters: lanzamiento global 29/05/2024, junta personajes de Clash of Clans, Clash Royale, Brawl Stars, Hay Day y
  Boom Beach (Supercell, "Squad Busters goes global").
- Serie animada de Clash en Netflix: anunciada por Supercell el 20/05/2025, estudio ICON Creative Studios
  (Supercell, "Clash is coming to Netflix").
No repite preguntas anteriores (Supercell: país, Hay Day antes de Clash, CEO, año de Clash Royale, compra de Tencent).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
EP = TriviaLarga(
    title="Trivia larga: el universo Clash",
    intro=dict(kicker="TRIVIA DE CLASH", lines=[("¿CUÁNTO SABÉS", "w"), ("DEL UNIVERSO", "y"), ("CLASH?", "y")],
               vo="Trivia de Clash. Cinco preguntas sobre todo lo que pasó fuera de tu aldea: juegos, series y mundiales. A ver cuántas acertás.",
               sticker=K + "estatua_rey_barbaro.png", bg=K + "arte_coliseo_en_las_nubes.jpg"),
    preguntas=[
        dict(q="¿QUÉ JUEGO SACÓ SUPERCELL JUSTO DESPUÉS DE CLASH OF CLANS?",
             options=["CLASH ROYALE", "BOOM BEACH", "BRAWL STARS"], answer=1,
             vo="Pregunta uno. ¿Qué juego sacó Supercell justo después de Clash of Clans? ¿Clash Royale, Boom Beach o Brawl Stars?",
             dato="Boom Beach salió en marzo de 2014; Clash Royale llegó en 2016",
             vo_dato="¡La be! Boom Beach, en marzo de dos mil catorce. Clash Royale llegó recién en dos mil dieciséis.",
             source="Wikipedia \"Boom Beach\"; Pocket Gamer (marzo 2014)", sticker=K + "gema_verde_hexagonal.png",
             bg=K + "arte_mitologia_griega_mar.jpg"),
        dict(q="LA SERIE ANIMADA CLASH-A-RAMA (2016) LA HICIERON GUIONISTAS DE...",
             options=["LOS SIMPSON", "BOB ESPONJA", "HORA DE AVENTURA"], answer=0,
             vo="Pregunta dos. La serie animada Clash a rama, de dos mil dieciséis, la hicieron guionistas de una serie famosa. ¿Los Simpson, Bob Esponja o Hora de aventura?",
             dato="Tres guionistas de Los Simpson; se estrenó el 9 de diciembre de 2016",
             vo_dato="¡La a! Tres guionistas de Los Simpson. Se estrenó el nueve de diciembre de dos mil dieciséis.",
             source="TouchArcade (18/11/2016 y 05/12/2016)", sticker=K + "estatua_barbaro_estrella.png",
             bg=K + "humor_barbaro_cine_palomitas.jpg"),
        dict(q="¿EN QUÉ PAÍS SE JUGÓ EL PRIMER MUNDIAL DE CLASH OF CLANS EN 2019?",
             options=["FINLANDIA", "ESTADOS UNIDOS", "ALEMANIA"], answer=2,
             vo="Pregunta tres. ¿En qué país se jugó el primer Mundial de Clash of Clans, en dos mil diecinueve? ¿Finlandia, Estados Unidos o Alemania?",
             dato="En Hamburgo, Alemania: un millón de dólares en premios",
             vo_dato="¡La ce! En Hamburgo, Alemania, con un millón de dólares en premios. Ganó el equipo Nova.",
             source="Supercell, \"Nova Win Clash World Championship\" (29/10/2019)", sticker=K + "medalla_dorada_rombo.png",
             bg=K + "arte_aniversario_fiesta.jpg"),
        dict(q="¿QUÉ JUEGO DE 2024 JUNTA PERSONAJES DE CLASH, HAY DAY Y BRAWL STARS?",
             options=["SQUAD BUSTERS", "CLASH MINI", "BOOM BEACH"], answer=0,
             vo="Pregunta cuatro. ¿Qué juego de Supercell de dos mil veinticuatro junta personajes de Clash, Hay Day, Brawl Stars y más? ¿Squad Busters, Clash Mini o Boom Beach?",
             dato="Squad Busters salió el 29 de mayo de 2024",
             vo_dato="¡La a! Squad Busters. Salió el veintinueve de mayo de dos mil veinticuatro.",
             source="Supercell, \"Squad Busters goes global\" (29/05/2024)", sticker=K + "duende_con_bolsa.png",
             bg=K + "arte_batalla_esqueletos_bruja.jpg"),
        dict(q="EN 2025 SUPERCELL ANUNCIÓ UNA SERIE ANIMADA DE CLASH. ¿PARA QUÉ PLATAFORMA?",
             options=["DISNEY+", "NETFLIX", "PRIME VIDEO"], answer=1,
             vo="Pregunta cinco, la última. En dos mil veinticinco, Supercell anunció una serie animada de Clash. ¿Para qué plataforma? ¿Disney plus, Netflix o Prime Video?",
             dato="Netflix: anunciada el 20 de mayo de 2025",
             vo_dato="¡La be! Netflix. Supercell la anunció el veinte de mayo de dos mil veinticinco.",
             source="Supercell, \"Clash is coming to Netflix\" (20/05/2025)", sticker=K + "estatua_constructor_martillo.png",
             bg=K + "arte_aniversario_paisaje.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje y suscribite para más trivias de Clash.",
    thumb=dict(lines=[("¿CUÁNTO SABÉS DEL", "w"), ("UNIVERSO CLASH?", "y")], sticker=K + "estatua_rey_barbaro.png",
               bg=K + "arte_coliseo_en_las_nubes.jpg"),
)

if __name__ == "__main__":
    main(EP)
