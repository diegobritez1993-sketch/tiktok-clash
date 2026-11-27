"""TikTok (trivia, viernes 13:00): fin de semana de asaltos (Capital del clan). Hoy viernes arranca uno.
Datos (consultados el 27/11/2026):
- Supercell, blog oficial "Clan Capital Raids" (01/05/2022): "Raid Weekends are expected to begin every Friday and will
  end on the following Monday."; "Each player will have 5 attacks over the course of the entire Raid Weekend."
  (+1 ataque extra una sola vez); "Only destroyed Buildings will yield Capital Gold."; recompensas: Oro de la capital
  y Medallas de asalto.
- MobileMatters, "Complete Guide to Raid Weekends" (17/12/2025): "They begin every Friday and end on the following
  Monday."; "You can attack five times throughout an entire Raid Weekend."
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial; MobileMatters"
EP = Episode([
    dict(type="hook", kicker="TRIVIA DE ASALTOS", lines=[("SOLO EL 1%", "y"), ("ACIERTA", "w"), ("LAS TRES", "y")],
         sizes=(150, 140, 150), card=K + "arte_coliseo_en_las_nubes.jpg", card_y=1420, dur=3.5, color=5,
         sticker=K + "maquina_dirigible_barril_rojo.png", sticker_h=320, sticker_x=860, sticker_y=1720, sticker_t=1.0,
         vo="Trivia de la Capital del clan. Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿QUÉ DÍA", "ARRANCA EL FIN DE", "SEMANA DE ASALTOS?"],
         options=["A) JUEVES", "B) VIERNES", "C) SÁBADO"], answer=1,
         source=SRC, dur=6.5, color=2,
         sticker=K + "boton_eventos_calendario.png", sticker_h=220, sticker_x=880, sticker_y=1730, sticker_t=1.0,
         vo="¿Qué día arranca el fin de semana de asaltos?"),
    dict(type="trivia", q=["¿CUÁNTOS ATAQUES", "TENÉS POR FIN DE SEMANA", "(SIN EL EXTRA)?"],
         options=["A) TRES", "B) CINCO", "C) SEIS"], answer=1,
         source="Supercell, blog oficial (2022)", dur=6.5, color=0,
         sticker=K + "barbaro_realista_espada.png", sticker_h=300, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Cuántos ataques tenés en todo el fin de semana, sin contar el extra?"),
    dict(type="trivia", q=["¿QUÉ TE DAN LOS", "EDIFICIOS QUE", "DESTRUÍS?"],
         options=["A) GEMAS", "B) ORO DE LA CAPITAL", "C) ELIXIR OSCURO"], answer=1,
         source="Supercell, blog oficial (2022)", dur=6.5, color=4,
         sticker=K + "duende_con_bolsa.png", sticker_h=300, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="Y en un asalto, ¿qué te dan los edificios que destruís?"),
    dict(type="outro", dur=3.0, color=3, vo="Hoy arrancan los asaltos. ¿Cuántas acertaste? ¡Seguime!"),
], title="Trivia: fin de semana de asaltos", bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/menu_eventos_1.jpg",
                                                       "capturas/aldea_nueva_interfaz.jpg", "capturas/guerra_desde_chat.jpg"])

if __name__ == "__main__":
    main(EP)
