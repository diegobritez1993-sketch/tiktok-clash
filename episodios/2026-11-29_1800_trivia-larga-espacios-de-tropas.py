"""TRIVIA LARGA (YouTube 16:9) — Espacios de tropas. Domingo 29/11/2026 18:00.
Fuentes (consultadas el 29/11/2026):
- SuperCheats, "Clash of Clans unit guide": Housing Space Dragón 20, Mago 4, Rompemuros 2, Gigante 5, Globo 5.
- Pocket Gamer, "Dragon - soldier stats and troop tactics in Clash of Clans" (27/06/2014): Housing Space 20.
(Espacios de tropas de la aldea principal, sin cambios en la actualización del TH19.)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
SC = "SuperCheats, \"Clash of Clans unit guide\""
EP = TriviaLarga(
    title="Trivia larga: Espacios de tropas",
    intro=dict(kicker="SOLO EL 1% ACIERTA LAS 5", lines=[("¿CUÁNTO OCUPA", "w"), ("CADA", "w"), ("TROPA?", "y")],
               vo="Trivia de Clash. Cinco preguntas sobre cuánto espacio ocupa cada tropa en tu ejército. ¿Te animás?",
               sticker=K + "dragon_gris_volando.png", bg=K + "arte_aniversario_fiesta.jpg"),
    preguntas=[
        dict(q="¿CUÁNTOS ESPACIOS OCUPA EL DRAGÓN?",
             options=["10", "15", "20"], answer=2,
             vo="Pregunta uno. ¿Cuántos espacios del ejército ocupa el Dragón? ¿Diez, quince o veinte?",
             dato="El Dragón ocupa 20 espacios: lo mismo que 20 bárbaros",
             vo_dato="¡La ce! Veinte espacios, lo mismo que veinte bárbaros.",
             source="Pocket Gamer (27/06/2014); " + SC,
             sticker=K + "dragon_gris_volando.png", bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="¿CUÁNTOS ESPACIOS OCUPA EL MAGO?",
             options=["2", "4", "6"], answer=1,
             vo="Pregunta dos. ¿Y el Mago? ¿Ocupa dos, cuatro o seis espacios?",
             dato="El Mago ocupa 4 espacios",
             vo_dato="¡La be! Cuatro espacios.",
             source=SC, sticker=K + "skin_mago_comic_capa.png", bg=K + "humor_mago_bana_bebe_dragon.jpg"),
        dict(q="¿CUÁNTOS ESPACIOS OCUPA EL ROMPEMUROS?",
             options=["1", "2", "3"], answer=1,
             vo="Pregunta tres. ¿Cuántos espacios ocupa el Rompemuros? ¿Uno, dos o tres?",
             dato="El Rompemuros ocupa 2 espacios",
             vo_dato="¡La be! Dos espacios, aunque explote enseguida.",
             source=SC, sticker=K + "esqueleto_casco_aviador.png", bg=K + "arte_batalla_esqueletos_bruja.jpg"),
        dict(q="¿CUÁNTOS ESPACIOS OCUPA EL GIGANTE?",
             options=["3", "5", "8"], answer=1,
             vo="Pregunta cuatro. ¿Cuántos espacios ocupa el Gigante? ¿Tres, cinco u ocho?",
             dato="El Gigante ocupa 5 espacios",
             vo_dato="¡La be! Cinco espacios.",
             source=SC, sticker=K + "barbaro_realista_espada.png", bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="¿QUÉ TROPA OCUPA LO MISMO QUE EL GIGANTE?",
             options=["MAGO", "GLOBO", "ROMPEMUROS"], answer=1,
             vo="Pregunta cinco, la última. ¿Qué tropa ocupa lo mismo que el Gigante? ¿Mago, Globo o Rompemuros?",
             dato="El Globo también ocupa 5 espacios",
             vo_dato="¡La be! El Globo, también cinco espacios.",
             source=SC, sticker=K + "globo_calavera.png", bg=K + "humor_barbaro_cine_palomitas.jpg"),
    ],
    thumb=dict(lines=[("¿ACERTÁS", "w"), ("LAS 5?", "y")], sticker=K + "dragon_gris_volando.png",
               bg=K + "arte_aniversario_fiesta.jpg"),
)

if __name__ == "__main__":
    main(EP)
