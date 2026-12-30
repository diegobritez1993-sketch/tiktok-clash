"""TikTok + Short (trivia corta, miércoles 30/12 18:00): hechizos (furia, invisibilidad, crecimiento salvaje).
Datos (consultados el 30/12/2026):
- El Hechizo de furia sube temporalmente el daño y la velocidad de las tropas en su radio:
  Pocket Gamer, "Rage Spell stats and strategies in Clash of Clans". Nombre en español "hechizo de furia":
  Supercell, blog en español "Notas de la actualización de febrero de 2024".
- El Hechizo de invisibilidad se desbloquea con el Caldero de hechizos nivel 6 en el Ayuntamiento 11:
  Supercell, blog oficial en español "coming soon 1 2" (actualización de diciembre 2020); Clash Ninja 10/12/2020.
- El Hechizo de crecimiento salvaje "hará invisibles e invulnerables las defensas enemigas" (y no pueden atacar):
  Supercell, blog en español "Notas de la actualización de febrero de 2024".
No repite: la trivia larga #31 (Hechizos) preguntó Rayo, Veneno, Clonación, Salto y Terremoto; ninguna trivia
anterior de furia, invisibilidad ni crecimiento salvaje.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="HECHIZOS", lines=[("¿SABÉS QUÉ HACE", "w"), ("CADA HECHIZO?", "w"), ("SOLO EL 1% ACIERTA", "y")],
         sizes=(130, 150, 120), card=K + "humor_mago_bana_bebe_dragon.jpg", card_y=1430, dur=4.5, color=1,
         sticker=K + "hechizo_pocion_rosa_pulpo.png", sticker_h=300, sticker_x=850, sticker_y=1740, sticker_t=1.0,
         vo="¿Sabés de verdad qué hace cada hechizo? Solo el uno por ciento acierta estas tres."),
    dict(type="trivia", q=["¿QUÉ HACE", "EL HECHIZO", "DE FURIA?"],
         options=["A) CURA A TUS TROPAS", "B) MÁS DAÑO Y VELOCIDAD", "C) FRENA LAS DEFENSAS"], answer=1,
         source="Pocket Gamer, guía del Hechizo de furia", dur=6.5, color=4,
         sticker=K + "skin_mago_comic_capa.png", sticker_h=260, sticker_x=870, sticker_y=1760, sticker_t=1.0,
         vo="Primera: ¿qué hace el hechizo de furia?"),
    dict(type="trivia", q=["¿DESDE QUÉ", "AYUNTAMIENTO HAY", "INVISIBILIDAD?"],
         options=["A) TH9", "B) TH13", "C) TH11"], answer=2,
         source="Supercell, blog oficial (actualización dic. 2020)", dur=6.5, color=0,
         sticker=K + "libro_atril_purpura.png", sticker_h=240, sticker_x=880, sticker_y=1770, sticker_t=1.0,
         vo="Segunda: ¿desde qué ayuntamiento tenés el hechizo de invisibilidad?"),
    dict(type="trivia", q=["¿QUÉ LE HACE", "EL CRECIMIENTO SALVAJE", "A LAS DEFENSAS?"],
         options=["A) LAS MEJORA", "B) LAS VUELVE INVISIBLES", "C) LAS HACE EXPLOTAR"], answer=1,
         source="Supercell, notas de febrero de 2024", dur=6.5, color=2,
         sticker=K + "bruja_con_calavera.png", sticker_h=260, sticker_x=870, sticker_y=1760, sticker_t=1.0,
         vo="Última: ¿qué le hace el hechizo de crecimiento salvaje a las defensas enemigas?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de hechizos",
   bg_pool=[K + "arte_batalla_esqueletos_bruja.jpg", K + "arte_coliseo_en_las_nubes.jpg",
            "capturas/aldea_nueva_interfaz.jpg", "capturas/base_guerra_th17_armada.jpg"])

if __name__ == "__main__":
    main(EP)
