# -*- coding: utf-8 -*-
"""Army Gym — carousel CARDIO: JAKÉ TEMPO A JAK DLOUHO (verze 2).

1. 10. 2026, předěláno na pokyn Aleše: verze 1 (cardio.py — tepová rezerva,
přepočet na tepy, Borgova škála 6–20) byla „hrozně odborná, normální člověk
se v tom ztratí". Verze 2 stojí na tom, co pozná každý bez hodinek:
stupnice námahy 0–10 a test mluvením (ACSM, infografika 2020),
plus minuty za den a za týden (stanovisko ACSM, Garber et al., MSSE 2011).

Barevná kombinace: bone-zelená (BONE_GREEN) — světlý podklad, zelené písmo,
na přání Aleše podle manuálu. CTA na slajdu 06: ULOŽ SI TO. V popisku otázka.
"""
import os
import sys
from PIL import Image
from carousel_base import Slide, BONE_GREEN, W, contrast
import svgart_cardio2 as art
import svgart_cardio as art1

OUT = os.path.dirname(os.path.abspath(__file__))
T = BONE_GREEN


def _data(sl, kicker, number, headline, body, idx):
    for ln in sl.wrap(body, 37, 900, bold=False, track=0)[:-1]:
        last = ln.split()[-1]
        assert len(last) > 1, "jednopísmenné slovo na konci řádku: %r" % ln
    assert sl.tw(kicker, sl.font(28, True), 10) / sl.s <= 900, "kicker přetéká"
    sl.data_slide_mono(kicker, number, headline, body, idx)


def cover():
    sl = Slide(T, seed=701)
    sl.logo()
    art1.cover_bars(sl, y_base=560, filled=2)
    lines = ["CARDIO:", "JAKÉ TEMPO", "A JAK DLOUHO"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "ČTYŘI ČÍSLA OD ACSM, BEZ HODINEK."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=707)
    art.scale_blocks(sl, "JAK TĚŽKÉ TO PRÁVĚ JE — STUPNICE OD 0 DO 10",
                     (3, 4), (5, 7), "STŘEDNÍ", "VYSOKÉ",
                     ("0 = SEDÍŠ V KLIDU", "10 = NAPLNO"))
    _data(sl,
          "ACSM — STŘEDNÍ TEMPO",
          "3 AŽ 4",
          "STŘEDNÍ TEMPO NA STUPNICI 0–10",
          "Nula je sezení v klidu, desítka to nejtěžší, co zvládneš. Střední tempo "
          "dává ACSM na trojku až čtyřku, vysoké na pětku až sedmičku.", 2)
    return sl


def s03():
    sl = Slide(T, seed=713)
    art.talk_bubbles(sl, "TEST MLUVENÍM",
                     "STŘEDNÍ TEMPO",
                     ["JAK BYLO O VÍKENDU? MY JSME", "BYLI NA CHALUPĚ A V NEDĚLI…"],
                     "VYSOKÉ TEMPO",
                     "JO… DOBRÝ… UF.")
    _data(sl,
          "ACSM — TEST MLUVENÍM",
          "CELÉ VĚTY",
          "ZVLÁDNEŠ PŘI STŘEDNÍM TEMPU",
          "Při středním tempu se podle ACSM dá normálně povídat. Když ze sebe "
          "dostaneš jen pár slov, jsi už ve vysokém tempu.", 3)
    return sl


def s04():
    sl = Slide(T, seed=719)
    art1.dur_bars(sl, "MINUTY CARDIA ZA DEN",
                  [("STŘEDNÍ", 30, 60, True), ("VYSOKÉ", 20, 60, False)],
                  60, [0, 10, 20, 30, 40, 50, 60], "MINUTY ZA DEN")
    _data(sl,
          "ACSM — MINUTY ZA DEN",
          "30 AŽ 60 MIN",
          "ZA DEN PŘI STŘEDNÍM TEMPU",
          "Tolik minut cardia za den uvádí ACSM při středním tempu. "
          "Při vysokém tempu je to 20 až 60 minut.", 4)
    return sl


def s05():
    sl = Slide(T, seed=731)
    art.week_strip(sl, "PŘÍKLAD: PĚTKRÁT PŮL HODINY", 5, "30 MIN", "= 150 MIN",
                   "")
    _data(sl,
          "ACSM — MINUTY ZA TÝDEN",
          "150 MIN",
          "TÝDNĚ PŘI STŘEDNÍM TEMPU",
          "Tolik minut cardia za týden uvádí ACSM při středním tempu. "
          "Při vysokém tempu je to 75 minut za týden.", 5)
    return sl


def s06():
    sl = Slide(T, seed=741)
    sl.logo()
    lines = ["AŤ TO MÁŠ PO RUCE", "NA CARDIU."]
    size = min(sl.fit(t, 105, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "ULOŽ SI TO.", 72)
    sl.text(W / 2, 980, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10,
            align="c")
    sl.footer(6)
    return sl


def main(out=None):
    out = out or OUT
    fns = [cover, s02, s03, s04, s05, s06]
    for i, fn in enumerate(fns, start=1):
        fn().save(os.path.join(out, "%02d.png" % i))
    sheet = Image.new("RGB", (3 * 360 + 4 * 8, 2 * 450 + 3 * 8), (24, 24, 24))
    for i in range(6):
        im = Image.open(os.path.join(out, "%02d.png" % (i + 1))).resize((360, 450),
                                                                        Image.LANCZOS)
        sheet.paste(im, (8 + (i % 3) * 368, 8 + (i // 3) * 458))
    sheet.save(os.path.join(out, "_nahled_vsech_slajdu.png"))
    print("zelená na bone          %.2f : 1" % contrast(T.accent, T.bg))
    print("bone na zelené ploše    %.2f : 1" % contrast(T.bg, T.accent))
    print("tlumené na bone         %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
