"""TRIVIA LARGA (YouTube 16:9) — Los primeros años de Clash (2012-2013). Domingo 13/12/2026 18:00.
Fuentes (consultadas el 13/12/2026):
- Clash Ninja, "History of Updates - What has changed?": oct. 2012 "Town Hall 9 Introduced" y "X-Bow and Jump Spell
  added"; ene. 2013 héroes (Rey bárbaro y Reina arquera) y elixir oscuro; mayo 2013 "Town Hall 10 introduced".
- clasher.us, "Clash of Clans game - Release, History, Timeline": 27/10/2012 TH9, Ballesta y hechizo de Salto;
  10/01/2013 héroes; 12/03/2013 cuartel oscuro; 23/05/2013 TH10; 29/07/2013 Bruja.
- Pocket Gamer (12/03/2013): llegan Montapuercos, Valquiria y Esbirro (cuartel oscuro).
- TouchArcade (29/07/2013): llega la Bruja (cuartel oscuro nivel 5) y se pueden compartir repeticiones.
No repite trivias anteriores: #31 (qué hechizo hace saltar muros), #46 (Ballesta tierra/aire), #53 (qué invoca la
Bruja), #55 (primera tropa del cuartel oscuro), #37 (año de los héroes), #16 (año del TH10).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
CN = "Clash Ninja, historial de actualizaciones; clasher.us"
EP = TriviaLarga(
    title="Trivia larga: los primeros años de Clash",
    intro=dict(kicker="SOLO LOS VETERANOS ACIERTAN", lines=[("¿CONOCÉS", "w"), ("EL CLASH", "y"), ("DE 2012?", "w")],
               vo="Trivia de Clash. Cinco preguntas sobre los primeros años del juego. ¿Te animás?",
               sticker=K + "torta_aniversario_14.png", bg=K + "arte_aniversario_fiesta.jpg"),
    preguntas=[
        dict(q="¿QUÉ HECHIZO LLEGÓ JUNTO CON EL AYUNTAMIENTO 9 EN 2012?",
             options=["SALTO", "VENENO", "TERREMOTO"], answer=0,
             vo="Pregunta uno. ¿Qué hechizo llegó junto con el Ayuntamiento nueve en dos mil doce? ¿Salto, Veneno o Terremoto?",
             dato="El Salto: llegó en octubre de 2012 con el TH9 y la Ballesta",
             vo_dato="¡La a! El Salto, en octubre de dos mil doce, junto con la Ballesta.",
             source=CN, sticker=K + "hechizo_pocion_rosa_pulpo.png",
             bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="¿CUÁNTOS AYUNTAMIENTOS NUEVOS LLEGARON EN EL PRIMER AÑO DE CLASH?",
             options=["UNO", "DOS", "TRES"], answer=1,
             vo="Pregunta dos. En el primer año de Clash, ¿cuántos Ayuntamientos nuevos llegaron? ¿Uno, dos o tres?",
             dato="Dos: el 9 (octubre 2012) y el 10 (mayo 2013)",
             vo_dato="¡La be! Dos: el nueve en octubre de dos mil doce y el diez en mayo de dos mil trece.",
             source=CN, sticker=K + "estatua_constructor_martillo.png",
             bg="capturas/aldea_nueva_interfaz.jpg"),
        dict(q="¿QUÉ LLEGÓ PRIMERO A CLASH?",
             options=["EL REY BÁRBARO", "EL CUARTEL OSCURO", "LLEGARON JUNTOS"], answer=0,
             vo="Pregunta tres. ¿Qué llegó primero a Clash? ¿El Rey bárbaro, el cuartel oscuro, o llegaron juntos?",
             dato="El Rey: enero de 2013. El cuartel oscuro: marzo de 2013",
             vo_dato="¡La a! El Rey bárbaro, en enero de dos mil trece. El cuartel oscuro, en marzo.",
             source="Clash Ninja; clasher.us; Pocket Gamer (12/03/2013)", sticker=K + "estatua_rey_barbaro.png",
             bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="¿EN QUÉ AÑO LLEGÓ LA BRUJA?",
             options=["2012", "2013", "2015"], answer=1,
             vo="Pregunta cuatro. ¿En qué año llegó la Bruja a Clash? ¿Dos mil doce, dos mil trece o dos mil quince?",
             dato="En julio de 2013, con el cuartel oscuro nivel 5",
             vo_dato="¡La be! En julio de dos mil trece, con el cuartel oscuro nivel cinco.",
             source="TouchArcade (29/07/2013); clasher.us", sticker=K + "bruja_con_calavera.png",
             bg=K + "arte_batalla_esqueletos_bruja.jpg"),
        dict(q="EN ESA MISMA ACTUALIZACIÓN, ¿QUÉ SE PUDO EMPEZAR A COMPARTIR?",
             options=["LAS REPETICIONES", "LOS DISEÑOS DE BASE", "LOS ESCUDOS"], answer=0,
             vo="Pregunta cinco, la última. Con la Bruja llegó otra novedad. ¿Qué se pudo empezar a compartir? ¿Repeticiones, diseños de base o escudos?",
             dato="Las repeticiones de ataques: desde julio de 2013",
             vo_dato="¡La a! Las repeticiones de los ataques.",
             source="TouchArcade (29/07/2013)", sticker=K + "carta_dorada_q.png",
             bg=K + "humor_barbaro_cine_palomitas.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje y suscribite para más trivias de Clash.",
    thumb=dict(lines=[("¿CONOCÉS EL", "w"), ("CLASH DE 2012?", "y")], sticker=K + "estatua_rey_barbaro.png",
               bg=K + "arte_aniversario_fiesta.jpg"),
)

if __name__ == "__main__":
    main(EP)
