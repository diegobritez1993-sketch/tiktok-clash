"""VOZ EN OFF (Diego), 30/12/2026 22:00: Supercell hizo tres promesas, ¿las cumplió? (guion 3 de guiones/2026-12-30.md, va a las 22 h
por pedido de Diego). SOLO AUDIO (crudos/2026-12-30_voz-video3.mp4, recortado: arranca en "Supercell hizo 3 promesas" para no
empezar igual que el de las 20 h -> crudos/2026-12-30_voz-video3.wav). Tomas de crudos viejos: Ayuntamiento de cerca (pantalla-extra),
registro de ligas de guerra y victoria (pantalla-todo), clasificación (pantalla-tia), ataque de esports, registro con colores
(pantalla-super-bowl). Nombres difuminados. Fuentes: Supercell 24/03/2026 y notas "The Sound of Clash" 27/04/2026."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f); KIT = 'capturas/kit_creador/'; art = lambda f: os.path.join(R, KIT + f)
TODO = c('2026-12-21_pantalla-todo.mp4'); EX = c('2026-12-21_pantalla-extra.mp4'); TIA = c('2026-12-19_pantalla-tia.mp4')
SB = c('2026-12-20_pantalla-super-bowl.mp4'); ES = c('2026-12-19_ataque-esports.mov')
CHAT = [(85, 25, 225, 62), (88, 100, 225, 450)]
VIC = CHAT + [(335, 262, 480, 292), (585, 286, 695, 314), (835, 296, 925, 324), (604, 500, 726, 526), (320, 562, 485, 592)]
CLASIF = [(380, 165, 640, 480)]
REG = [(185, 118, 350, 172), (185, 248, 335, 300), (185, 378, 335, 428), (185, 508, 420, 548)]
TX = ("0.00:Supercell 0.38:hizo 0.62:3 0.94:promesas. | 1.76:¿Las 1.84:cumplió? | 2.50:Uno: 2.96:más 3.14:ligas 3.40:en 3.60:la 3.72:Liga 4.16:de "
      "4.42:guerras. | 5.00:En 5.06:abril 5.22:llegaron 5.46:4: 6.12:Titán 6.28:3, 6.76:Titán 6.88:2, 7.26:Titán 7.40:1 7.82:y 8.02:Leyenda. | "
      "8.74:Dos: 9.28:partir 9.58:la 9.72:Liga 9.96:de 10.04:leyendas 10.42:en 10.64:capas, | 11.32:hasta 11.58:los 11.74:10.000 12.16:mejores. | "
      "12.92:En 13.02:abril 13.60:la 13.76:dividieron 14.22:en 14.52:3. | 15.52:Y 15.60:en 15.68:la 15.74:más 15.88:alta, 16.36:si 16.40:quedabas "
      "16.76:debajo 17.16:del 17.34:puesto 17.50:10.000, 18.14:bajabas. | 18.88:Tres: 19.52:un 19.60:registro 19.96:de 20.04:batallas 20.32:más "
      "20.66:claro. | 21.14:Cumplido: 21.58:con 22.00:colores 22.34:según 22.58:cómo 22.92:te 23.04:fue. | 23.46:3 23.62:de 23.74:3… 24.16:¿o "
      "24.36:falta 24.52:algo? | 25.10:¿Qué 25.14:le 25.26:pedís 25.46:para 25.64:el 25.78:2027? 26.78:Contame.")
WORDS = [[(float(x.split(':', 1)[0]), x.split(':', 1)[1]) for x in s.split()] for s in TX.split('|')]
cfg = dict(
    audio=c('2026-12-30_voz-video3.wav'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[], words=WORDS,
    keywords=['supercell', '3', 'promesas', 'cumplió?', 'uno:', 'ligas', 'liga', 'guerras', 'abril', '4', 'titán', 'leyenda', 'dos:', 'capas',
              '10000', 'mejores', 'dividieron', 'alta', 'bajabas', 'tres:', 'registro', 'claro', 'cumplido', 'colores', 'falta', '2027', 'contame'],
    shots=[
        # gancho distinto: Ayuntamiento de cerca
        dict(t0=0, t1=('s', 2, 0), src=EX, s0=3.8, speed=0.5, mode='full', a=(700, 260, 470), b=(680, 200, 300)),
        # 1: Liga de guerras: registro de ligas de guerra
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=TODO, s0=18.8, speed=0.15, mode='card', z0=1.6, z1=1.9, focus=(0.55, 0.5), cy=800, blur=CHAT),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=TODO, s0=20.6, speed=0.15, mode='card', z0=1.8, z1=2.1, focus=(0.5, 0.45), cy=800, blur=VIC),
        # 2: Liga de leyendas en capas: clasificación
        dict(t0=('s', 4, 0), t1=('s', 6, 0), src=TIA, s0=14.3, speed=0.4, mode='card', z0=1.6, z1=1.95, focus=(0.5, 0.5), focus_y=0.45, cy=820, blur=CLASIF),
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=ES, s0=26.0, speed=1.2, mode='full', a=(424, 192, 384), b=(470, 170, 290)),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), src=art('humor_barbaro_rey_asustados.jpg'), mode='full', a=(0.35, .5, 1), b=(0.6, .5, .85)),
        # 3: registro de batallas con colores
        dict(t0=('s', 8, 0), t1=('s', 9, 0), src=SB, s0=6.5, speed=0, mode='card', z0=1.2, z1=1.45, focus=(0.5, 0.5), cy=800, blur=REG),
        dict(t0=('s', 9, 0), t1=('s', 10, 0), src=SB, s0=6.5, speed=0, mode='full', a=(900, 300, 592), b=(1000, 200, 330), blur=REG),
        # 3 de 3: ataque de 3 estrellas
        dict(t0=('s', 10, 0), t1=('s', 11, 0), src=ES, s0=47.6, speed=0.4, mode='full', a=(424, 160, 300), b=(424, 192, 384)),
        # pregunta: aldea alejando
        dict(t0=('s', 11, 0), t1=99, src=EX, s0=9.0, speed=0.6, mode='full', a=(700, 330, 330), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=0.3, t1=('s', 2, 0), path=KIT + 'carta_dorada_q.png', h=380, y=1150, x=820),
        dict(t0=('s', 3, .1), t1=('s', 4, 0), path=KIT + 'insignia_dorada_cuernos.png', h=320, y=1180, x=820),
        dict(t0=('s', 10, .1), t1=('s', 11, 0), path=KIT + 'medalla_dorada_rombo.png', h=360, y=1150, x=540),
    ],
    pills=[
        dict(t0=0.1, t1=('s', 1, 0), text='3 PROMESAS', color=(40, 110, 220), y=600, size=120),
        dict(t0=('s', 1, 0), t1=('s', 2, 0), text='¿LAS CUMPLIÓ?', color=(225, 50, 40), y=600, size=110),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), text='1 · MÁS LIGAS DE GUERRA', color=(220, 150, 20), y=330, size=72),
        dict(t0=6.0, t1=6.7, text='TITÁN III', color=(150, 60, 200), y=330, size=110),
        dict(t0=6.7, t1=7.2, text='TITÁN II', color=(150, 60, 200), y=330, size=110),
        dict(t0=7.2, t1=7.8, text='TITÁN I', color=(150, 60, 200), y=330, size=110),
        dict(t0=7.8, t1=('s', 4, 0), text='LEYENDA', color=(220, 150, 20), y=330, size=120),
        dict(t0=('s', 4, 0), t1=('s', 6, 0), text='2 · LEYENDAS EN CAPAS', color=(220, 150, 20), y=330, size=76),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), text='TOP 10.000', color=(40, 150, 60), y=460, size=90),
        dict(t0=('s', 6, 0), t1=('s', 7, 0), text='ABRIL: 3 NIVELES', color=(40, 110, 220), y=330, size=96),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), text='FUERA DEL TOP 10.000: BAJÁS', color=(225, 50, 40), y=330, size=62),
        dict(t0=('s', 8, 0), t1=('s', 9, 0), text='3 · REGISTRO MÁS CLARO', color=(220, 150, 20), y=330, size=76),
        dict(t0=('s', 9, 0), t1=('s', 10, 0), text='¡CUMPLIDO!', color=(40, 150, 60), y=330, size=120),
        dict(t0=('s', 10, 0), t1=('s', 11, 0), text='3 DE 3', color=(40, 150, 60), y=330, size=130),
        dict(t0=('s', 11, 0), t1=99, text='¿QUÉ PEDÍS PARA 2027?', color=(150, 60, 200), y=330, size=82),
    ],
)
for _s in cfg['shots']:
    if _s['src'].endswith('.jpg'):
        _im = V.cv2.imread(_s['src']); _h, _w = _im.shape[:2]
        for _k in 'ab': _s[_k] = (_s[_k][0] * _w, _s[_k][1] * _h, _s[_k][2] * _h)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_v3')
