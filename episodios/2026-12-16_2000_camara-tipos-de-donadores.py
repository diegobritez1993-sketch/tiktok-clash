"""Video con CÁMARA de Diego (Humor, 16/12/2026 20:00): los tipos de donadores de tu clan.
Crudo: crudos/2026-12-16_video1_donadores.mp4 (cámara frontal, 720x1280). Humor (sin datos).
Termina con "En Clash of Clans!" para que el loop empalme con el inicio ("En cada clan hay...").
Tiempos de los eventos = segundos del CRUDO.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from camara import CamEpisode, main

K = "capturas/kit_creador/"
EP = CamEpisode(
    "crudos/2026-12-16_video1_donadores.mp4", title="Tipos de donadores (camara)", kicker="TIPOS DE DONADORES",
    start=0.70, end=47.55, cuts=[(32.0, 33.75)],
    fix={"sabes": "sabés", "super": "", "yeti": "Superyeti", "0": "0,1", "1": "", },
    fix_phrases={"vos que tipo": "vos qué tipo", "no se pedís": "no sé, pedís,"},
    punch=[12.70, 21.54, 40.54],
    events=[
        dict(t0=5.86, t1=9.0, kind="pill", text="1 · SOLO DONA BÁRBAROS", color=(214, 48, 32), y=300),
        dict(t0=5.90, t1=9.0, kind="sticker", path=K + "barbaro_realista_espada.png", x=900, y=1260, h=360),
        dict(t0=10.81, t1=13.62, kind="pill", text="2 · PIDE Y NUNCA DONA", color=(30, 120, 230), y=300),
        dict(t0=10.85, t1=13.62, kind="card", path="capturas/guerra_desde_chat.jpg", x=850, y=1060, w=340, rot=4),
        dict(t0=15.38, t1=19.40, kind="pill", text="3 · DONA EN 0,1 SEGUNDOS", color=(140, 60, 220), y=300),
        dict(t0=15.45, t1=19.40, kind="icon", icon="clock", x=900, y=1240, size=200),
        dict(t0=19.42, t1=22.10, kind="big", lines=[("¿PERSONA", "w"), ("O BOT?", "y")], y=1000, sizes=(120, 150)),
        dict(t0=23.20, t1=26.05, kind="pill", text="4 · DONA LO QUE QUIERE", color=(30, 170, 80), y=300),
        dict(t0=23.25, t1=26.05, kind="sticker", path=K + "elefante_enojado.png", x=900, y=1260, h=340),
        dict(t0=28.78, t1=31.98, kind="full", path=K + "arte_coliseo_en_las_nubes.jpg", ci=1),
        dict(t0=28.80, t1=31.98, kind="big", lines=[("PEDISTE", "w"), ("1 SUPERYETI", "y")], y=420, sizes=(120, 140)),
        dict(t0=28.90, t1=31.98, kind="sticker", path=K + "yeti_azul_con_canasta.png", x=540, y=1050, h=520),
        dict(t0=33.75, t1=37.30, kind="card", path=K + "humor_barbaro_cine_palomitas.jpg", y=1080, w=640, rot=-3),
        dict(t0=35.95, t1=37.30, kind="pill", text="¿Y ESTOS BARBARITOS?", color=(214, 48, 32), y=300),
        dict(t0=38.65, t1=41.25, kind="full", path="capturas/guerra_desde_chat.jpg", ci=0),
        dict(t0=38.68, t1=41.25, kind="big", lines=[("ANTES:", "w"), ("NO DONABAS", "y"), ("= EXPULSADO", "r")], y=420,
             sizes=(110, 130, 130)),
        dict(t0=38.80, t1=41.25, kind="sticker", path=K + "boton_clan.png", x=540, y=1100, h=240),
        dict(t0=41.80, t1=44.80, kind="icon", icon="chat", x=540, y=290, size=190),
        dict(t0=42.00, t1=44.80, kind="pill", text="¡COMENTÁ CUÁL SOS!", color=(30, 170, 80), y=470),
        dict(t0=46.30, t1=47.55, kind="pill", text="CLASH OF CLANS", color=(214, 140, 0), y=330, size=100),
    ],
)

if __name__ == "__main__":
    main(EP)
