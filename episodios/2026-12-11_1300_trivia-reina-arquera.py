"""TikTok (trivia, viernes 13:00): la Reina arquera (hoy 11/12 sale su aspecto nuevo de la caza invernal).
Datos (consultados el 11/12/2026):
- Sportskeeda, "Hero Hall in Clash of Clans: Everything you need to know": desde la actualización del TH17
  (nov. 2024) la Reina arquera se desbloquea con el Ayuntamiento 8 (Consejo heroico nivel 2).
- clasher.us, ficha de la Reina arquera: objetivo preferido "None" (ataca lo más cercano); ataque a distancia,
  tierra y aire.
- Supercell, blog oficial de Clash Royale "Champions Update" (25/10/2021): la Reina arquera fue uno de los 3
  primeros campeones de Clash Royale.
- Aspecto de la Reina desde el 11/12 (Supercell, blog 01/12/2026; trophycoach.com, calendario diciembre 2026).
No repite: #12 (héroes), #37 (año de la Reina, elixir oscuro), #48 (Flecha congelada es de la Reina), #87 (Príncipe TH9).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="TRIVIA · HOY SALE SU ASPECTO", lines=[("SOLO EL 1%", "w"), ("CONOCE BIEN A", "y"), ("LA REINA", "y")],
         sizes=(140, 120, 160), card="capturas/heroe_reina_stats.jpg", card_y=1420, dur=4.0, color=2,
         sticker=K + "decoracion_fuente_reina_xl.png", sticker_h=320, sticker_x=870, sticker_y=1730, sticker_t=1.0,
         vo="Hoy sale el aspecto nuevo de la Reina arquera. ¿La conocés de verdad? Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["HOY, ¿DESDE QUÉ", "AYUNTAMIENTO TENÉS", "A LA REINA?"],
         options=["A) DESDE EL TH8", "B) DESDE EL TH9", "C) DESDE EL TH10"], answer=0,
         source="Sportskeeda, Consejo heroico (act. TH17, nov. 2024)", dur=6.5, color=1,
         sticker=K + "banner_jugador_ayuntamiento.png", sticker_h=220, sticker_x=880, sticker_y=1770, sticker_t=1.0,
         vo="Hoy en día, ¿desde qué ayuntamiento tenés a la Reina arquera?"),
    dict(type="trivia", q=["¿A QUÉ ATACA", "PRIMERO LA", "REINA ARQUERA?"],
         options=["A) A LAS DEFENSAS", "B) A LOS RECURSOS", "C) A LO MÁS CERCA"], answer=2,
         source="clasher.us, ficha de la Reina arquera", dur=6.5, color=4,
         sticker=K + "estatua_valquiria_espada.png", sticker_h=280, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Y a qué ataca primero la Reina?"),
    dict(type="trivia", q=["¿EN QUÉ OTRO JUEGO", "DE SUPERCELL", "APARECE LA REINA?"],
         options=["A) HAY DAY", "B) CLASH ROYALE", "C) BOOM BEACH"], answer=1,
         source="Supercell, blog de Clash Royale (25/10/2021)", dur=6.5, color=3,
         sticker=K + "carta_dorada_q.png", sticker_h=260, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="Última: ¿en qué otro juego de Supercell aparece la Reina arquera?"),
    dict(type="outro", dur=3.0, color=5, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de la Reina arquera",
   bg_pool=[K + "arte_coliseo_en_las_nubes.jpg", "capturas/heroe_reina_stats.jpg",
            K + "arte_aniversario_paisaje.jpg", K + "arte_batalla_esqueletos_bruja.jpg"])

if __name__ == "__main__":
    main(EP)
