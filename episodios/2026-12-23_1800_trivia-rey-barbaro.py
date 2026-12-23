"""TikTok + Short (trivia corta, miércoles 18:00): Rey bárbaro (hoy 23/12 arranca el desafío de héroes controlables, 23/12-1/1).
Datos (consultados el 23/12/2026):
- Desafío "Controllable Hunt" 23/12 al 1/1: cocbasedrop.com (calendario dic. 2026) y Supercell (ver historial #116).
- Primer héroe que desbloqueás = Rey bárbaro (TH7; Reina TH8, Príncipe TH9...): Sportskeeda, "Hero Hall in Clash of Clans".
- Rey bárbaro y Reina arquera llegaron JUNTOS (misma actualización, enero 2013, con el elixir oscuro): TouchArcade 10/01/2013.
- Su equipamiento de la marioneta invoca bárbaros furiosos: Supercell, blog oficial "Introducing Hero Equipment" (12/12/2023).
No repite: #37 preguntaba el AÑO de ambos y el recurso; acá se pregunta cuál llegó primero.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¡HOY MANEJÁS A TUS HÉROES!", lines=[("REY", "w"), ("BÁRBARO", "w"), ("SOLO EL 1% ACIERTA", "y")],
         sizes=(170, 170, 120), card=K + "humor_rey_espejo_manga.jpg", card_y=1430, dur=4.5, color=2,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=340, sticker_x=860, sticker_y=1740, sticker_t=1.0,
         vo="Hoy arranca el desafío donde manejás a tus héroes. Solo el uno por ciento acierta estas tres del Rey."),
    dict(type="trivia", q=["¿CUÁL ES EL", "PRIMER HÉROE QUE", "DESBLOQUEÁS?"],
         options=["A) REINA ARQUERA", "B) REY BÁRBARO", "C) GRAN CENTINELA"], answer=1,
         source="Sportskeeda, Hero Hall (Rey: Ayuntamiento 7)", dur=6.5, color=0,
         sticker=K + "barbaro_realista_espada.png", sticker_h=240, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="Primera: ¿cuál es el primer héroe que desbloqueás en la aldea?"),
    dict(type="trivia", q=["¿QUIÉN LLEGÓ", "PRIMERO AL", "JUEGO?"],
         options=["A) EL REY", "B) LA REINA", "C) LLEGARON JUNTOS"], answer=2,
         source="TouchArcade, 10/01/2013", dur=6.5, color=4,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=240, sticker_x=880, sticker_y=1770, sticker_t=1.0,
         vo="Segunda: ¿quién llegó primero al juego, el Rey o la Reina?"),
    dict(type="trivia", q=["¿QUÉ TROPAS", "PUEDE INVOCAR", "EL REY?"],
         options=["A) DUENDES", "B) ESQUELETOS", "C) BÁRBAROS"], answer=2,
         source="Supercell, Introducing Hero Equipment", dur=6.5, color=1,
         sticker=K + "skin_rey_esqueleto.png", sticker_h=250, sticker_x=870, sticker_y=1770, sticker_t=1.0,
         vo="Última: con su equipamiento, ¿qué tropas puede invocar el Rey en batalla?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia del Rey bárbaro",
   bg_pool=[K + "humor_barbaro_rey_asustados.jpg", "capturas/heroe_reina_stats.jpg",
            K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
