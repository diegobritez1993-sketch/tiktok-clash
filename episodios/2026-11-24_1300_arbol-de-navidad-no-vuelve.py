"""TikTok (¿sabías que? / tip, martes 13:00): el árbol de Navidad de tu aldea es único y no vuelve.
Fuentes (consultadas el 24/11/2026):
- GameRevolution, guía "Clash of Clans Christmas Tree (Clashmas) year history" (2023): colecciones de árboles
  "going back all the way to 2012"; árboles distintos cada año (2019 azul con copo, 2022 rojo y blanco).
- AllClash, "Seasonal Obstacles Guide": aparecen al azar, "you can't move them around", "they won't disappear when the
  event ends", "only spawn once in a lifetime", "no chance that somebody today could get the Christmas Tree from 2014 or 2015";
  el borde exterior de 3 casillas donde no se construye.
- iTechPost 22/12/2016: llenar la aldea para que salgan en el borde (pasto de afuera) y queden para siempre.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("TU ÁRBOL", "w"), ("DE NAVIDAD", "y"), ("ES ÚNICO", "y")],
         sizes=(140, 140, 150), dur=3.5, color=3,
         card="capturas/aldea_nueva_interfaz.jpg", card_y=1420,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=360, sticker_x=880, sticker_y=1650, sticker_t=1.2,
         vo="¿Sabías que tu árbol de Navidad no vuelve nunca más?"),
    dict(type="hook", kicker="UNO DISTINTO CADA AÑO", lines=[("DESDE", "w"), ("2012", "y"), ("CADA DICIEMBRE", "w")],
         sizes=(130, 220, 110), source="GameRevolution, historia de los árboles (2023)", dur=3.5, color=1,
         vo="Desde dos mil doce, sale un árbol distinto cada diciembre."),
    dict(type="list", title="LO QUE POCOS SABEN", icon="check", step=0.8,
         items=["APARECE AL AZAR", "NO SE PUEDE MOVER", "SI NO LO SACÁS, QUEDA"],
         source="AllClash, guía de obstáculos de temporada", dur=4.5, color=2,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=360, sticker_x=880, sticker_y=1500, sticker_t=2.8,
         vo="Sale donde quiere, no se mueve y, si no lo sacás, se queda."),
    dict(type="alert", lines=[("¡OJO!", "r"), ("LOS VIEJOS", "w"), ("NO VUELVEN", "y")], sub="EL DE 2014 YA NO LO CONSIGUE NADIE",
         source="AllClash, guía de obstáculos de temporada", dur=4.0, color=0,
         vo="Ojo: los viejos no vuelven. El de dos mil catorce ya nadie lo consigue."),
    dict(type="list", title="TIP PARA GUARDARLO", icon="star", step=0.8,
         items=["LLENÁ TU ALDEA", "PUEDE SALIR EN EL BORDE", "AHÍ NO TE ESTORBA"],
         source="iTechPost (22/12/2016); AllClash", dur=4.0, color=4,
         vo="Tip: con la aldea llena, puede salir en el borde, y ahí no molesta."),
    dict(type="question", q=["¿CUÁNTOS ÁRBOLES", "GUARDÁS VOS?"], options=["NINGUNO", "1 A 3", "MÁS DE 5"],
         dur=3.5, color=5, vo="¿Cuántos árboles de Navidad guardás vos? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="Tu árbol de Navidad es único", bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg",
                                                   K + "arte_coliseo_en_las_nubes.jpg", "capturas/base_th18_antidos_1.jpg"])

if __name__ == "__main__":
    main(EP)
