"""TikTok (humor / ¿qué pasaría si...?, martes 20:00): si Clash tuviera atención al cliente. Sin datos (humor)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿QUÉ PASARÍA SI...?", lines=[("CLASH TUVIERA", "w"), ("ATENCIÓN", "y"), ("AL CLIENTE", "y")],
         sizes=(120, 150, 150), dur=3.5, color=1,
         card=K + "humor_barbaro_rey_asustados.jpg", card_y=1420,
         vo="¿Y si Clash tuviera atención al cliente? Mirá los reclamos."),
    dict(type="list", title="LOS RECLAMOS", icon="chat", step=0.8,
         items=["\"PERDÍ MI MONTAPUERCOS\"", "\"EL ROMPEMUROS ERRÓ\"", "\"LA CURANDERA NO ME CURA\""],
         dur=5.0, color=0,
         sticker=K + "duende_con_bolsa.png", sticker_h=320, sticker_x=860, sticker_y=1520, sticker_t=3.0,
         vo="Hola, perdí mi Montapuercos. El Rompemuros explotó en otro muro. Y la Curandera no me cura."),
    dict(type="hook", kicker="EL OPERADOR", lines=[("\"¿PROBÓ", "w"), ("APAGAR Y", "y"), ("PRENDER?\"", "w")],
         sizes=(150, 150, 150), dur=3.5, color=2,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=420, sticker_x=540, sticker_y=1450, sticker_t=1.0,
         vo="El operador: ¿probó apagar y prender el Ayuntamiento?"),
    dict(type="versus", title="DÍAS DE ESPERA", left=("TU MEJORA", "13"), right=("LA LLAMADA", "14"),
         dur=4.0, color=4, vo="Y el tiempo de espera es más largo que mejorar el Ayuntamiento."),
    dict(type="alert", lines=[("\"SU RECLAMO", "w"), ("FUE ENVIADO AL", "y"), ("CONSTRUCTOR\"", "w")], sub="ESTÁ OCUPADO: VUELVA EN 3 DÍAS",
         dur=4.0, color=3,
         sticker=K + "estatua_constructor_martillo.png", sticker_h=340, sticker_x=850, sticker_y=1560, sticker_t=1.3,
         vo="Su reclamo fue enviado al constructor. Está ocupado, vuelva en tres días."),
    dict(type="question", q=["¿Y VOS QUÉ", "RECLAMARÍAS?"], options=["EL BOTÍN", "MIS TROPAS", "EL EMPAREJAMIENTO"],
         dur=3.5, color=5, vo="¿Y vos qué reclamarías? Comentá."),
    dict(type="outro", dur=2.5, color=1),
], title="Atención al cliente de Clash", bg_pool=[K + "arte_aniversario_fiesta.jpg", "capturas/guerra_desde_chat.jpg",
                                                   K + "arte_batalla_esqueletos_bruja.jpg", "capturas/lista_mejoras.jpg"])

if __name__ == "__main__":
    main(EP)
