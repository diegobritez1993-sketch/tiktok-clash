"""Video con CÁMARA (Humor, 17/12/2026 20:00): "Una más y me voy a dormir". Crudo: crudos/2026-12-17_video1.mp4
(original IMG_3989.mov, gran angular 0.5x). Sin transcripción disponible: sin subtítulos palabra por palabra;
carteles por tramo en el orden del guion (guiones/2026-12-17.md #1)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from camara import CamEpisode, main
from cam_auto import build_events, dynamize
K = "capturas/kit_creador/"
SRC = "/mnt/user-data/uploads/IMG_3989.mov" if os.path.exists("/mnt/user-data/uploads/IMG_3989.mov") else "crudos/2026-12-17_video1.mp4"
EP = CamEpisode(SRC, title="Una mas y me voy a dormir (camara)", kicker="UNA MÁS Y ME VOY A DORMIR",
    min_sil=0.2, pad=0.05, min_keep=0.25, sil_db=-33, script="", zoom_base=1.10, face_y=0.50, face_x=0.60, tag=True, voice_light=True, voice_pitch=0.96,
    img_eq="hqdn3d=3:3:8:8,eq=contrast=1.10:saturation=1.35:brightness=0.04:gamma=1.10")
dynamize(EP)
EP.events = build_events(EP.keep, "", None,
    [K + "estatua_rey_barbaro.png", K + "aldeana_pelirroja_sorprendida.png", K + "boton_escudo_dorado.png", K + "boton_batalla_oficial.png"],
    [K + "humor_barbaro_duerme_con_trofeo.jpg", K + "humor_barbaro_cine_palomitas.jpg"],
    [(0.08, "¡LAS 3 DE LA MAÑANA!", (140, 60, 220)), (0.22, "1 ESTRELLA...", (214, 48, 32)), (0.42, "2 ESTRELLAS", (230, 160, 0)),
     (0.58, "¿Y EL ESCUDO?", (30, 120, 230)), (0.70, "MIRANDO LA REPETICIÓN", (214, 48, 32)), (0.85, "¡3 ESTRELLAS!", (30, 170, 80))],
    "UNA MÁS Y ME VOY A DORMIR")
if __name__ == "__main__":
    main(EP)
