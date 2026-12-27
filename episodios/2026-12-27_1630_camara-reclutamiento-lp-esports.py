"""Video CON CÁMARA, extra (27/12/2026 16:30): Diego arranca el proyecto LP Esports 2027 y busca 5 jugadores de Clash
para competitivo (libres, que quieran volver, sin equipo): contacto por privado. Grabado natural, sin guion.
Crudo: crudos/2026-12-27_reclutamiento-lp-esports.mp4 (IMG_4302). Pedido: texto fijo de Clash of Clans en pantalla que
no tape la cara (cara arriba/centro; el bloque fijo va en el pecho, y≈1290-1400). Voz natural (sin cambiar el tono)."""
import os, sys
os.environ.setdefault("WHISPER_MODEL", "/tmp/whisper_small")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from camara import CamEpisode, main
K = "capturas/kit_creador/"
EP = CamEpisode("crudos/2026-12-27_reclutamiento-lp-esports.mp4", title="Reclutamiento LP Esports", kicker="PROYECTO 2027",
    min_sil=0.35, pad=0.1, min_keep=0.3, fps=60, zoom_base=1.04, face_y=0.33, face_x=0.5, tag=False,
    voice_pitch=1.0, voice_light=True, sub_y=1560,
    fix={"mr.": "Mister", "esports,": "Esports,", "esports": "Esports", "contactenme": "contáctenme", "él": "ir",
         "2027,": "2027,"},
    transitions=[2.8, 14.8, 21.96, 27.44, 31.78])
FIX = 999
EP.events = [
    # bloque fijo (todo el video), en el pecho: no tapa la cara
    dict(t0=0.0, t1=FIX, kind="pill", text="CLASH OF CLANS · LP ESPORTS", color=(214, 140, 0), y=1320, size=56),
    dict(t0=0.0, t1=FIX, kind="pill", text="PROYECTO 2027 · BUSCO JUGADORES", color=(214, 48, 32), y=1412, size=46),
]
if __name__ == "__main__":
    main(EP)
