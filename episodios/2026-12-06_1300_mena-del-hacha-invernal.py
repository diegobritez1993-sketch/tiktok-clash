"""TikTok (tips, domingo 13:00): ¿cuánta mena te come el Hacha invernal?
Datos (Supercell, blog oficial "An all-new Equipment rarity is coming to Clash of Clans", 17/11/2026):
- Hacha invernal (primer equipo legendario, del Rey bárbaro) al nivel 33: 79.760 mena brillante, 5.100 reluciente,
  705 estelar.
- Épicas futuras al máximo: 430 estelar (antes 480) y 3.550 reluciente (antes 3.720); brillante igual.
- Ingreso promedio de mena estelar de TH16+ activos (14+ días al mes): 98 en marzo -> 203 en septiembre.
- Forjado: Supercell, blog oficial "The Winter Hunt Has Begun!" (01/12/2026): evento de forjado 9-23/12.
Cuenta propia: 705 / 203 ≈ 3,5 meses.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (17/11/2026)"
EP = Episode([
    dict(type="hook", kicker="MIÉRCOLES 9: FORJADO", lines=[("¿CUÁNTA MENA", "w"), ("TE COME EL", "w"), ("HACHA INVERNAL?", "y")],
         sizes=(140, 140, 120), card="capturas/equipo_flecha_congelada.jpg", card_y=1420, dur=4.0, color=1,
         sticker=K + "barbaro_realista_espada.png", sticker_h=380, sticker_x=870, sticker_y=1700, sticker_t=1.0,
         vo="El miércoles se forja el Hacha invernal. ¿Cuánta mena te come?"),
    dict(type="list", title="AL NIVEL 33 TE PIDE:", icon="star", step=0.9,
         items=["79.760 MENA BRILLANTE", "5.100 MENA RELUCIENTE", "705 MENA ESTELAR"],
         source=SRC, dur=5.5, color=5,
         vo="Al máximo: casi ochenta mil brillante, cinco mil cien reluciente y setecientas cinco estelar."),
    dict(type="change", name="ÉPICAS NUEVAS AL MÁXIMO", label="MENA ESTELAR", before="480", after="430",
         note="Reluciente: de 3.720 a 3.550", up=False, source=SRC, dur=4.5, color=2,
         sticker=K + "runa_naranja_brillante.png", sticker_h=220, sticker_x=880, sticker_y=1560, sticker_t=2.0,
         vo="Ojo: las épicas nuevas bajan de cuatrocientas ochenta a cuatrocientas treinta de estelar."),
    dict(type="alert", lines=[("≈ 3,5 MESES", "y"), ("DE ESTELAR", "w")], sizes=(130, 110),
         sub="CON 203 POR MES (PROM. TH16+)", source=SRC, dur=5.0, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=340, sticker_x=540, sticker_y=1560, sticker_t=1.6,
         vo="Un jugador activo junta unas doscientas tres por mes. O sea, tres meses y medio de estelar."),
    dict(type="question", q=["¿GUARDÁS ESTELAR", "PARA EL HACHA?"], options=["¡SÍ, TODA!", "SIGO CON MIS ÉPICAS"],
         dur=3.5, color=3, sticker=K + "estatua_rey_barbaro.png", sticker_h=240, sticker_x=900, sticker_y=1800,
         sticker_t=1.4, vo="¿Vos guardás estelar para el hacha? Comentá."),
    dict(type="outro", dur=2.5, color=4),
], title="¿Cuánta mena te come el Hacha invernal?",
   bg_pool=["capturas/equipo_flecha_congelada.jpg", "capturas/heroe_reina_stats.jpg",
            K + "arte_coliseo_en_las_nubes.jpg", "capturas/lista_mejoras.jpg"])

if __name__ == "__main__":
    main(EP)
