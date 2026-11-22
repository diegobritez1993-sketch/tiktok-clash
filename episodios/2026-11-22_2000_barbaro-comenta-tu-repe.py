"""TikTok (humor / ¿qué pasaría si...?, domingo 20:00): si el Bárbaro comentara tu repetición. Sin datos (humor)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿QUÉ PASARÍA SI...?", lines=[("EL BÁRBARO", "y"), ("COMENTARA", "w"), ("TU REPE", "y")],
         sizes=(130, 130, 150), dur=3.5, color=4,
         card=K + "humor_barbaro_cine_palomitas.jpg", card_y=1420,
         vo="¿Qué pasaría si el Bárbaro comentara tu repetición?"),
    dict(type="list", title="ARRANCA EL ATAQUE", icon="chat", step=0.8,
         items=["\"ARRANCÓ BIEN, ARRANCÓ BIEN\"", "\"¿ESE HECHIZO A DÓNDE FUE?\"", "\"LA REINA SE FUE A PASEAR\""],
         dur=5.0, color=1,
         sticker=K + "barbaro_realista_espada.png", sticker_h=380, sticker_x=880, sticker_y=1440, sticker_t=2.9,
         vo="Arrancó bien, arrancó bien. ¿Y ese hechizo a dónde fue? La reina se fue a pasear."),
    dict(type="versus", title="ESTRELLAS", left=("EL PLAN", "3"), right=("LA REPE", "1"),
         dur=4.0, color=0, vo="Vos ibas por las tres estrellas. La repe dice: una, y gracias."),
    dict(type="hook", kicker="FALTAN DIEZ SEGUNDOS", lines=[("\"¡SOLTÁ", "w"), ("TODO, SOLTÁ", "y"), ("TODO!\"", "w")],
         sizes=(140, 130, 140), dur=3.5, color=2, card=K + "humor_barbaro_rey_asustados.jpg", card_y=1430,
         vo="¡Faltan diez segundos! ¡Soltá todo, soltá todo!"),
    dict(type="alert", lines=[("\"LA VEMOS", "w"), ("OTRA VEZ", "y"), ("EN CÁMARA LENTA\"", "w")], sub="PARA SUFRIR MÁS",
         dur=3.5, color=3,
         sticker=K + "duende_con_bolsa.png", sticker_h=300, sticker_x=820, sticker_y=1580, sticker_t=1.3,
         vo="La vemos otra vez, en cámara lenta. Para sufrir más."),
    dict(type="question", q=["¿QUÉ DIRÍA DE TU", "ÚLTIMO ATAQUE?"], options=["\"¡CRACK!\"", "\"¡NOOO!\"", "\"¿QUÉ HICISTE?\""],
         dur=3.5, color=5, vo="¿Y de tu último ataque qué diría? Comentá."),
    dict(type="outro", dur=2.5, color=4),
], title="El Bárbaro comenta tu repe", bg_pool=[K + "arte_aniversario_fiesta.jpg", "capturas/base_guerra_th18_armada.jpg",
                                                 "capturas/guerra_desde_chat.jpg", K + "arte_coliseo_en_las_nubes.jpg"])

if __name__ == "__main__":
    main(EP)
