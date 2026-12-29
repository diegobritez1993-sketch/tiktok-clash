"""Video CON CÁMARA, extra (29/12/2026 20:30): Diego presenta su equipo competitivo Nova Stars Esports (de cara al 2027)
y avisa que hoy juegan el Trio Cups (triangular 5vs5, 22:00 PY, organizado por LordJoshe y Bukanas90, en vivo en sus canales).
Crudo: crudos/2026-12-29_novastar-trio-cups.mp4 (IMG_4347). Pedido: dinámico, tono Clash, voz tal cual (sin corregir).
B-roll con el material de Diego (capturas/novastar/): logo y roster al presentar el equipo, flyer del torneo al anunciarlo."""
import os, sys
os.environ.setdefault("WHISPER_MODEL", "/tmp/whisper_small")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from camara import CamEpisode, main
N = "capturas/novastar/"
EP = CamEpisode("crudos/2026-12-29_novastar-trio-cups.mp4", title="Nova Stars Esports + Trio Cups", kicker="NOVA STARS ESPORTS",
    min_sil=0.35, pad=0.1, min_keep=0.3, fps=60, zoom_base=1.04, face_y=0.33, face_x=0.5, tag=False,
    voice_pitch=1.0, voice_light=True, sub_y=1560,
    fix={"novas": "Nova", "20": "2027", "-27": "", "cap": "Cup", "trio": "Trio", "hoshi": "Joshe", "bucanas,": "Bukanas,",
         "bucanas": "Bukanas"},
    transitions=[4.2, 7.3, 13.0, 20.6, 28.0, 34.4, 37.7])
EP.events = [
    dict(t0=0.3, t1=4.1, kind="pill", text="¡YA HAY EQUIPO!", color=(140, 60, 220), y=1330, size=70),
    # presenta al equipo: logo + roster
    dict(t0=4.2, t1=7.3, kind="plain", path=N + "broll_logo.jpg"),
    dict(t0=7.3, t1=10.0, kind="plain", path=N + "broll_roster.jpg"),
    dict(t0=7.5, t1=10.0, kind="pill", text="RUMBO AL 2027", color=(214, 140, 0), y=1400, size=64),
    dict(t0=10.1, t1=12.9, kind="pill", text="¡GRACIAS A TODOS!", color=(214, 48, 32), y=300, size=64),
    dict(t0=13.0, t1=17.2, kind="plain", path=N + "broll_roster.jpg", zoom=0.08),
    dict(t0=13.2, t1=17.2, kind="pill", text="PRÓXIMAMENTE: LOS 5 JUGADORES", color=(140, 60, 220), y=1400, size=54),
    # anuncia el torneo: flyer
    dict(t0=20.6, t1=28.0, kind="plain", path=N + "broll_flyer.jpg", zoom=0.06),
    dict(t0=28.0, t1=30.7, kind="pill", text="HOY 22:00 (PY) · EN VIVO", color=(214, 48, 32), y=300, size=60),
    dict(t0=28.2, t1=30.7, kind="pill", text="LORDJOSHE · BUKANAS90", color=(214, 140, 0), y=400, size=52),
    dict(t0=34.4, t1=37.6, kind="plain", path=N + "broll_logo.jpg", zoom=0.08),
    dict(t0=37.7, t1=99, kind="pill", text="¡SE VIENE CON TODO!", color=(214, 140, 0), y=300, size=70),
    dict(t0=38.0, t1=99, kind="pill", text="EQUIPO COMPETITIVO 2027", color=(140, 60, 220), y=410, size=52),
]
if __name__ == "__main__":
    main(EP)
