"""TRIVIA LARGA (YouTube 16:9) — Guerras de clanes. Jueves 26/11/2026 18:00.
Fuentes (consultadas el 26/11/2026):
- Pocket Gamer, "Clans can finally clash in Clash of Clans's huge Clan Wars update" (09/04/2014); Supercell, blog
  "Happy fourth anniversary of Clan Wars" (09/04/2018).
- Clash of Clans Wiki, "Clan Wars": "Each participant can attack twice during Battle Day"; "Preparation Day lasts for 23
  hours"; "47 hour event (23 hour preparation + 24 hour battle day)"; "Only the best attack against each enemy counts".
- Supercell, blog "Clan War Leagues are coming": "each Clanmate gets only ONE attack in each Battle day"; 8 días
  (1 de preparación + 7 de batalla).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
WIKI = "Clash of Clans Wiki, \"Clan Wars\""
EP = TriviaLarga(
    title="Trivia larga: Guerras de clanes",
    intro=dict(kicker="SOLO EL 1% ACIERTA LAS 5", lines=[("¿CUÁNTO SABÉS", "w"), ("DE LAS", "w"), ("GUERRAS?", "y")],
               vo="Trivia de Clash. Cinco preguntas sobre las guerras de clanes. Treinta segundos para cada una. ¿Te animás?",
               sticker=K + "jinete_elefante_mangual.png", bg=K + "arte_coliseo_en_las_nubes.jpg"),
    preguntas=[
        dict(q="¿EN QUÉ AÑO LLEGARON LAS GUERRAS DE CLANES?",
             options=["2012", "2014", "2016"], answer=1,
             vo="Pregunta uno. ¿En qué año llegaron las guerras de clanes? ¿Dos mil doce, dos mil catorce o dos mil dieciséis?",
             dato="Llegaron con la actualización del 9 de abril de 2014",
             vo_dato="¡La be! En abril de dos mil catorce.",
             source="Pocket Gamer (09/04/2014); Supercell, blog oficial",
             sticker=K + "estatua_valquiria_espada.png", bg=K + "arte_batalla_esqueletos_bruja.jpg"),
        dict(q="¿CUÁNTOS ATAQUES TENÉS EN UNA GUERRA NORMAL?",
             options=["1 ATAQUE", "2 ATAQUES", "3 ATAQUES"], answer=1,
             vo="Pregunta dos. En una guerra normal, ¿cuántos ataques tenés? ¿Uno, dos o tres?",
             dato="Cada participante ataca dos veces el día de batalla",
             vo_dato="¡La be! Dos ataques. No te olvides el segundo.",
             source=WIKI, sticker=K + "barbaro_realista_espada.png", bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="¿CUÁNTO DURA EL DÍA DE PREPARACIÓN?",
             options=["12 HORAS", "23 HORAS", "48 HORAS"], answer=1,
             vo="Pregunta tres. ¿Cuánto dura el día de preparación de una guerra? ¿Doce, veintitrés o cuarenta y ocho horas?",
             dato="23 horas de preparación + 24 horas de batalla",
             vo_dato="¡La be! Veintitrés horas, y después veinticuatro de batalla.",
             source=WIKI, sticker=K + "cofre_madera_hierro.png", bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="SI DOS COMPAÑEROS ATACAN LA MISMA BASE, ¿QUÉ CUENTA?",
             options=["LA SUMA", "EL PRIMERO", "EL MEJOR"], answer=2,
             vo="Pregunta cuatro. Si dos compañeros atacan la misma base, ¿qué cuenta? ¿La suma, el primero o el mejor ataque?",
             dato="Solo cuenta el mejor ataque contra cada base enemiga",
             vo_dato="¡La ce! Solo cuenta el mejor ataque.",
             source=WIKI, sticker=K + "estatua_barbaro_estrella.png", bg=K + "humor_barbaro_cine_palomitas.jpg"),
        dict(q="EN LA LIGA DE GUERRAS, ¿CUÁNTOS ATAQUES TENÉS POR DÍA?",
             options=["1 ATAQUE", "2 ATAQUES", "3 ATAQUES"], answer=0,
             vo="Pregunta cinco, la última. En la Liga de guerras, ¿cuántos ataques tenés por día? ¿Uno, dos o tres?",
             dato="Un solo ataque por día, durante 7 días de batalla",
             vo_dato="¡La a! Un solo ataque por día, durante siete días.",
             source="Supercell, blog \"Clan War Leagues are coming\"",
             sticker=K + "medalla_dorada_rombo.png", bg=K + "arte_aniversario_fiesta.jpg"),
    ],
    thumb=dict(lines=[("¿ACERTÁS", "w"), ("LAS 5?", "y")], sticker=K + "jinete_elefante_mangual.png",
               bg=K + "arte_coliseo_en_las_nubes.jpg"),
)

if __name__ == "__main__":
    main(EP)
