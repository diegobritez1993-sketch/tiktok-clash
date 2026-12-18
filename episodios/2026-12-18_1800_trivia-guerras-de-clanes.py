"""TikTok + Short (trivia corta, viernes 18:00): guerras de clanes.
Datos (consultados el 18/12/2026):
- Supercell, blog oficial "Clan Wars Explained Part 2: Battle Day": "Every player gets two attacks";
  "you've got 24 hours for battle!" -> 2 ataques en guerra normal; el día de batalla dura 24 horas.
- Supercell, blog oficial "Clan War Leagues are coming!" (2018): "each Clanmate gets only ONE attack in each
  Battle day, instead of the two attacks in regular Clan Wars" -> 1 ataque por día en la Liga de guerras.
No repite: #32 (clanes por grupo en la Liga de guerras = 8; máximo 50 en un clan), ni otras trivias.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (Battle Day)"
EP = Episode([
    dict(type="hook", kicker="TRIVIA · SOLO EL 1% ACIERTA", lines=[("¿SABÉS TODO", "w"), ("DE LAS", "w"), ("GUERRAS?", "y")],
         sizes=(130, 130, 180), card="capturas/guerra_desde_chat.jpg", card_y=1430, dur=4.0, color=2,
         sticker=K + "barbaro_realista_espada.png", sticker_h=330, sticker_x=870, sticker_y=1740, sticker_t=1.0,
         vo="¿Jugás guerras todas las semanas? Solo el uno por ciento acierta estas tres preguntas."),
    dict(type="trivia", q=["¿CUÁNTOS ATAQUES", "TENÉS EN UNA", "GUERRA NORMAL?"],
         options=["A) UNO", "B) DOS", "C) TRES"], answer=1,
         source=SRC, dur=6.5, color=0,
         sticker=K + "boton_batalla_oficial.png", sticker_h=220, sticker_x=880, sticker_y=1760, sticker_t=1.0,
         vo="Primera: ¿cuántos ataques tenés en una guerra de clanes normal?"),
    dict(type="trivia", q=["¿Y EN LA LIGA", "DE GUERRAS,", "POR DÍA?"],
         options=["A) UNO", "B) DOS", "C) TRES"], answer=0,
         source="Supercell, blog oficial (Liga de guerras)", dur=6.5, color=1,
         sticker=K + "medalla_dorada_rombo.png", sticker_h=240, sticker_x=880, sticker_y=1760, sticker_t=1.0,
         vo="Segunda: ¿y en la Liga de guerras, cuántos ataques tenés por día?"),
    dict(type="trivia", q=["¿CUÁNTO DURA", "EL DÍA DE", "BATALLA?"],
         options=["A) 12 HORAS", "B) 24 HORAS", "C) 48 HORAS"], answer=1,
         source=SRC, dur=6.5, color=4,
         sticker=K + "boton_clan.png", sticker_h=220, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="Última: ¿cuánto dura el día de batalla de una guerra?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de guerras de clanes",
   bg_pool=["capturas/guerra_desde_chat.jpg", "capturas/base_guerra_th18_armada.jpg",
            K + "humor_barbaro_cine_palomitas.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
