import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f)
E = c('2026-12-21_pantalla-extra.mp4'); B = c('2026-12-20_pantalla-super-bowl.mp4')
KIT = 'capturas/kit_creador/'; ej = dict(src=E, s0=37.2, speed=0.3, mode='full')
cfg = dict(
    audio=c('2026-12-21_voz-constructor-renuncio.mov'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[],
    words=[
        [(.15, 'Un'), (.3, 'día,'), (.5, 'el'), (.66, 'constructor'), (1.14, 'de'), (1.5, 'Clash'), (1.86, 'of'), (1.94, 'Clans'), (2.24, 'renunció…'), (3.15, 'sí,'), (3.62, 'y'), (3.7, 'se'), (3.8, 'fue'), (4.02, 'de'), (4.24, 'tu'), (4.38, 'aldea.')],
        [(5.0, 'Pasó'), (5.16, 'en'), (5.24, 'agosto'), (5.5, 'de'), (5.74, '2017,'), (6.6, 'para'), (6.92, 'el'), (7.12, 'quinto'), (7.4, 'aniversario'), (7.92, 'del'), (8.06, 'juego.')],
        [(8.62, 'Estaba'), (8.9, 'harto'), (9.24, 'de'), (9.42, 'que'), (9.58, 'le'), (9.7, 'destruyeran'), (10.38, 'todo'), (10.68, 'lo'), (10.86, 'que'), (11.02, 'construía,')],
        [(11.84, 'armó'), (12.08, 'las'), (12.24, 'valijas'), (12.72, 'y'), (12.92, 'se'), (13.04, 'fue.')],
        [(13.55, 'En'), (13.64, 'las'), (13.74, 'cabañas'), (14.04, 'quedó'), (14.24, 'un'), (14.34, 'cartel'), (14.6, 'de'), (14.92, '“se'), (15.18, 'vende”.')],
        [(16.05, '¿Y'), (16.14, 'quién'), (16.28, 'construía?')],
        [(17.02, 'Primero'), (17.26, 'los'), (17.38, 'bárbaros,')],
        [(18.0, 'después'), (18.3, 'gigantes,'), (19.2, 'brujas'), (19.6, 'y'), (19.86, 'magos.')],
        [(20.68, 'Volvió'), (20.98, 'recién'), (21.34, 'el'), (21.52, '31'), (22.1, 'de'), (22.32, 'agosto.')],
        [(23.0, '¿Vos'), (23.2, 'ya'), (23.34, 'jugabas?')],
        [(24.05, 'Contame…'), (24.7, 'porque'), (24.94, 'un'), (25.12, 'día'), (25.32, 'el'), (25.64, 'constructor'), (26.12, 'de'), (26.42, 'Clash'), (26.95, 'renunció.')],
    ],
    keywords=['constructor', 'renunció', 'fue', 'aldea', 'agosto', '2017', 'quinto', 'aniversario', 'harto', 'destruyeran', 'valijas', 'cabañas',
              'vende', 'quién', 'bárbaros', 'gigantes', 'brujas', 'magos', 'volvió', '31', 'jugabas', 'clash', 'clans'],
    shots=[
        dict(t0=0, t1=2.2, src=E, s0=4.0, mode='full', a=(800, 250, 420), b=(815, 285, 300)),
        dict(t0=2.2, t1=('s', 1, 0), src=E, s0=9.4, speed=0.9, mode='full', a=(640, 296, 480), b=(640, 296, 592)),
        dict(t0=('s', 1, 0), t1=('s', 2, 0), src=os.path.join(R, KIT + 'arte_aniversario_fiesta.jpg'), mode='full', a=(0.2, .5, 1), b=(0.75, .5, .9), blur=[(634, 412, 668, 440)]),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=B, s0=13.6, mode='full', a=(800, 200, 460), b=(690, 190, 340)),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=B, s0=17.3, speed=1.2, mode='full', a=(690, 220, 400), b=(660, 250, 560)),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=E, s0=4.2, speed=0.9, mode='full', a=(520, 380, 420), b=(490, 440, 300)),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=E, s0=3.8, mode='full', a=(700, 200, 400), b=(680, 160, 300)),
        dict(ej, t0=('s', 6, 0), t1=('s', 7, 0), a=(620, 205, 300), b=(615, 205, 220)),
        dict(ej, t0=('s', 7, 0), t1=('s', 7, .43), a=(870, 205, 300), b=(875, 205, 220)),
        dict(ej, t0=('s', 7, .43), t1=('s', 7, .67), a=(787, 205, 250), b=(787, 205, 210)),
        dict(ej, t0=('s', 7, .67), t1=('s', 8, 0), a=(700, 205, 250), b=(700, 205, 210)),
        dict(t0=('s', 8, 0), t1=('s', 9, 0), src=E, s0=5.0, mode='full', a=(790, 270, 320), b=(770, 310, 260)),
        dict(t0=('s', 9, 0), t1=('s', 10, .15), src=E, s0=41.2, mode='full', a=(640, 296, 592), b=(640, 296, 460)),
        dict(t0=('s', 10, .15), t1=99, src=E, s0=5.4, speed=1, mode='full', a=(785, 300, 290), b=(760, 290, 480)),
    ],
    stickers=[
        dict(t0=2.3, t1=('s', 1, 0), path=KIT + 'estatua_constructor_martillo.png', h=760, y=900, x=540),
        dict(t0=('s', 3, .1), t1=('s', 4, 0), path=KIT + 'cofre_madera_hierro.png', h=420, y=880, x=540),
    ],
    pills=[
        dict(t0=5.3, t1=6.9, text='AGOSTO DE 2017', color=(225, 50, 40), y=330, size=80),
        dict(t0=7.0, t1=('s', 2, 0), text='5.º ANIVERSARIO', color=(150, 60, 200), y=330, size=80),
        dict(t0=14.9, t1=('s', 5, 0), text='SE VENDE', color=(225, 50, 40), y=520, size=130),
        dict(t0=('s', 6, .3), t1=('s', 7, 0), text='1.º BÁRBAROS', color=(220, 150, 20), y=330, size=80),
        dict(t0=18.3, t1=('s', 7, .43), text='2.º GIGANTES', color=(220, 110, 20), y=330, size=80),
        dict(t0=('s', 7, .44), t1=('s', 7, .67), text='3.º BRUJAS', color=(150, 60, 200), y=330, size=80),
        dict(t0=('s', 7, .68), t1=('s', 8, 0), text='4.º MAGOS', color=(40, 110, 220), y=330, size=80),
        dict(t0=21.4, t1=('s', 9, 0), text='VOLVIÓ EL 31 DE AGOSTO', color=(40, 150, 60), y=330),
    ],
)
_im = V.cv2.imread(cfg['shots'][2]['src']); _h, _w = _im.shape[:2]
for _k in 'ab': cfg['shots'][2][_k] = (cfg['shots'][2][_k][0] * _w, cfg['shots'][2][_k][1] * _h, cfg['shots'][2][_k][2] * _h)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_constructor')
