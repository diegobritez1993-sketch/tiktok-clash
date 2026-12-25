"""TikTok + Short (trivia corta, viernes 25/12 18:00, Navidad): Dragón eléctrico y Montadragones.
Datos (consultados el 25/12/2026):
- Nombres en español del juego: "Dragón eléctrico" y "Montadragones": Supercell, blog oficial en español
  "Ajustes de equilibrio de julio" (13/07/2026) y "Destrucción desde lo alto" (Montadragones).
- El rayo del Dragón eléctrico encadena hasta 5 objetivos: Supercell, "The Electro Dragon is here to wreak devastation" (08/06/2018).
- Al morir, el Dragón eléctrico suelta una última lluvia de rayos: mismo blog (08/06/2018).
- El dragón del Montadragones es una máquina ("vuelo mecánico", con forma de dragón, piloto esqueleto): Supercell,
  "Destrucción desde lo alto" (blog en español); Clash of Clans Wiki "Dragon Rider".
No repite: #53/#69 preguntaban espacios del Dragón (20) y del P.E.K.K.A; ninguna trivia anterior de estas dos tropas.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¡FELIZ NAVIDAD, CLASHERO!", lines=[("TRIVIA DE", "w"), ("DRAGONES", "w"), ("SOLO EL 1% ACIERTA", "y")],
         sizes=(150, 170, 120), card=K + "humor_mago_bana_bebe_dragon.jpg", card_y=1430, dur=4.5, color=1,
         sticker=K + "dragon_gris_volando.png", sticker_h=320, sticker_x=850, sticker_y=1740, sticker_t=1.0,
         vo="¡Feliz Navidad! Trivia de dragones: solo el uno por ciento acierta estas tres."),
    dict(type="trivia", q=["¿A CUÁNTOS OBJETIVOS", "SALTA EL RAYO DEL", "DRAGÓN ELÉCTRICO?"],
         options=["A) A 3", "B) A 5", "C) A 8"], answer=1,
         source="Supercell, blog oficial (08/06/2018)", dur=6.5, color=4,
         sticker=K + "fuente_dragon_verde.png", sticker_h=250, sticker_x=880, sticker_y=1760, sticker_t=1.0,
         vo="Primera: ¿a cuántos objetivos puede saltar el rayo del Dragón eléctrico?"),
    dict(type="trivia", q=["¿QUÉ HACE EL", "DRAGÓN ELÉCTRICO", "AL MORIR?"],
         options=["A) NADA", "B) SE PARTE EN DOS", "C) SUELTA RAYOS"], answer=2,
         source="Supercell, blog oficial (08/06/2018)", dur=6.5, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=240, sticker_x=880, sticker_y=1770, sticker_t=1.0,
         vo="Segunda: ¿qué hace el Dragón eléctrico cuando muere?"),
    dict(type="trivia", q=["¿DE QUÉ ESTÁ HECHO", "EL DRAGÓN DEL", "MONTADRAGONES?"],
         options=["A) ES DE VERDAD", "B) ES UNA MÁQUINA", "C) ES DE HIELO"], answer=1,
         source="Supercell, blog oficial: Destrucción desde lo alto", dur=6.5, color=2,
         sticker=K + "esqueleto_casco_aviador.png", sticker_h=250, sticker_x=870, sticker_y=1770, sticker_t=1.0,
         vo="Última: el dragón del Montadragones, ¿de qué está hecho?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de dragones",
   bg_pool=[K + "arte_aniversario_fiesta.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
