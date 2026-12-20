"""TRIVIA LARGA (YouTube 16:9) — La Navidad en Clash. Domingo 20/12/2026 18:00.
Fuentes:
- Hechizo navideño de Papá Noel (Santa's Surprise): Papá Noel pasa en su trineo y tira 5 regalos explosivos; ocupa
  2 espacios (Sportskeeda, "Santa's Surprise spell: What it does and best ways to use"; clasher.us, ficha del hechizo).
- Apareció por primera vez en la Navidad de 2012 (clasher.us: "introduced during the 2012 winter theme update";
  Sportskeeda: "first introduced in December 2012"). Volvió en 2016 (Yahoo/IBTimes 22/12/2016).
- Árbol navideño (obstáculo): quitarlo cuesta 25.000 de oro y devuelve 75.000 de oro (+5 de experiencia), no gemas
  (Clash of Clans Wiki, "Obstacles/Home Village").
- El árbol más raro es el de 2012: unos 2.600 jugadores lo tenían según un conteo de un community manager de Supercell
  (dic. 2019), contra ~5,5 millones el de 2019 (GameBoost, "Rarest Clash of Clans obstacles").
No repite preguntas de trivias anteriores (ver historial: ninguna trivia previa habló de Navidad).
El nombre en español del hechizo no está verificado: se dice "el hechizo navideño de Papá Noel".
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
SK = "Sportskeeda; clasher.us (ficha del hechizo)"
WIKI = "Clash of Clans Wiki, \"Obstacles/Home Village\""
EP = TriviaLarga(
    title="Trivia larga: la Navidad en Clash",
    intro=dict(kicker="ESPECIAL NAVIDAD", lines=[("¿CUÁNTO SABÉS", "w"), ("DE LA NAVIDAD", "y"), ("EN CLASH?", "w")],
               vo="Trivia de Clash, especial de Navidad. Cinco preguntas sobre las fiestas en la aldea. ¿Te animás?",
               sticker=K + "cofre_rosa_hexagono.png", bg=K + "arte_aniversario_fiesta.jpg"),
    preguntas=[
        dict(q="EN NAVIDAD, ¿QUÉ TIRA PAPÁ NOEL CON SU HECHIZO SOBRE LA ALDEA ENEMIGA?",
             options=["BOLAS DE NIEVE", "REGALOS EXPLOSIVOS", "CARBÓN"], answer=1,
             vo="Pregunta uno. En Navidad, ¿qué tira Papá Noel con su hechizo sobre la aldea enemiga? ¿Bolas de nieve, regalos explosivos o carbón?",
             dato="Regalos explosivos: pasa en su trineo y tira 5",
             vo_dato="¡La be! Regalos explosivos. Pasa en su trineo y tira cinco.",
             source=SK, sticker=K + "aldeana_pelirroja_sorprendida.png",
             bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="¿EN QUÉ AÑO APARECIÓ POR PRIMERA VEZ EL HECHIZO NAVIDEÑO DE PAPÁ NOEL?",
             options=["2012", "2014", "2016"], answer=0,
             vo="Pregunta dos. ¿En qué año apareció por primera vez el hechizo navideño de Papá Noel? ¿Dos mil doce, dos mil catorce o dos mil dieciséis?",
             dato="2012: en la primera Navidad de Clash",
             vo_dato="¡La a! Dos mil doce. Llegó en la primera Navidad del juego.",
             source="clasher.us; Sportskeeda", sticker=K + "torta_aniversario_14.png",
             bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="¿CUÁNTOS ESPACIOS OCUPA HOY EL HECHIZO NAVIDEÑO DE PAPÁ NOEL?",
             options=["1", "2", "4"], answer=1,
             vo="Pregunta tres. ¿Cuántos espacios ocupa hoy el hechizo navideño de Papá Noel? ¿Uno, dos o cuatro?",
             dato="2 espacios: el doble que un Rayo",
             vo_dato="¡La be! Dos espacios. El doble que un hechizo de Rayo.",
             source=SK, sticker=K + "hechizo_pocion_rosa_pulpo.png",
             bg=K + "humor_mago_bana_bebe_dragon.jpg"),
        dict(q="CUANDO QUITÁS UN ÁRBOL NAVIDEÑO DE TU ALDEA, ¿QUÉ TE DEVUELVE?",
             options=["ORO", "GEMAS", "ELIXIR OSCURO"], answer=0,
             vo="Pregunta cuatro. Cuando quitás un árbol navideño de tu aldea, ¿qué te devuelve? ¿Oro, gemas o elixir oscuro?",
             dato="Oro: cuesta 25.000 y te devuelve 75.000",
             vo_dato="¡La a! Oro. Quitarlo cuesta veinticinco mil y te devuelve setenta y cinco mil.",
             source=WIKI, sticker=K + "duende_con_bolsa.png",
             bg="capturas/aldea_nueva_interfaz.jpg"),
        dict(q="¿DE QUÉ AÑO ES EL ÁRBOL NAVIDEÑO MÁS RARO DE CLASH?",
             options=["2012", "2015", "2019"], answer=0,
             vo="Pregunta cinco, la última. ¿De qué año es el árbol navideño más raro de Clash? ¿Dos mil doce, dos mil quince o dos mil diecinueve?",
             dato="El de 2012: solo unos 2.600 jugadores lo tenían en 2019",
             vo_dato="¡La a! El de dos mil doce. En dos mil diecinueve lo tenían unos dos mil seiscientos jugadores nomás.",
             source="GameBoost (conteo de Supercell, dic. 2019)", sticker=K + "medalla_dorada_rombo.png",
             bg=K + "humor_barbaro_duerme_con_trofeo.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje y suscribite para más trivias de Clash. ¡Felices fiestas!",
    thumb=dict(lines=[("¿CUÁNTO SABÉS DE", "w"), ("LA NAVIDAD EN CLASH?", "y")], sticker=K + "cofre_rosa_hexagono.png",
               bg=K + "arte_aniversario_fiesta.jpg"),
)

if __name__ == "__main__":
    main(EP)
