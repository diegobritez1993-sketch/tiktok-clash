"""TikTok (trivia, lunes 13:00): el Príncipe esbirro y la actualización del TH17 (hoy 7/12 sale su aspecto navideño).
Datos (consultados el 07/12/2026):
- Supercell, blog oficial en español "Llega la actualización del ayuntamiento de nivel 17" (25/11/2024):
  el "príncipe esbirro" se desbloquea con "ayuntamiento de nivel 9 o superior"; el "consejo heroico" reemplaza a los
  altares de los héroes; nuevo "hechizo de reanimación" que revive a un héroe caído.
- Aspecto navideño del Príncipe desde el 7/12 (Supercell, blog "The Winter Hunt Has Begun!" 01/12/2026; theclick.gg).
No repite trivias anteriores (héroes #12: Gran centinela TH11, Campeona TH13, 6 héroes).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial en español (25/11/2024)"
EP = Episode([
    dict(type="hook", kicker="TRIVIA · HOY SALE SU ASPECTO", lines=[("¿CUÁNTO SABÉS", "w"), ("DEL PRÍNCIPE", "y"), ("ESBIRRO?", "y")],
         sizes=(130, 150, 150), card="capturas/heroe_reina_stats.jpg", card_y=1420, dur=4.0, color=2,
         sticker=K + "insignia_dorada_cuernos.png", sticker_h=280, sticker_x=870, sticker_y=1720, sticker_t=1.0,
         vo="Hoy sale el aspecto navideño del Príncipe. ¿Cuánto sabés de él? Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿DESDE QUÉ", "AYUNTAMIENTO TENÉS", "AL PRÍNCIPE ESBIRRO?"],
         options=["A) TH7", "B) TH9", "C) TH12"], answer=1,
         source=SRC, dur=6.5, color=1,
         sticker=K + "banner_jugador_ayuntamiento.png", sticker_h=220, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Desde qué Ayuntamiento tenés al Príncipe esbirro?"),
    dict(type="trivia", q=["¿QUÉ REEMPLAZÓ", "A LOS ALTARES", "DE LOS HÉROES?"],
         options=["A) CONSEJO HEROICO", "B) TALLER DE HÉROES", "C) SALA DEL REY"], answer=0,
         source=SRC, dur=6.5, color=4,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=300, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Qué edificio reemplazó a los altares de los héroes?"),
    dict(type="trivia", q=["¿QUÉ HECHIZO", "REVIVE A UN", "HÉROE CAÍDO?"],
         options=["A) CURACIÓN", "B) FURIA", "C) REANIMACIÓN"], answer=2,
         source=SRC, dur=6.5, color=3,
         sticker=K + "hechizo_pocion_rosa_pulpo.png", sticker_h=280, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Qué hechizo revive a un héroe caído?"),
    dict(type="outro", dur=3.0, color=5, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia del Príncipe esbirro",
   bg_pool=["capturas/heroe_reina_stats.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            "capturas/aldea_nueva_interfaz.jpg", K + "arte_aniversario_paisaje.jpg"])

if __name__ == "__main__":
    main(EP)
