"""TikTok (novedades / esports, martes 13:00): ¿quién ganó el Mundial de Clash 2026?
Datos (consultados el 08/12/2026):
- Finales del Mundial (Clash of Clans World Championship) 14-15/11/2026, 8 equipos, doble eliminación, bolsa US$700.000.
- Campeón: Tribe Gaming (US$300.000). Gran final contra ZOOS Esports con reinicio de llave: ZOOS ganó la primera 13-12
  y Tribe ganó la segunda 13-12. 2º ZOOS (US$150.000), 3º FuChing NO.1 (US$80.000).
  Tribe entró por el clasificatorio de última oportunidad (Last Chance Qualifier).
  Fuente: players.com.ua (16/11/2026); esportslens.com (fechas, 8 equipos, doble eliminación).
- Tribe Gaming bicampeón (2025 y 2026); el Mundial vuelve en 2027 (post de @CoCEsports).
  Fuente: clashofclans-dicas.com (nov. 2026).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "players.com.ua (16/11/2026)"
EP = Episode([
    dict(type="hook", kicker="MUNDIAL DE CLASH", lines=[("¿QUIÉN GANÓ", "w"), ("EL MUNDIAL", "y"), ("DE CLASH?", "y")],
         sizes=(140, 160, 160), card=K + "arte_coliseo_en_las_nubes.jpg", card_y=1430, dur=3.6, color=1,
         sticker=K + "medalla_dorada_rombo.png", sticker_h=280, sticker_x=880, sticker_y=1740, sticker_t=1.0,
         vo="¿Sabés quién ganó el Mundial de Clash? La final fue de infarto."),
    dict(type="stat", title="FINALES 14-15 NOV.", value=300000, prefix="US$ ", suffix="", label="PARA EL CAMPEÓN",
         sub="BOLSA TOTAL: US$ 700.000", source=SRC, dur=4.0, color=4,
         sticker=K + "icono_diamante.png", sticker_h=240, sticker_x=880, sticker_y=1650, sticker_t=1.4,
         vo="Había setecientos mil dólares en juego. Trescientos mil para el campeón."),
    dict(type="list", title="UNA FINAL DE LOCOS", icon="star", step=0.9,
         items=["ZOOS GANÓ LA 1ª: 13-12", "HUBO QUE REPETIR LA FINAL", "TRIBE GANÓ LA 2ª: 13-12", "¡POR UNA ESTRELLA!"],
         source=SRC, dur=6.5, color=0,
         vo="Zoos ganó la primera final trece a doce. Hubo revancha, y Tribe ganó trece a doce. ¡Por una estrella!"),
    dict(type="alert", lines=[("TRIBE GAMING", "w"), ("BICAMPEÓN", "y")], sizes=(120, 150),
         sub="GANÓ 2025 Y 2026", source="clashofclans-dicas.com", dur=4.5, color=3,
         sticker=K + "estatua_barbaro_estrella.png", sticker_h=300, sticker_x=540, sticker_y=1540, sticker_t=1.4,
         vo="Tribe Gaming es bicampeón: ganó en dos mil veinticinco y en dos mil veintiséis. ¡Y entró por la repesca!"),
    dict(type="question", q=["VUELVE EN 2027:", "¿QUIÉN GANA?"], options=["TRIBE OTRA VEZ", "ZOOS SE VENGA", "OTRO (COMENTÁ)"],
         source="X oficial @CoCEsports", dur=4.5, color=2,
         vo="El Mundial vuelve en dos mil veintisiete. ¿Quién querés que gane? Comentá."),
    dict(type="outro", dur=2.5, color=5),
], title="Quién ganó el Mundial de Clash",
   bg_pool=[K + "arte_coliseo_en_las_nubes.jpg", "capturas/guerra_desde_chat.jpg",
            K + "arte_batalla_esqueletos_bruja.jpg", "capturas/base_guerra_th18_armada.jpg"])

if __name__ == "__main__":
    main(EP)
