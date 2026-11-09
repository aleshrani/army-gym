# -*- coding: utf-8 -*-
"""Army Gym — carousel NAKOPÁVAČ: KOLIK KOFEINU A KDY.

Nahrazuje první pokus (KOFEIN — čtyři čísla od EFSA), který Aleš 9/2026 odmítl:
„jsme gym, tohle je moc vědecké". Nosič se proto přesunul od potravinového úřadu
ke sportovní výživě — ISSN, stanovisko ke kofeinu a výkonu (JISSN 2021, Guest et al.),
a dávka je přepočítaná na tělesnou hmotnost, stejně jako u odsouhlaseného kreatinu.

Slajd 05 přidává orientační obsah kofeinu v nápojích podle EFSA — jen jako referenční
hodnoty, žádný denní strop, aby se to nebilo s dávkou od ISSN.

Barevná kombinace: zeleno-bone (GREEN_BONE). Šest slajdů 1080 × 1350.
"""
import os
from PIL import Image
from carousel_base import Slide, GREEN_BONE, W, contrast
import svgart_kofein as art
import svgart_kreatin_dose as art2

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
    lines = ["KOFEIN", "V NAKOPÁVAČI:", "KOLIK A KDY"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "DÁVKA PODLE ISSN, PŘEPOČÍTANÁ NA TVOJI VÁHU."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=223)
    rows = [("%d KG" % kg, "%d–%d" % (kg * 3, kg * 6)) for kg in range(50, 101, 10)]
    art2.weight_table_wide(sl, "DÁVKA PŘED TRÉNINKEM PODLE VÁHY", rows,
                           "HMOTNOST", "MILIGRAMŮ")
    sl.data_slide_mono(
        "ISSN, STANOVISKO KE KOFEINU",
        "3 AŽ 6 MG / KG",
        "TOLIK SI PŘEPOČÍTÁŠ NA SVOJI VÁHU",
        "V tomhle rozsahu na kilo tělesné hmotnosti se podle ISSN výkon opakovaně "
        "zvedal — od vytrvalosti přes sprint po sílu a svalovou vytrvalost.", 2)
    return sl


def s03():
    sl = Slide(T, seed=227)
    art.moment_axis(sl, "ČAS MEZI DÁVKOU A ZAČÁTKEM TRÉNINKU",
                    [(0.0, "90 MIN"), (1 / 3.0, "60 MIN"),
                     (2 / 3.0, "30 MIN"), (1.0, "START")],
                    1 / 3.0, "60 MINUT", "TRÉNINK",
                    "U ŽVÝKAČEK A GELŮ JE TEN ČAS KRATŠÍ")
    sl.data_slide_mono(
        "TÉŽ STANOVISKO ISSN",
        "60 MINUT",
        "NEJBĚŽNĚJŠÍ ČAS PŘED ZÁTĚŽÍ",
        "Takhle dlouho před cvičením se kofein podle ISSN bere nejčastěji. "
        "Ideální čas se liší podle formy, ve které ho člověk má.", 3)
    return sl


def s04():
    sl = Slide(T, seed=229)
    art2.two_zone_scale(sl, "DÁVKA NA KILO TĚLESNÉ HMOTNOSTI", 0, 10,
                        [0, 2, 4, 6, 8, 10], 3, 6, 9,
                        "3 AŽ 6 MG / KG", "SMĚREM K 9 MG / KG",
                        "MILIGRAMŮ NA KILO")
    sl.data_slide_mono(
        "ISSN O VYSOKÝCH DÁVKÁCH",
        "9 MG / KG",
        "ODKUD PŘIBÝVAJÍ NEŽÁDOUCÍ ÚČINKY",
        "U velmi vysokých dávek kolem devíti miligramů na kilo popisuje ISSN "
        "vyšší výskyt nežádoucích účinků.", 4)
    return sl


def s05():
    sl = Slide(T, seed=233)
    rows = [("ENERGETICKÝ NÁPOJ, 250 ML", 80, "80 MG", True),
            ("FILTROVANÁ KÁVA, 200 ML", 90, "90 MG", False),
            ("ESPRESSO, 60 ML", 80, "80 MG", False),
            ("ČAJ, 220 ML", 50, "50 MG", False),
            ("KOLA, 355 ML", 40, "40 MG", False)]
    art.source_bars(sl, "ORIENTAČNÍ OBSAH PODLE EFSA", rows, 90,
                    "NAKOPÁVAČ SI PŘIČTI PODLE ETIKETY")
    sl.data_slide_mono(
        "EFSA O OBSAHU V NÁPOJÍCH",
        "80 MG",
        "TOLIK MÁ PLECHOVKA ENERGEŤÁKU",
        "Kolik kofeinu má nakopávač, najdeš na jeho etiketě. U nápojů uvádí "
        "orientační hodnoty EFSA, skutečný obsah se liší podle výrobce.", 5)
    return sl


def s06():
    sl = Slide(T, seed=239)
    sl.logo()
    lines = ["KOLIK TOHO JE,", "ZÁLEŽÍ NA TVOJÍ VÁZE."]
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
    print("tlumené na zelené      %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
