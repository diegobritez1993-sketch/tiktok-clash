import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f)
A = c('2026-12-21_pantalla-todo.mp4'); E = c('2026-12-21_pantalla-extra.mp4'); N = c('2026-12-20_pantalla-1-enero.mp4')
kit = lambda f: os.path.join(R, 'capturas/kit_creador', f)
cfg = dict(
    audio=c('2026-12-21_voz-cena-navidad.mov'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.55, sub_y=1440, script=[],
    words=[
        [(.15, 'Si'), (.3, 'tu'), (.4, 'clan'), (.54, 'fuera'), (.78, 'una'), (1.12, 'familia'), (1.46, 'en'), (1.72, 'la'), (1.82, 'cena'), (2.02, 'de'), (2.18, 'Navidad…')],
        [(2.88, 'El'), (2.98, 'líder'), (3.44, 'es'), (3.7, 'el'), (3.84, 'abuelo:')],
        [(4.36, 'organiza'), (4.78, 'todo'), (4.96, 'y'), (5.2, 'nadie'), (5.5, 'le'), (5.74, 'hace'), (5.96, 'caso.')],
        [(6.65, 'El'), (6.78, 'colíder'), (7.46, 'es'), (7.62, 'el'), (7.74, 'tío'), (7.98, 'que'), (8.14, 'opina'), (8.4, 'de'), (8.54, 'todo,')],
        [(8.74, 'pero'), (9.0, 'no'), (9.16, 'ayuda'), (9.4, 'a'), (9.62, 'poner'), (9.86, 'la'), (10.06, 'mesa'), (10.32, 'ni'), (10.46, 'nada.')],
        [(11.06, 'El'), (11.18, 'que'), (11.34, 'nunca'), (11.52, 'ataca'), (11.92, 'en'), (12.06, 'guerra'), (12.32, 'es'), (12.6, 'el'), (12.74, 'primo')],
        [(12.94, 'que'), (13.12, 'llega'), (13.36, 'cuando'), (13.66, 'ya'), (13.9, 'se'), (14.02, 'comió.')],
        [(14.6, 'El'), (14.7, 'que'), (14.82, 'pide'), (15.0, 'tropas'), (15.32, 'todo'), (15.52, 'el'), (15.7, 'día')],
        [(15.88, 'es'), (16.04, 'el'), (16.12, 'que'), (16.22, 'se'), (16.34, 'lleva'), (16.52, 'comida'), (16.78, 'para'), (16.96, 'la'), (17.1, 'casa.')],
        [(17.72, 'Y'), (17.79, 'el'), (17.87, 'nuevo'), (17.99, 'del'), (18.1, 'clan'), (18.45, 'es'), (18.95, 'el'), (19.3, 'novio'), (19.54, 'de'), (19.64, 'tu'), (19.74, 'prima:')],
        [(20.22, 'nadie'), (20.46, 'sabe'), (20.72, 'quién'), (21.05, 'lo'), (21.3, 'invitó.')],
        [(22.14, '¿Vos'), (22.27, 'quién'), (22.38, 'sos?'), (22.82, 'Contame.')],
    ],
    keywords=['clan', 'familia', 'navidad', 'líder', 'abuelo', 'nadie', 'caso', 'colíder', 'tío', 'opina', 'mesa', 'nunca', 'ataca', 'primo',
              'comió', 'tropas', 'comida', 'casa', 'nuevo', 'novio', 'prima', 'invitó', 'quién', 'contame'],
    shots=[
        dict(t0=0, t1=1.42, src=E, s0=44.85, speed=0, mode='card', z0=1.5, z1=1.7, focus=(.4, .5), blur=[(430, 505, 640, 592)]),
        dict(t0=1.42, t1=('s', 1, 0), src=N, s0=15.9, speed=0.9, mode='full', a=(690, 230, 380), b=(680, 250, 480)),
        dict(t0=('s', 1, 0), t1=('s', 2, 0), src=E, s0=53, speed=0.5, mode='card', z0=1.9, z1=2.3, focus=(.27, .5), focus_y=.76, cy=860, blur=[(415, 120, 640, 412), (415, 490, 640, 592)]),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=A, s0=18.3, speed=0, mode='card', z0=1.6, z1=2.0, focus=(.36, .5), focus_y=.6, cy=860, blur=[(430, 525, 660, 592)]),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=E, s0=46.3, speed=0, mode='card', z0=1.9, z1=2.3, focus=(.27, .5), focus_y=.54, cy=860, blur=[(415, 120, 640, 292), (415, 355, 640, 592)]),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=kit('humor_barbaro_duerme_con_trofeo.jpg'), mode='card', z0=1.0, z1=1.15),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=A, s0=28.4, speed=0, mode='card', z0=2.4, z1=2.9, focus=(.5, .5), focus_y=.78, cy=900,
             blur=[(580, 378, 700, 402), (700, 165, 845, 218), (370, 345, 475, 398), (600, 462, 745, 500), (628, 496, 714, 530), (300, 60, 475, 135)]),
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=kit('humor_barbaro_cine_palomitas.jpg'), mode='card', z0=1.0, z1=1.15),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), src=A, s0=33.5, speed=0, mode='card', z0=1.8, z1=2.1, focus=(.5, .5)),
        dict(t0=('s', 8, 0), t1=('s', 9, 0), src=A, s0=38.4, speed=1, mode='full', a=(243, 296, 592), b=(243, 250, 470), blur=[(85, 40, 400, 125)]),
        dict(t0=('s', 9, 0), t1=('s', 9, .5), src=A, s0=32.0, speed=0, mode='full', a=(243, 296, 592), b=(243, 270, 560), blur=[(90, 122, 330, 150), (100, 176, 215, 202), (100, 312, 225, 358)]),
        dict(t0=('s', 9, .5), t1=('s', 10, 0), src=E, s0=53, speed=0.5, mode='card', z0=2.4, z1=2.9, focus=(.24, .5), focus_y=.88, cy=900, blur=[(415, 120, 640, 495), (415, 503, 640, 524)]),
        dict(t0=('s', 10, 0), t1=('s', 11, 0), src=kit('humor_barbaro_rey_asustados.jpg'), mode='card', z0=1.35, z1=1.6),
        dict(t0=('s', 11, 0), t1=99, src=N, s0=26.0, mode='full', a=(640, 296, 440), b=(640, 296, 592)),
    ],
    stickers=[],
    pills=[
        dict(t0=3.7, t1=('s', 3, 0), text='LÍDER = EL ABUELO', color=(220, 150, 20), y=330, size=74),
        dict(t0=7.6, t1=('s', 5, 0), text='COLÍDER = EL TÍO', color=(40, 110, 220), y=330, size=74),
        dict(t0=11.6, t1=12.55, text='2 ATAQUES SIN USAR', color=(225, 50, 40), y=330, size=74),
        dict(t0=12.6, t1=('s', 7, 0), text='EL QUE NO ATACA = EL PRIMO', color=(225, 50, 40), y=330),
        dict(t0=15.9, t1=('s', 9, 0), text='PIDE TROPAS = SE LLEVA COMIDA', color=(40, 150, 60), y=330, size=58),
        dict(t0=18.95, t1=('s', 11, 0), text='EL NUEVO = EL NOVIO DE TU PRIMA', color=(150, 60, 200), y=330, size=56),
        dict(t0=22.14, t1=99, text='¿VOS QUIÉN SOS?', color=(225, 50, 40), y=330, size=84),
    ],
)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_cena')
