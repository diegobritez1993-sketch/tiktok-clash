"""TikTok (humor, jueves 20:00): "Este diciembre no gasto nada"... y Clash saca algo cada dos días.
Datos (calendario real de la temporada):
- Supercell, blog oficial "The Winter Hunt Has Begun!" (01/12/2026) + clashscout.gg (calendario dic. 2026):
  Pase de oro 1/12; aspecto del Rey 5/12, Príncipe 7/12, Campeona 9/12, Reina 11/12, Gran centinela 13/12;
  forjado del Hacha invernal 9-23/12 con pase de la fragua opcional (US$9,99, Supercell 17/11/2026).
No repite: #79 informó las fechas; acá es humor sobre la billetera (sin precios de aspectos, no verificados).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (01/12/2026)"
EP = Episode([
    dict(type="hook", kicker="YO, EL 1 DE DICIEMBRE", lines=[("“ESTE MES", "w"), ("NO GASTO", "y"), ("NADA”", "y")],
         sizes=(130, 170, 170), card=K + "humor_rey_espejo_manga.jpg", card_y=1440, dur=4.0, color=3,
         sticker=K + "icono_diamante.png", sticker_h=240, sticker_x=880, sticker_y=1760, sticker_t=1.0,
         vo="Yo, el primero de diciembre: este mes no gasto nada en Clash."),
    dict(type="list", title="MIENTRAS TANTO, CLASH:", icon="star", step=0.7,
         items=["1/12: PASE DE ORO", "5/12: SKIN DEL REY", "7/12: SKIN DEL PRÍNCIPE",
                "9/12: PASE DE LA FRAGUA", "9/12: SKIN DE LA CAMPEONA"],
         source=SRC, dur=5.5, color=2,
         vo="Y Clash: pase de oro, el Rey lobo, el Príncipe, el pase de la fragua y la Campeona."),
    dict(type="alert", lines=[("MAÑANA 11/12:", "w"), ("SKIN DE LA REINA", "y")], sizes=(110, 110),
         sub="Y EL 13 LA DEL GRAN CENTINELA", source=SRC, dur=4.5, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=320, sticker_x=540, sticker_y=1560, sticker_t=1.2,
         vo="Y mañana sale la de la Reina. El trece, la del Gran centinela."),
    dict(type="versus", title="MI BILLETERA", left=("EL 1/12", "LLENA"), right=("HOY", "VACÍA"),
         dur=4.0, color=4, card=K + "humor_barbaro_rey_asustados.jpg", card_y=1500,
         vo="Mi billetera el primero de diciembre... y mi billetera hoy. Vacía."),
    dict(type="question", q=["¿CUÁNTO GASTASTE", "ESTE DICIEMBRE?"],
         options=["NADA, SOY FUERTE", "SOLO EL PASE", "NO PREGUNTES"], dur=4.5, color=1,
         vo="¿Y vos? ¿Cuánto llevás gastado este diciembre? Comentá."),
    dict(type="outro", dur=2.5, color=5),
], title="Este diciembre no gasto nada",
   bg_pool=[K + "arte_aniversario_fiesta.jpg", "capturas/boton_tienda.jpg",
            "capturas/aldea_nueva_interfaz.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
