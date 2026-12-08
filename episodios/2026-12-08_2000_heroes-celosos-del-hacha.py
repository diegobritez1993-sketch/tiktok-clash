"""TikTok (humor / ¿qué pasaría si...?, martes 20:00): los demás héroes, celosos del Hacha invernal del Rey.
Humor. Contexto real: desde el 9/12 arranca el evento de forjado (9-23/12) del Hacha invernal, primer equipo
legendario, del Rey bárbaro (Supercell, blog oficial "An all-new Equipment rarity is coming to Clash of Clans"
17/11/2026 y "The Winter Hunt Has Begun!" 01/12/2026).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¿QUÉ PASARÍA SI...?", lines=[("EL REY ESTRENA", "w"), ("HACHA", "y"), ("LEGENDARIA", "y")],
         sizes=(120, 170, 150), card=K + "humor_rey_espejo_manga.jpg", card_y=1430, dur=3.8, color=1,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=300, sticker_x=880, sticker_y=1740, sticker_t=1.0,
         vo="Desde mañana se forja el hacha legendaria del Rey. ¿Y los otros héroes qué dicen?"),
    dict(type="list", title="EL GRUPO DE LOS HÉROES", icon="star", step=0.9,
         items=["REINA: ¿Y LO MÍO CUÁNDO?", "CENTINELA: QUÉ FRÍO", "CAMPEONA: MI LANZA ES MEJOR", "DUQUE: YO TE LA DERRITO"],
         dur=7.5, color=0,
         vo="La Reina: ¿y lo mío para cuándo? El Centinela: qué frío. La Campeona: mi lanza es mejor. Y el Duque: yo te la derrito."),
    dict(type="versus", title="EL REY CON HACHA", left=("ÉL SE CREE", "INVENCIBLE"), right=("VOS", "SIN MENA"),
         source="Forjado del Hacha invernal: 9-23/12 (Supercell)", dur=4.0, color=4,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=340, sticker_x=540, sticker_y=1600, sticker_t=1.4,
         vo="Él se siente invencible... y vos sin mena para subirla."),
    dict(type="alert", lines=[("Y EL BÁRBARO", "w"), ("SIGUE SIN NADA", "y")], sizes=(110, 110),
         sub="NI REMERA LE DIERON", dur=3.6, color=5,
         sticker=K + "barbaro_realista_espada.png", sticker_h=380, sticker_x=820, sticker_y=1600, sticker_t=1.2,
         vo="Y el bárbaro de siempre sigue sin nada. Ni remera."),
    dict(type="question", q=["¿QUIÉN MERECE", "LA PRÓXIMA", "LEGENDARIA?"], options=["LA REINA", "EL CENTINELA", "LA CAMPEONA"],
         dur=4.0, color=2, vo="¿Qué héroe merece el próximo equipo legendario? Comentá."),
    dict(type="outro", dur=2.5, color=3),
], title="Héroes celosos del hacha",
   bg_pool=[K + "humor_barbaro_rey_asustados.jpg", "capturas/heroe_reina_stats.jpg",
            K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
