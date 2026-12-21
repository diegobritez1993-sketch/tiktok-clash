import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f)
A = c('2026-12-21_pantalla-todo.mp4'); E = c('2026-12-21_pantalla-extra.mp4'); T = c('2026-12-19_pantalla-tia.mp4')
KIT = 'capturas/kit_creador/'
cfg = dict(
    audio=c('2026-12-21_voz-objetos-magicos.mov'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.6, sub_y=1440, script=[],
    words=[  # tiempos de Whisper sobre la voz editada; texto = lo que dice Diego
        [(.15, 'Arrancan'), (.66, 'los'), (.9, 'Juegos'), (1.22, 'del'), (1.44, 'clan…'), (1.68, 'y'), (1.84, 'capaz'), (2.04, 'no'), (2.5, 'te'), (2.68, 'entra'), (2.92, 'el'), (3.04, 'premio.')],
        [(3.65, 'Porque'), (3.8, 'los'), (3.94, 'objetos'), (4.28, 'mágicos'), (4.9, 'tienen'), (5.18, 'tope:')],
        [(5.85, 'un'), (5.96, 'solo'), (6.1, 'libro'), (6.26, 'de'), (6.38, 'cada'), (6.52, 'tipo,')],
        [(6.8, 'y'), (6.96, 'cinco'), (7.28, 'pociones'), (7.62, 'de'), (7.8, 'cada'), (8.02, 'una.')],
        [(8.58, 'Si'), (8.68, 'ya'), (8.82, 'estás'), (9.0, 'lleno,')],
        [(9.6, 'ese'), (9.72, 'premio'), (10.1, 'no'), (10.32, 'lo'), (10.44, 'podés'), (10.66, 'sumar.')],
        [(11.45, 'Así'), (11.64, 'que'), (11.84, 'hoy'), (12.14, 'usá'), (12.38, 'el'), (12.56, 'libro'), (12.76, 'en'), (12.96, 'tu'), (13.06, 'mejora'), (13.36, 'más'), (13.48, 'larga')],
        [(13.76, 'y'), (13.9, 'activá'), (14.2, 'esas'), (14.32, 'pociones'), (14.68, 'que'), (14.96, 'juntan'), (15.32, 'polvo.')],
        [(16.2, '¿Y'), (16.27, 'si'), (16.35, 'no'), (16.43, 'te'), (16.54, 'sirven?')],
        [(17.12, 'Se'), (17.26, 'venden:'), (17.66, '50'), (17.95, 'gemitas'), (18.48, 'el'), (18.64, 'libro,'), (18.92, 'a'), (19.24, '10'), (19.44, 'la'), (19.6, 'poción.')],
        [(20.2, '¿Qué'), (20.3, 'tenés'), (20.44, 'guardado'), (20.7, 'hace'), (20.84, 'meses?')],
        [(21.27, 'Contame…'), (21.86, 'porque'), (22.02, 'mañana'), (22.28, 'arrancan'), (22.74, 'los'), (23.02, 'Juegos'), (23.38, 'del'), (23.58, 'clan.')],
    ],
    keywords=['juegos', 'clan', 'premio', 'objetos', 'mágicos', 'tope', 'libro', 'cinco', 'pociones', 'lleno', 'sumar', 'mejora', 'larga',
              'polvo', 'venden', '50', '10', 'gemitas', 'poción', 'guardado', 'meses', 'mañana', 'solo'],
    shots=[
        dict(t0=0, t1=1.66, src=E, s0=41.2, mode='full', a=(640, 296, 592), b=(660, 300, 440)),
        dict(t0=1.66, t1=('s', 1, 0), src=A, s0=12.1, speed=0.35, mode='card', z0=1.7, z1=2.0, focus=(0.3, .5)),
        dict(t0=('s', 1, 0), t1=('s', 2, 0), src=A, s0=3.2, mode='card', z0=1.6, z1=1.75),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=A, s0=6.6, speed=0.2, mode='card', z0=2.1, z1=2.35, focus=(0.74, .5)),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=A, s0=12.1, speed=0.25, mode='card', z0=2.1, z1=2.4, focus=(0.24, .5), focus_y=.45),
        dict(t0=('s', 4, 0), t1=('s', 6, 0), src=A, s0=12.05, speed=0.25, mode='full', a=(350, 215, 420), b=(358, 232, 270)),
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=T, s0=5.55, speed=0.75, mode='full', a=(1040, 296, 592), b=(1040, 200, 400)),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), src=A, s0=1.1, speed=0.5, mode='card', z0=2.1, z1=2.45),
        dict(t0=('s', 8, 0), t1=('s', 9, 0), src=A, s0=8.6, speed=0.6, mode='card', z0=2.1, z1=2.35),
        dict(t0=('s', 9, 0), t1=('s', 10, 0), src=A, s0=9.2, speed=0.6, mode='full', a=(600, 330, 500), b=(490, 405, 350)),
        dict(t0=('s', 10, 0), t1=('s', 11, 0), src=A, s0=4.2, speed=1, mode='card', z0=1.6, z1=1.85),
        dict(t0=('s', 11, 0), t1=99, src=A, s0=43.1, speed=0.7, mode='full', a=(640, 296, 420), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=1.84, t1=('s', 1, 0), path=KIT + 'cofre_rosa_hexagono.png', h=300, y=1225, x=540),
        dict(t0=17.66, t1=19.0, path=KIT + 'boton_libros_pociones.png', h=300, y=620, x=800),
        dict(t0=19.24, t1=('s', 10, 0), path=KIT + 'icono_diamante.png', h=280, y=620, x=800),
    ],
    pills=[
        dict(t0=('s', 2, .05), t1=('s', 3, 0), text='1 LIBRO DE CADA TIPO', color=(200, 60, 50), y=330),
        dict(t0=('s', 3, .05), t1=('s', 4, 0), text='5 POCIONES DE CADA TIPO', color=(150, 60, 200), y=330),
        dict(t0=('s', 4, .15), t1=('s', 6, 0), text='¡LLENO!', color=(225, 50, 40), y=330, size=84),
        dict(t0=('s', 6, .2), t1=('s', 7, 0), text='TU MEJORA MÁS LARGA', color=(40, 150, 60), y=330),
        dict(t0=17.66, t1=19.1, text='LIBRO = 50 GEMAS', color=(40, 150, 60), y=330),
        dict(t0=19.24, t1=('s', 10, 0), text='POCIÓN = 10 GEMAS', color=(150, 60, 200), y=330),
        dict(t0=22.02, t1=99, text='JUEGOS DEL CLAN · 22 AL 28/12', color=(220, 130, 20), y=330),
    ],
)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_objetos')
