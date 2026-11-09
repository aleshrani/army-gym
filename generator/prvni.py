# -*- coding: utf-8 -*-
"""Army Gym — carousel PRVNÍ TRÉNINK: CO SE V GYMU DĚLÁ POPRVÉ (28. 10. 2026, směr „víc gym, míň věda").

Na slajdech žádné instituce. Zdroje v pozadí: viz poznamky_k_carouselu.md.
Barevná kombinace: zeleno-okrová. CTA slajd 06: uložení. V popisku: otázka.
"""
import os
from PIL import Image
from carousel_base import Slide, GREEN_OKR, W, contrast
import svgart_prvni as art

OUT = os.environ.get("OUTDIR", os.path.dirname(os.path.abspath(__file__)))
T = GREEN_OKR


def cover():
    sl = Slide(T, seed=801)
    sl.logo()
    y, bh, gap = 462, 40, 20
    pw = (900 - gap) / 2
    sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + pw), sl.p(y + bh)], radius=sl.p(8), fill=T.accent)
    sl.d.rounded_rectangle([sl.p(90 + pw + gap), sl.p(y), sl.p(990), sl.p(y + bh)],
                           radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["POPRVÉ V GYMU.", "CO TAM", "DĚLÁŠ?"]
    size = min(sl.fit(t, 112, 900, True, 1) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "ČTYŘI ČÍSLA Z TYPICKÉHO PRVNÍHO TRÉNINKU."
    sl.text(90, 1077, sub, sl.fit(sub, 37, 900, False, 0), T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=803)
    art.warm_bar(sl, "ZAČÁTEK TRÉNINKU", ["ROZCVIČKA", "5 AŽ 10 MIN"], ["CVIKY", "S ČINKAMI"],
                 "NEJDŘÍV ROZCVIČKA, PAK ČINKY")
    sl.data_slide("PRVNÍ TRÉNINK — ROZCVIČKA", "5 AŽ 10", "MINUT LEHKÉ ROZCVIČKY",
                  "Většina lidí začíná pár minutami na kole nebo na běžeckém pásu v klidném tempu. "
                  "Teprve potom přijdou na řadu činky a stroje.", 2)
    return sl


def s03():
    sl = Slide(T, seed=809)
    rows = ["DŘEP", "LEG PRESS", "TLAK NA LAVICI", "VESLOVÁNÍ", "TLAK NA RAMENA",
            "STAŽENÍ KLADKY", "BICEPSOVÝ ZDVIH", "TRICEPSOVÝ STAH", "LÝTKA", "PLANK"]
    art.two_col(sl, "PŘÍKLAD PLÁNU NA CELÉ TĚLO", rows, 8, "OBVYKLE 8 AŽ 10 CVIKŮ")
    sl.data_slide("PRVNÍ TRÉNINK — CVIKY", "8 AŽ 10", "CVIKŮ NA CELÉ TĚLO",
                  "Začátečnický trénink v gymu obvykle projde hlavní svaly: nohy, záda, "
                  "hrudník, ramena, ruce a střed těla. Každému patří jeden cvik.", 3)
    return sl


def s04():
    sl = Slide(T, seed=819)
    art.rep_scale(sl, "JEDNA SÉRIE = OPAKOVÁNÍ V KUSU", 20, [0, 4, 8, 12, 16, 20], 8, 12,
                  "8 AŽ 12", "OPAKOVÁNÍ", "TYPICKÝ ROZSAH JEDNÉ SÉRIE")
    sl.data_slide("PRVNÍ TRÉNINK — SÉRIE", "8 AŽ 12", "OPAKOVÁNÍ V JEDNÉ SÉRII",
                  "U každého cviku se na začátku obvykle dělá jedna série. Série je blok "
                  "opakování v kuse a obvyklý rozsah je osm až dvanáct.", 4)
    return sl


def s05():
    sl = Slide(T, seed=827)
    art.week_row(sl, "PŘÍKLAD TÝDNE", ["PO", "ÚT", "ST", "ČT", "PÁ", "SO", "NE"], [0, 2, 4],
                 "MEZI TRÉNINKY MIN. 48 HODIN")
    sl.data_slide("PRVNÍ TRÉNINK — TÝDEN", "2 AŽ 3", "TRÉNINKY V TÝDNU",
                  "Začátečníci obvykle chodí do gymu dva až tři dny v týdnu. Mezi dvěma "
                  "tréninky stejných svalů bývá aspoň 48 hodin, třeba po, st a pá.", 5)
    return sl


def s06():
    sl = Slide(T, seed=833)
    sl.logo()
    lines = ["AŤ TO MÁŠ PO RUCE", "PŘED PRVNÍM TRÉNINKEM."]
    size = min(sl.fit(t, 105, 900, True, 1) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "ULOŽ SI TO.", 72)
    sl.text(W / 2, 980, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10, align="c")
    sl.footer(6)
    return sl


def main():
    fns = [cover, s02, s03, s04, s05, s06]
    for i, fn in enumerate(fns, start=1):
        fn().save(os.path.join(OUT, "%02d.png" % i))
    sheet = Image.new("RGB", (3 * 360 + 4 * 8, 2 * 450 + 3 * 8), (24, 24, 24))
    for i in range(6):
        im = Image.open(os.path.join(OUT, "%02d.png" % (i + 1))).resize((360, 450), Image.LANCZOS)
        sheet.paste(im, (8 + (i % 3) * 368, 8 + (i // 3) * 458))
    sheet.save(os.path.join(OUT, "_nahled_vsech_slajdu.png"))
    print("okr na zelené          %.2f : 1" % contrast(T.accent, T.bg))
    print("zelená na okru         %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na zelené         %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na zelené      %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
