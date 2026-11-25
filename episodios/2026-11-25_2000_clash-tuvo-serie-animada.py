"""TikTok (¿sabías que? / historia, miércoles 20:00): Clash tuvo su propia serie animada, Clash-A-Rama!
Fuentes (consultadas el 25/11/2026):
- PocketGamer.biz, "Clash-A-Rama surpasses 50 million views": "over 50 million views since it started on December 8th
  2016"; personajes de Clash of Clans y Clash Royale; "three writers and producers from The Simpsons and Rough Draft
  Studios, the animation studio behind Futurama".
- TVmaze, Clash-A-Rama! seasons: "Season 1: YouTube, 2016 - 2017"; "Season 2: YouTube, 2018 - 2019".
(No se usa la cantidad de episodios: las fuentes no coinciden.)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("CLASH TUVO", "w"), ("SU PROPIA", "w"), ("SERIE ANIMADA", "y")],
         sizes=(140, 140, 120), dur=4.0, color=2,
         card=K + "humor_barbaro_cine_palomitas.jpg", card_y=1400,
         vo="¿Sabías que Clash tuvo su propia serie de dibujos animados?"),
    dict(type="hook", kicker="SE LLAMABA", lines=[("CLASH-A-RAMA!", "y"), ("8/12/2016", "w"), ("EN YOUTUBE", "w")],
         sizes=(130, 150, 110), source="PocketGamer.biz", dur=4.0, color=1,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=380, sticker_x=850, sticker_y=1550, sticker_t=1.2,
         vo="Se llamaba Clash a rama y se estrenó en YouTube el ocho de diciembre de dos mil dieciséis."),
    dict(type="list", title="¿QUIÉN LA HIZO?", icon="star", step=0.8,
         items=["GENTE DE LOS SIMPSON", "EL ESTUDIO DE FUTURAMA", "TROPAS DE CLASH Y ROYALE"],
         source="PocketGamer.biz", dur=4.5, color=4,
         sticker=K + "skin_mago_comic_capa.png", sticker_h=380, sticker_x=850, sticker_y=1500, sticker_t=2.8,
         vo="La hicieron guionistas de Los Simpson y el estudio que animaba Futurama."),
    dict(type="stat", value=50, suffix=" MILLONES", label="DE VISTAS",
         source="PocketGamer.biz", dur=3.5, color=0,
         vo="Y superó los cincuenta millones de vistas."),
    dict(type="versus", title="DOS TEMPORADAS", left=("ARRANCÓ", "2016"), right=("TERMINÓ", "2019"),
         source="TVmaze", dur=4.0, color=5,
         vo="Tuvo dos temporadas: arrancó en dos mil dieciséis y terminó en dos mil diecinueve."),
    dict(type="question", q=["¿LA VISTE?", "¿QUERÉS QUE VUELVA?"], options=["SÍ, QUE VUELVA", "NI SABÍA", "NO"],
         dur=3.5, color=3, vo="¿La viste? ¿Querés que vuelva? Comentá."),
    dict(type="outro", dur=2.5, color=2),
], title="Clash tuvo su propia serie animada", bg_pool=[K + "arte_aniversario_fiesta.jpg", "capturas/aldea_nueva_interfaz.jpg",
                                                         K + "arte_batalla_esqueletos_bruja.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
