"""Video con CÁMARA (Tips, 17/12/2026 21:00): errores de novato que todos cometimos. Crudo: crudos/2026-12-17_video2.mp4
(original IMG_3993.mov, gran angular). Sin transcripción: carteles por tramo en el orden del guion (guiones/2026-12-17.md #2)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from camara import CamEpisode, main
from cam_auto import build_events, dynamize
K = "capturas/kit_creador/"
SRC = "/mnt/user-data/uploads/IMG_3993.mov" if os.path.exists("/mnt/user-data/uploads/IMG_3993.mov") else "crudos/2026-12-17_video2.mp4"
EP = CamEpisode(SRC, title="Errores de novato (camara)", kicker="ERRORES DE NOVATO",
    min_sil=0.2, pad=0.05, min_keep=0.25, sil_db=-33, script="", zoom_base=1.10, face_y=0.50, face_x=0.60, tag=True, voice_light=True, voice_pitch=0.96,
    img_eq="hqdn3d=3:3:8:8,eq=contrast=1.10:saturation=1.35:brightness=0.04:gamma=1.10")
dynamize(EP)
EP.events = build_events(EP.keep, "", None,
    [K + "icono_diamante.png", K + "banner_jugador_ayuntamiento.png", K + "estatua_constructor_martillo.png", K + "boton_clan.png",
     K + "duende_con_bolsa.png", K + "edificio_cabana_constructor_dorada.png"],
    ["capturas/lista_mejoras.jpg", "capturas/aldea_nueva_interfaz.jpg", "capturas/guerra_desde_chat.jpg"],
    [(0.12, "1 · NO GASTES GEMAS ASÍ", (30, 170, 80)), (0.34, "2 · AYUNTAMIENTO SIN MEJORAR", (214, 48, 32)),
     (0.55, "3 · LOS MUROS", (140, 60, 220)), (0.74, "4 · UNITE A UN CLAN", (30, 120, 230)), (0.90, "¿CUÁL COMETISTE?", (214, 48, 32))],
    "ERRORES DE NOVATO")
if __name__ == "__main__":
    main(EP)
