"""Video con CÁMARA (Humor, 18/12/2026 22:00): cosas que hacés en Clash y no le contás a nadie.
Crudo: crudos/2026-12-18_video2.mp4 (IMG_4041, de noche en el auto: imagen muy oscura + ruido del aire acondicionado).
Diego contó solo la parte de mirar la aldea que vas a atacar y ver las repeticiones de cómo la atacaron (guion 3 de
guiones/2026-12-18.md, improvisado). Sin transcripción: carteles por tramo. Humor (sin datos)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from camara import CamEpisode, main
from cam_auto import build_events, dynamize
K = "capturas/kit_creador/"
NOCHE = "hqdn3d=6:5:12:12,curves=master='0/0.02 0.05/0.22 0.18/0.48 0.5/0.78 1/1',eq=saturation=1.35:contrast=1.04"
AUTO = ("highpass=f=90,lowpass=f=11000,afftdn=nr=24:nf=-40:tn=1,anlmdn=s=5:p=0.002:r=0.006,rubberband=pitch={pitch}:formant=shifted,"
        "lowshelf=f=160:g=3,equalizer=f=3000:t=o:w=1.5:g=2,acompressor=threshold=-22dB:ratio=3.5:attack=6:release=120:makeup=3,"
        "loudnorm=I=-15:TP=-1.5:LRA=8")
EP = CamEpisode("crudos/2026-12-18_video2.mp4", title="Cosas que no contas (camara)", kicker="LO QUE NO LE CONTÁS A NADIE",
    min_sil=0.28, pad=0.09, min_keep=0.25, sil_db=-32, detect=True, script="", fps=60,
    zoom_base=1.08, face_y=0.47, face_x=0.47, tag=True, voice_pitch=0.95, img_eq=NOCHE, voice_af=AUTO)
dynamize(EP)
EP.events = build_events(EP.keep, "", None,
    [K + "barbaro_realista_espada.png", K + "aldeana_pelirroja_sorprendida.png", K + "duende_con_bolsa.png",
     K + "elefante_enojado.png", K + "estatua_rey_barbaro.png"],
    [K + "humor_barbaro_cine_palomitas.jpg", "capturas/base_guerra_th18_armada.jpg", K + "humor_rey_espejo_manga.jpg"],
    [], "COMENTÁ ABAJO")
EP.events += [
    dict(t0=3.0, t1=6.8, kind="pill", text="COSAS QUE HACÉS EN CLASH", color=(214, 48, 32), y=300, size=60),
    dict(t0=7.02, t1=10.27, kind="pill", text="...Y NO LE CONTÁS A NADIE", color=(140, 60, 220), y=300, size=60),
    dict(t0=10.9, t1=15.57, kind="pill", text="ESPIAR LA ALDEA DEL RIVAL", color=(30, 120, 230), y=300, size=60),
    dict(t0=10.95, t1=15.57, kind="card", path="capturas/base_guerra_th18_armada.jpg", x=850, y=1620, w=380, rot=4),
    dict(t0=15.7, t1=19.5, kind="pill", text="ANTES DE ATACAR...", color=(230, 160, 0), y=300, size=64),
    dict(t0=19.5, t1=23.0, kind="pill", text="VER LAS REPETICIONES", color=(30, 170, 80), y=300, size=62),
    dict(t0=23.62, t1=29.72, kind="pill", text="¿CÓMO LA ATACARON LOS DEMÁS?", color=(214, 48, 32), y=300, size=54),
    dict(t0=29.98, t1=33.14, kind="pill", text="¿VOS TAMBIÉN LO HACÉS?", color=(140, 60, 220), y=300, size=60),
]
if __name__ == "__main__":
    main(EP)
