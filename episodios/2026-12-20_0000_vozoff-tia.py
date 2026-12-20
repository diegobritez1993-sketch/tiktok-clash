import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT
P = os.path.join(R, 'crudos/2026-12-19_pantalla-tia.mp4')
A = os.path.join(R, 'crudos/2026-12-19_ataque-esports.mov')
cfg = dict(
    audio=os.path.join(R, 'crudos/2026-12-19_voz-tia.mp4'),
    tempo=1.3, max_pause=0.3,
    script=[
        "En Navidad siempre aparece la tía: “¿Y ese jueguito qué es?”",
        "“Es estrategia, tía. Tengo una aldea, un clan, guerras…”",
        "“¿Y para qué tanto?” “Para mejorar el ayuntamiento.” “¿Y después?” “…Otro ayuntamiento.”",
        "Tu primo de diez años: “Yo tengo más trofeos que vos.”",
        "Y a las doce, mientras todos brindan… vos atacando, porque se termina la guerra.",
        "¿A vos también te preguntan? Contame… porque en Navidad siempre aparece la tía: “¿Y ese jueguito qué es?”",
    ],
    keywords=['navidad', 'tía', 'jueguito', 'estrategia', 'aldea', 'clan', 'guerras', 'ayuntamiento', 'otro', 'primo',
              'trofeos', 'doce', 'brindan', 'atacando', 'guerra', 'preguntan'],
    shots=[
        dict(t0=0, t1=('s', 1, 0), src=P, s0=1.2, speed=0.45, mode='full', a=(640, 215, 420), b=(640, 220, 360)),
        dict(t0=('s', 1, 0), t1=('s', 1, 0.45), src=P, s0=2.6, speed=0.4, mode='full', a=(560, 215, 400), b=(700, 220, 340)),
        dict(t0=('s', 1, 0.45), t1=('s', 1, 0.72), src=P, s0=0.0, speed=0.5, mode='card', z0=1.5, z1=1.7, focus=(0.15, 0.5)),
        dict(t0=('s', 1, 0.72), t1=('s', 2, 0), src=A, s0=8, mode='full', a=(424, 192, 384), b=(470, 150, 300)),
        dict(t0=('s', 2, 0), t1=('s', 2, 0.5), src=P, s0=4.1, speed=0.5, mode='card', z0=1.35, z1=1.55),
        dict(t0=('s', 2, 0.5), t1=('s', 2, 0.74), src=P, s0=6.1, speed=0.6, mode='card', z0=1.35, z1=1.5, focus=(0.75, 0.5)),
        dict(t0=('s', 2, 0.74), t1=('s', 3, 0), src=P, s0=8, speed=0.6, mode='full', a=(640, 296, 440), b=(640, 296, 300)),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=P, s0=14.2, speed=0.55, mode='card', z0=1.5, z1=1.75, focus=(0.7, 0.5), cy=880),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=A, s0=24, mode='full', a=(470, 155, 300), b=(495, 125, 250)),
        dict(t0=('s', 5, 0), t1=99, src=P, s0=8.0, speed=0.25, mode='full', a=(640, 260, 380), b=(640, 260, 500)),
    ],
    stickers=[
        dict(t0=('s', 0, 0.45), t1=('s', 1, 0), path='capturas/kit_creador/humor_barbaro_rey_asustados.jpg', h=430, y=720, frame=True),
        dict(t0=('s', 3, 0.35), t1=('s', 4, 0), path='capturas/kit_creador/humor_barbaro_duerme_con_trofeo.jpg', h=380, y=300, frame=True),
    ],
    sub_y=1420,
    pills=[
        dict(t0=('s', 4, 0.05), t1=('s', 4, 0.55), text='00:00 · ¡FELIZ NAVIDAD!', color=(200, 40, 40), y=330),
    ],
)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_tia2')
