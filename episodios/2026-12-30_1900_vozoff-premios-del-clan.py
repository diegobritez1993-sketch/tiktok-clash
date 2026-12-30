"""VOZ EN OFF (Diego), 30/12/2026 19:00: los premios 2026 de tu clan (guion 1 de guiones/2026-12-30.md).
Diego mandó SOLO EL AUDIO (crudos/2026-12-30_voz-video1.mp4, recortado sin la primera toma fallida -> crudos/2026-12-30_voz-video1.wav);
tomas de crudos viejos (pedido: "recompilá de todo lo que ya te pasé", que no se parezca a los otros dos del día). Arranca con el
arte de fiesta del kit + cartel grande "PREMIOS 2026". Nombres de otros jugadores difuminados. Subtítulos: Whisper sobre voz.wav."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f); KIT = 'capturas/kit_creador/'; art = lambda f: os.path.join(R, KIT + f)
TODO = c('2026-12-21_pantalla-todo.mp4'); EX = c('2026-12-21_pantalla-extra.mp4'); NE = c('2026-12-20_pantalla-1-enero.mp4')
TIA = c('2026-12-19_pantalla-tia.mp4'); SN = c('2026-12-19_pantalla-semana-navidad.mp4')
CHAT = [(85, 25, 225, 62), (88, 100, 225, 450)]
MIEMB = [(410, 120, 650, 592)] + CHAT
MAPA = [(322, 42, 445, 72), (718, 138, 832, 167), (383, 320, 462, 350), (585, 378, 700, 404), (712, 440, 775, 464), (632, 458, 775, 488)]
CHATALL = [(80, 15, 405, 592)]
CLASIF = [(380, 165, 640, 480)]
TX = ("0.00:Llegaron 0.34:los 0.48:premios 0.78:de 1.10:2026 | 2.04:Premio 2.42:al 2.60:fantasma: 3.40:no 3.52:ataca, 4.00:no 4.12:dona, "
      "4.50:no 4.58:habla… 5.14:pero 5.30:nunca 5.64:se 5.98:va 6.12:del 6.26:clan. | 6.80:Premio 7.34:a 7.52:la 7.60:excusa 7.98:del 8.08:año: "
      "8.56:“se 8.68:me 8.76:cortó 9.10:el 9.28:internet”… 9.62:en 10.02:todas 10.12:las 10.32:guerras. | 10.86:Premio 11.82:al 11.94:visitante: "
      "12.54:entrás, 12.86:preguntás 13.46:“¿suben 13.60:de 13.68:nivel? 14.24:¿Hay 14.34:guerra?” 14.56:y 14.86:se 14.96:va 15.08:a 15.20:los "
      "15.28:cinco 15.54:minutos. | 16.44:Premio 16.66:al 16.70:despertador: 17.68:el 17.76:que 17.88:avisa 18.10:la 18.24:guerra 18.44:a 18.64:las "
      "18.74:3 18.96:de 19.10:la 19.12:mañana. | 19.38:Y 19.84:el 19.96:premio 20.24:mayor: 20.54:para 21.04:el 21.22:líder, 21.46:que 21.80:aguantó "
      "22.26:a 22.42:todos. | 23.16:¿Qué 23.24:premio 23.46:le 23.54:das 23.66:a 23.84:alguien 24.02:de 24.12:tu 24.20:clan? 24.58:Contame.")
WORDS = [[(float(x.split(':', 1)[0]), x.split(':', 1)[1]) for x in s.split()] for s in TX.split('|')]
cfg = dict(
    audio=c('2026-12-30_voz-video1.wav'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[], words=WORDS,
    keywords=['premios', '2026', 'fantasma', 'nunca', 'clan', 'excusa', 'año', 'internet', 'todas', 'guerras', 'visitante', 'nivel',
              'guerra', 'cinco', 'minutos', 'despertador', '3', 'mañana', 'mayor', 'líder', 'todos', 'premio', 'contame'],
    shots=[
        # gancho distinto: arte de fiesta del kit (gala de premios)
        dict(t0=0, t1=('s', 1, 0), src=art('arte_aniversario_fiesta.jpg'), mode='full', a=(0.25, .5, 1), b=(0.6, .5, .8), blur=[(634, 412, 668, 440)]),
        # el fantasma: lista de miembros del clan (nombres difuminados)
        dict(t0=('s', 1, 0), t1=('s', 1, .55), src=EX, s0=45.5, speed=0.6, mode='card', z0=1.6, z1=1.85, focus=(0.5, 0.5), cy=800, blur=MIEMB),
        dict(t0=('s', 1, .55), t1=('s', 2, 0), src=art('humor_barbaro_duerme_con_trofeo.jpg'), mode='full', a=(0.4, .5, 1), b=(0.55, .5, .85)),
        # la excusa: mapa de guerra
        dict(t0=('s', 2, 0), t1=('s', 2, .55), src=TODO, s0=14.2, speed=0.15, mode='full', a=(560, 300, 592), b=(560, 300, 460), blur=[(610, 370, 775, 415), (330, 485, 480, 530), (870, 95, 1045, 135), (440, 92, 585, 138)]),
        dict(t0=('s', 2, .55), t1=('s', 3, 0), src=TODO, s0=25.0, speed=0.1, mode='card', z0=1.9, z1=2.2, focus=(0.5, 0.65), cy=800, blur=MAPA),
        # el visitante: chat del clan
        dict(t0=('s', 3, 0), t1=('s', 3, .55), src=TODO, s0=33.0, speed=0.4, mode='card', z0=2.1, z1=2.4, focus=(0.12, 0.5), cy=820, blur=CHATALL),
        dict(t0=('s', 3, .55), t1=('s', 4, 0), src=TODO, s0=36.0, speed=0.4, mode='full', a=(640, 296, 560), b=(560, 300, 420), blur=CHATALL),
        # el despertador: aldea de noche
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=NE, s0=28.0, speed=0.7, mode='full', a=(640, 296, 592), b=(700, 280, 400)),
        # premio mayor: clasificación con el puesto 1 (nombres difuminados)
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=TIA, s0=14.3, speed=0.3, mode='card', z0=1.7, z1=2.0, focus=(0.5, 0.5), focus_y=0.35, cy=820, blur=CLASIF),
        # pregunta: aldea alejando
        dict(t0=('s', 6, 0), t1=99, src=SN, s0=16.0, speed=0.6, mode='full', a=(640, 296, 380), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=0.3, t1=('s', 1, 0), path=KIT + 'medalla_dorada_rombo.png', h=420, y=1050, x=540),
        dict(t0=('s', 4, .1), t1=('s', 5, 0), path=KIT + 'aldeana_pelirroja_sorprendida.png', h=460, y=1150, x=830),
        dict(t0=('s', 5, .15), t1=('s', 6, 0), path=KIT + 'insignia_dorada_cuernos.png', h=330, y=1180, x=820),
        dict(t0=('s', 6, .3), t1=99, path=KIT + 'cofre_rosa_hexagono.png', h=380, y=1100, x=540),
    ],
    pills=[
        dict(t0=0.1, t1=('s', 1, 0), text='PREMIOS 2026', color=(220, 150, 20), y=600, size=120),
        dict(t0=2.6, t1=('s', 2, 0), text='EL FANTASMA', color=(150, 60, 200), y=330, size=100),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), text='LA EXCUSA DEL AÑO', color=(225, 50, 40), y=330, size=88),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), text='EL VISITANTE', color=(40, 110, 220), y=330, size=100),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), text='EL DESPERTADOR', color=(40, 150, 60), y=330, size=96),
        dict(t0=18.6, t1=('s', 5, 0), text='3:00 AM', color=(225, 50, 40), y=470, size=90),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), text='PREMIO MAYOR: EL LÍDER', color=(220, 150, 20), y=330, size=76),
        dict(t0=('s', 6, 0), t1=99, text='¿QUÉ PREMIO DAS?', color=(150, 60, 200), y=330, size=96),
    ],
)
for _s in cfg['shots']:
    if _s['src'].endswith('.jpg'):
        _im = V.cv2.imread(_s['src']); _h, _w = _im.shape[:2]
        for _k in 'ab': _s[_k] = (_s[_k][0] * _w, _s[_k][1] * _h, _s[_k][2] * _h)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_v1')
