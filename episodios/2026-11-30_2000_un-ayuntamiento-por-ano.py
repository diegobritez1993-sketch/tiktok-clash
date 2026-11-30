"""TikTok (lo que dice la comunidad / debate, lunes 20:00): ¿un Ayuntamiento nuevo por año es mucho?
Datos (consultados el 30/11/2026):
- TH16: Supercell, blog oficial "December 2023: Town Hall 16".
- TH17: Sportskeeda, mantenimiento y actualización del 25/11/2024 ("the new Town Hall 17").
- TH18: Clash Ninja (noviembre 2025; ya usado como fuente en el historial #16).
- TH19: Supercell, notas oficiales "The Clash of Titans Update Is Rolling Out" (16/11/2026).
Los argumentos a favor/en contra son opinión (debate), no datos.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell; Sportskeeda; Clash Ninja"
EP = Episode([
    dict(type="hook", kicker="DEBATE", lines=[("¿UN AYUNTAMIENTO", "w"), ("POR AÑO", "y"), ("ES MUCHO?", "r")],
         sizes=(120, 160, 140), card="capturas/aldea_nueva_interfaz.jpg", card_y=1420, dur=4.0, color=1,
         sticker=K + "estatua_rey_barbaro.png",
         sticker_h=340, sticker_x=880, sticker_y=1700, sticker_t=1.0,
         vo="¿Un Ayuntamiento nuevo por año es demasiado? Mirá las fechas."),
    dict(type="list", title="LAS FECHAS", icon="up", step=0.8,
         items=["TH16: DICIEMBRE 2023", "TH17: NOVIEMBRE 2024", "TH18: NOVIEMBRE 2025", "TH19: NOVIEMBRE 2026"],
         source=SRC, dur=5.0, color=4,
         vo="Diciembre dos mil veintitrés, noviembre veinticuatro, veinticinco, y ahora veintiséis."),
    dict(type="stat", value=4, label="AYUNTAMIENTOS NUEVOS", sub="EN MENOS DE 3 AÑOS", source=SRC, dur=3.5, color=0,
         sticker=K + "edificio_cabana_constructor_dorada.png", sticker_h=300, sticker_x=540, sticker_y=1500, sticker_t=1.5,
         vo="Cuatro ayuntamientos en menos de tres años."),
    dict(type="versus", title="¿QUÉ OPINA CADA UNO?", left=("A FAVOR", "NOVEDAD"),
         right=("EN CONTRA", "¿Y EL MÁX?"), dur=5.0, color=2,
         bg=K + "humor_barbaro_rey_asustados.jpg",
         vo="Unos dicen que así siempre hay algo nuevo. Otros, que nunca llegan al máximo."),
    dict(type="question", q=["¿Y VOS", "QUÉ OPINÁS?"], options=["MUY RÁPIDO", "ESTÁ BIEN", "QUIERO MÁS"],
         dur=4.0, color=5, vo="¿Y vos qué opinás? Dejalo en los comentarios."),
    dict(type="outro", dur=2.5, color=1),
], title="Un ayuntamiento por año", bg_pool=["capturas/base_guerra_th18_vacia.jpg", K + "arte_coliseo_en_las_nubes.jpg",
                                             "capturas/lista_mejoras.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
