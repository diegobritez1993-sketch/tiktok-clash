"""Video con CÁMARA (¿Sabías que? / Supercell, 18/12/2026 21:00): Tencent compró el 84 % de Supercell.
Crudo: crudos/2026-12-18_video1.mov (IMG_4040, de noche en el auto: imagen muy oscura + ruido del aire acondicionado).
Diego leyó el resumen del guion 2 (guiones/2026-12-18.md): "Tencent compró el 84 % de Supercell en 2016 por unos
8.600 millones de dólares, y Supercell siguió en Helsinki". Sin transcripción: carteles en ese orden.
Fuente: TechCrunch 21/06/2016 (también Bloomberg y CNBC)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from camara import CamEpisode, main
K = "capturas/kit_creador/"
NOCHE = "hqdn3d=6:5:12:12,curves=master='0/0.02 0.06/0.20 0.2/0.46 0.5/0.76 1/1',eq=saturation=1.35:contrast=1.04"
AUTO = ("highpass=f=90,lowpass=f=11000,afftdn=nr=24:nf=-40:tn=1,anlmdn=s=5:p=0.002:r=0.006,rubberband=pitch={pitch}:formant=shifted,"
        "lowshelf=f=160:g=3,equalizer=f=3000:t=o:w=1.5:g=2,acompressor=threshold=-22dB:ratio=3.5:attack=6:release=120:makeup=3,"
        "loudnorm=I=-15:TP=-1.5:LRA=8")
EP = CamEpisode("crudos/2026-12-18_video1.mov", title="Tencent compro Supercell (camara)", kicker="¿SABÍAS QUE...?",
    start=0.45, min_sil=0.28, pad=0.09, min_keep=0.25, sil_db=-32, detect=True, script="", fps=60,
    zoom_base=1.08, face_y=0.46, face_x=0.52, tag=True, voice_pitch=0.95, img_eq=NOCHE, voice_af=AUTO,
    punch=[3.6, 6.2, 8.6], transitions=[5.03, 8.07], looks={1: "pop"},
    events=[
        dict(t0=2.70, t1=4.91, kind="pill", text="TENCENT COMPRÓ EL 84%", color=(214, 48, 32), y=300, size=66),
        dict(t0=2.75, t1=4.91, kind="sticker", path=K + "estatua_maestro_constructor.png", x=880, y=1560, h=330),
        dict(t0=5.05, t1=7.89, kind="pill", text="2016 · US$ 8.600 MILLONES", color=(30, 170, 80), y=300, size=62),
        dict(t0=5.10, t1=7.89, kind="sticker", path=K + "recurso_monedas_turquesa.png", x=190, y=1580, h=280),
        dict(t0=5.15, t1=7.89, kind="icon", icon="up", x=900, y=1560, size=170),
        dict(t0=2.70, t1=7.89, kind="pill", text="Fuente: TechCrunch, 21/06/2016", color=(30, 30, 30), y=1830, size=34),
        dict(t0=8.09, t1=9.35, kind="pill", text="SIGUE EN HELSINKI", color=(30, 120, 230), y=300, size=64),
        dict(t0=8.45, t1=9.35, kind="pill", text="¿TE LO IMAGINABAS?", color=(140, 60, 220), y=440, size=60),
        dict(t0=8.12, t1=9.35, kind="icon", icon="chat", x=880, y=1560, size=170),
    ],
)
if __name__ == "__main__":
    main(EP)
