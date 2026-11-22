"""TikTok (tips / cosas que pocos saben, domingo 13:00): la nueva interfaz, dónde quedó cada cosa.
Fuentes (consultadas el 22/11/2026):
- Supercell, blog oficial "We've revamped the Clash of Clans User Interface" (08/10/2026): botón de batalla abajo a la
  izquierda con registro de batallas, editar ejército, espada en llamas para venganza y ojo para repetición en vivo;
  botón de construir abajo a la derecha con pestañas (edificios y héroes, mejoras de ejército = ex Laboratorio,
  equipamiento = ex Herrería, mascotas = ex Casa de mascotas); edificios nuevos salen de la Tienda; ajustes y buzón dentro
  del perfil; "Can I switch back to the old User Interface? No."
- Supercell, blog oficial "A Word on the new Home Village Screen" (15/10/2026): la barra de experiencia "It's not gone.
  It moved to your Profile."; filtros que se reinician y escala: "looking into it".
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (08/10/2026)"
EP = Episode([
    dict(type="hook", kicker="NUEVA INTERFAZ", lines=[("¿DÓNDE", "w"), ("QUEDÓ", "y"), ("TODO?", "y")],
         sizes=(150, 150, 170), dur=3.5, color=1,
         card="capturas/aldea_nueva_interfaz.jpg", card_y=1420,
         vo="¿No encontrás nada con la nueva interfaz? Te lo explico."),
    dict(type="list", title="AHORA VA EN CONSTRUIR", icon="check", step=0.7,
         items=["EL LABORATORIO", "LA HERRERÍA", "LAS MASCOTAS", "EDIFICIOS NUEVOS"],
         source=SRC, dur=4.5, color=3,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=250, sticker_x=930, sticker_y=1500, sticker_t=2.6,
         vo="Laboratorio, herrería, mascotas y edificios nuevos: todo en el botón de construir."),
    dict(type="versus", title="BARRA DE EXPERIENCIA", left=("ANTES", "ARRIBA"), right=("AHORA", "PERFIL"),
         source="Supercell, blog oficial (15/10/2026)", dur=3.5, color=4,
         vo="¿Y la barra de experiencia? No se borró: está en tu perfil."),
    dict(type="list", title="BOTÓN DE BATALLA", icon="star", step=0.7,
         items=["REGISTRO DE BATALLAS", "EDITAR EJÉRCITO", "ESPADA EN LLAMAS: VENGANZA", "OJO: REPE EN VIVO"],
         source=SRC, dur=4.5, color=0,
         sticker=K + "boton_batalla_oficial.png", sticker_h=200, sticker_x=900, sticker_y=1460, sticker_t=2.8,
         vo="En batalla tenés el registro y el ejército. La espada en llamas es venganza, y el ojo, repe en vivo."),
    dict(type="alert", lines=[("¿VOLVER A", "w"), ("LA VIEJA?", "y")], sub="SUPERCELL DICE QUE NO",
         source=SRC, dur=3.5, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=400, sticker_x=820, sticker_y=1560, sticker_t=1.3,
         vo="¿Se puede volver a la vieja? Supercell dice que no."),
    dict(type="question", q=["¿TE GUSTA LA", "NUEVA INTERFAZ?"], options=["SÍ", "NO", "ME ACOSTUMBRO"],
         dur=3.5, color=5, vo="¿Te gusta la nueva o extrañás la vieja? Comentá."),
    dict(type="outro", dur=2.5, color=1),
], title="Nueva interfaz: dónde quedó todo", bg_pool=["capturas/aldea_nueva_interfaz.jpg", "capturas/lista_mejoras.jpg",
                                                       K + "arte_aniversario_paisaje.jpg", "capturas/lista_mejoras_filtro.jpg"])

if __name__ == "__main__":
    main(EP)
