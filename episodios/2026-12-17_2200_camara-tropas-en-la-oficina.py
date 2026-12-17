"""Video con CÁMARA (Humor, 17/12/2026 22:00): si las tropas trabajaran en una oficina. Crudo: crudos/2026-12-17_video3.mp4
(original IMG_3994.mov, gran angular). Sin transcripción: carteles por tramo en el orden del guion (guiones/2026-12-17.md #3)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from camara import CamEpisode, main
from cam_auto import build_events, dynamize
K = "capturas/kit_creador/"
SRC = "/mnt/user-data/uploads/IMG_3994.mov" if os.path.exists("/mnt/user-data/uploads/IMG_3994.mov") else "crudos/2026-12-17_video3.mp4"
EP = CamEpisode(SRC, title="Tropas en la oficina (camara)", kicker="LAS TROPAS EN LA OFICINA",
    min_sil=0.2, pad=0.05, min_keep=0.25, sil_db=-33, script="", zoom_base=1.10, face_y=0.50, face_x=0.60, tag=True, voice_light=True, voice_pitch=0.96,
    img_eq="hqdn3d=3:3:8:8,eq=contrast=1.10:saturation=1.35:brightness=0.04:gamma=1.10")
dynamize(EP)
EP.events = build_events(EP.keep, "", None,
    [K + "barbaro_realista_espada.png", K + "jinete_elefante_mangual.png", K + "aldeana_pelirroja_sorprendida.png",
     K + "globo_calavera.png", K + "trol_con_totem.png", K + "oso_marron_azul.png"],
    [K + "humor_barbaro_rey_asustados.jpg", K + "humor_rey_espejo_manga.jpg", K + "arte_aniversario_fiesta.jpg"],
    [(0.18, "EL GÓLEM", (140, 60, 220)), (0.36, "EL MONTAPUERCOS", (214, 48, 32)), (0.55, "LA CURANDERA", (30, 170, 80)),
     (0.72, "EL ROMPEMUROS", (230, 160, 0)), (0.88, "¿QUÉ TROPA SERÍAS?", (30, 120, 230))],
    "LAS TROPAS EN LA OFICINA")
if __name__ == "__main__":
    main(EP)
