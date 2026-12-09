"""TikTok (novedades / lo que dice la comunidad, miércoles 20:00): ¿tu Laboratorio no da abasto en el TH19? Supercell lo admitió.
Datos (consultados el 09/12/2026):
- Supercell, blog oficial "Why is the Lab so busy at Town Hall 19?" (07/12/2026; versión en español
  "¿Por qué está tan saturado el laboratorio con el ayuntamiento de nivel 19?"):
  * Con el TH18 el meta era muy reducido (dominaban los Gólems meteóricos) y otras tropas recibían niveles tarde.
  * En el TH19 sacaron muchas mejoras de tropas a la vez (ej. Yeti nivel 9) para que haya más estrategias desde el día 1.
  * Las mejoras de los escuadrones salieron al mismo tiempo y compiten por el mismo laboratorio.
  * Reconocen que deberían haber sacado las mejoras de escuadrones de forma más gradual.
  * NO hay segundo investigador por ahora (afecta economía y equilibrio).
  * Durante Clashvidad: investigador duende por 1 gema y objetos de eventos para acelerar la investigación.
  * En enero revisan el ritmo de progresión del laboratorio.
No repite: #4 mencionó un "2º investigador" como idea insinuada en octubre; acá es la respuesta oficial (no hay).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, blog oficial (07/12/2026)"
EP = Episode([
    dict(type="hook", kicker="SUPERCELL LO ADMITIÓ", lines=[("¿TU LABORATORIO", "w"), ("NO DA", "y"), ("ABASTO?", "y")],
         sizes=(120, 170, 170), card="capturas/lista_mejoras.jpg", card_y=1430, dur=4.0, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png",
         sticker_h=320, sticker_x=870, sticker_y=1730, sticker_t=1.0,
         vo="¿Tu Laboratorio no da abasto en el Ayuntamiento diecinueve? Supercell lo admitió."),
    dict(type="stat", title="EN EL TH19 TENÉS", value=1, prefix="", suffix="", label="SOLO LABORATORIO",
         sub="PARA TROPAS Y ESCUADRONES", source=SRC, dur=4.5, color=1,
         sticker=K + "libro_atril_purpura.png", sticker_h=300, sticker_x=540, sticker_y=1560, sticker_t=1.4,
         vo="Sacaron muchas mejoras de tropas juntas, y las de los escuadrones pelean por el mismo laboratorio."),
    dict(type="alert", lines=[("“DEBIMOS IR", "w"), ("MÁS DESPACIO”", "y")], sizes=(120, 120),
         sub="ADMITEN QUE FUE MUCHO DE GOLPE", source=SRC, dur=4.5, color=0,
         vo="Ellos mismos dicen que tendrían que haber sacado los escuadrones de a poco."),
    dict(type="list", title="LO QUE VIENE", icon="check", step=0.8,
         items=["2º INVESTIGADOR: NO, POR AHORA", "INVESTIGADOR DUENDE: 1 GEMA", "ACELERADORES EN EVENTOS", "EN ENERO REVISAN EL RITMO"],
         source=SRC, dur=6.0, color=4,
         sticker=K + "hechizo_pocion_rosa_pulpo.png", sticker_h=240, sticker_x=880, sticker_y=1430, sticker_t=3.0,
         vo="Segundo investigador, no por ahora. En Navidad: investigador duende por una gema y aceleradores en eventos. Y en enero lo revisan."),
    dict(type="question", q=["¿HACE FALTA UN", "2º INVESTIGADOR?"], options=["SÍ, YA", "CON ESTO ALCANZA", "ME DA IGUAL"],
         dur=4.5, color=3,
         vo="¿Vos qué decís? ¿Hace falta un segundo investigador? Comentá."),
    dict(type="outro", dur=2.5, color=5),
], title="Laboratorio TH19: Supercell lo admitió",
   bg_pool=["capturas/lista_mejoras_filtro.jpg", "capturas/aldea_nueva_interfaz.jpg",
            K + "arte_coliseo_en_las_nubes.jpg", "capturas/lista_mejoras.jpg"])

if __name__ == "__main__":
    main(EP)
