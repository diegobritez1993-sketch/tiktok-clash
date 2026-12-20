import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT
P = os.path.join(R, 'crudos/2026-12-20_pantalla-super-bowl.mp4')
cfg = dict(
    audio=os.path.join(R, 'crudos/2026-12-20_voz-super-bowl.mov'),
    tempo=1.3, max_pause=0.3,
    script=[
        "Liam Neeson, el de Búsqueda implacable, una vez se volvió loco por Clash of Clans.",
        "Fue en el Super Bowl de dos mil quince: un comercial de un minuto que costó unos nueve millones de dólares.",
        "Él está en una cafetería, pierde contra un tal BigBuffetBoy85… y le jura venganza, como en la película.",
        "Fue el comercial del Super Bowl más visto en YouTube ese año: casi treinta y seis millones de vistas.",
        "¿Vos usás el botón de venganza? Contame… porque Liam Neeson una vez se volvió loco por Clash of Clans.",
    ],
    keywords=['liam', 'neeson', 'búsqueda', 'implacable', 'loco', 'super', 'bowl', 'quince', 'minuto', 'nueve', 'millones',
              'cafetería', 'bigbuffetboy85', 'venganza', 'película', 'visto', 'youtube', 'treinta', 'seis', 'botón'],
    shots=[
        dict(t0=0, t1=('s', 0, 0.5), src=P, s0=0.2, speed=0.7, mode='full', a=(640, 296, 592), b=(620, 300, 440)),
        dict(t0=('s', 0, 0.5), t1=('s', 1, 0), src=P, s0=6.3, speed=0.5, mode='card', z0=1.45, z1=1.7, focus=(0.6, 0.5)),
        dict(t0=('s', 1, 0), t1=('s', 1, 0.5), src=P, s0=1.5, speed=0.8, mode='full', a=(500, 300, 520), b=(760, 280, 400)),
        dict(t0=('s', 1, 0.5), t1=('s', 2, 0), src=P, s0=5.1, speed=0.5, mode='card', z0=1.4, z1=1.65, focus=(0.3, 0.5)),
        dict(t0=('s', 2, 0), t1=('s', 2, 0.4), src=P, s0=9.5, speed=0.9, mode='full', a=(640, 296, 560), b=(640, 280, 420)),
        dict(t0=('s', 2, 0.4), t1=('s', 3, 0), src=P, s0=14.5, speed=0.9, mode='full', a=(560, 260, 440), b=(600, 240, 320)),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=P, s0=4.2, speed=0.4, mode='card', z0=1.5, z1=1.85, focus=(0.6, 0.5)),
        dict(t0=('s', 4, 0), t1=('s', 4, 0.3), src=P, s0=22.5, speed=0.5, mode='card', z0=1.6, z1=2.0, focus=(0.85, 0.5)),
        dict(t0=('s', 4, 0.3), t1=('s', 4, 0.45), src=P, s0=25.05, speed=0.8, mode='full', a=(640, 296, 560), b=(640, 330, 380)),
        dict(t0=('s', 4, 0.45), t1=99, src=P, s0=26.3, speed=0.7, mode='full', a=(640, 296, 560), b=(640, 296, 400)),
    ],
    stickers=[
        dict(t0=('s', 0, 0.12), t1=('s', 0, 0.5), path='capturas/kit_creador/humor_barbaro_cine_palomitas.jpg', h=430, y=760, frame=True),
        dict(t0=('s', 2, 0.55), t1=('s', 3, 0), path='capturas/kit_creador/humor_barbaro_rey_asustados.jpg', h=360, y=760, frame=True),
    ],
    sub_y=1440,
    pills=[
        dict(t0=('s', 1, 0.05), t1=('s', 1, 0.55), text='SUPER BOWL 2015', color=(40, 110, 220), y=330),
        dict(t0=('s', 1, 0.55), t1=('s', 2, 0), text='≈ US$ 9 MILLONES', color=(40, 150, 60), y=330),
        dict(t0=('s', 2, 0.25), t1=('s', 3, 0), text='RIVAL: BigBuffetBoy85', color=(225, 50, 40), y=330),
        dict(t0=('s', 3, 0.05), t1=('s', 4, 0), text='≈ 36 MILLONES DE VISTAS', color=(200, 30, 30), y=330),
    ],
)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_superbowl')
