# -*- coding: utf-8 -*-
"""Army Gym — carousel KREATIN: CO DĚLÁ A KOLIK HO BRÁT.

Nahrazuje díly A (co o něm víme) a B (jak ho brát) — jeden kus, který má
přínos i dávkování na jednom místě, a dávka je přepočítaná na tělesnou hmotnost
(zadání Aleše 9/2026).

Všechna čísla jsou z jednoho dokumentu: ISSN position stand ke kreatinu,
JISSN 2017, Kreider et al. Instituce je jmenovaná přímo v textu slajdu.
Poslední slajd navazuje na téma dávky, ne na bariéru.

Barevná kombinace: černo-zlatá (BLACK_GOLD) — kreatinová řada ji drží napořád.
Šest slajdů 1080 × 1350.
"""
import os
from PIL import Image
from carousel_base import Slide, BLACK_GOLD, W, contrast
import svgart_kreatin_dose as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = BLACK_GOLD


def cover():
    sl = Slide(T, seed=131)
    sl.logo()
    # dvě plochy — přínos a dávka, dvě věci, které carousel řeší
    y, bh, gap = 462, 40, 20
    pw = (900 - gap) / 2
    sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + pw), sl.p(y + bh)],
                           radius=sl.p(8), fill=T.accent)
    sl.d.rounded_rectangle([sl.p(90 + pw + gap), sl.p(y), sl.p(990), sl.p(y + bh)],
                           radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["KREATIN:", "CO DĚLÁ", "A KOLIK HO BRÁT"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "DÁVKA JE PŘEPOČÍTANÁ NA TĚLESNOU HMOTNOST."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=137)
    art.stacked_gain(sl, "ZÁSOBA KREATINU A FOSFOKREATINU VE SVALU", 0.75,
                     "ZÁSOBA Z JÍDLA", "+ 20 AŽ 40 %", "ZÁSOBA PO NASYCENÍ")
    sl.data_slide(
        "ISSN, STANOVISKO KE KREATINU",
        "20 AŽ 40 %",
        "O TOLIK STOUPNE ZÁSOBA VE SVALU",
        "Z běžné stravy je zásoba podle ISSN naplněná na 60 až 80 procent. "
        "Suplementace kreatin a fosfokreatin ve svalu zvedne o tuhle část.", 2)
    return sl


def s03():
    sl = Slide(T, seed=139)
    art.uplift_columns(sl, "VÝKON PŘI VYSOKÉ INTENZITĚ A OPAKOVANÉ ZÁTĚŽI",
                       "PŘED NASYCENÍM", "PO NASYCENÍ", "+ 10 AŽ 20 %")
    sl.data_slide(
        "TÉŽ STANOVISKO ISSN",
        "10 AŽ 20 %",
        "TOLIK PŘIDÁ VÝKON PO NASYCENÍ",
        "Po naplnění zásoby je podle ISSN výkon při vysoké intenzitě a opakované zátěži "
        "vyšší v tomhle rozsahu, podle toho, o kolik stoupne fosfokreatin ve svalu.", 3)
    return sl


def s04():
    sl = Slide(T, seed=149)
    # 0,3 g na kilo tělesné hmotnosti, od 50 do 100 kg po pěti kilech
    rows = [("%d KG" % kg, ("%.1f G" % (kg * 0.3)).replace(".0", "").replace(".", ","))
            for kg in range(50, 101, 5)]
    art.weight_table_wide(sl, "NASYCENÍ ZÁSOBY PODLE VÁHY", rows,
                          "HMOTNOST", "DENNÍ DÁVKA")
    sl.data_slide(
        "ISSN O NAPLNĚNÍ ZÁSOBY",
        "0,3 G / KG",
        "DÁVKA NA NAPLNĚNÍ ZÁSOBY",
        "Tolik na kilo tělesné hmotnosti za den uvádí ISSN k naplnění zásoby, "
        "rozdělené do čtyř porcí a držené pět až sedm dní.", 4)
    return sl


def s05():
    sl = Slide(T, seed=151)
    art.two_zone_scale(sl, "UDRŽOVACÍ DÁVKA PO NAPLNĚNÍ ZÁSOBY", 0, 12,
                       [0, 2, 4, 6, 8, 10, 12], 3, 5, 10,
                       "3 AŽ 5 G", "U VĚTŠÍCH SPORTOVCŮ AŽ 10 G", "GRAMŮ ZA DEN")
    sl.data_slide(
        "ISSN O UDRŽOVÁNÍ",
        "3 AŽ 5 G",
        "TAKHLE ZŮSTANE ZÁSOBA PLNÁ",
        "Když je zásoba plná, uvádí ISSN k jejímu udržení tuhle denní dávku. "
        "U větších sportovců zmiňuje pět až deset gramů za den.", 5)
    return sl


def s06():
    sl = Slide(T, seed=157)
    sl.logo()
    lines = ["PŘEPOČTI SI TO", "NA SVOJI VÁHU."]
    size = min(sl.fit(t, 105, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "ULOŽ SI TO.", 72)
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
    print("gold na černé          %.2f : 1" % contrast(T.accent, T.bg))
    print("černá na gold ploše    %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na černé          %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na černé       %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
