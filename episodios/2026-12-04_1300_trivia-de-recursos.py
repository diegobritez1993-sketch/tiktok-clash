"""TikTok (trivia, viernes 13:00): recursos.
Datos (consultados el 04/12/2026):
- Elixir oscuro: "Dark Elixir is the only resource to be unlocked once the player reaches to Town Hall 7"
  (Clash of Clans Wiki, "Resource Buildings").
- Gran centinela: se construye y mejora con Elixir, "not Dark Elixir" (MobileMatters, guía del Gran centinela).
- Menas del equipamiento: 3 tipos (brillante, reluciente, estelar) (Pocket Gamer, guía de la Herrería).
No repite trivias anteriores (equipamiento #48 preguntó piezas, Flecha congelada y Herrería TH8).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="TRIVIA DE RECURSOS", lines=[("SOLO EL 1%", "w"), ("ACIERTA", "w"), ("LAS 3", "y")],
         sizes=(140, 140, 190), card="capturas/lista_mejoras.jpg", card_y=1420, dur=3.5, color=1,
         sticker=K + "duende_con_bolsa.png", sticker_h=340, sticker_x=870, sticker_y=1720, sticker_t=1.0,
         vo="Trivia de recursos. Solo el uno por ciento acierta las tres."),
    dict(type="trivia", q=["¿DESDE QUÉ", "AYUNTAMIENTO HAY", "ELIXIR OSCURO?"],
         options=["A) TH5", "B) TH7", "C) TH9"], answer=1,
         source="Clash of Clans Wiki, \"Resource Buildings\"", dur=6.5, color=4,
         sticker=K + "hechizo_pocion_rosa_pulpo.png", sticker_h=280, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Desde qué Ayuntamiento tenés elixir oscuro?"),
    dict(type="trivia", q=["¿CON QUÉ SE MEJORA", "EL GRAN", "CENTINELA?"],
         options=["A) ORO", "B) ELIXIR OSCURO", "C) ELIXIR"], answer=2,
         source="MobileMatters, guía del Gran centinela", dur=6.5, color=0,
         sticker=K + "estatua_rey_barbaro.png", sticker_h=300, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Con qué recurso se mejora el Gran centinela?"),
    dict(type="trivia", q=["¿CUÁNTOS TIPOS", "DE MENA HAY PARA", "EL EQUIPAMIENTO?"],
         options=["A) 2", "B) 3", "C) 4"], answer=1,
         source="Pocket Gamer, guía de la Herrería", dur=6.5, color=3,
         sticker=K + "gema_verde_hexagonal.png", sticker_h=240, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="¿Cuántos tipos de mena hay para el equipamiento?"),
    dict(type="outro", dur=3.0, color=5, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de recursos", bg_pool=["capturas/lista_mejoras_filtro.jpg", K + "arte_aniversario_paisaje.jpg",
                                         "capturas/heroe_reina_stats.jpg", "capturas/equipo_flecha_congelada.jpg"])

if __name__ == "__main__":
    main(EP)
