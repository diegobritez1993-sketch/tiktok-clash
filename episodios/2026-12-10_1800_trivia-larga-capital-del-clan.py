"""TRIVIA LARGA (YouTube 16:9) — Capital del clan. Jueves 10/12/2026 18:00.
Fuentes (consultadas el 10/12/2026), blog oficial de Supercell en español:
- "Capital del clan y la Forja": el distrito más alto es la "Cima de la Capital"; para entrar hace falta Ayuntamiento 6;
  la Forja produce Oro de la capital a diario; las mejoras en la capital son instantáneas (las hace el gran constructor).
- "Asaltos de la Capital del clan": 5 ataques por fin de semana; destruir un distrito da UN ataque extra, solo uno por
  fin de semana de asaltos.
No repite: #64 (día de inicio, 5 ataques, oro por edificios) ni #32 (año 2022).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
CF = "Supercell, blog oficial \"Capital del clan y la Forja\""
AS = "Supercell, blog oficial \"Asaltos de la Capital del clan\""
EP = TriviaLarga(
    title="Trivia larga: Capital del clan",
    intro=dict(kicker="SOLO EL 1% ACIERTA LAS 5", lines=[("¿CONOCÉS", "w"), ("LA CAPITAL", "y"), ("DEL CLAN?", "w")],
               vo="Trivia de Clash. Cinco preguntas sobre la Capital del clan. ¿Te animás?",
               sticker=K + "maquina_dirigible_barril_rojo.png", bg=K + "arte_coliseo_en_las_nubes.jpg"),
    preguntas=[
        dict(q="¿CÓMO SE LLAMA EL DISTRITO MÁS ALTO DE LA CAPITAL?",
             options=["TORRE DEL CLAN", "CIMA DE LA CAPITAL", "VALLE DEL REY"], answer=1,
             vo="Pregunta uno. ¿Cómo se llama el distrito más alto de la Capital? ¿Torre del clan, Cima de la Capital o Valle del rey?",
             dato="La Cima de la Capital: ahí está el Ayuntamiento de la capital",
             vo_dato="¡La be! La Cima de la Capital, con el Ayuntamiento de la capital en el centro.",
             source=CF, sticker=K + "edificio_rojo_dorado_espadas.png",
             bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="¿DESDE QUÉ AYUNTAMIENTO PODÉS ENTRAR A LA CAPITAL?",
             options=["EL 4", "EL 6", "EL 9"], answer=1,
             vo="Pregunta dos. ¿Desde qué Ayuntamiento podés entrar a la Capital del clan? ¿El cuatro, el seis o el nueve?",
             dato="Desde el Ayuntamiento 6 ya podés ir a la Capital",
             vo_dato="¡La be! Desde el Ayuntamiento seis.",
             source=CF, sticker=K + "maquina_dirigible_barril_rojo.png",
             bg="capturas/aldea_nueva_interfaz.jpg"),
        dict(q="¿QUÉ EDIFICIO TE DA ORO DE LA CAPITAL TODOS LOS DÍAS?",
             options=["LA FORJA", "EL LABORATORIO", "LA HERRERÍA"], answer=0,
             vo="Pregunta tres. ¿Qué edificio te da Oro de la capital todos los días? ¿La Forja, el Laboratorio o la Herrería?",
             dato="La Forja: fabrica Oro de la capital a diario",
             vo_dato="¡La a! La Forja, que fabrica Oro de la capital todos los días.",
             source=CF, sticker=K + "recurso_monedas_turquesa.png",
             bg=K + "arte_aniversario_paisaje.jpg"),
        dict(q="¿CUÁNTO TARDAN LAS MEJORAS EN LA CAPITAL?",
             options=["SON INSTANTÁNEAS", "UN DÍA", "UNA SEMANA"], answer=0,
             vo="Pregunta cuatro. Cuando el clan junta el oro, ¿cuánto tarda una mejora en la Capital? ¿Es instantánea, un día o una semana?",
             dato="Son instantáneas: el gran constructor la hace al toque",
             vo_dato="¡La a! Son instantáneas: el gran constructor la hace al toque.",
             source=CF, sticker=K + "estatua_maestro_constructor.png",
             bg=K + "arte_aniversario_fiesta.jpg"),
        dict(q="¿CUÁNTOS ATAQUES EXTRA PODÉS GANAR POR FIN DE SEMANA DE ASALTOS?",
             options=["UNO SOLO", "TRES", "ILIMITADOS"], answer=0,
             vo="Pregunta cinco, la última. ¿Cuántos ataques extra podés ganar en un fin de semana de asaltos? ¿Uno solo, tres o ilimitados?",
             dato="Uno solo: destruís un distrito y ganás 1 ataque extra por finde",
             vo_dato="¡La a! Uno solo. Destruís un distrito y ganás un ataque extra por fin de semana.",
             source=AS, sticker=K + "cofre_madera_hierro.png",
             bg=K + "arte_batalla_esqueletos_bruja.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje y suscribite para más trivias de Clash.",
    thumb=dict(lines=[("¿CONOCÉS", "w"), ("LA CAPITAL?", "y")], sticker=K + "maquina_dirigible_barril_rojo.png",
               bg=K + "arte_coliseo_en_las_nubes.jpg"),
)

if __name__ == "__main__":
    main(EP)
