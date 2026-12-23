from _comun_2312 import *

cfg = frac(dict(
    audio=c('2026-12-23_voz-champan.mov'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[],
    words=[
        [(.05, '¿Sabías'), (.36, 'que'), (.52, 'en'), (.76, 'Supercell,'), (1.2, 'cuando'), (1.4, 'un'), (1.54, 'juego'), (1.66, 'fracasa,'), (2.08, 'brindan'), (2.62, 'con'), (2.78, 'champán?')],
        [(3.46, 'Sí:'), (3.76, 'cuando'), (3.92, 'deciden'), (4.18, 'cancelar'), (4.48, 'un'), (4.58, 'juego,'), (4.96, 'descorchan'), (5.38, 'una'), (5.56, 'botella.')],
        [(6.1, 'No'), (6.18, 'festejan'), (6.52, 'el'), (6.62, 'fracaso:'), (7.04, 'festejan'), (7.5, 'lo'), (7.86, 'que'), (7.98, 'aprendieron.')],
        [(8.68, 'Uno'), (8.84, 'de'), (8.94, 'esos'), (9.02, 'juegos'), (9.2, 'fue'), (9.4, 'Smash'), (9.88, 'Land:')],
        [(10.58, 'al'), (10.64, 'jefe'), (10.84, 'de'), (10.92, 'Supercell'), (11.18, 'le'), (11.36, 'encantaba.')],
        [(12.04, 'Lo'), (12.12, 'jugaba'), (12.36, 'después'), (12.56, 'del'), (12.74, 'trabajo…')],
        [(13.0, 'y'), (13.2, 'aun'), (13.36, 'así'), (13.56, 'lo'), (13.7, 'cancelaron'), (14.12, 'porque'), (14.32, 'no'), (14.5, 'daba'), (14.66, 'los'), (14.78, 'números.')],
        [(15.2, 'Y'), (15.42, 'mientras'), (15.56, 'hacían'), (16.0, 'Clash'), (16.2, 'Royale,'), (16.84, 'cancelaron'), (17.28, 'otros'), (17.52, 'nueve'), (18.02, 'proyectos.')],
        [(18.96, '¿Vos'), (19.18, 'te'), (19.28, 'animarías'), (19.62, 'a'), (19.76, 'cancelar'), (20.06, 'un'), (20.14, 'juego'), (20.3, 'que'), (20.62, 'te'), (20.72, 'encanta?')],
        [(21.36, 'Contame.')],
    ],
    keywords=['supercell', 'fracasa', 'brindan', 'champán', 'cancelar', 'descorchan', 'botella', 'fracaso', 'aprendieron', 'smash', 'land',
              'jefe', 'encantaba', 'trabajo', 'cancelaron', 'números', 'clash', 'royale', 'nueve', 'proyectos', 'animarías', 'encanta'],
    shots=[
        dict(t0=0, t1=2.0, src=SB, s0=0.2, mode='full', a=(640, 300, 560), b=(600, 290, 470)),
        dict(t0=2.0, t1=('s', 1, 0), src=SN, s0=29.9, speed=0.4, mode='full', a=(660, 280, 480), b=(660, 250, 380)),
        dict(t0=('s', 1, 0), t1=('s', 2, 0), src=art('arte_aniversario_fiesta.jpg'), mode='full', a=(0.2, .5, 1), b=(0.75, .5, .9), blur=[(634, 412, 668, 440)]),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=TIA, s0=5.8, speed=0.8, mode='card', z0=2.1, z1=2.35, focus=(0.88, 0.5), cy=760),
        dict(t0=('s', 3, 0), t1=('s', 5, 0), src=art('humor_barbaro_cine_palomitas.jpg'), mode='full', a=(0.3, .5, 1), b=(0.65, .5, .85)),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=EN, s0=24.0, mode='full', a=(560, 280, 520), b=(600, 300, 440)),
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=SB, s0=4.0, speed=0.22, mode='card', z0=1.3, z1=1.45, focus=(0.6, 0.5), cy=760),
        dict(t0=('s', 7, 0), t1=('s', 8, 0), src=SN, s0=10.0, mode='full', a=(560, 300, 560), b=(660, 280, 470)),
        dict(t0=('s', 8, 0), t1=99, src=SB, s0=37.6, mode='full', a=(640, 280, 420), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=2.1, t1=('s', 1, 0), path=KIT + 'torta_aniversario_14.png', h=420, y=930, x=540),
        dict(t0=('s', 7, .55), t1=('s', 8, 0), path=KIT + 'cofre_calavera_morado.png', h=400, y=930, x=540),
        dict(t0=('s', 8, .1), t1=99, path=KIT + 'estatua_barbaro_estrella.png', h=600, y=960, x=540),
    ],
    pills=[
        dict(t0=2.6, t1=('s', 1, 0), text='¡SALUD!', color=(220, 150, 20), y=330, size=110),
        dict(t0=4.9, t1=('s', 2, 0), text='JUEGO CANCELADO', color=(225, 50, 40), y=330, size=80),
        dict(t0=9.4, t1=('s', 5, 0), text='SMASH LAND', color=(225, 50, 40), y=330, size=110),
        dict(t0=13.7, t1=('s', 7, 0), text='CANCELADO', color=(225, 50, 40), y=330, size=110),
        dict(t0=16.0, t1=16.8, text='CLASH ROYALE', color=(40, 110, 220), y=330, size=90),
        dict(t0=16.84, t1=('s', 8, 0), text='9 PROYECTOS CANCELADOS', color=(150, 60, 200), y=330, size=72),
    ],
))

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_champan')
