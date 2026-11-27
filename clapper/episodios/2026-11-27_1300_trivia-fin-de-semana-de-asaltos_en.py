"""CLAPPER (versión con textos en INGLÉS, voz en español) de episodios/2026-11-27_1300_trivia-fin-de-semana-de-asaltos.py"""
import os, sys
os.environ["CLASH_LANG"] = "en"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell official blog; MobileMatters"
EP = Episode([
    dict(type="hook", kicker="RAID WEEKEND TRIVIA", lines=[("ONLY 1%", "y"), ("GET ALL", "w"), ("THREE RIGHT", "y")],
         sizes=(150, 140, 150), card=K + "arte_coliseo_en_las_nubes.jpg", card_y=1420, dur=3.5, color=5,
         sticker=K + "maquina_dirigible_barril_rojo.png", sticker_h=320, sticker_x=860, sticker_y=1720, sticker_t=1.0,
         vo="Trivia de la Capital del clan. Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["WHAT DAY DOES", "RAID WEEKEND", "START?"],
         options=["A) THURSDAY", "B) FRIDAY", "C) SATURDAY"], answer=1, source=SRC, dur=6.5, color=2,
         sticker=K + "boton_eventos_calendario.png", sticker_h=220, sticker_x=880, sticker_y=1730, sticker_t=1.0,
         vo="¿Qué día arranca el fin de semana de asaltos?"),
    dict(type="trivia", q=["HOW MANY ATTACKS", "PER RAID WEEKEND", "(WITHOUT THE BONUS)?"],
         options=["A) THREE", "B) FIVE", "C) SIX"], answer=1, source="Supercell official blog (2022)", dur=6.5, color=0,
         sticker=K + "barbaro_realista_espada.png", sticker_h=300, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Cuántos ataques tenés en todo el fin de semana, sin contar el extra?"),
    dict(type="trivia", q=["WHAT DO DESTROYED", "BUILDINGS", "GIVE YOU?"],
         options=["A) GEMS", "B) CAPITAL GOLD", "C) DARK ELIXIR"], answer=1, source="Supercell official blog (2022)",
         dur=6.5, color=4, sticker=K + "duende_con_bolsa.png", sticker_h=300, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="Y en un asalto, ¿qué te dan los edificios que destruís?"),
    dict(type="outro", dur=3.0, color=3, vo="Hoy arrancan los asaltos. ¿Cuántas acertaste? ¡Seguime!"),
], title="Trivia: fin de semana de asaltos", bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/menu_eventos_1.jpg",
                                                       "capturas/aldea_nueva_interfaz.jpg", "capturas/guerra_desde_chat.jpg"])

if __name__ == "__main__":
    main(EP)
