"""TikTok (trivia, lunes 13:00): el Gran centinela (desde el 13/12 está su aspecto de la caza invernal).
Datos (consultados el 14/12/2026):
- MobileMatters, "Clash of Clans: Hero Guide To The Grand Warden":
  * Habilidad (Tomo eterno): "all friendly troops within the aura circle will be invincible to damage for a brief
    period of time" -> vuelve invulnerables a las tropas.
  * Se puede desplegar en modo aire o en modo tierra.
  * "follows troops (with the highest housing space or largest mass)" -> sigue a la tropa que más espacio ocupa.
- Aspecto del Gran centinela desde el 13/12 (Supercell, blog 01/12/2026; trophycoach.com, calendario dic. 2026).
No repite: #12 (con qué TH llegó: TH11), #80 (se mejora con elixir).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "MobileMatters, guía del Gran centinela"
EP = Episode([
    dict(type="hook", kicker="TRIVIA · YA ESTÁ SU ASPECTO", lines=[("¿CONOCÉS AL", "w"), ("GRAN", "y"), ("CENTINELA?", "y")],
         sizes=(130, 170, 150), card=K + "arte_aniversario_fiesta.jpg", card_y=1430, dur=4.0, color=5,
         sticker=K + "lanza_violeta_brillante.png", sticker_h=320, sticker_x=880, sticker_y=1740, sticker_t=1.0,
         vo="Ya salió el aspecto nuevo del Gran centinela. ¿Lo conocés de verdad? Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿QUÉ HACE LA", "HABILIDAD DEL", "GRAN CENTINELA?"],
         options=["A) TROPAS INVULNERABLES", "B) TROPAS INVISIBLES", "C) TROPAS MÁS RÁPIDAS"], answer=0,
         source=SRC, dur=6.5, color=2,
         sticker=K + "libro_atril_purpura.png", sticker_h=260, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="Primera: ¿qué hace la habilidad del Gran centinela?"),
    dict(type="trivia", q=["¿EN QUÉ MODO", "LO PODÉS", "SOLTAR?"],
         options=["A) SOLO TIERRA", "B) TIERRA O AIRE", "C) SOLO AIRE"], answer=1,
         source=SRC, dur=6.5, color=1,
         sticker=K + "dragon_gris_volando.png", sticker_h=280, sticker_x=880, sticker_y=1760, sticker_t=1.0,
         vo="Segunda: ¿en qué modo lo podés soltar en batalla?"),
    dict(type="trivia", q=["¿A QUÉ TROPA", "SIGUE EL GRAN", "CENTINELA?"],
         options=["A) A LA MÁS DÉBIL", "B) AL REY BÁRBARO", "C) A LA MÁS GRANDE"], answer=2,
         source="MobileMatters (sigue a la de más espacio)", dur=6.5, color=4,
         sticker=K + "elefante_enojado.png", sticker_h=280, sticker_x=880, sticker_y=1760, sticker_t=1.0,
         vo="Última: ¿a qué tropa sigue el Gran centinela?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia del Gran centinela",
   bg_pool=[K + "arte_coliseo_en_las_nubes.jpg", "capturas/aldea_nueva_interfaz.jpg",
            K + "arte_batalla_esqueletos_bruja.jpg", K + "arte_aniversario_paisaje.jpg"])

if __name__ == "__main__":
    main(EP)
