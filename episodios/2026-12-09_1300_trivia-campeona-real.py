"""TikTok (trivia, miércoles 13:00): la Campeona real (hoy 9/12 sale su aspecto nuevo de la caza invernal).
Datos (consultados el 09/12/2026):
- Supercell, blog oficial "A Fourth Hero Comes to the Village" (06/12/2019): objetivo favorito: defensas;
  salta los muros ("hop over walls"); habilidad: lanza su escudo a las 4 defensas más cercanas, sin importar el alcance.
- MobileMatters, guía de la Campeona real: confirma defensas primero, salta muros, escudo a 4 defensas.
- Aspecto de la Campeona desde el 9/12 (trophycoach.com, calendario de diciembre 2026; Supercell, blog 01/12/2026).
No repite trivias anteriores (héroes #12 ya usó "con qué ayuntamiento llegó la Campeona": TH13).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (06/12/2019)"
EP = Episode([
    dict(type="hook", kicker="TRIVIA · HOY SALE SU ASPECTO", lines=[("SOLO EL 1%", "w"), ("CONOCE BIEN A", "y"), ("LA CAMPEONA", "y")],
         sizes=(140, 120, 140), card=K + "arte_batalla_esqueletos_bruja.jpg", card_y=1420, dur=4.0, color=0,
         sticker=K + "estatua_valquiria_espada.png", sticker_h=300, sticker_x=870, sticker_y=1720, sticker_t=1.0,
         vo="Hoy sale el aspecto nuevo de la Campeona real. ¿La conocés de verdad? Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿A QUÉ ATACA", "PRIMERO LA", "CAMPEONA REAL?"],
         options=["A) A LOS RECURSOS", "B) A LAS DEFENSAS", "C) A LO MÁS CERCA"], answer=1,
         source=SRC, dur=6.5, color=1,
         sticker=K + "defensa_tarta_dorada_chispas.png", sticker_h=260, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿A qué ataca primero la Campeona real?"),
    dict(type="trivia", q=["¿QUÉ HACE LA", "CAMPEONA CUANDO", "HAY UN MURO?"],
         options=["A) LO ROMPE", "B) LO RODEA", "C) LO SALTA"], answer=2,
         source=SRC, dur=6.5, color=3,
         sticker=K + "estatua_barbaro_estrella.png", sticker_h=280, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Y qué hace cuando se encuentra con un muro?"),
    dict(type="trivia", q=["SU HABILIDAD LANZA", "EL ESCUDO... ¿A CUÁNTAS", "DEFENSAS VA?"],
         options=["A) A 2", "B) A 4", "C) A 6"], answer=1,
         source=SRC, dur=6.5, color=2,
         sticker=K + "insignia_dorada_cuernos.png", sticker_h=260, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="Con su habilidad tira el escudo. ¿A cuántas defensas va?"),
    dict(type="outro", dur=3.0, color=5, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de la Campeona real",
   bg_pool=[K + "arte_coliseo_en_las_nubes.jpg", "capturas/heroe_reina_stats.jpg",
            K + "arte_aniversario_paisaje.jpg", "capturas/base_guerra_th18_armada.jpg"])

if __name__ == "__main__":
    main(EP)
