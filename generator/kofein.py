# -*- coding: utf-8 -*-
"""Army Gym — carousel KOFEIN: ČTYŘI ČÍSLA OD EFSA.

Všechna čtyři čísla jsou z jednoho dokumentu: stanovisko EFSA k bezpečnosti
kofeinu, EFSA Journal 2015;13(5):4102. Instituce je jmenovaná přímo na slajdu,
takže kdo chce oponovat, oponuje Evropskému úřadu pro bezpečnost potravin.

Barevná kombinace: zeleno-bone (GREEN_BONE) — monochromatická, poslední série
byla černo-zlatá. Šest slajdů 1080 × 1350.
"""
import os
from PIL import Image
from carousel_base import Slide, GREEN_BONE, W, contrast
import svgart_kofein as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = GREEN_BONE


def cover():
    sl = Slide(T, seed=211)
    sl.logo()
    y, bh, gap = 462, 40, 20
    pw = (900 - gap) / 2
    sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + pw), sl.p(y + bh)],
                           radius=sl.p(8), fill=T.accent)
    sl.d.rounded_rectangle([sl.p(90 + pw + gap), sl.p(y), sl.p(990), sl.p(y + bh)],
                           radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["KOFEIN:", "ČTYŘI ČÍSLA", "OD EFSA"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "EVROPSKÝ ÚŘAD PRO BEZPEČNOST POTRAVIN, 2015."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=223)
    art.day_span(sl, "OKNO, NA KTERÉ SE TO ČÍSLO VZTAHUJE", 24,
                 "KAŽDÝ ZDROJ SE DO SOUČTU POČÍTÁ", "JEDEN DEN, 24 HODIN")
    sl.data_slide_mono(
        "EFSA O BĚŽNÉM DENNÍM PŘÍJMU",
        "400 MG",
        "SOUČET ZE VŠECH ZDROJŮ ZA DEN",
        "U zdravých dospělých EFSA uvádí, že běžný denní příjem do téhle hranice "
        "nevyvolává obavy. Pro těhotné uvádí číslo jiné.", 2)
    return sl


def s03():
    sl = Slide(T, seed=227)
    art.dose_scale(sl, "JEDNA DÁVKA V MILIGRAMECH", 400, [0, 100, 200, 300, 400],
                   200, "200 MG", "ZHRUBA DVĚ A PŮL ESPRESSA")
    sl.data_slide_mono(
        "EFSA O JEDNORÁZOVÉ DÁVCE",
        "200 MG",
        "KOLIK SI DÁŠ V JEDNU CHVÍLI",
        "Jednorázová dávka do téhle hranice podle EFSA u zdravých dospělých "
        "nevyvolává obavy o bezpečnost.", 3)
    return sl


def s04():
    sl = Slide(T, seed=229)
    art.pre_workout_axis(sl, "ČAS PŘED INTENZIVNÍM CVIČENÍM",
                         "MÉNĚ NEŽ 2 HODINY PŘED",
                         [(0.0, "4 H PŘED"), (0.25, "3 H PŘED"), (0.5, "2 H PŘED"),
                          (0.75, "1 H PŘED"), (1.0, "TRÉNINK")],
                         "",
                         "ZA BĚŽNÝCH PODMÍNEK PROSTŘEDÍ")
    sl.data_slide_mono(
        "EFSA A INTENZIVNÍ CVIČENÍ",
        "2 HODINY",
        "KOFEIN KRÁTCE PŘED ZÁTĚŽÍ",
        "Stejných 200 mg méně než dvě hodiny před intenzivním cvičením "
        "podle EFSA u zdravých dospělých obavy nevyvolává.", 4)
    return sl


def s05():
    sl = Slide(T, seed=233)
    rows = [("FILTROVANÁ KÁVA, 200 ML", 90, "90 MG", True),
            ("ESPRESSO, 60 ML", 80, "80 MG", False),
            ("ENERGETICKÝ NÁPOJ, 250 ML", 80, "80 MG", False),
            ("ČAJ, 220 ML", 50, "50 MG", False),
            ("KOLA, 355 ML", 40, "40 MG", False),
            ("HOŘKÁ ČOKOLÁDA, 50 G", 25, "25 MG", False)]
    art.source_bars(sl, "PŘEHLED BĚŽNÝCH ZDROJŮ PODLE EFSA", rows, 90,
                    "TAKHLE SE TEN DENNÍ SOUČET SKLÁDÁ")
    sl.data_slide_mono(
        "EFSA O OBSAHU V NÁPOJÍCH",
        "90 MG",
        "TOLIK MÁ ŠÁLEK FILTROVANÉ KÁVY",
        "Jsou to orientační hodnoty z přehledu EFSA. Skutečný obsah se liší "
        "podle zrna, přípravy i výrobce.", 5)
    return sl


def s06():
    sl = Slide(T, seed=239)
    sl.logo()
    lines = ["KOFEIN SE SČÍTÁ", "BĚHEM CELÉHO DNE."]
    size = min(sl.fit(t, 105, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "SLEDUJ NÁS.", 72)
    sl.text(W / 2, 980, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10,
            align="c")
    sl.footer(6)
    return sl


def main():
    fns = [cover, s02, s03, s04, s05, s06]
    for i, fn in enumerate(fns, start=1):
        fn().save(os.path.join(OUT, "%02d.png" % i))
    sheet = Image.new("RGB", (3 * 360 + 4 * 8, 2 * 450 + 3 * 8), (24, 24, 24))
    for i in range(6):
        im = Image.open(os.path.join(OUT, "%02d.png" % (i + 1))).resize((360, 450),
                                                                        Image.LANCZOS)
        sheet.paste(im, (8 + (i % 3) * 368, 8 + (i // 3) * 458))
    sheet.save(os.path.join(OUT, "_nahled_vsech_slajdu.png"))
    print("bone na zelené         %.2f : 1" % contrast(T.accent, T.bg))
    print("zelená na bone ploše   %.2f : 1" % contrast(T.bg, T.accent))
    print("sazba na zelené        %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na zelené      %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
