"""CLAPPER (versión con textos en INGLÉS, voz en español) de episodios/2026-11-27_2000_terminan-los-juegos-del-clan.py"""
import os, sys
os.environ["CLASH_LANG"] = "en"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="alert", lines=[("CLAN GAMES", "y"), ("END", "w"), ("TOMORROW", "w")], sizes=(120, 120, 120),
         sub="SATURDAY, NOVEMBER 28", source="Official Supercell calendar, November 2026", dur=4.0, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=340, sticker_x=870, sticker_y=1720, sticker_t=1.2,
         vo="¡Ojo! Mañana sábado se terminan los Juegos del clan."),
    dict(type="stat", title="THE TOP REWARD", value=50000, label="CLAN POINTS", sub="6 REWARD TIERS",
         source="MobileMatters (May 2026); Sportskeeda", dur=4.0, color=4,
         sticker=K + "cofre_madera_hierro.png", sticker_h=240, sticker_x=880, sticker_y=1790, sticker_t=1.6,
         vo="El último nivel de premios pide cincuenta mil puntos entre todo el clan."),
    dict(type="list", title="BEFORE IT ENDS", icon="check", step=0.7,
         items=["LONG TASK? TRASH IT", "PICK A QUICK, EASY ONE", "EARN YOUR POINTS TODAY"],
         source="TheGamer (trashing tasks)", dur=4.5, color=3,
         sticker=K + "estatua_barbaro_estrella.png", sticker_h=280, sticker_x=900, sticker_y=1780, sticker_t=2.4,
         vo="Si te tocó una tarea larga, descartala y agarrá una rápida. Hacé tus puntos hoy."),
    dict(type="versus", title="AFTER THE GAMES", left=("REWARDS", "PICK"), right=("DEADLINE", "7 DAYS"),
         source="MobileMatters, Clan Games (May 2026)", dur=4.0, color=1,
         sticker=K + "carta_dorada_q.png", sticker_h=220, sticker_x=540, sticker_y=1420, sticker_t=1.5,
         vo="Después elegís un premio por cada nivel que alcanzó tu clan. Tenés siete días."),
    dict(type="alert", lines=[("DON'T CLAIM THEM?", "w"), ("THEY'RE GONE", "r")], sizes=(100, 130),
         sub="DON'T FORGET!", source="MobileMatters, Clan Games (May 2026)", dur=3.5, color=0,
         vo="Si no los elegís a tiempo, los premios se pierden."),
    dict(type="question", q=["DID YOUR CLAN", "MAX IT OUT?"], options=["YES, 50,000", "NOT EVEN CLOSE", "WHAT GAMES?"],
         source="Clan Games: Nov 22-28", dur=3.5, color=2,
         vo="¿Tu clan llegó al máximo? Contame en los comentarios."),
    dict(type="outro", dur=2.5, color=5),
], title="Mañana terminan los Juegos del clan", bg_pool=["capturas/evento_racha_premios_1.jpg", K + "arte_aniversario_fiesta.jpg",
                                                          "capturas/menu_eventos_1.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
