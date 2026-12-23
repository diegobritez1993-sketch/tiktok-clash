from _comun_2312 import *

cfg = frac(dict(
    audio=c('2026-12-23_voz-heroe-dedo.mov'), tempo=1.3, max_pause=0.3, tal_cual=True, sfx=0.5, sub_y=1440, script=[],
    words=[
        [(.2, 'Desde'), (.8, 'hoy'), (1.04, 'pasa'), (1.44, 'algo'), (1.78, 'raro'), (2.26, 'en'), (2.52, 'Clash'), (2.78, 'of'), (2.88, 'Clans:')],
        [(3.26, 'ya'), (3.32, 'podés'), (3.46, 'manejar'), (3.72, 'a'), (4.02, 'tu'), (4.14, 'héroe'), (4.36, 'con'), (4.56, 'el'), (4.72, 'dedo.')],
        [(4.96, 'Arrancó'), (5.32, 'el'), (5.5, 'desafío'), (5.94, '“Controla'), (6.4, 'la'), (6.58, 'caza”,'), (6.84, 'y'), (7.32, 'dura'), (7.46, 'hasta'), (7.68, 'el'), (7.78, '1'), (7.96, 'de'), (8.08, 'enero.')],
        [(8.26, 'Y'), (8.42, 'no'), (8.5, 'es'), (8.58, 'la'), (8.66, 'primera'), (8.84, 'vez:'), (9.32, 'en'), (9.38, 'la'), (9.46, 'Navidad'), (9.72, 'de'), (9.86, '2024'), (10.32, 'ya'), (10.9, 'pasó.')],
        [(11.52, 'Tocabas'), (11.78, 'el'), (11.88, 'piso'), (12.12, 'y'), (12.28, 'el'), (12.4, 'héroe'), (12.58, 'caminaba'), (13.0, 'ahí;')],
        [(13.46, 'tocabas'), (13.7, 'un'), (13.88, 'edificio,'), (14.26, 'y'), (14.38, 'lo'), (14.5, 'atacaba.')],
        [(14.9, 'Eran'), (15.28, '24'), (15.86, 'aldeas,'), (16.42, '72'), (17.02, 'estrellas'), (17.92, 'y'), (18.08, 'cofres'), (18.4, 'de'), (18.56, 'premio.')],
        [(19.18, 'El'), (19.24, 'truco:'), (19.78, 'romper'), (20.0, 'los'), (20.24, 'edificios'), (20.5, 'de'), (20.6, 'fuegos'), (20.74, 'artificiales,')],
        [(21.34, 'y'), (21.4, 'la'), (21.52, 'aldea'), (21.76, 'se'), (21.86, 'caía'), (22.12, 'entera.')],
        [(22.72, 'Y'), (23.02, 'este'), (23.14, 'año'), (23.32, 'ya'), (23.52, 'está'), (23.66, 'en'), (23.8, 'el'), (23.88, 'juego:'), (24.24, 'entrá,'), (24.45, 'fijate'), (24.68, 'qué'), (24.92, 'premios'), (25.22, 'trae.')],
        [(25.7, '¿Lo'), (25.82, 'jugaste'), (26.06, 'en'), (26.14, '2024?'), (26.84, 'Contame…')],
    ],
    keywords=['raro', 'héroe', 'dedo', 'desafío', 'controla', 'caza', 'enero', 'primera', 'navidad', '2024', 'piso', 'caminaba', 'edificio', 'atacaba',
              '24', 'aldeas', '72', 'estrellas', 'cofres', 'truco', 'fuegos', 'artificiales', 'entera', 'premios', 'jugaste', 'clash', 'clans'],
    shots=[
        dict(t0=0, t1=('s', 1, 0), src=EN, s0=0.5, mode='full', a=(700, 300, 560), b=(640, 290, 470)),
        dict(t0=('s', 1, 0), t1=('s', 1, .45), src=SN, s0=24.0, mode='full', a=(480, 230, 440), b=(165, 240, 400)),
        dict(t0=('s', 1, .45), t1=('s', 2, 0), src=SN, s0=29.9, speed=0.4, mode='full', a=(660, 300, 520), b=(660, 260, 400)),
        dict(t0=('s', 2, 0), t1=('s', 3, 0), src=EN, s0=22.0, mode='full', a=(520, 260, 560), b=(560, 250, 470)),
        dict(t0=('s', 3, 0), t1=('s', 4, 0), src=art('humor_barbaro_rey_asustados.jpg'), mode='full', a=(0.35, .5, 1), b=(0.6, .5, .85)),
        dict(t0=('s', 4, 0), t1=('s', 5, 0), src=SB, s0=13.3, mode='full', a=(600, 210, 430), b=(620, 190, 360)),
        dict(t0=('s', 5, 0), t1=('s', 6, 0), src=SB, s0=16.2, mode='full', a=(540, 190, 400), b=(560, 190, 320)),
        dict(t0=('s', 6, 0), t1=('s', 7, 0), src=ES, s0=47.8, speed=0.25, mode='full', a=(425, 150, 330), b=(425, 120, 250), blur=[(240, 26, 362, 64)]),
        dict(t0=('s', 7, 0), t1=('s', 9, 0), src=ES, s0=39.5, speed=1.9, mode='full', a=(330, 210, 384), b=(330, 230, 300)),
        dict(t0=('s', 9, 0), t1=('s', 10, 0), src=SN, s0=4.5, mode='full', a=(560, 300, 560), b=(620, 280, 450)),
        dict(t0=('s', 10, 0), t1=99, src=SN, s0=30.2, speed=0.3, mode='full', a=(660, 270, 400), b=(640, 296, 592)),
    ],
    stickers=[
        dict(t0=0.9, t1=('s', 1, 0), path=KIT + 'estatua_rey_barbaro.png', h=720, y=960, x=540),
        dict(t0=5.9, t1=('s', 3, 0), path=KIT + 'boton_eventos_calendario.png', h=360, y=930, x=540),
        dict(t0=18.0, t1=('s', 7, 0), path=KIT + 'cofre_madera_hierro.png', h=420, y=930, x=540),
        dict(t0=24.2, t1=('s', 10, 0), path=KIT + 'boton_eventos_calendario.png', h=340, y=930, x=540),
    ],
    pills=[
        dict(t0=5.9, t1=7.3, text='“CONTROLA LA CAZA”', color=(225, 50, 40), y=330, size=80),
        dict(t0=7.3, t1=('s', 3, 0), text='23/12 AL 1/1', color=(40, 150, 60), y=330, size=90),
        dict(t0=9.4, t1=('s', 4, 0), text='NAVIDAD 2024', color=(225, 50, 40), y=330, size=90),
        dict(t0=15.28, t1=16.4, text='24 ALDEAS', color=(40, 110, 220), y=330, size=90),
        dict(t0=16.42, t1=('s', 7, 0), text='72 ESTRELLAS', color=(220, 150, 20), y=330, size=90),
        dict(t0=20.5, t1=('s', 8, .9), text='FUEGOS ARTIFICIALES', color=(150, 60, 200), y=330, size=80),
        dict(t0=24.2, t1=('s', 10, 0), text='¡ENTRÁ Y FIJATE!', color=(40, 150, 60), y=330, size=90),
    ],
))

if __name__ == '__main__':
    V.main(cfg, '/tmp/vozoff_heroe-dedo')
