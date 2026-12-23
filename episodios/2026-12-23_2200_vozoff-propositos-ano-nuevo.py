from _comun_2312 import *

cfg = frac(dict(
    audio=c('2026-12-23_voz-propositos.mov'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[],
    words=[
        [(.05, 'Mis'), (.5, 'propósitos'), (1.08, 'de'), (1.22, 'Año'), (1.3, 'Nuevo'), (1.54, 'en'), (1.78, 'Clash'), (2.0, 'of'), (2.08, 'Clans:')],
        [(2.6, 'Uno:'), (3.18, 'este'), (3.26, 'año'), (3.46, 'sí'), (3.84, 'mejoro'), (4.18, 'los'), (4.28, 'muros.')],
        [(4.66, 'Dos:'), (5.38, 'no'), (5.42, 'gasto'), (5.78, 'ni'), (5.88, 'una'), (6.06, 'gema'), (6.22, 'en'), (6.48, 'acelerar.')],
        [(7.04, 'Tres:'), (7.76, 'ataco'), (8.0, 'en'), (8.34, 'todas'), (8.64, 'las'), (8.96, 'guerras,')],
        [(9.56, 'aunque'), (9.72, 'sea'), (10.04, 'a'), (10.38, 'las'), (10.46, '3'), (10.64, 'de'), (10.72, 'la'), (10.8, 'mañana.')],
        [(11.28, 'Cuatro:'), (11.92, 'no'), (11.98, 'compro'), (12.36, 'el'), (12.58, 'Pase'), (12.8, 'de'), (12.98, 'oro.')],
        [(13.42, 'Dos'), (13.6, 'de'), (13.68, 'enero:'), (13.86, 'los'), (14.16, 'muros'), (14.42, 'igual,')],
        [(14.98, 'las'), (15.1, 'gemas'), (15.38, 'gastadas…')],
        [(15.76, 'y'), (16.12, 'el'), (16.2, 'pase,'), (16.42, 'ya'), (16.8, 'comprado.')],
    ],
    keywords=['propósitos', 'año', 'nuevo', 'muros', 'gema', 'acelerar', 'guerras', '3', 'mañana', 'pase', 'oro', 'enero', 'igual', 'gemas',
              'gastadas', 'comprado', 'clash', 'clans'],
    shots=[
        dict(t0=0, t1=('s', 1, 0), src=EN, s0=0.3, mode='full', a=(560, 300, 560), b=(640, 280, 460)),
        dict(t0=('s', 1, 0), t1=('s', 2, 0), src=TIA, s0=2.72, speed=0.28, mode='full', a=(640, 330, 592), b=(640, 360, 430)),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=TIA, s0=1.2, speed=0.5, mode='full', a=(600, 360, 560), b=(640, 410, 360)),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=TODO, s0=20.8, speed=0.3, mode='card', z0=1.5, z1=1.7, focus=(0.5, 0.5), cy=800),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=ES, s0=26.0, speed=1.3, mode='full', a=(470, 190, 384), b=(470, 200, 300)),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=TIA, s0=10.6, speed=0.5, mode='card', z0=1.8, z1=2.0, focus=(0.5, 0.5), cy=760),
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=TIA, s0=2.72, speed=0.35, mode='full', a=(640, 400, 380), b=(640, 380, 500)),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), src=TIA, s0=1.2, mode='full', a=(1110, 130, 260), b=(1110, 125, 170)),
        dict(t0=('s', 8, 0), t1=99, src=art('humor_rey_espejo_manga.jpg'), mode='full', a=(0.4, .5, 1), b=(0.55, .5, .85)),
    ],
    stickers=[
        dict(t0=0.6, t1=('s', 1, 0), path=KIT + 'estatua_rey_barbaro.png', h=700, y=960, x=540),
        dict(t0=('s', 2, .1), t1=('s', 3, 0), path=KIT + 'gema_verde_hexagonal.png', h=340, y=930, x=540),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), path=KIT + 'gema_verde_hexagonal.png', h=300, y=930, x=540),
    ],
    pills=[
        dict(t0=1.0, t1=('s', 1, 0), text='AÑO NUEVO', color=(220, 150, 20), y=560, size=100),
        dict(t0=('s', 1, 0), t1=('s', 2, 0), text='1. MEJORAR MUROS', color=(40, 110, 220), y=330, size=80),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), text='2. CERO GEMAS', color=(40, 150, 60), y=330, size=80),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), text='3. TODAS LAS GUERRAS', color=(225, 50, 40), y=330, size=76),
        dict(t0=10.4, t1=('s', 5, 0), text='3:00 AM', color=(150, 60, 200), y=330, size=110),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), text='4. NO COMPRO EL PASE', color=(220, 150, 20), y=330, size=76),
        dict(t0=('s', 6, 0), t1=('s', 8, 0), text='2 DE ENERO', color=(225, 50, 40), y=330, size=110),
        dict(t0=16.4, t1=99, text='YA COMPRADO', color=(40, 150, 60), y=330, size=100),
    ],
))

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_propositos')
