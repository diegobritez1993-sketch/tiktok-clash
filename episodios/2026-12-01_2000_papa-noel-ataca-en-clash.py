"""TikTok (¿sabías que? / historia, martes 20:00): La sorpresa de Papá Noel, el hechizo navideño que va y vuelve.
Fuentes (consultadas el 01/12/2026):
- Sportskeeda, "Santa's Surprise spell: what it does" (2024): introducido en diciembre de 2012; 5 regalos; 2 espacios;
  volvió del 24 al 31/12/2024.
- IBTimes (22/12/2016): vuelve como primer regalo de la Navidad 2016.
- Supercell, notas oficiales en español "Actualización de diciembre" (12/12/2022): "La sorpresa de Papá Noel" regresa;
  trineo tirado por cerdos; el botín de cada regalo que cae en la aldea defensora baja de 5.000 a 1.000 de elixir.
Este diciembre no está confirmado que vuelva: la pregunta es para comentarios.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("PAPÁ NOEL", "r"), ("TAMBIÉN", "w"), ("ATACA EN CLASH", "y")],
         sizes=(150, 120, 120), card="capturas/aldea_nueva_interfaz.jpg", card_y=1420, dur=3.5, color=0,
         sticker=K + "cofre_rosa_hexagono.png", sticker_h=320, sticker_x=870, sticker_y=1700, sticker_t=1.0,
         vo="¿Sabías que Papá Noel también ataca en Clash? Con un hechizo."),
    dict(type="stat", value=2012, nosep=True, label="LA SORPRESA DE PAPÁ NOEL", sub="hechizo de Navidad, por tiempo limitado",
         source="Sportskeeda (2024)", dur=4.0, color=3,
         vo="Se llama La sorpresa de Papá Noel, y apareció en diciembre de dos mil doce."),
    dict(type="list", title="CÓMO FUNCIONA", icon="check", step=0.7,
         items=["TIRA 5 REGALOS AL AZAR", "COMO UN RAYO MÁS DÉBIL", "OCUPA 2 ESPACIOS", "UN TRINEO... ¡CON CERDOS!"],
         source="Sportskeeda; Supercell (12/12/2022)", dur=5.0, color=2,
         sticker=K + "hechizo_pocion_rosa_pulpo.png", sticker_h=280, sticker_x=880, sticker_y=1650, sticker_t=2.2,
         vo="Tira cinco regalos al azar, como un rayo más débil. Y en dos mil veintidós lo trajo un trineo con cerdos."),
    dict(type="change", name="CADA REGALO EN TU ALDEA", label="ELIXIR QUE TE DEJA", before="5.000", after="1.000", up=False,
         note="los regalos quedan en la aldea del defensor", source="Supercell, notas oficiales (12/12/2022)", dur=4.5, color=1,
         vo="Y los regalos quedan en tu aldea: antes daban cinco mil de elixir, ahora mil."),
    dict(type="question", q=["¿QUERÉS QUE", "VUELVA ESTA", "NAVIDAD?"], options=["SÍ, YA", "ME DA IGUAL", "NO"],
         dur=4.0, color=5, vo="Volvió en dos mil dieciséis y en dos mil veinticuatro. ¿Querés que vuelva?"),
    dict(type="outro", dur=2.5, color=0),
], title="Papá Noel ataca en Clash",
   bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/menu_eventos_2.jpg",
            K + "arte_aniversario_fiesta.jpg", "capturas/boton_batalla.jpg"])

if __name__ == "__main__":
    main(EP)
