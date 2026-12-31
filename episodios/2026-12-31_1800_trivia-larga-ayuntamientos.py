"""TRIVIA LARGA (YouTube 16:9) — Ayuntamientos: del 2012 al TH19. Jueves 31/12/2026 18:00 (último video del año).
Fuentes:
- Al salir en agosto de 2012 el Ayuntamiento máximo era el 8; el TH9 llegó el 27/10/2012 y el TH10 el 23/05/2013
  (clasher.us, "Clash of Clans game - Release, History, Timeline"; Clash Ninja, historial de actualizaciones).
- TH12 (11/06/2018): el Ayuntamiento pasa a ser una estructura que se defiende sola; su arma aparece cuando el atacante
  daña el Ayuntamiento, aunque sea apenas ("so much as scratches the paint") (Supercell, "Town Hall 12 Patch Notes").
  Antes del TH12 el Ayuntamiento no tenía arma.
- TH19 (16/11/2026): +25 muros, 350 en total; el Ayuntamiento lo pueden ocupar tropas: solo Bárbaro, Arquera o Mago
  (Supercell, notas oficiales "The Clash of Titans Update Is Rolling Out").
No repite preguntas anteriores (trivia #16: año del TH10, espera TH10-TH11, mes con más ayuntamientos; larga #85: casillas
del Ayuntamiento; nombres de las armas no se nombran porque no está verificado su nombre en español).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
EP = TriviaLarga(
    title="Trivia larga: Ayuntamientos",
    intro=dict(kicker="TRIVIA DE FIN DE AÑO", lines=[("¿CUÁNTO SABÉS", "w"), ("DE LOS", "w"), ("AYUNTAMIENTOS?", "y")],
               vo="Último video del año. Cinco preguntas sobre los Ayuntamientos, desde dos mil doce hasta el diecinueve. A ver cuántas acertás.",
               sticker=K + "estatua_maestro_constructor.png", bg=K + "arte_aniversario_fiesta.jpg"),
    preguntas=[
        dict(q="CUANDO CLASH SALIÓ EN 2012, ¿CUÁL ERA EL AYUNTAMIENTO MÁXIMO?",
             options=["TH6", "TH8", "TH10"], answer=1,
             vo="Pregunta uno. Cuando Clash salió, en dos mil doce, ¿cuál era el Ayuntamiento máximo? ¿El seis, el ocho o el diez?",
             dato="El 8: el TH9 llegó en octubre de 2012 y el TH10 en mayo de 2013",
             vo_dato="¡La be! El ocho. El nueve llegó en octubre de dos mil doce y el diez en mayo de dos mil trece.",
             source="clasher.us, \"Release, History, Timeline\"; Clash Ninja", sticker=K + "estatua_constructor_martillo.png",
             bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="¿CUÁL FUE EL PRIMER AYUNTAMIENTO QUE SE DEFENDÍA SOLO, CON ARMA PROPIA?",
             options=["TH10", "TH11", "TH12"], answer=2,
             vo="Pregunta dos. ¿Cuál fue el primer Ayuntamiento que se defendía solo, con arma propia? ¿El diez, el once o el doce?",
             dato="El 12, en junio de 2018: antes el Ayuntamiento no atacaba",
             vo_dato="¡La ce! El doce, en junio de dos mil dieciocho. Antes, el Ayuntamiento no atacaba.",
             source="Supercell, \"Town Hall 12 Patch Notes\" (11/06/2018)", sticker=K + "dientes_electricos_azules.png",
             bg=K + "arte_batalla_esqueletos_bruja.jpg"),
        dict(q="¿QUÉ HACE FALTA PARA QUE APAREZCA EL ARMA DEL AYUNTAMIENTO 12?",
             options=["QUE LO DAÑEN", "UN HECHIZO", "UN MINUTO DE BATALLA"], answer=0,
             vo="Pregunta tres. ¿Qué hace falta para que aparezca el arma del Ayuntamiento doce? ¿Que lo dañen, que caiga un hechizo, o que pase un minuto de batalla?",
             dato="Basta con que el atacante le haga un rasguño al Ayuntamiento",
             vo_dato="¡La a! Que lo dañen. Basta con un rasguño y el arma sale a pelear.",
             source="Supercell, \"Town Hall 12 Patch Notes\" (11/06/2018)", sticker=K + "aldeana_pelirroja_sorprendida.png",
             bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="CON EL AYUNTAMIENTO 19, ¿CUÁNTOS MUROS PODÉS TENER EN TOTAL?",
             options=["300 MUROS", "350 MUROS", "400 MUROS"], answer=1,
             vo="Pregunta cuatro. Con el Ayuntamiento diecinueve, ¿cuántos muros podés tener en total? ¿Trescientos, trescientos cincuenta o cuatrocientos?",
             dato="350: el TH19 sumó 25 muros más",
             vo_dato="¡La be! Trescientos cincuenta. El diecinueve sumó veinticinco muros más.",
             source="Supercell, \"The Clash of Titans Update Is Rolling Out\" (16/11/2026)", sticker=K + "edificio_cabana_constructor_dorada.png",
             bg=K + "arte_mitologia_griega_mar.jpg"),
        dict(q="¿QUÉ TROPA NO PUEDE OCUPAR TU AYUNTAMIENTO 19?",
             options=["BÁRBARO", "MAGO", "DRAGÓN"], answer=2,
             vo="Pregunta cinco, la última del año. En el Ayuntamiento diecinueve podés poner tropas adentro. ¿Cuál de estas no puede ocuparlo? ¿El Bárbaro, el Mago o el Dragón?",
             dato="Solo Bárbaro, Arquera o Mago: el Dragón no entra",
             vo_dato="¡La ce! El Dragón. Solo pueden ocuparlo el Bárbaro, la Arquera o el Mago.",
             source="Supercell, \"The Clash of Titans Update Is Rolling Out\" (16/11/2026)", sticker=K + "estatua_barbaro_estrella.png",
             bg=K + "arte_aniversario_fiesta.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje, suscribite para más trivias de Clash, y ¡feliz año nuevo!",
    thumb=dict(lines=[("¿CUÁNTO SABÉS DE LOS", "w"), ("AYUNTAMIENTOS?", "y")], sticker=K + "estatua_maestro_constructor.png",
               bg=K + "arte_aniversario_fiesta.jpg"),
)

if __name__ == "__main__":
    main(EP)
