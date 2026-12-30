"""VOZ EN OFF (Diego), 30/12/2026 20:00: el botón de venganza que regalaba mena (guion 2 de guiones/2026-12-30.md).
Diego mandó SOLO EL AUDIO (crudos/2026-12-30_voz-video2.mp4; grabó dos arranques, queda el segundo, el del guion ->
crudos/2026-12-30_voz-video2.wav). Tomas de crudos viejos: registro de defensas con el botón "Vengarse" (pantalla-super-bowl 20/12),
Equipo heroico y Hacha invernal con el contador de menas (pantalla-semana-navidad 19/12). Arranca distinto: zoom al contador de menas.
Nombres de rivales difuminados. Fuentes: Fragster 11/10/2025, EGW 07/10/2025, Supercell 17/02/2026."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V

R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f); KIT = 'capturas/kit_creador/'; art = lambda f: os.path.join(R, KIT + f)
SB = c('2026-12-20_pantalla-super-bowl.mp4'); SN = c('2026-12-19_pantalla-semana-navidad.mp4'); TIA = c('2026-12-19_pantalla-tia.mp4')
REG = [(185, 118, 350, 172), (185, 248, 335, 300), (185, 378, 335, 428), (185, 508, 420, 548)]   # nombres en el registro
TX = ("0.00:¿Sabías 0.30:que 0.48:en 0.62:Clash 1.10:podés 1.28:quedar 1.44:con 1.70:mena 2.00:en 2.24:negativo? | 2.92:En 3.08:octubre 3.40:del "
      "3.62:año 3.78:pasado 4.04:volvió 4.54:el 4.68:botón 5.02:de 5.12:venganza. | 6.00:Pero 6.02:tenía 6.20:un 6.32:error: | 6.82:cada 6.94:vez "
      "7.08:que 7.16:lo 7.24:tocabas, 7.72:te 7.86:regalaba 8.24:menas 8.64:estelares. | 9.54:Hubo 9.74:gente 9.94:que 10.14:subió 10.44:equipos "
      "10.86:de 10.94:golpe, 11.46:varios 11.68:niveles 12.08:en 12.28:minutos. | 13.00:Supercell 13.48:apagó 13.98:los 14.08:servidores 14.42:en "
      "14.76:pocas 15.04:horas… | 15.28:y 15.56:después 15.86:les 16.04:sacó 16.42:toda 16.80:la 16.98:mena 17.44:del 17.64:error. 17.88:A 18.18:todos. | "
      "18.74:Aunque 19.12:ya 19.56:la 19.78:hubieran 20.04:gastado. | 20.90:Por 20.98:eso 21.08:algunos 21.24:quedaron 21.52:en 21.68:negativo. | "
      "22.44:El 22.56:arreglo 22.80:definitivo 23.20:recién 23.46:llegó 23.54:en 23.62:febrero. | 24.24:¿Vos 24.34:te 24.44:enteraste 24.68:a "
      "24.74:tiempo? 25.28:Contame.")
WORDS = [[(float(x.split(':', 1)[0]), x.split(':', 1)[1]) for x in s.split()] for s in TX.split('|')]
cfg = dict(
    audio=c('2026-12-30_voz-video2.wav'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[], words=WORDS,
    keywords=['mena', 'negativo', 'octubre', 'botón', 'venganza', 'error', 'regalaba', 'menas', 'estelares', 'golpe', 'niveles', 'minutos',
              'supercell', 'apagó', 'servidores', 'horas', 'sacó', 'toda', 'todos', 'gastado', 'arreglo', 'febrero', 'tiempo', 'contame'],
    shots=[
        # gancho distinto: zoom directo al contador de menas de la Herrería
        dict(t0=0, t1=('s', 1, 0), src=SN, s0=37.2, speed=0, mode='full', a=(830, 432, 330), b=(900, 432, 190)),
        # volvió el botón de venganza: registro de defensas, zoom a "Vengarse"
        dict(t0=('s', 1, 0), t1=('s', 1, .5), src=SB, s0=6.5, speed=0, mode='card', z0=1.25, z1=1.45, focus=(0.6, 0.5), cy=800, blur=REG),
        dict(t0=('s', 1, .5), t1=('s', 2, 0), src=SB, s0=6.5, speed=0, mode='full', a=(1000, 200, 420), b=(1150, 195, 230), blur=REG),
        # pero tenía un error
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=art('humor_barbaro_rey_asustados.jpg'), mode='full', a=(0.4, .5, 1), b=(0.55, .5, .8)),
        # cada vez que lo tocabas: otra vez el registro
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=SB, s0=22.5, speed=0.3, mode='card', z0=1.7, z1=2.1, focus=(0.9, 0.5), focus_y=0.3, cy=760, blur=REG),
        # subió equipos de golpe: Equipo heroico -> Hacha invernal nivel 26
        dict(t0=('s', 4, 0), t1=('s', 4, .5), src=SN, s0=34.3, speed=0.6, mode='card', z0=1.4, z1=1.6, focus=(0.5, 0.5), cy=800),
        dict(t0=('s', 4, .5), t1=('s', 5, 0), src=SN, s0=36.4, speed=0.4, mode='card', z0=1.5, z1=1.75, focus=(0.62, 0.5), cy=800),
        # apagó los servidores
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=art('dibujo_manga_mirada.jpg'), mode='full', a=(0.5, .5, 1), b=(0.5, .45, .7)),
        # les sacó toda la mena: contador de menas de nuevo
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=SN, s0=37.2, speed=0, mode='full', a=(760, 432, 420), b=(860, 432, 230)),
        # aunque ya la hubieran gastado: Equipo heroico
        dict(t0=('s', 7, 0), t1=('s', 8, 0), src=SN, s0=34.6, speed=0.4, mode='full', a=(640, 296, 560), b=(540, 260, 420)),
        # quedaron en negativo
        dict(t0=('s', 8, 0), t1=('s', 9, 0), src=art('humor_rey_espejo_manga.jpg'), mode='full', a=(0.45, .5, 1), b=(0.55, .5, .8)),
        # arreglo en febrero: aldea
        dict(t0=('s', 9, 0), t1=('s', 10, 0), src=TIA, s0=2.0, speed=0.8, mode='full', a=(500, 300, 560), b=(640, 290, 420)),
        # pregunta: aldea alejando
        dict(t0=('s', 10, 0), t1=99, src=SB, s0=0.3, speed=0.6, mode='full', a=(640, 296, 380), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=('s', 3, .1), t1=('s', 4, 0), path=KIT + 'runa_naranja_brillante.png', h=340, y=1180, x=820),
        dict(t0=('s', 8, .1), t1=('s', 9, 0), path=KIT + 'aldeana_pelirroja_sorprendida.png', h=480, y=1150, x=820),
    ],
    pills=[
        dict(t0=0.1, t1=('s', 1, 0), text='¿MENA EN NEGATIVO?', color=(225, 50, 40), y=620, size=96),
        dict(t0=('s', 1, 0), t1=('s', 2, 0), text='OCTUBRE 2025', color=(40, 110, 220), y=330, size=100),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), text='¡ERROR!', color=(225, 50, 40), y=330, size=130),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), text='VENGANZA = MENAS ESTELARES', color=(220, 150, 20), y=330, size=64),
        dict(t0=('s', 4, .2), t1=('s', 5, 0), text='VARIOS NIVELES EN MINUTOS', color=(150, 60, 200), y=330, size=66),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), text='SERVIDORES APAGADOS', color=(225, 50, 40), y=330, size=80),
        dict(t0=('s', 6, 0), t1=('s', 8, 0), text='LES SACARON TODO', color=(225, 50, 40), y=330, size=90),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), text='AUNQUE LA HAYAS GASTADO', color=(40, 110, 220), y=460, size=62),
        dict(t0=('s', 8, 0), t1=('s', 9, 0), text='MENA EN NEGATIVO', color=(150, 60, 200), y=330, size=92),
        dict(t0=('s', 9, 0), t1=('s', 10, 0), text='ARREGLO: FEBRERO 2026', color=(40, 150, 60), y=330, size=76),
        dict(t0=('s', 10, 0), t1=99, text='¿TE ENTERASTE?', color=(220, 150, 20), y=330, size=100),
    ],
)
for _s in cfg['shots']:
    if _s['src'].endswith('.jpg'):
        _im = V.cv2.imread(_s['src']); _h, _w = _im.shape[:2]
        for _k in 'ab': _s[_k] = (_s[_k][0] * _w, _s[_k][1] * _h, _s[_k][2] * _h)

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_v2')
