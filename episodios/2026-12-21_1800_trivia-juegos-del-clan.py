"""TikTok + Short (trivia corta, lunes 18:00): Juegos del clan (22 al 28/12/2026, arrancan mañana).
Datos (consultados el 21/12/2026):
- Fechas 22-28/12: Supercell (blog 01/12/2026, ver historial #116) y estrategiascoc.com.
- Desde TH6: Clash of Clans Wiki "Clan Games", Sportskeeda, TheGamer, GameBoost.
- Descartar una tarea = 10 minutos de espera (se puede saltear con gemas): Clash of Clans Wiki y TheGamer.
- Para elegir premios alcanza con haber completado al menos UNA tarea: Clash of Clans Wiki y GameBoost.
No repite: #11 (año de los Juegos del clan), ni topes de puntos (historial 23 y 27/11).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from clash_engine import Episode, main

K = "capturas/kit_creador/"
EP = Episode([
    dict(type="hook", kicker="¡MAÑANA ARRANCAN!", lines=[("JUEGOS", "w"), ("DEL CLAN", "w"), ("SOLO EL 1% ACIERTA", "y")],
         sizes=(170, 170, 120), card="capturas/menu_eventos_1.jpg", card_y=1430, dur=4.5, color=1,
         sticker=K + "cofre_madera_hierro.png", sticker_h=330, sticker_x=860, sticker_y=1740, sticker_t=1.0,
         vo="Mañana arrancan los Juegos del clan. Solo el uno por ciento acierta estas tres."),
    dict(type="trivia", q=["¿DESDE QUÉ", "AYUNTAMIENTO", "PODÉS JUGARLOS?"],
         options=["A) EL 4", "B) EL 6", "C) EL 8"], answer=1,
         source="Clash of Clans Wiki, Clan Games", dur=6.5, color=4,
         sticker=K + "boton_clan.png", sticker_h=220, sticker_x=890, sticker_y=1760, sticker_t=1.0,
         vo="Primera: ¿desde qué ayuntamiento podés jugar los Juegos del clan?"),
    dict(type="trivia", q=["SI DESCARTÁS", "UNA TAREA,", "¿CUÁNTO ESPERÁS?"],
         options=["A) NADA", "B) 1 HORA", "C) 10 MINUTOS"], answer=2,
         source="Clash of Clans Wiki; TheGamer", dur=6.5, color=0,
         sticker=K + "aldeana_pelirroja_sorprendida.png", sticker_h=240, sticker_x=880, sticker_y=1770, sticker_t=1.0,
         vo="Segunda: si descartás una tarea, ¿cuánto esperás para elegir otra?"),
    dict(type="trivia", q=["¿CUÁNTAS TAREAS", "NECESITÁS PARA", "TENER PREMIO?"],
         options=["A) UNA SOLA", "B) CINCO", "C) DIEZ"], answer=0,
         source="Clash of Clans Wiki; GameBoost", dur=6.5, color=2,
         sticker=K + "cofre_calavera_morado.png", sticker_h=230, sticker_x=860, sticker_y=1775, sticker_t=1.0,
         vo="Última: ¿cuántas tareas necesitás, como mínimo, para elegir premios?"),
    dict(type="outro", dur=3.0, color=3, vo="¿Cuántas acertaste? Comentá. ¡Seguime para más!"),
], title="Trivia de los Juegos del clan",
   bg_pool=["capturas/menu_eventos_2.jpg", "capturas/evento_racha_premios_1.jpg",
            K + "arte_aniversario_fiesta.jpg", "capturas/aldea_nueva_interfaz.jpg"])

if __name__ == "__main__":
    main(EP)
