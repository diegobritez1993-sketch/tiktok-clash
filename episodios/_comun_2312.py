import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
import voz_off as V
R = V.ROOT; c = lambda f: os.path.join(R, 'crudos', f); KIT = 'capturas/kit_creador/'
SN = c('2026-12-19_pantalla-semana-navidad.mp4'); SB = c('2026-12-20_pantalla-super-bowl.mp4'); EN = c('2026-12-20_pantalla-1-enero.mp4')
ES = c('2026-12-19_ataque-esports.mov'); TIA = c('2026-12-19_pantalla-tia.mp4'); TODO = c('2026-12-21_pantalla-todo.mp4')
art = lambda f: os.path.join(R, KIT + f)


def frac(cfg):
    """shots con imagen fija: a/b en fracciones (cx/ancho, cy/alto, h/alto) -> px."""
    for s in cfg['shots']:
        if s['src'].lower().endswith('.jpg') and s.get('mode', 'full') == 'full':
            h, w = V.cv2.imread(s['src']).shape[:2]
            for k in 'ab':
                if k in s: s[k] = (s[k][0] * w, s[k][1] * h, s[k][2] * h)
    return cfg
