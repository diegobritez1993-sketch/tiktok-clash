"""TikTok (¿sabías que? / Supercell, domingo 20:00): los que hacen Clash son menos de 900.
Datos (resultados financieros 2025 de Supercell, publicados el 10/02/2026, vía Outlook Respawn 11/02/2026):
- Facturación 2025: 2.650 millones de euros (≈ 3.010 millones de dólares), -4%.
- Empleados a fin de 2025: 890 (+30% interanual).
- ~290 millones de jugadores activos por mes en todo su catálogo.
Cuenta propia: 2.650 / 890 ≈ 2,98 millones de euros por empleado.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, resultados 2025 (feb. 2026)"
EP = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("LOS QUE HACEN", "w"), ("CLASH SON", "w"), ("MENOS DE 900", "y")],
         sizes=(130, 140, 150), card=K + "arte_aniversario_fiesta.jpg", card_y=1420, dur=4.5, color=4,
         sticker=K + "duende_con_bolsa.png", sticker_h=360, sticker_x=870, sticker_y=1700, sticker_t=1.0,
         vo="Supercell, la que hace Clash, es menos de novecientas personas. Y mirá cuánto factura."),
    dict(type="stat", value=890, label="EMPLEADOS", sub="A FIN DE 2025 (+30% EN UN AÑO)", source=SRC,
         dur=4.0, color=1, vo="Ochocientos noventa empleados a fin de dos mil veinticinco."),
    dict(type="stat", value=2650, label="MILLONES DE EUROS", sub="FACTURÓ EN 2025 (≈ US$ 3.010 M)", source=SRC,
         dur=4.5, color=3, sticker=K + "icono_diamante.png", sticker_h=200, sticker_x=880, sticker_y=1560, sticker_t=2.0,
         vo="Y en dos mil veinticinco facturó dos mil seiscientos cincuenta millones de euros."),
    dict(type="list", title="O SEA...", icon="check", step=0.8,
         items=["≈ €3 M POR EMPLEADO", "290 M DE JUGADORES AL MES", "EN TODOS SUS JUEGOS"],
         dur=5.5, color=2,
         card=K + "humor_barbaro_rey_asustados.jpg", card_y=1480, card_t=2.4,
         vo="Casi tres millones por empleado. Y doscientos noventa millones de jugadores por mes."),
    dict(type="question", q=["¿Y VOS CUÁNTO", "LE APORTASTE?"], options=["NADA, SOY F2P", "SOLO EL PASE", "MEJOR NO DIGO"],
         dur=3.5, color=0, sticker=K + "recurso_monedas_turquesa.png", sticker_h=220, sticker_x=900, sticker_y=1820,
         sticker_t=1.4, vo="¿Y vos cuánto le aportaste? Comentá."),
    dict(type="outro", dur=2.5, color=5),
], title="Supercell: menos de 900 empleados",
   bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg",
            K + "arte_aniversario_fiesta.jpg", "capturas/menu_eventos_1.jpg"])

if __name__ == "__main__":
    main(EP)
