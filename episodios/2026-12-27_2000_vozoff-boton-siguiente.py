"""VOZ EN OFF (Diego), 27/12/2026 20:00: el botón más usado de Clash es Siguiente (guion 3 de guiones/2026-12-27.md, humor).
Diego grabó SOLO EL AUDIO (crudos/2026-12-27_voz-siguiente.mov); las tomas salen de crudos que ya había mandado:
pantalla-super-bowl (menú Batalla, nubes de búsqueda, aldea rival con la cuenta regresiva) y ataque-esports (848x384),
sin repetir material con el video de la Liga de guerras. Nombre del rival difuminado."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f); KIT = 'capturas/kit_creador/'; art = lambda f: os.path.join(R, KIT + f)
SB = c('2026-12-20_pantalla-super-bowl.mp4'); ES = c('2026-12-19_ataque-esports.mov')
RIVAL = [(108, 6, 252, 46), (792, 368, 868, 422)]          # nombre del rival + estandarte de su clan (búsqueda)
cfg = dict(
    audio=c('2026-12-27_voz-siguiente.mov'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[],
    words=[
        [(0.0, 'El'), (0.24, 'botón'), (0.4, 'más'), (0.52, 'usado'), (0.78, 'de'), (0.96, 'Clash'), (1.38, 'no'), (1.88, 'es'), (2.16, 'Atacar:'), (2.94, 'es'), (3.36, 'Siguiente.')],
        [(4.58, 'Aldea'), (4.86, 'con'), (4.92, 'mucho'), (5.06, 'botín,'), (5.58, 'pero'), (5.7, 'con'), (5.9, 'todo'), (6.02, 'al'), (6.16, 'máximo:'), (6.78, 'siguiente.')],
        [(7.8, 'Botín'), (8.08, 'perfecto,'), (8.84, 'aldea'), (9.06, 'débil…'), (9.42, 'y'), (9.62, 'yo:'), (10.04, '“es'), (10.56, 'una'), (10.78, 'trampa”.'), (11.36, 'Siguiente.')],
        [(12.6, '20'), (12.8, 'minutos'), (13.04, 'después,'), (13.64, 'gasté'), (14.04, 'más'), (14.24, 'oro'), (14.54, 'buscando'), (15.02, 'que'), (15.42, 'lo'), (15.5, 'que'), (15.6, 'voy'), (15.72, 'a'), (15.92, 'robar.')],
        [(16.6, 'Y'), (16.62, 'la'), (16.72, 'última'), (16.92, 'que'), (17.1, 'salió'), (17.36, 'es'), (17.56, 'peor'), (17.94, 'que'), (18.06, 'la'), (18.16, 'primera…')],
        [(18.9, 'así'), (19.06, 'que'), (19.16, 'ataco…'), (19.46, 'y'), (19.76, 'me'), (19.84, 'saco'), (20.1, 'una'), (20.22, 'estrellita.')],
        [(20.98, '¿Cuántas'), (21.16, 'veces'), (21.4, 'tocás'), (21.78, 'Siguiente'), (22.16, 'antes'), (22.82, 'de'), (22.94, 'atacar?')],
        [(23.64, 'Contame…'), (24.16, 'porque'), (24.38, 'el'), (24.56, 'botón'), (24.8, 'más'), (24.92, 'usado'), (25.3, 'de'), (25.46, 'Clash'), (25.66, 'of'), (25.78, 'Clans'), (26.0, 'es'), (26.56, 'Siguiente.')],
    ],
    keywords=['botón', 'usado', 'atacar', 'siguiente', 'botín', 'máximo', 'perfecto', 'débil', 'trampa', '20', 'minutos', 'oro',
              'robar', 'última', 'peor', 'primera', 'ataco', 'estrellita', 'cuántas', 'contame', 'clash', 'clans'],
    shots=[
        # gancho: menú Batalla (Buscar batalla) y nubes de búsqueda
        dict(t0=0, t1=2.1, src=SB, s0=21.6, speed=0.4, mode='full', a=(210, 300, 560), b=(210, 330, 420)),
        dict(t0=2.1, t1=('s', 1, 0), src=SB, s0=35.0, speed=0.5, mode='full', a=(640, 296, 592), b=(640, 296, 480)),
        # aldea con mucho botín / todo al máximo (aldea rival en la búsqueda)
        dict(t0=('s', 1, 0), t1=6.7, src=SB, s0=26.5, speed=0.6, mode='full', a=(180, 90, 230), b=(200, 110, 300), blur=RIVAL),
        dict(t0=6.7, t1=('s', 2, 0), src=SB, s0=28.5, speed=0.6, mode='full', a=(660, 230, 470), b=(660, 250, 400), blur=RIVAL),
        # botín perfecto, aldea débil... ¿trampa?
        dict(t0=('s', 2, 0), t1=11.3, src=SB, s0=30.5, speed=0.5, mode='full', a=(430, 260, 500), b=(470, 250, 380), blur=RIVAL),
        dict(t0=11.3, t1=('s', 3, 0), src=SB, s0=35.2, speed=0.6, mode='full', a=(640, 296, 592), b=(640, 296, 470)),
        # 20 minutos después: buscar batalla cuesta oro (1800)
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=SB, s0=21.55, speed=0.05, mode='full', a=(210, 380, 300), b=(210, 400, 200)),
        # la última es peor que la primera
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=art('humor_barbaro_rey_asustados.jpg'), mode='full', a=(0.35, .5, 1), b=(0.6, .5, .85)),
        # ataco... una estrellita
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=ES, s0=19.0, speed=1.2, mode='full', a=(424, 200, 384), b=(424, 200, 300)),
        # ¿cuántas veces tocás Siguiente?: pantalla de ataque (ejército) antes de buscar
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=art('humor_barbaro_cine_palomitas.jpg'), mode='full', a=(0.4, .5, 1), b=(0.55, .5, .85)),
        # loop: aldea
        dict(t0=('s', 7, 0), t1=99, src=SB, s0=0.4, speed=0.6, mode='full', a=(700, 300, 330), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=0.4, t1=2.1, path=KIT + 'boton_batalla_oficial.png', h=380, y=1180, x=800),
        dict(t0=('s', 7, .55), t1=99, path=KIT + 'estatua_barbaro_estrella.png', h=560, y=1000, x=540),
    ],
    pills=[
        dict(t0=2.9, t1=('s', 1, 0), text='¡SIGUIENTE!', color=(220, 150, 20), y=560, size=120),
        dict(t0=('s', 1, 0), t1=5.5, text='MUCHO BOTÍN', color=(40, 150, 60), y=330, size=100),
        dict(t0=5.5, t1=6.7, text='TODO AL MÁXIMO', color=(225, 50, 40), y=330, size=96),
        dict(t0=6.7, t1=('s', 2, 0), text='¡SIGUIENTE!', color=(220, 150, 20), y=330, size=110),
        dict(t0=('s', 2, 0), t1=8.8, text='BOTÍN PERFECTO', color=(40, 150, 60), y=330, size=96),
        dict(t0=8.8, t1=10.0, text='ALDEA DÉBIL', color=(40, 110, 220), y=330, size=100),
        dict(t0=10.0, t1=11.3, text='¿TRAMPA?', color=(150, 60, 200), y=330, size=120),
        dict(t0=11.3, t1=('s', 3, 0), text='¡SIGUIENTE!', color=(220, 150, 20), y=560, size=120),
        dict(t0=12.6, t1=13.6, text='20 MINUTOS DESPUÉS', color=(150, 60, 200), y=330, size=86),
        dict(t0=13.6, t1=('s', 4, 0), text='MÁS ORO BUSCANDO QUE ROBANDO', color=(225, 50, 40), y=330, size=60),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), text='LA ÚLTIMA: PEOR', color=(225, 50, 40), y=330, size=96),
        dict(t0=20.0, t1=('s', 6, 0), text='★ UNA ESTRELLITA', color=(220, 150, 20), y=330, size=96),
        dict(t0=('s', 6, 0), t1=('s', 7, 0), text='¿CUÁNTAS VECES?', color=(40, 110, 220), y=330, size=100),
    ],
)
for _i in (7, 9):
    _im = V.cv2.imread(cfg['shots'][_i]['src']); _h, _w = _im.shape[:2]
    for _k in 'ab': cfg['shots'][_i][_k] = (cfg['shots'][_i][_k][0] * _w, cfg['shots'][_i][_k][1] * _h, cfg['shots'][_i][_k][2] * _h)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_siguiente')
