"""TikTok (novedades confirmadas, viernes 20:00): ¿qué HACE el Hacha invernal? Supercell mostró la habilidad.
Datos (consultados el 11/12/2026):
- Supercell, blog oficial "Fire Up The Forge: It's Time For The Craft Event!" (09/12/2026):
  * Al activarla, el Rey bárbaro invoca una ventisca a su alrededor que ATRAE a las tropas enemigas hacia él y
    les hace daño con el tiempo.
  * Ralentiza el movimiento y los ataques de las tropas enemigas, y los ataques de las defensas cercanas.
  * Más daño y más ralentización cerca del centro.
  * Hasta 3 veces por batalla, con 2 s de espera después de cada ventisca.
  * Evento de forja: del 10/12 08:00 UTC al 22/12 08:00 UTC (05:00 de Paraguay), desde Ayuntamiento 8.
- Supercell había anunciado el 08/12 en X que el evento se retrasaba; arrancó el 10/12 (Clash Ninja en X, blog 09/12).
No repite: #49 (anuncio/pase), #84 (mena), #90 (humor), #93 (cómo sumar puntos). Acá: qué hace en batalla.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (09/12/2026)"
EP = Episode([
    dict(type="hook", kicker="SUPERCELL LO MOSTRÓ", lines=[("¿QUÉ HACE", "w"), ("EL HACHA", "y"), ("INVERNAL?", "y")],
         sizes=(140, 170, 170), card=K + "humor_rey_espejo_manga.jpg", card_y=1430, dur=4.0, color=1,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=360, sticker_x=870, sticker_y=1720, sticker_t=1.0,
         vo="Todos hablan del Hacha invernal, pero ¿qué hace de verdad? Supercell lo mostró."),
    dict(type="alert", lines=[("UNA VENTISCA", "w"), ("QUE ATRAE A", "y"), ("LAS TROPAS", "y")], sizes=(120, 120, 120),
         sub="LAS ENEMIGAS VAN HACIA EL REY", source=SRC, dur=4.5, color=5,
         sticker=K + "yeti_azul_con_canasta.png", sticker_h=260, sticker_x=870, sticker_y=1480, sticker_t=1.6,
         vo="El Rey arma una ventisca que atrae a las tropas enemigas hacia él y las va dañando."),
    dict(type="list", title="ADEMÁS RALENTIZA", icon="down", step=0.8,
         items=["TROPAS ENEMIGAS: MÁS LENTAS", "SUS ATAQUES: MÁS LENTOS", "DEFENSAS CERCANAS TAMBIÉN",
                "EN EL CENTRO, PEGA MÁS"],
         source=SRC, dur=6.0, color=2,
         vo="Además frena a las tropas enemigas y sus ataques, y también a las defensas cercanas. En el centro pega más fuerte."),
    dict(type="stat", title="LA PODÉS USAR", value=3, prefix="", suffix="", label="VECES POR BATALLA",
         sub="CON 2 SEGUNDOS DE ESPERA", source=SRC, dur=4.5, color=4,
         sticker=K + "barbaro_realista_espada.png", sticker_h=300, sticker_x=870, sticker_y=1480, sticker_t=1.4,
         vo="Y la podés usar hasta tres veces por batalla, con dos segundos de espera."),
    dict(type="question", q=["¿EL HACHA ROMPE", "EL JUEGO?"], options=["SÍ, ESTÁ ROTA", "NORMAL", "LA REINA ES MEJOR"],
         dur=4.5, color=0,
         vo="¿Vos qué decís? ¿Está rota o es normal? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="Qué hace el Hacha invernal",
   bg_pool=[K + "arte_coliseo_en_las_nubes.jpg", "capturas/menu_eventos_1.jpg",
            K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
