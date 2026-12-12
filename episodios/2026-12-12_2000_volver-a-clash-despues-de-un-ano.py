"""TikTok (humor, sábado 20:00): cuando volvés a Clash después de un año.
Datos usados como chiste (todos ya verificados en el historial):
- Nueva interfaz de la aldea (Supercell, blog oficial 08/10/2026; no se puede volver a la vieja) — #52.
- TH19 salió el 16/11/2026 (Supercell, notas oficiales "The Clash of Titans Update Is Rolling Out") — #41.
- Chau supercargas con el TH19 (mismas notas) — #41.
- Escuadrones nuevos con el TH19 (Sportsdunia / GamingonPhone 13-14/11/2026) — #35.
- Hacha invernal: primer equipamiento legendario del Rey (Supercell, blog 17/11 y 09/12/2026) — #49/#97.
No repite: #10 (fases de que te roben), #26 (vos también hiciste esto), #22 (plan vs realidad TH19). Tema nuevo: el que vuelve.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog y notas oficiales (oct.-dic. 2026)"
EP = Episode([
    dict(type="hook", kicker="DESPUÉS DE 1 AÑO SIN JUGAR", lines=[("VOLVÉS A", "w"), ("CLASH Y...", "y")],
         sizes=(160, 170), card=K + "humor_rey_espejo_manga.jpg", card_y=1420, dur=4.0, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=360, sticker_x=870, sticker_y=1740, sticker_t=1.0,
         vo="Cuando volvés a Clash después de un año sin jugar..."),
    dict(type="alert", lines=[("¿DÓNDE ESTÁ", "w"), ("MI LABORATORIO?", "y")], sizes=(120, 110),
         sub="NADA ESTÁ DONDE LO DEJASTE", source=SRC, dur=4.0, color=0,
         bg="capturas/aldea_nueva_interfaz.jpg", sticker=K + "boton_batalla_oficial.png", sticker_h=220, sticker_x=540, sticker_y=1450, sticker_t=1.2,
         vo="Abrís el juego y no encontrás nada. Interfaz nueva, todo cambiado de lugar."),
    dict(type="list", title="LO QUE TE PERDISTE", icon="star", step=0.7,
         items=["SALIÓ EL TH19", "ESCUADRONES NUEVOS", "CHAU SUPERCARGAS", "REY CON HACHA LEGENDARIA"],
         source=SRC, dur=5.0, color=5,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=300, sticker_x=880, sticker_y=1560, sticker_t=2.6,
         vo="Salió el Ayuntamiento diecinueve, hay escuadrones, se fueron las supercargas y el Rey tiene un hacha legendaria."),
    dict(type="versus", title="TU CLAN", left=("HACE 1 AÑO", "50"), right=("HOY", "3"),
         dur=4.0, color=4, card=K + "humor_barbaro_cine_palomitas.jpg", card_y=1500,
         vo="Tu clan hace un año: cincuenta miembros. Tu clan hoy: vos y dos inactivos."),
    dict(type="question", q=["¿CUÁNTO TIEMPO", "DEJASTE CLASH?"], options=["NUNCA LO DEJÉ", "UNOS MESES", "AÑOS, VOLVÍ HOY"],
         dur=4.5, color=1,
         vo="¿Y vos? ¿Cuánto tiempo dejaste Clash alguna vez? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="Volver a Clash después de un año",
   bg_pool=["capturas/aldea_nueva_interfaz.jpg", K + "arte_aniversario_fiesta.jpg",
            "capturas/lista_mejoras.jpg", K + "arte_aniversario_paisaje.jpg"])

if __name__ == "__main__":
    main(EP)
