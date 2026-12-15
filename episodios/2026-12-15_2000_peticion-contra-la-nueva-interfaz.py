"""TikTok (Lo que dice la comunidad, martes 20:00): ¿odiás la nueva interfaz? Hay una petición para volver atrás.
Datos (consultados el 15/12/2026):
- ipetitions.com, "This isn't what the community wants, do it again!" (creada el 08/10/2026 por "Clashing Clasher",
  dirigida a Supercell e Ilkka Paananen): 352 firmas de 500; pide revertir o revisar la interfaz nueva, dar la opción
  de usar la anterior mientras se mejora, y consultar a la comunidad (encuestas o servidores de prueba) antes de
  cambios grandes; dice que el juego pierde su "magia".
- Clash of Clans Dicas (30/10/2026), basado en un post oficial de Supercell en X: confirmados para noviembre: vuelve la
  animación clásica de subida de nivel, Construir recuerda filtros y orden, se corrige la animación constante de las
  espadas del botón de guerra; en desarrollo sin fecha: tamaño ajustable de botones (tablets) y colores neutros; volver
  al diseño viejo "está descartado" (afirmación del medio, no cita textual de Supercell).
No repite: #52 (dónde quedó todo con la nueva interfaz, tips), #99 (humor volver a Clash).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="LO QUE DICE LA COMUNIDAD", lines=[("¿ODIÁS LA", "w"), ("NUEVA", "y"), ("INTERFAZ?", "y")],
         sizes=(140, 170, 170), card="capturas/aldea_nueva_interfaz.jpg", card_y=1430, dur=3.5, color=0,
         sticker=K + "elefante_enojado.png", sticker_h=340, sticker_x=870, sticker_y=1740, sticker_t=1.0,
         vo="¿Odiás la nueva interfaz de Clash? No sos el único."),
    dict(type="stat", value=350, prefix="+", label="FIRMAS CONTRA LA INTERFAZ", sub="PIDEN VOLVER A LA VIEJA O PODER ELEGIR",
         source="ipetitions.com, petición del 08/10/2026", dur=4.5, color=2,
         vo="Hay una petición en internet, con más de trescientas cincuenta firmas: piden volver a la vieja, o poder elegir."),
    dict(type="list", title="SUPERCELL RESPONDIÓ", icon="check", step=0.8,
         items=["VUELVE LA ANIMACIÓN DE NIVEL", "CONSTRUIR RECUERDA FILTROS", "ESPADAS DE GUERRA QUIETAS",
                "EN CAMINO: BOTONES A MEDIDA"],
         source="Supercell en X, vía Clash of Clans Dicas (30/10/2026)", dur=5.5, color=3,
         sticker=K + "boton_batalla_oficial.png", sticker_h=180, sticker_x=880, sticker_y=1450, sticker_t=3.2,
         vo="Supercell respondió: vuelve la animación al subir de nivel, Construir recuerda tus filtros, y vienen botones ajustables."),
    dict(type="alert", lines=[("¿VUELVE LA", "w"), ("VIEJA?", "r")], sizes=(130, 170),
         sub="SEGÚN MEDIOS DE CLASH: DESCARTADO", source="Clash of Clans Dicas (30/10/2026)", dur=4.0, color=1,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=300, sticker_x=540, sticker_y=1400, sticker_t=1.0,
         vo="¿Y volver a la interfaz vieja? Según los medios de Clash, eso está descartado."),
    dict(type="question", q=["¿VIEJA O", "NUEVA?"], options=["VIEJA, SIN DUDAS", "NUEVA, ME ACOSTUMBRÉ"],
         dur=4.0, color=5,
         vo="¿Y vos? ¿Interfaz vieja o nueva? Comentá."),
    dict(type="outro", dur=2.5, color=4),
], title="Peticion contra la nueva interfaz",
   bg_pool=["capturas/boton_construir.jpg", K + "arte_aniversario_paisaje.jpg",
            "capturas/aldea_nueva_interfaz.jpg", "capturas/boton_perfil.jpg"])

if __name__ == "__main__":
    main(EP)
