"""TikTok (¿Sabías que? / historia, lunes 20:00): el día que Supercell "se olvidó un cero".
Datos (consultados el 14/12/2026):
- Supercell, blog oficial en español "Evento de la comunidad: desbloqueo de los héroes ilimitados" (24/06/2024):
  evento del 24 al 30/06/2024; 5 objetivos de elixir oscuro saqueado entre toda la comunidad (70, 100, 125, 150 y
  160 mil millones) que sumaban días (1+3+6+9+12 = 31) de héroes ilimitados (usarlos mientras se mejoran) desde el 1/7.
- Sportskeeda, "Clash of Clans players can enjoy 31 days of Unlimited Heroes due to a simple mistake": el 26/06/2024
  la cuenta oficial en X anunció los 5 objetivos cumplidos (160 mil millones) en ~2 días; en otro post dijo que se
  "olvidaron de agregar un cero" al poner las metas (la nota aclara que puede haber sido en broma).
- Héroes ilimitados no es permanente: vuelve como evento algunas veces (cocbasedrop.com, 21/07/2026).
No repite: #25 (Superyeti salió por error), #88 (la comunidad le ganó a Supercell con el Pase de oro).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("SUPERCELL", "w"), ("SE OLVIDÓ", "y"), ("UN CERO", "r")],
         sizes=(150, 160, 175), card=K + "humor_rey_espejo_manga.jpg", card_y=1430, dur=3.5, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=360, sticker_x=870, sticker_y=1730, sticker_t=1.0,
         vo="¿Sabías que una vez Supercell se olvidó un cero? Y ganamos todos."),
    dict(type="stat", value=160, label="MIL MILLONES DE ELIXIR OSCURO", sub="META DE TODA LA COMUNIDAD (JUNIO 2024)",
         source="Supercell, blog oficial (24/06/2024)", dur=4.0, color=2,
         vo="En junio de dos mil veinticuatro, la meta era saquear entre todos ciento sesenta mil millones de elixir oscuro."),
    dict(type="versus", title="¿CUÁNTO TARDAMOS?", left=("PLAZO (DÍAS)", "6"), right=("LO LOGRAMOS", "2"),
         source="Sportskeeda; cuenta oficial en X (26/06/2024)", dur=3.5, color=4,
         vo="Había casi una semana de plazo. La comunidad lo logró en dos días."),
    dict(type="alert", lines=[("\"NOS OLVIDAMOS", "w"), ("DE UN CERO\"", "y")], sizes=(110, 130),
         sub="DIJERON EN X (¿EN BROMA?)", source="Sportskeeda (junio 2024)", dur=4.0, color=1,
         sticker=K + "obstaculo_roca_rosa_ojos.png", sticker_h=260, sticker_x=540, sticker_y=1430, sticker_t=1.0,
         vo="¿La explicación? En X dijeron que se olvidaron de agregar un cero. Capaz en broma."),
    dict(type="stat", value=31, label="DÍAS DE HÉROES ILIMITADOS", sub="USARLOS MIENTRAS SE MEJORAN (JULIO 2024)",
         source="Supercell, blog oficial (24/06/2024)", dur=4.0, color=3,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=340, sticker_x=860, sticker_y=1770, sticker_t=1.2,
         vo="¿El premio? Treinta y un días usando a los héroes mientras se mejoraban."),
    dict(type="question", q=["¿HÉROES ILIMITADOS", "PARA SIEMPRE?"], options=["¡SÍ, YA!", "NO, ROMPE EL JUEGO"],
         dur=4.0, color=5,
         vo="¿Y vos? ¿Querés héroes ilimitados para siempre? Comentá."),
    dict(type="outro", dur=2.5, color=0),
], title="Supercell se olvido un cero",
   bg_pool=["capturas/heroe_reina_stats.jpg", K + "arte_aniversario_paisaje.jpg",
            "capturas/lista_mejoras.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
