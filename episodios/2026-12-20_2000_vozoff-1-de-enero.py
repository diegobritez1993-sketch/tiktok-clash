import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT
P = os.path.join(R, 'crudos/2026-12-20_pantalla-1-enero.mp4')
Q = os.path.join(R, 'crudos/2026-12-19_pantalla-semana-navidad.mp4')  # material de ayer: héroes con aspectos
cfg = dict(
    audio=os.path.join(R, 'crudos/2026-12-20_voz-1-enero.mov'),
    tempo=1.3, max_pause=0.3,
    script=[
        "El uno de enero, todo esto desaparece de Clash.",
        "El árbol de Clashvidad de este año: aparece solo hasta ese día.",
        "El paisaje de la caza invernal, con doce regalos que cambian la decoración de tu aldea con un toque.",
        "Los aspectos de héroe del mes, del Rey lobo al Centinela invernal.",
        "Y el Pase de oro con el Duque gruñón.",
        "¿Cuál te falta? Contame… porque el uno de enero, todo esto desaparece de Clash.",
    ],
    keywords=['uno', 'enero', 'desaparece', 'árbol', 'clashvidad', 'año', 'paisaje', 'caza', 'invernal', 'doce', 'regalos',
              'toque', 'aspectos', 'rey', 'lobo', 'centinela', 'pase', 'oro', 'duque', 'gruñón', 'falta'],
    shots=[
        dict(t0=0, t1=('s', 0, 0.55), src=P, s0=0.2, speed=0.7, mode='full', a=(640, 296, 592), b=(620, 300, 430)),
        dict(t0=('s', 0, 0.55), t1=('s', 1, 0), src=P, s0=11.5, speed=0.8, mode='full', a=(700, 280, 520), b=(760, 300, 380)),
        dict(t0=('s', 1, 0), t1=('s', 1, 0.5), src=P, s0=15.6, speed=0.9, mode='full', a=(620, 200, 400), b=(600, 175, 330)),
        dict(t0=('s', 1, 0.5), t1=('s', 2, 0), src=P, s0=17.4, speed=0.4, mode='full', a=(600, 175, 330), b=(585, 160, 270)),
        dict(t0=('s', 2, 0), t1=('s', 2, 0.5), src=P, s0=20.5, speed=0.7, mode='full', a=(300, 300, 560), b=(420, 300, 440)),
        dict(t0=('s', 2, 0.5), t1=('s', 3, 0), src=P, s0=24.5, speed=0.7, mode='card', z0=1.6, z1=1.9),
        dict(t0=('s', 3, 0), t1=('s', 3, 0.5), src=Q, s0=28.1, speed=0.4, mode='card', z0=1.5, z1=1.75, focus=(0.4, 0.5)),
        dict(t0=('s', 3, 0.5), t1=('s', 4, 0), src=Q, s0=29.1, speed=0.4, mode='card', z0=1.4, z1=1.7, focus=(0.35, 0.5)),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=P, s0=4.3, speed=0.6, mode='card', z0=1.35, z1=1.6, focus=(0.3, 0.5)),
        dict(t0=('s', 5, 0), t1=('s', 5, 0.45), src=P, s0=9.2, speed=0.5, mode='card', z0=1.3, z1=1.45, focus=(0.5, 0.5)),
        dict(t0=('s', 5, 0.45), t1=99, src=P, s0=27.0, speed=0.6, mode='full', a=(640, 296, 380), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=('s', 2, 0.1), t1=('s', 2, 0.5), path='capturas/kit_creador/cofre_rosa_hexagono.png', h=380, y=760, x=800),
        dict(t0=('s', 4, 0.15), t1=('s', 5, 0), path='capturas/kit_creador/dragon_gris_volando.png', h=360, y=1120, x=820),
    ],
    sub_y=1440,
    pills=[
        dict(t0=('s', 0, 0.6), t1=('s', 1, 0), text='1 DE ENERO', color=(225, 50, 40), y=480),
        dict(t0=('s', 1, 0.1), t1=('s', 2, 0), text='ÁRBOL 2026 · HASTA EL 1/1', color=(40, 150, 60), y=330),
        dict(t0=('s', 2, 0.5), t1=('s', 3, 0), text='12 REGALOS · 3/12 AL 1/1', color=(40, 110, 220), y=330),
        dict(t0=('s', 3, 0.05), t1=('s', 4, 0), text='ASPECTOS · HASTA EL 1/1', color=(150, 60, 200), y=330),
        dict(t0=('s', 4, 0.05), t1=('s', 5, 0), text='PASE DE ORO · HASTA EL 1/1', color=(220, 150, 20), y=330),
    ],
)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_1enero')
