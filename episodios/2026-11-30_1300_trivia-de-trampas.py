"""TikTok (trivia, lunes 13:00): trampas de la aldea.
Datos (consultados el 30/11/2026):
- Clash of Clans Wiki "Traps": "Re-arming is free and occurs automatically once the player logs in."; "the Hidden Tesla
  is not listed here as it actually a hidden Defensive Building and does not need to be re-armed for re-use."
- Supercell, notas oficiales "Get Ready for Ranked! - Update" (06/10/2025): "Spring Trap now targets a singular Troop
  with the largest Housing Space in its radius" (lanza a las que entran en su capacidad; a las más grandes las empuja
  y les hace daño). Anunciado en el blog "Upcoming changes to Spring Trap" (22/08/2025).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="TRIVIA DE TRAMPAS", lines=[("SOLO EL 1%", "y"), ("ACIERTA", "w"), ("LAS TRES", "y")],
         sizes=(150, 140, 150), card="capturas/base_guerra_th18_armada.jpg", card_y=1420, dur=3.5, color=0,
         sticker=K + "maquina_taladro_calavera.png", sticker_h=330, sticker_x=870, sticker_y=1720, sticker_t=1.0,
         vo="Trivia de trampas. Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿QUÉ TENÉS QUE HACER", "PARA REARMAR", "TUS TRAMPAS?"],
         options=["A) PAGAR ORO", "B) NADA: SE REARMAN SOLAS", "C) USAR UN CONSTRUCTOR"], answer=1,
         source="Clash of Clans Wiki, \"Traps\"", dur=6.5, color=1,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=300, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Qué tenés que hacer para rearmar tus trampas?"),
    dict(type="trivia", q=["LA TESLA OCULTA,", "¿QUÉ ES", "EN REALIDAD?"],
         options=["A) UNA TRAMPA", "B) UNA DEFENSA", "C) UNA DECORACIÓN"], answer=1,
         source="Clash of Clans Wiki, \"Traps\"", dur=6.5, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=320, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="La Tesla oculta, ¿qué es en realidad?"),
    dict(type="trivia", q=["DESDE 2025, ¿A CUÁNTAS", "TROPAS AGARRA LA", "TRAMPA DE RESORTE?"],
         options=["A) A TODAS LAS CERCANAS", "B) A UNA SOLA", "C) A TRES"], answer=1,
         source="Supercell, notas oficiales (06/10/2025)", dur=6.5, color=4,
         sticker=K + "barbaro_realista_espada.png", sticker_h=300, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="Desde dos mil veinticinco, ¿a cuántas tropas agarra la Trampa de resorte?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de trampas", bg_pool=["capturas/base_guerra_th17_armada.jpg", "capturas/base_th18_antidos_2.jpg",
                                       K + "arte_aniversario_paisaje.jpg", "capturas/base_th18_antidos_3.jpg"])

if __name__ == "__main__":
    main(EP)
