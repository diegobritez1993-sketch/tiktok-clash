import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT
P = os.path.join(R, 'crudos/2026-12-19_pantalla-semana-navidad.mp4')
cfg = dict(
    audio=os.path.join(R, 'crudos/2026-12-19_voz-semana-navidad.mp4'),
    tempo=1.3, max_pause=0.3,
    script=[
        "Esta semana en Clash pasa de todo… y si te dormís, te lo perdés.",
        "El lunes veintidós a las cinco de la mañana se termina el evento de forja: si no tenés el Hacha invernal, te quedan dos días.",
        "Ese mismo lunes arrancan los Juegos del clan, hasta el domingo veintiocho.",
        "El martes veintitrés llega el desafío donde manejás vos a tus héroes, hasta el uno de enero.",
        "Y el veintiocho y veintinueve, tropas en masa de Gran J.E.N.G.I.",
        "¿Qué te toca primero? Contame… porque esta semana en Clash pasa de todo, y si te dormís, te lo perdés.",
    ],
    keywords=['semana', 'todo', 'perdés', 'lunes', 'forja', 'hacha', 'invernal', 'juegos', 'clan', 'martes', 'héroes',
              'jengi', 'primero', 'veintidós', 'veintiocho', 'veintinueve', 'enero'],
    shots=[
        dict(t0=0, t1=('s', 1, 0), src=P, s0=0, mode='full', a=(640, 296, 592), b=(600, 300, 420)),
        dict(t0=('s', 1, 0), t1=('s', 1, 0.33), src=P, s0=34.1, speed=0.6, mode='card', z0=1.3, z1=1.45),
        dict(t0=('s', 1, 0.33), t1=('s', 2, 0), src=P, s0=35.5, speed=0.7, mode='card', z0=1.6, z1=2.0, focus=(0.22, 0.5)),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=P, s0=7, mode='full', a=(700, 300, 500), b=(560, 280, 380)),
        dict(t0=('s', 3, 0), t1=('s', 3, 0.4), src=P, s0=24.1, speed=0.5, mode='card', z0=1.25, z1=1.4),
        dict(t0=('s', 3, 0.4), t1=('s', 4, 0), src=P, s0=27.5, speed=0.8, mode='full', a=(620, 300, 560), b=(610, 330, 400)),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=P, s0=13, mode='full', a=(500, 300, 480), b=(700, 280, 360)),
        dict(t0=('s', 5, 0), t1=99, src=P, s0=18, speed=0.7, mode='full', a=(640, 300, 380), b=(640, 296, 592)),
    ],
    sub_y=1420,
    pills=[
        dict(t0=('s', 1, 0.05), t1=('s', 2, 0), text='TERMINA: LUNES 22 · 05:00', color=(225, 50, 40), y=330),
        dict(t0=('s', 2, 0.05), t1=('s', 3, 0), text='JUEGOS DEL CLAN · 22 AL 28', color=(40, 160, 60), y=330),
        dict(t0=('s', 3, 0.05), t1=('s', 4, 0), text='DESAFÍO · 23 DIC AL 1 ENE', color=(40, 110, 220), y=330),
        dict(t0=('s', 4, 0.05), t1=('s', 5, 0), text='GRAN J.E.N.G.I. · 28 Y 29', color=(150, 60, 200), y=330),
    ],
)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_semana2')
