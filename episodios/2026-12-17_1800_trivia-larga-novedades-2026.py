"""TRIVIA LARGA (YouTube 16:9) — Lo nuevo de Clash en 2026. Jueves 17/12/2026 18:00.
Fuentes (ya verificadas en el historial):
- Chat global: lo borraron en 2019 y volvió en junio de 2026 (Clash Ninja, update oct. 2019; GamingonPhone 15/06/2026) -> #17.
- Con el TH19 se van las supercargas para TH16-18; las que estaban a medias se devuelven (Supercell, notas oficiales
  "The Clash of Titans Update Is Rolling Out", 16/11/2026) -> #41.
- Hacha invernal del Rey bárbaro: primer equipamiento de rareza legendaria (Supercell, blog oficial 17/11/2026) -> #49/#97.
- Castillo del clan pasa de 55 a 60 tropas con el TH19 (Supercell, notas oficiales 16/11/2026) -> #42.
- Chat global con los rivales de la Liga de guerras: los 8 clanes del grupo, hasta 400 jugadores (Supercell, blog oficial
  "Meet Your Clan War League Rivals in Global Chat!", 29/11/2026) -> #76.
No repite preguntas de trivias anteriores (#7, #11, #12, #16, #21, #23, #27, #31, #32, #37, #39, #43, #46, #48, #53, #55,
#59, #62, #64, #69, #71, #75, #78, #80, #85, #87, #91, #94, #96, #101, #103, #107).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
NOTAS = "Supercell, notas oficiales del TH19 (16/11/2026)"
EP = TriviaLarga(
    title="Trivia larga: lo nuevo de Clash en 2026",
    intro=dict(kicker="¿ESTUVISTE ATENTO ESTE AÑO?", lines=[("¿CUÁNTO SABÉS", "w"), ("DEL CLASH", "y"), ("DE 2026?", "w")],
               vo="Trivia de Clash. Cinco preguntas sobre todo lo que cambió este año. ¿Te animás?",
               sticker=K + "cofre_rosa_hexagono.png", bg=K + "arte_coliseo_en_las_nubes.jpg"),
    preguntas=[
        dict(q="¿QUÉ VOLVIÓ A CLASH EN JUNIO DE 2026, AÑOS DESPUÉS DE QUE LO SACARAN?",
             options=["EL CHAT GLOBAL", "LOS GUARDIANES", "LA BASE DEL CONSTRUCTOR 1.0"], answer=0,
             vo="Pregunta uno. ¿Qué volvió a Clash en junio de este año, años después de que lo sacaran? ¿El chat global, los guardianes o la Base del constructor vieja?",
             dato="El chat global: lo sacaron en 2019 y volvió en junio de 2026",
             vo_dato="¡La a! El chat global. Lo habían sacado en dos mil diecinueve.",
             source="Clash Ninja (2019); GamingonPhone (15/06/2026)", sticker=K + "aldeana_pelirroja_sorprendida.png",
             bg="capturas/aldea_nueva_interfaz.jpg"),
        dict(q="CON EL AYUNTAMIENTO 19, ¿QUÉ DESAPARECIÓ PARA LOS TH16, 17 Y 18?",
             options=["LAS MASCOTAS", "LAS SUPERCARGAS", "LAS SUPERTROPAS"], answer=1,
             vo="Pregunta dos. Con el Ayuntamiento diecinueve, ¿qué desapareció para los Ayuntamientos dieciséis, diecisiete y dieciocho? ¿Las mascotas, las supercargas o las supertropas?",
             dato="Las supercargas: las que estaban a medias se devolvieron",
             vo_dato="¡La be! Las supercargas. Y las que estaban a medias, se devolvieron.",
             source=NOTAS, sticker=K + "runa_naranja_brillante.png",
             bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="EL HACHA INVERNAL DEL REY ES EL PRIMER EQUIPAMIENTO DE RAREZA...",
             options=["ÉPICA", "MÍTICA", "LEGENDARIA"], answer=2,
             vo="Pregunta tres. El Hacha invernal del Rey bárbaro es el primer equipamiento de rareza... ¿épica, mítica o legendaria?",
             dato="Legendaria: la primera de esa rareza en el juego",
             vo_dato="¡La ce! Legendaria. Es la primera de esa rareza en Clash.",
             source="Supercell, blog oficial (17/11/2026)", sticker=K + "estatua_rey_barbaro.png",
             bg=K + "humor_rey_espejo_manga.jpg"),
        dict(q="CON EL AYUNTAMIENTO 19, ¿CUÁNTAS TROPAS ENTRAN EN EL CASTILLO DEL CLAN?",
             options=["50", "55", "60"], answer=2,
             vo="Pregunta cuatro. Con el Ayuntamiento diecinueve, ¿cuántas tropas entran en el Castillo del clan? ¿Cincuenta, cincuenta y cinco o sesenta?",
             dato="60: antes el máximo era 55",
             vo_dato="¡La ce! Sesenta. Antes el máximo era cincuenta y cinco.",
             source=NOTAS, sticker=K + "edificio_rojo_dorado_espadas.png",
             bg="capturas/guerra_desde_chat.jpg"),
        dict(q="EN EL CHAT CON TUS RIVALES DE LA LIGA DE GUERRAS, ¿HASTA CUÁNTOS JUGADORES HAY?",
             options=["100", "400", "1.000"], answer=1,
             vo="Pregunta cinco, la última. En el chat con tus rivales de la Liga de guerras, ¿hasta cuántos jugadores puede haber? ¿Cien, cuatrocientos o mil?",
             dato="Hasta 400: los 8 clanes de tu grupo",
             vo_dato="¡La be! Hasta cuatrocientos: los ocho clanes de tu grupo.",
             source="Supercell, blog oficial (29/11/2026)", sticker=K + "medalla_dorada_rombo.png",
             bg=K + "arte_batalla_esqueletos_bruja.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje y suscribite para más trivias de Clash.",
    thumb=dict(lines=[("¿CUÁNTO SABÉS", "w"), ("DEL CLASH 2026?", "y")], sticker=K + "estatua_rey_barbaro.png",
               bg=K + "arte_coliseo_en_las_nubes.jpg"),
)

if __name__ == "__main__":
    main(EP)
