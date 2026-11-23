"""TikTok (trivia, lunes 13:00): 3 preguntas sobre tropas y a qué atacan.
Datos (consultados el 23/11/2026):
- Pocket Gamer, guía del Duende (19/06/2014): "Favorite Target: Resources (Damage x2)".
- Pocket Gamer, guía del Globo (24/06/2014): "Favorite Target: Defenses".
- Clash of Clans Wiki, "Minion": "the first Dark Elixir Troop unlocked in the game, and is automatically unlocked once
  the Dark Barracks has finished being built" (agregado el 12/03/2013).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="TRIVIA DE TROPAS", lines=[("SOLO EL 1%", "y"), ("ACIERTA", "w"), ("LAS TRES", "w")],
         sizes=(160, 130, 140), card=K + "arte_aniversario_fiesta.jpg", card_y=1420, dur=3.5, color=0,
         sticker=K + "duende_con_bolsa.png", sticker_h=300, sticker_x=880, sticker_y=1700, sticker_t=1.0,
         vo="Trivia de tropas. Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿A QUÉ ATACA", "PRIMERO EL", "DUENDE?"],
         options=["A) A LAS DEFENSAS", "B) A LOS RECURSOS", "C) A LOS MUROS"], answer=1,
         source="Pocket Gamer, guía del Duende", dur=6.5, color=4,
         sticker=K + "duende_con_bolsa.png", sticker_h=280, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿A qué ataca primero el Duende?"),
    dict(type="trivia", q=["¿Y A QUÉ VA", "PRIMERO EL", "GLOBO?"],
         options=["A) A LAS DEFENSAS", "B) AL AYUNTAMIENTO", "C) A LO MÁS CERCA"], answer=0,
         source="Pocket Gamer, guía del Globo", dur=6.5, color=1,
         sticker=K + "globo_calavera.png", sticker_h=300, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Y a qué va primero el Globo?"),
    dict(type="trivia", q=["¿CUÁL ES LA PRIMERA", "TROPA DEL", "CUARTEL OSCURO?"],
         options=["A) MONTAPUERCOS", "B) VALQUIRIA", "C) ESBIRRO"], answer=2,
         source="Clash of Clans Wiki", dur=6.5, color=2,
         sticker=K + "cofre_calavera_morado.png", sticker_h=260, sticker_x=880, sticker_y=1720, sticker_t=1.0,
         vo="¿Cuál es la primera tropa que te da el cuartel oscuro?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? ¡Seguime para más de Clash!"),
], title="Trivia: a qué atacan las tropas", bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg",
                                                     K + "arte_coliseo_en_las_nubes.jpg", "capturas/base_guerra_th17_armada.jpg"])

if __name__ == "__main__":
    main(EP)
