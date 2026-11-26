"""TikTok (historia de Clash, jueves 13:00): el día que el Ayuntamiento empezó a defenderse solo.
Fuentes (consultadas el 26/11/2026):
- Supercell, blog oficial "Town Hall 12 patch notes" (11/06/2018): "Town Hall 12 itself is now a defensive structure
  capable of self-defending"; 5 niveles; en nivel 5 "the Town Hall itself turns into a massive bomb".
- Clash Ninja, "Identifying the Giga Tesla": "It becomes active either once 51% destruction has been reached or the Town
  Hall itself is damaged."
- Clash of Clans Wiki, "Giga Inferno (TH13)": llegó con la actualización del 9/12/2019, reemplazando a la Giga Tesla.
  Supercell, blog en español (TH14): "Giga torre infernal".
- Supercell, blog oficial "The Town Hall 17 update is here": "Merge your Town Hall and Eagle Artillery to create a
  devastating new Town Hall Weapon... This weapon is always active."
(No se nombra el arma del TH12 en español: nombre en el juego no verificado.)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="HISTORIA DE CLASH", lines=[("TU AYUNTAMIENTO", "w"), ("NO SIEMPRE", "w"), ("DISPARABA", "y")],
         sizes=(120, 140, 150), card="capturas/aldea_nueva_interfaz.jpg", card_y=1420, dur=3.5, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=340, sticker_x=870, sticker_y=1700, sticker_t=1.0,
         vo="¿Sabías que tu Ayuntamiento no siempre se defendía solo?"),
    dict(type="hook", kicker="TODO CAMBIÓ EL", lines=[("11 DE JUNIO", "y"), ("DE 2018", "w"), ("CON EL TH12", "w")],
         sizes=(140, 140, 120), source="Supercell, notas del Ayuntamiento 12 (11/06/2018)", dur=3.5, color=1,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=380, sticker_x=850, sticker_y=1500, sticker_t=1.0,
         vo="Todo cambió el once de junio de dos mil dieciocho, con el Ayuntamiento doce."),
    dict(type="list", title="¿CÓMO FUNCIONABA?", icon="check", step=0.7,
         items=["ARRANCABA ESCONDIDA", "SE ACTIVA CON EL 51%", "O SI DAÑAN EL AYUNTAMIENTO", "NIVEL 5: ¡EXPLOTA AL CAER!"],
         source="Clash Ninja; Supercell (notas del TH12)", dur=4.5, color=4,
         sticker=K + "defensa_tarta_dorada_chispas.png", sticker_h=320, sticker_x=870, sticker_y=1600, sticker_t=3.0,
         vo="El arma arrancaba escondida. Se activaba al cincuenta y uno por ciento, o si le pegabas al Ayuntamiento."),
    dict(type="versus", title="DE ELÉCTRICA A INFERNAL", left=("TH12 · 2018", "RAYO"), right=("TH13 · 2019", "FUEGO"),
         source="Clash of Clans Wiki (TH13, 09/12/2019)", dur=4.0, color=2,
         vo="Era eléctrica, y en dos mil diecinueve el TH trece la cambió por la Giga torre infernal."),
    dict(type="change", name="ARMA DEL AYUNTAMIENTO", label="DESDE EL TH17", before="ESCONDIDA", after="SIEMPRE ACTIVA",
         up=True, note="se fusiona con el Águila de artillería", source="Supercell, blog oficial del Ayuntamiento 17",
         dur=4.5, color=5,
         vo="Y desde el TH diecisiete se fusiona con el Águila de artillería y está siempre activa."),
    dict(type="question", q=["¿CUÁL FUE", "LA MEJOR?"], options=["TH12 ELÉCTRICA", "TH13 INFERNAL", "TH17 ARTILLERÍA"],
         dur=3.5, color=3, vo="¿Cuál fue la mejor arma? Comentá."),
    dict(type="outro", dur=2.5, color=0),
], title="El día que el Ayuntamiento empezó a disparar",
   bg_pool=["capturas/base_guerra_th18_armada.jpg", "capturas/aldea_nueva_interfaz.jpg",
            "capturas/base_guerra_th17_armada.jpg", "capturas/base_th18_antidos_1.jpg"])

if __name__ == "__main__":
    main(EP)
