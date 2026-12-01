"""TikTok (novedades del mes, martes 13:00): ¡la filtración era cierta! Pase de oro de diciembre + agenda del mes.
Fuentes (consultadas el 01/12/2026):
- GamingonPhone, "Clash of Clans December 2026 Gold Pass Season introduces the Grouch Duke skin" (01/12/2026):
  aspecto nuevo del Duque dragón en el Pase de oro; alternativa: vuelve un aspecto navideño de la Reina arquera (de hace ~4 años),
  se elige uno de los dos.
- GamingonPhone, "Clash of Clans December 2026: List of Weekly Events" (30/11/2026) + clashscout.gg/calendar +
  clashofclans-dicas (30/11/2026): Liga de guerras 1-11/12; tropas masivas de Yeti 4-5/12; evento de forjado 9-23/12
  (Hacha invernal, gratis desde Ayuntamiento 8, ver historial #49); Juegos del clan 22-28/12; Navidad 25/12.
- Historial #66: la filtración (Clash With Rithik, 27/11) había anticipado el aspecto del Duque dragón en el Pase de oro.
Fechas de medios, no del blog oficial: se aclaran como "pueden cambiar".
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "GamingonPhone; clashscout.gg"
EP = Episode([
    dict(type="hook", kicker="PASE DE ORO DE DICIEMBRE", lines=[("¡LA FILTRACIÓN", "w"), ("ERA", "w"), ("CIERTA!", "y")],
         sizes=(120, 150, 180), card="capturas/evento_racha_premios_1.jpg", card_y=1420, dur=3.5, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=360, sticker_x=870, sticker_y=1700, sticker_t=1.0,
         vo="¿Te acordás de la filtración del Pase de oro? Era cierta."),
    dict(type="versus", title="ELEGÍS UNO DE LOS DOS", left=("NUEVO", "DUQUE"), right=("VUELVE", "REINA"),
         source="GamingonPhone (01/12/2026)", dur=4.5, color=2,
         sticker=K + "cofre_madera_hierro.png", sticker_h=300, sticker_x=540, sticker_y=1500, sticker_t=1.4,
         vo="Aspecto nuevo del Duque dragón, o vuelve uno navideño de la Reina. Elegís uno."),
    dict(type="list", title="TU DICIEMBRE EN CLASH", icon="star", step=0.7,
         items=["1-11: LIGA DE GUERRAS", "4-5: TROPAS MASIVAS: YETI", "9-23: FORJÁ EL HACHA", "22-28: JUEGOS DEL CLAN",
                "25: NAVIDAD"],
         source=SRC, dur=5.5, color=4,
         sticker=K + "yeti_azul_con_canasta.png", sticker_h=280, sticker_x=900, sticker_y=1760, sticker_t=2.0,
         vo="Liga de guerras hasta el once, yetis masivos el cuatro, el Hacha invernal del nueve al veintitrés, y Juegos del clan."),
    dict(type="alert", lines=[("HACHA INVERNAL", "y"), ("GRATIS DESDE TH8", "w")], sizes=(110, 110), sub="EVENTO DE FORJADO DEL 9 AL 23",
         source="GamingonPhone · fechas pueden cambiar", dur=4.0, color=1,
         vo="Ojo: el Hacha invernal se consigue gratis desde Ayuntamiento ocho."),
    dict(type="question", q=["¿DUQUE O", "REINA?"], options=["DUQUE DRAGÓN", "REINA", "NINGUNO"],
         dur=3.5, color=5, vo="¿Y vos cuál elegís? Comentá."),
    dict(type="outro", dur=2.5, color=0),
], title="Pase de oro de diciembre",
   bg_pool=["capturas/menu_eventos_1.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            "capturas/evento_racha_premios_2.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
