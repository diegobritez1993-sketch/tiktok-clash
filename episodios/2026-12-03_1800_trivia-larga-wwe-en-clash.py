"""TRIVIA LARGA (YouTube 16:9) — WWE en Clash. Jueves 03/12/2026 18:00.
Fuentes (consultadas el 03/12/2026):
- WWE.com, "WWE Superstars take over Clash of Clans ahead of WrestleMania 41" (31/03/2025): colab desde el martes 1/04/2025,
  todo abril; culmina en WrestleMania 41 (Allegiant Stadium, Las Vegas). Cody Rhodes = Rey bárbaro (su usuario de jugador
  "OverlordRhodes"), Rhea Ripley = Reina arquera, The Undertaker = Gran centinela, Bianca Belair = Campeona real,
  Rey Mysterio = Príncipe de los esbirros, Kane = P.E.K.K.A, Becky Lynch = Valquiria, Jey Uso = Lanzador.
- Supercell, blog oficial "WWE: Search for Cena Steps Into the Ring" (01/09/2026): evento 1-30/09/2026; contratos de
  aspirante dan 24 h para atacar la base escondida de John Cena; con 2 estrellas, decoración "Cody's Callout"; aspectos:
  Cody Rhodes (Rey bárbaro), Alexa Bliss (Reina), Iyo Sky (Campeona), Kane (Duque dragón), Undertaker (Gran centinela),
  Jey Uso (Príncipe, Pase de oro).
- Sportskeeda, "3 best collaborations in Clash of Clans": WWE 1-30/04/2025 ligada a WrestleMania 41.
Kit de creador WWE: se usa solo porque el tema es la colab con WWE (regla de CLAUDE.md). No se nombra en pantalla a qué
luchador corresponde cada sticker.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from trivia_larga import TriviaLarga, main

K = "capturas/kit_creador/"
W25 = "WWE.com (31/03/2025)"
S26 = "Supercell, blog oficial (01/09/2026)"
EP = TriviaLarga(
    title="Trivia larga: WWE en Clash",
    intro=dict(kicker="SOLO EL 1% ACIERTA LAS 5", lines=[("¿CUÁNTO SABÉS", "w"), ("DE WWE", "y"), ("EN CLASH?", "w")],
               vo="Trivia de Clash. Cinco preguntas sobre las colaboraciones con WWE. ¿Te animás?",
               sticker=K + "wwe_ring_barbaro_salto.png", bg=K + "arte_wwe_grupo_luchadores.jpg"),
    preguntas=[
        dict(q="¿EN QUÉ MES DE 2025 LLEGÓ LA PRIMERA COLAB CON WWE?",
             options=["ENERO", "ABRIL", "DICIEMBRE"], answer=1,
             vo="Pregunta uno. ¿En qué mes de dos mil veinticinco llegó la primera colab con WWE? ¿Enero, abril o diciembre?",
             dato="Abril de 2025, antes de WrestleMania 41 en Las Vegas",
             vo_dato="¡La be! En abril, justo antes de WrestleMania, en Las Vegas.",
             source=W25, sticker=K + "wwe_ticket_evento.png", bg=K + "wwe_escenario_money_in_the_bank.jpg"),
        dict(q="¿QUÉ LUCHADOR FUE EL REY BÁRBARO EN LAS DOS COLABS?",
             options=["CODY RHODES", "JOHN CENA", "REY MYSTERIO"], answer=0,
             vo="Pregunta dos. ¿Qué luchador fue el Rey bárbaro en las dos colabs? ¿Cody Rhodes, John Cena o Rey Mysterio?",
             dato="Cody Rhodes, que juega Clash hace años como \"OverlordRhodes\"",
             vo_dato="¡La a! Cody Rhodes, que encima juega Clash hace años.",
             source=W25 + "; " + S26, sticker=K + "wwe_luchador_saco_blanco_dorado.png",
             bg=K + "arte_wwe_grupo_luchadores.jpg"),
        dict(q="¿EN QUÉ HÉROE SE CONVIRTIÓ THE UNDERTAKER?",
             options=["REY BÁRBARO", "CAMPEONA REAL", "GRAN CENTINELA"], answer=2,
             vo="Pregunta tres. ¿En qué héroe se convirtió The Undertaker? ¿Rey bárbaro, Campeona real o Gran centinela?",
             dato="Fue el Gran centinela en 2025 y otra vez en 2026",
             vo_dato="¡La ce! El Gran centinela, en las dos colabs.",
             source=W25 + "; " + S26, sticker=K + "wwe_estatua_luchador.png",
             bg=K + "arte_coliseo_en_las_nubes.jpg"),
        dict(q="¿QUÉ TROPA FUE KANE EN LA PRIMERA COLAB?",
             options=["GÓLEM", "P.E.K.K.A", "VALQUIRIA"], answer=1,
             vo="Pregunta cuatro. ¿Qué tropa fue Kane en la primera colab? ¿Gólem, Pekka o Valquiria?",
             dato="Fue el P.E.K.K.A, y en 2026 volvió como Duque dragón",
             vo_dato="¡La be! El Pekka. Y en dos mil veintiséis volvió como Duque dragón.",
             source=W25 + "; " + S26, sticker=K + "wwe_luchador_mascara_alas.png",
             bg=K + "arte_batalla_esqueletos_bruja.jpg"),
        dict(q="EN SEPTIEMBRE DE 2026, ¿QUÉ BASE ESCONDIDA HABÍA QUE ATACAR?",
             options=["LA DE UNDERTAKER", "LA DE KANE", "LA DE JOHN CENA"], answer=2,
             vo="Pregunta cinco, la última. En septiembre, ¿qué base escondida había que atacar? ¿La de Undertaker, la de Kane o la de John Cena?",
             dato="La de John Cena: con 2 estrellas ganabas una decoración",
             vo_dato="¡La ce! La de John Cena. Con dos estrellas te llevabas una decoración.",
             source=S26, sticker=K + "wwe_trofeo_gemas.png", bg=K + "wwe_escenario_money_in_the_bank.jpg"),
    ],
    outro_vo="¿Cuántas acertaste? Comentá tu puntaje y suscribite para más trivias de Clash.",
    thumb=dict(lines=[("WWE", "y"), ("EN CLASH", "w")], sticker=K + "wwe_ring_barbaro_salto.png",
               bg=K + "arte_wwe_grupo_luchadores.jpg"),
)

if __name__ == "__main__":
    main(EP)
