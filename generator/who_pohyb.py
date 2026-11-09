# -*- coding: utf-8 -*-
"""Army Gym — carousel POHYB DOSPĚLÝCH: čtyři čísla přímo z doporučení WHO.

Každý slajd nese stanovisko instituce, která je na slajdu jmenovaná (WHO).
Žádné srovnání dvou postupů, žádné „stačí / musíš / nejlepší", žádná rada od nás.

Barevná kombinace: černo-okrová (BLACK_OKR). Šest slajdů 1080 × 1350.
"""
import os
from PIL import Image
from carousel_base import Slide, BLACK_OKR, W, contrast
import svgart_who as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = BLACK_OKR


def cover():
    sl = Slide(T, seed=7)
    sl.logo()
    bars = [1.00, 0.78, 0.56, 0.34]
    y = 455
    for frac in bars:
        sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + 900 * frac), sl.p(y + 26)],
                               radius=sl.p(6), fill=T.accent)
        y += 34
    lines = ["POHYB DOSPĚLÝCH:", "ČTYŘI ČÍSLA", "PŘÍMO OD WHO"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sl.text(90, 1077, "TÝDENNÍ OBJEM, POSILOVÁNÍ, ROVNOVÁHA, DÉLKA BLOKU.", 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=17)
    art.scale_range(sl, "AEROBNÍ POHYB ZA TÝDEN", 0, 360,
                    [0, 60, 120, 180, 240, 300, 360], 150, 300,
                    "150 AŽ 300", "ROZSAH WHO", "MINUT ZA TÝDEN")
    sl.data_slide(
        "DOPORUČENÍ WHO Z ROKU 2020",
        "150 AŽ 300",
        "MINUT ZA TÝDEN",
        "Tolik středně intenzivního aerobního pohybu za týden uvádí pro dospělé "
        "Světová zdravotnická organizace ve svém doporučení z roku 2020.", 2)
    return sl


def s03():
    sl = Slide(T, seed=23)
    art.week_blocks(sl, "POSILOVÁNÍ V RÁMCI TÝDNE", 7, 2, "DEN",
                    "DVA DNY V TÝDNU A VÍC")
    sl.data_slide(
        "STEJNÝ DOKUMENT WHO",
        "2 DNY",
        "POSILOVÁNÍ V TÝDNU",
        "WHO ve stejném doporučení uvádí posilování všech hlavních svalových skupin "
        "ve střední nebo vyšší intenzitě, dva dny v týdnu a víc.", 3)
    return sl


def s04():
    sl = Slide(T, seed=29)
    art.label_plates(sl, "NA CO SE PESTRÝ POHYB PODLE WHO ZAMĚŘUJE",
                     ["FUNKČNÍ ROVNOVÁHA", "SILOVÝ TRÉNINK"],
                     "TŘI DNY V TÝDNU A VÍC, DOSPĚLÍ NAD 65 LET")
    sl.data_slide(
        "ČÁST WHO PRO DOSPĚLÉ NAD 65",
        "3 DNY",
        "ROVNOVÁHY A SÍLY PO 65. ROCE",
        "Pro dospělé nad 65 let uvádí WHO ve stejném dokumentu navíc pestrý pohyb "
        "zaměřený na funkční rovnováhu a sílu, tři dny v týdnu a víc.", 4)
    return sl


def s05():
    sl = Slide(T, seed=41)
    art.segments_sum(sl, "JAK SE SKLÁDÁ TÝDENNÍ OBJEM",
                     [12, 30, 8, 45, 20, 35, 15],
                     "POČÍTÁ SE BLOK JAKÉKOLI DÉLKY")
    sl.data_slide(
        "ZMĚNA V DOPORUČENÍ WHO 2020",
        "10 MINUT",
        "TOHLE MINIMUM UŽ WHO NEUVÁDÍ",
        "Do roku 2020 se do týdenního objemu počítal jen pohyb v blocích od deseti minut. "
        "V doporučení z roku 2020 už minimální délka bloku není.", 5)
    return sl


def s06():
    sl = Slide(T, seed=53)
    sl.logo()
    lines = ["NEMUSÍŠ BÝT", "VE FORMĚ."]
    size = min(sl.fit(t, 105, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "ULOŽ SI TO.", 72)
    sl.text(W / 2, 980, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10,
            align="c")
    sl.footer(6)
    return sl


def main():
    for i, fn in enumerate([cover, s02, s03, s04, s05, s06], start=1):
        fn().save(os.path.join(OUT, "%02d.png" % i))
    sheet = Image.new("RGB", (3 * 360 + 4 * 8, 2 * 450 + 3 * 8), (24, 24, 24))
    for i in range(6):
        im = Image.open(os.path.join(OUT, "%02d.png" % (i + 1))).resize((360, 450), Image.LANCZOS)
        sheet.paste(im, (8 + (i % 3) * 368, 8 + (i // 3) * 458))
    sheet.save(os.path.join(OUT, "_nahled_vsech_slajdu.png"))
    print("okr na černé          %.2f : 1" % contrast(T.accent, T.bg))
    print("černá na okr ploše    %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na černé         %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na černé      %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
