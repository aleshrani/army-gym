# -*- coding: utf-8 -*-
"""Army Gym — carousel REGENERACE: čtyři čísla, která se dají změřit.

Provedení podle revize: každý slajd nese buď naměřenou hodnotu, nebo oficiální
doporučení instituce, které je na slajdu jmenovaná. Žádné „stačí", „musíš",
žádné srovnání dvou postupů, žádná rada od nás.

Barevná kombinace: zeleno-bone (GREEN_BONE). Šest slajdů 1080 × 1350.
"""
import os
from PIL import Image
from carousel_base import Slide, GREEN_BONE, W, contrast
import svgart_regen as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = GREEN_BONE


def cover():
    sl = Slide(T, seed=5)
    sl.logo()
    bars = [0.40, 0.60, 0.80, 1.00]
    y = 455
    for frac in bars:
        sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + 900 * frac), sl.p(y + 26)],
                               radius=sl.p(6), fill=T.accent)
        y += 34
    lines = ["SPÁNEK:", "ČTYŘI ČÍSLA", "A JEJICH ZDROJ"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sl.text(90, 1077, "DÉLKA, CYKLY, REM A KOFEIN.", 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=13)
    art.scale_zone(sl, "DÉLKA SPÁNKU U DOSPĚLÝCH", 4, 11, [4, 5, 6, 7, 8, 9, 10, 11],
                   7, "7 A VÍC", "DOPORUČENÍ", "HODIN ZA NOC")
    sl.data_slide_mono(
        "SPOLEČNÉ STANOVISKO AASM A SRS",
        "7 HODIN",
        "A VÍC ZA NOC",
        "Tolik uvádí pro dospělé společné stanovisko American Academy of Sleep Medicine "
        "a Sleep Research Society z roku 2015.", 2)
    return sl


def s03():
    sl = Slide(T, seed=19)
    art.block_row(sl, "CYKLY ZA JEDNU NOC", 6, 4, "CYKLUS",
                  "ČTYŘI AŽ ŠEST CYKLŮ ZA NOC")
    sl.data_slide_mono(
        "JEDEN CYKLUS SPÁNKU",
        "90 MINUT",
        "AŽ 110 MINUT",
        "Tak dlouho trvá jeden cyklus spánku a za noc jich dospělý projde čtyři až šest. "
        "Popisuje to americký National Institute of Neurological Disorders and Stroke.", 3)
    return sl


def s04():
    sl = Slide(T, seed=31)
    art.stacked_bar(sl, "Z ČEHO SE SKLÁDÁ NOC DOSPĚLÉHO",
                    [("LEHKÝ SPÁNEK N1 + N2", 55), ("HLUBOKÝ N3", 20), ("REM", 25)], 2,
                    "PODÍLY STADIÍ NA CELKOVÉ DÉLCE SPÁNKU")
    sl.data_slide_mono(
        "PŘEHLED INSTITUTE OF MEDICINE",
        "20 AŽ 25 %",
        "NOCI TVOŘÍ REM SPÁNEK",
        "Zbytek noci je lehký spánek N1 a N2 a hluboký spánek N3. Tyhle podíly zůstávají "
        "u dospělého po celý život v podobném rozsahu.", 4)
    return sl


def s05():
    sl = Slide(T, seed=37)
    art.pair_plates(sl, "CO UVÁDÍ EFSA PRO ZDRAVÉ DOSPĚLÉ",
                    [("JEDNORÁZOVĚ", "200 MG"), ("ZA CELÝ DEN", "400 MG")],
                    "TĚHOTNÝCH ŽEN SE STANOVISKO NETÝKÁ")
    sl.data_slide_mono(
        "STANOVISKO EFSA Z ROKU 2015",
        "400 MG",
        "KOFEINU ZA DEN",
        "Evropský úřad pro bezpečnost potravin uvádí, že u zdravých dospělých nevzbuzuje "
        "obavy denní příjem do 400 mg a jednorázová dávka do 200 mg.", 5)
    return sl


def s06():
    sl = Slide(T, seed=41)
    sl.logo()
    lines = ["NAJDEŠ NÁS", "V BOHNICÍCH."]
    size = min(sl.fit(t, 105, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "SLEDUJ NÁS.", 72)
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
    print("bone na zelené        %.2f : 1" % contrast(T.accent, T.bg))
    print("zelená na bone ploše  %.2f : 1" % contrast(T.bg, T.accent))
    print("tlumené na zelené     %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
