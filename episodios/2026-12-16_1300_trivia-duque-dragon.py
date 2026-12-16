"""TikTok (trivia, miércoles 13:00): el Duque dragón (su aspecto nuevo está en el Pase de oro de diciembre).
Datos (consultados el 16/12/2026):
- Supercell, notas oficiales "The February Update Has Escaped!" (23/02/2026):
  * "available to all Town Hall 15+ players" -> el Duque dragón se tiene desde el Ayuntamiento 15.
  * Estaba encerrado bajo la aldea y se liberó con un evento especial de la comunidad (24/02-01/03/2026,
    laberinto de puertas) -> lo consiguieron con un evento, no en la tienda ni con un Ayuntamiento nuevo.
  * Trabaja mejor solo: cuando no hay otras tropas voladoras cerca se enfurece y hace mucho más daño;
    además recibe la mitad de daño de las trampas.
- Pase de oro de diciembre 2026 con aspecto nuevo del Duque dragón (GamingonPhone 30/11 y 01/12/2026; ver #73).
No repite: #12, #37 (héroes/mascotas), #42 (nivel máximo del Duque 30), #91/#96/#103 (trivias de otros héroes).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
SRC = "Supercell, notas oficiales de febrero (23/02/2026)"
EP = Episode([
    dict(type="hook", kicker="TRIVIA · SOLO EL 1% ACIERTA", lines=[("¿CONOCÉS AL", "w"), ("DUQUE", "y"), ("DRAGÓN?", "y")],
         sizes=(130, 180, 160), card=K + "arte_coliseo_en_las_nubes.jpg", card_y=1430, dur=4.0, color=4,
         sticker=K + "dragon_gris_volando.png", sticker_h=330, sticker_x=870, sticker_y=1740, sticker_t=1.0,
         vo="Su aspecto nuevo está en el Pase de oro. ¿Conocés de verdad al Duque dragón? Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿DESDE QUÉ", "AYUNTAMIENTO", "LO TENÉS?"],
         options=["A) AYUNTAMIENTO 12", "B) AYUNTAMIENTO 15", "C) AYUNTAMIENTO 18"], answer=1,
         source=SRC, dur=6.5, color=1,
         sticker=K + "banner_jugador_ayuntamiento.png", sticker_h=220, sticker_x=880, sticker_y=1760, sticker_t=1.0,
         vo="Primera: ¿desde qué Ayuntamiento tenés al Duque dragón?"),
    dict(type="trivia", q=["¿CÓMO LO", "CONSIGUIERON", "LOS JUGADORES?"],
         options=["A) EN LA TIENDA", "B) CON EL TH19", "C) EN UN EVENTO"], answer=2,
         source="Supercell, evento de la comunidad (feb. 2026)", dur=6.5, color=2,
         sticker=K + "cofre_madera_hierro.png", sticker_h=260, sticker_x=880, sticker_y=1760, sticker_t=1.0,
         vo="Segunda: ¿cómo lo consiguieron los jugadores?"),
    dict(type="trivia", q=["¿CUÁNDO SE", "ENFURECE Y PEGA", "MÁS FUERTE?"],
         options=["A) SIN VOLADORES CERCA", "B) SI MUERE EL REY", "C) CON UN HECHIZO"], answer=0,
         source=SRC, dur=6.5, color=0,
         sticker=K + "runa_naranja_brillante.png", sticker_h=240, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="Última: ¿cuándo se enfurece y pega más fuerte?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia del Duque dragon",
   bg_pool=[K + "arte_aniversario_paisaje.jpg", "capturas/aldea_nueva_interfaz.jpg",
            K + "arte_coliseo_en_las_nubes.jpg", K + "arte_batalla_esqueletos_bruja.jpg"])

if __name__ == "__main__":
    main(EP)
