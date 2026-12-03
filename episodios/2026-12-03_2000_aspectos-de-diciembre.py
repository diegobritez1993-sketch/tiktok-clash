"""TikTok (novedades del mes, jueves 20:00): 5 aspectos de héroe en 9 días + nieve + vuelve la era glacial.
Fuentes (consultadas el 03/12/2026):
- Supercell, blog oficial "The Winter Hunt Has Begun!" (01/12/2026): aspectos de héroe Rey bárbaro 5/12, Príncipe de los
  esbirros 7/12 (con un muñeco de nieve), Campeona real 9/12, Reina arquera 11/12, Gran centinela 13/12 (todos hasta 1/1);
  "Snow Arrives" 8/12; "Frost Age Cosmetics Return" 15/12. Mismas fechas en clashscout.gg.
- Supercell, blog oficial en español "Empieza una era glacial" (01/12/2025): temporada "era glacial" de dic. 2025.
Nombres en español de los aspectos nuevos no verificados: en pantalla solo el héroe. Príncipe: solo "PRÍNCIPE".
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (01/12/2026)"
EP = Episode([
    dict(type="hook", kicker="ASPECTOS DE DICIEMBRE", lines=[("¡5 ASPECTOS", "w"), ("EN 9", "w"), ("DÍAS!", "y")],
         sizes=(130, 150, 190), card=K + "humor_rey_espejo_manga.jpg", card_y=1430, dur=3.5, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=360, sticker_x=880, sticker_y=1700, sticker_t=1.0,
         vo="Se vienen cinco aspectos nuevos de héroe en nueve días."),
    dict(type="list", title="ANOTÁ LAS FECHAS", icon="star", step=0.7,
         items=["5/12: REY BÁRBARO", "7/12: PRÍNCIPE", "9/12: CAMPEONA REAL", "11/12: REINA ARQUERA", "13/12: GRAN CENTINELA"],
         source=SRC, dur=6.0, color=0,
         vo="El cinco el Rey, el siete el Príncipe, el nueve la Campeona, el once la Reina y el trece el Centinela."),
    dict(type="alert", lines=[("8 DE DICIEMBRE:", "w"), ("¡LLEGA LA NIEVE!", "y")], sizes=(100, 110),
         sub="TU ALDEA SE PONE BLANCA", source=SRC, dur=3.8, color=5,
         sticker=K + "yeti_azul_con_canasta.png", sticker_h=300, sticker_x=840, sticker_y=1380, sticker_t=1.6,
         vo="Y el ocho de diciembre llega la nieve a tu aldea."),
    dict(type="stat", title="15 DE DICIEMBRE", value=2025, nosep=True, prefix="", suffix="", label="VUELVEN COSMÉTICOS",
         sub="DE LA ERA GLACIAL DEL AÑO PASADO", source=SRC + "; blog 01/12/2025", dur=4.2, color=1,
         sticker=K + "cofre_rosa_hexagono.png", sticker_h=190, sticker_x=540, sticker_y=1475, sticker_t=2.0,
         vo="Y el quince vuelven a la tienda cosméticos de la era glacial del año pasado."),
    dict(type="question", q=["¿CUÁL TE", "COMPRÁS?"], options=["REY", "REINA", "NINGUNO, AHORRO"],
         dur=3.8, color=4, vo="¿Cuál te comprás? ¿O ahorrás? Comentá."),
    dict(type="outro", dur=2.5, color=2),
], title="Aspectos de diciembre",
   bg_pool=[K + "arte_coliseo_en_las_nubes.jpg", "capturas/heroe_reina_stats.jpg",
            "capturas/aldea_nueva_interfaz.jpg", "capturas/menu_eventos_1.jpg"])

if __name__ == "__main__":
    main(EP)
