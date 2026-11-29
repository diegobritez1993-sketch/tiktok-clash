"""TikTok (historia de Clash, domingo 13:00): así nació el Pase de oro (el martes 1/12 arranca uno nuevo).
Fuentes (consultadas el 29/11/2026):
- Android Authority, "Clash of Clans new Seasonal Challenges explained" (02/04/2019): pase gratis 15 premios, Pase de oro
  30 premios, 4,99 USD.
- PocketGamer.biz, "New Clash of Clans Gold Pass leads to $27m in revenue in one week" (10/04/2019, datos de Sensor Tower).
- Sportskeeda, "Supercell hikes Clash of Clans Gold Pass price": desde julio 2023, 6,99 USD.
- Supercell, blog oficial "Big Changes are coming to Gold Pass!" (16/02/2026): desde el 1/3/2026 tareas diarias en vez
  de desafíos, 8 tareas siempre disponibles, elegís entre 2 premios, se quita el bono por comprar seguido.
- clashscout.gg: la temporada termina el 30/11 y la nueva arranca el 1/12/2026.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="EL MARTES ARRANCA UNO NUEVO", lines=[("ASÍ NACIÓ", "w"), ("EL PASE", "w"), ("DE ORO", "y")],
         sizes=(130, 150, 170), card="capturas/aldea_nueva_interfaz.jpg", card_y=1420, dur=3.5, color=4,
         sticker=K + "cofre_madera_hierro.png", sticker_h=340, sticker_x=860, sticker_y=1700, sticker_t=1.0,
         vo="El martes arranca un Pase de oro nuevo. ¿Sabés cómo nació?"),
    dict(type="versus", title="ABRIL 2019: PREMIOS", left=("GRATIS", "15"), right=("CON PASE", "30"),
         source="Android Authority (02/04/2019)", dur=4.0, color=1,
         vo="Llegó en abril de dos mil diecinueve: quince premios gratis, o treinta con el pase."),
    dict(type="stat", value=27, suffix=" MILLONES", label="DE DÓLARES EN 1 SEMANA", sub="estimación de Sensor Tower",
         source="PocketGamer.biz (10/04/2019)", dur=3.5, color=3,
         sticker=K + "duende_con_bolsa.png", sticker_h=360, sticker_x=850, sticker_y=1500, sticker_t=1.2,
         vo="Y Clash facturó unos veintisiete millones de dólares en una semana."),
    dict(type="change", name="PASE DE ORO", label="PRECIO", before="4,99 USD", after="6,99 USD", up=True,
         note="en 2019 · desde julio de 2023", source="PocketGamer.biz (2019); Sportskeeda (2023)", dur=4.5, color=0,
         vo="Costaba cuatro noventa y nueve. En dos mil veintitrés pasó a seis noventa y nueve."),
    dict(type="list", title="MARZO 2026: CAMBIÓ TODO", icon="check", step=0.7,
         items=["TAREAS DIARIAS, NO DESAFÍOS", "8 TAREAS SIEMPRE ABIERTAS", "ELEGÍS ENTRE 2 PREMIOS",
                "CHAU BONO POR COMPRA SEGUIDA"],
         source="Supercell, blog oficial (16/02/2026)", dur=4.5, color=2,
         vo="Y en marzo de este año cambió todo: tareas diarias, y elegís entre dos premios."),
    dict(type="question", q=["¿LO COMPRÁS", "TODOS LOS MESES?"], options=["SIEMPRE", "A VECES", "NUNCA"],
         dur=3.5, color=5, vo="¿Y vos lo comprás todos los meses? Comentá."),
    dict(type="outro", dur=2.5, color=4),
], title="Así nació el Pase de oro",
   bg_pool=["capturas/menu_eventos_1.jpg", "capturas/evento_racha_premios_1.jpg",
            "capturas/aldea_nueva_interfaz.jpg", "capturas/boton_tienda.jpg"])

if __name__ == "__main__":
    main(EP)
