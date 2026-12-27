"""VOZ EN OFF (Diego), 27/12/2026 18:00: el 1 de enero arranca la Liga de guerras (guion 1 de guiones/2026-12-27.md).
Diego grabó SOLO EL AUDIO (crudos/2026-12-27_voz-liga-de-guerras.mov); las tomas salen de crudos que ya había mandado
(pantalla-todo y pantalla-extra del 21/12), sin repetir material con el video del botón Siguiente. Nombres de otros
jugadores difuminados (blur, px del src 1280x592)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f); KIT = 'capturas/kit_creador/'; art = lambda f: os.path.join(R, KIT + f)
TODO = c('2026-12-21_pantalla-todo.mp4'); EX = c('2026-12-21_pantalla-extra.mp4')
CHAT = [(85, 25, 225, 62), (88, 100, 225, 450)]                       # nombres en el chat del clan (izquierda)
MIEMB = [(415, 140, 605, 548)] + CHAT                                 # columna de nombres en la lista de miembros
MAPA = [(322, 42, 445, 72), (718, 138, 832, 167), (383, 320, 462, 350), (585, 378, 700, 404), (712, 440, 775, 464),
        (632, 458, 775, 488)]                                         # nombres en el mapa de guerra y en el panel
VIC = CHAT + [(335, 262, 480, 292), (585, 286, 695, 314), (835, 296, 925, 324), (604, 500, 726, 526), (320, 562, 485, 592)]
cfg = dict(
    audio=c('2026-12-27_voz-liga-de-guerras.mov'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[],
    words=[
        [(0.0, 'El'), (0.24, '1'), (0.42, 'de'), (0.54, 'enero,'), (0.72, 'mientras'), (1.06, 'todos'), (1.48, 'duermen,'), (1.88, 'arranca'), (2.36, 'la'), (2.5, 'Liga'), (2.72, 'de'), (2.82, 'guerras.')],
        [(3.4, 'La'), (3.5, 'inscripción'), (3.88, 'abre'), (4.12, 'ese'), (4.38, 'mismo'), (4.58, 'día,'), (4.82, 'de'), (5.02, 'madrugada,'), (5.4, 'y'), (5.56, 'dura'), (5.72, 'dos'), (6.1, 'días.')],
        [(6.72, 'El'), (6.82, 'líder'), (6.96, 'o'), (7.16, 'un'), (7.22, 'colíder'), (7.52, 'elige:'), (7.78, '15'), (8.32, 'contra'), (8.5, '15'), (8.72, 'o'), (8.98, '30'), (9.16, 'contra'), (9.66, '30.')],
        [(10.3, '¿Y'), (10.4, 'quién'), (10.54, 'juega?')],
        [(10.82, 'Te'), (11.08, 'toca'), (11.22, 'un'), (11.3, 'grupo'), (11.4, 'de'), (11.58, 'ocho'), (11.72, 'clanes,'), (12.34, 'una'), (12.46, 'guerra'), (12.6, 'por'), (12.76, 'día'), (12.88, 'durante'), (13.12, 'una'), (13.44, 'semana.')],
        [(13.96, 'Y'), (14.02, 'ojo:'), (14.26, 'en'), (14.58, 'la'), (14.68, 'Liga'), (14.8, 'tenés'), (15.04, 'un'), (15.18, 'solo'), (15.36, 'ataque'), (15.54, 'por'), (15.76, 'día,'), (16.1, 'no'), (16.22, 'lo'), (16.28, 'regales.')],
        [(16.92, 'Al'), (17.02, 'final,'), (17.2, 'medallas'), (17.7, 'de'), (17.84, 'Liga'), (17.96, 'para'), (18.08, 'la'), (18.18, 'tienda'), (18.44, 'y'), (18.66, 'el'), (18.74, 'líder'), (18.86, 'reparte'), (19.18, 'medallas'), (19.62, 'extras:')],
        [(20.3, 'cuantas'), (20.48, 'más'), (20.68, 'guerras'), (20.88, 'ganen,'), (21.2, 'a'), (21.38, 'más'), (21.54, 'jugadores.')],
        [(22.44, '¿Tu'), (22.52, 'clan'), (22.68, 'juega'), (22.96, '15'), (23.38, 'o'), (23.62, '30?')],
        [(24.12, 'Contame…'), (24.78, 'porque'), (24.96, 'el'), (25.1, '1'), (25.26, 'de'), (25.38, 'enero,'), (25.56, 'mientras'), (25.8, 'todos'), (26.12, 'duermen,'), (26.58, 'arranca'), (27.34, 'la'), (27.54, 'Liga'), (27.9, 'de'), (28.24, 'guerras.')],
    ],
    keywords=['1', 'enero', 'duermen', 'liga', 'guerras', 'inscripción', 'madrugada', 'dos', 'días', 'líder', 'colíder', '15', '30',
              'quién', 'ocho', 'clanes', 'guerra', 'día', 'semana', 'ojo', 'solo', 'ataque', 'regales', 'medallas', 'tienda', 'extras',
              'más', 'jugadores', 'clan', 'contame'],
    shots=[
        # gancho: nubes + "Día de preparación" de una guerra
        dict(t0=0, t1=('s', 1, 0), src=TODO, s0=13.78, speed=0.08, mode='full', a=(560, 300, 592), b=(560, 300, 470)),
        # inscripción: arte del kit con paneo
        dict(t0=('s', 1, 0), t1=('s', 2, 0), src=art('arte_coliseo_en_las_nubes.jpg'), mode='full', a=(0.3, .5, 1), b=(0.6, .5, .85)),
        # 15 vs 15 / 30 vs 30: lista de miembros (nombres difuminados)
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=EX, s0=52.2, speed=0.2, mode='card', z0=1.75, z1=2.0, focus=(0.55, 0.55), cy=780, blur=MIEMB),
        # ¿y quién juega?: edición del ejército
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=EX, s0=22.0, speed=1.0, mode='full', a=(640, 420, 330), b=(640, 420, 280)),
        # grupo de 8 / una por día: registro de ligas de guerra
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=TODO, s0=19.3, speed=0.15, mode='card', z0=1.75, z1=2.0, focus=(0.55, 0.5), cy=780, blur=CHAT),
        # un solo ataque por día: mapa de guerra con el panel de ataques
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=TODO, s0=25.0, speed=0.1, mode='card', z0=1.9, z1=2.2, focus=(0.5, 0.65), cy=780, blur=MAPA),
        # medallas: pantalla de victoria 45-44
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=TODO, s0=21.0, speed=0.15, mode='card', z0=1.8, z1=2.05, focus=(0.5, 0.45), cy=780, blur=VIC),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), src=TODO, s0=21.5, speed=0.1, mode='full', a=(640, 165, 300), b=(640, 190, 360), blur=VIC),
        # ¿15 o 30?: ejército con los héroes
        dict(t0=('s', 8, 0), t1=('s', 9, 0), src=EX, s0=13.1, speed=0.5, mode='full', a=(640, 296, 560), b=(560, 300, 420)),
        # loop: aldea
        dict(t0=('s', 9, 0), t1=99, src=EX, s0=9.0, speed=0.6, mode='full', a=(700, 330, 330), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=('s', 1, .1), t1=('s', 2, 0), path=KIT + 'boton_eventos_calendario.png', h=420, y=950, x=540),
        dict(t0=('s', 6, .05), t1=('s', 8, 0), path=KIT + 'medalla_dorada_rombo.png', h=320, y=1180, x=820),
        dict(t0=('s', 9, .55), t1=99, path=KIT + 'estatua_rey_barbaro.png', h=560, y=1000, x=540),
    ],
    pills=[
        dict(t0=0.25, t1=('s', 1, 0), text='1 DE ENERO', color=(225, 50, 40), y=560, size=110),
        dict(t0=('s', 1, 0), t1=5.5, text='INSCRIPCIÓN: DE MADRUGADA', color=(40, 110, 220), y=330, size=72),
        dict(t0=5.5, t1=('s', 2, 0), text='DURA 2 DÍAS', color=(220, 150, 20), y=330, size=100),
        dict(t0=7.7, t1=8.9, text='15 VS 15', color=(40, 150, 60), y=330, size=110),
        dict(t0=8.9, t1=('s', 3, 0), text='30 VS 30', color=(150, 60, 200), y=330, size=110),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), text='¿QUIÉN JUEGA?', color=(225, 50, 40), y=330, size=96),
        dict(t0=11.5, t1=12.8, text='GRUPO DE 8 CLANES', color=(40, 110, 220), y=330, size=82),
        dict(t0=12.8, t1=('s', 5, 0), text='1 GUERRA POR DÍA', color=(220, 150, 20), y=330, size=88),
        dict(t0=15.0, t1=('s', 6, 0), text='1 ATAQUE POR DÍA', color=(225, 50, 40), y=330, size=88),
        dict(t0=17.1, t1=19.1, text='MEDALLAS DE LIGA', color=(220, 150, 20), y=330, size=88),
        dict(t0=19.1, t1=('s', 7, 0), text='+ MEDALLAS EXTRA', color=(40, 150, 60), y=330, size=88),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), text='MÁS VICTORIAS = MÁS JUGADORES', color=(150, 60, 200), y=330, size=62),
        dict(t0=22.8, t1=('s', 9, 0), text='¿15 O 30?', color=(225, 50, 40), y=330, size=120),
    ],
)
_im = V.cv2.imread(cfg['shots'][1]['src']); _h, _w = _im.shape[:2]
for _k in 'ab': cfg['shots'][1][_k] = (cfg['shots'][1][_k][0] * _w, cfg['shots'][1][_k][1] * _h, cfg['shots'][1][_k][2] * _h)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_liga-de-guerras')
