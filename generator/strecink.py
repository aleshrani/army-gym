# -*- coding: utf-8 -*-
"""Army Gym — carousel PROTAHOVÁNÍ: ČTYŘI ČÍSLA OD ACSM.

Téma zadal Aleš 16. 9. 2026. Nosičem je stanovisko ACSM k flexibilitě, jmenované
na každém datovém slajdu — stejný princip jako u odsouhlaseného carouselu WHO.

Žádné srovnání dvou postupů (statický vs. dynamický strečink se neřeší), žádné
zdravotní tvrzení (nic o zraněních ani o bolesti svalů), žádné „stačí" a „musíš".
Čísla mluví o čase a frekvenci, ne o tom, co má kdo dělat.

Barevná kombinace: zeleno-okrová (GREEN_OKR).
CTA na slajdu 06: ULOŽ SI TO. V popisku otázka.

Slajd 04 používá hotovou `two_zone_scale` ze `svgart_kreatin_dose` beze změny.
Šest slajdů 1080 × 1350.
"""
import os
from PIL import Image
from carousel_base import Slide, GREEN_OKR, W, contrast
import svgart_strecink as art
import svgart_kreatin_dose as art2

OUT = os.path.dirname(os.path.abspath(__file__))
T = GREEN_OKR


def cover():
    sl = Slide(T, seed=401)
    sl.logo()
    y, bh, gap = 462, 40, 20
    pw = (900 - gap) / 2
    sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + pw), sl.p(y + bh)],
                           radius=sl.p(8), fill=T.accent)
    sl.d.rounded_rectangle([sl.p(90 + pw + gap), sl.p(y), sl.p(990), sl.p(y + bh)],
                           radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["PROTAHOVÁNÍ:", "ČTYŘI ČÍSLA", "OD ACSM"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "KOLIKRÁT TÝDNĚ, KDY A JAK DLOUHO DRŽET."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=409)
    art.week_blocks(sl, "ROZSAH POHYBU V PRŮBĚHU TÝDNE",
                    ["PO", "ÚT", "ST", "ČT", "PÁ", "SO", "NE"], [1, 3, 5],
                    "ROZLOŽENÍ DO TÝDNE JE NA TOBĚ")
    sl.data_slide(
        "ACSM — STANOVISKO K FLEXIBILITĚ",
        "2 AŽ 3 DNY",
        "TOLIK DNÍ V TÝDNU A VÍC",
        "Tolik dní v týdnu uvádí ACSM u cvičení na rozsah pohybu. Týká se to "
        "hlavních svalových skupin — nohou, zad, hrudníku, ramen a paží.", 2)
    return sl


def s03():
    sl = Slide(T, seed=419)
    art.warmup_axis(sl, "POŘADÍ V RÁMCI JEDNÉ NÁVŠTĚVY", 15, (0, 10), (10, 15),
                    "ROZCVIČKA", "PROTAHOVÁNÍ", "MINUTY")
    sl.data_slide(
        "ACSM — ZAHŘÁTÍ PŘED PROTAHOVÁNÍM",
        "5 AŽ 10 MINUT",
        "LEHKÝ POHYB, KTERÝ JDE PŘED TÍM",
        "Pět až deset minut lehčího pohybu uvádí ACSM jako rozcvičku. "
        "Protahuje se až po ní, na zahřátém svalu.", 3)
    return sl


def s04():
    sl = Slide(T, seed=421)
    art2.two_zone_scale(sl, "VÝDRŽ V JEDNÉ POLOZE", 0, 60,
                        [0, 10, 20, 30, 40, 50, 60], 10, 30, 60,
                        "10 AŽ 30 SEKUND", "NAD 65 LET AŽ 60 SEKUND",
                        "SEKUND V JEDNÉ POLOZE")
    sl.data_slide(
        "ACSM — VÝDRŽ V JEDNÉ POLOZE",
        "10 AŽ 30 S",
        "TAK DLOUHO SE DRŽÍ JEDNA POLOHA",
        "U dospělých uvádí ACSM deset až třicet sekund v jedné poloze. "
        "U lidí nad pětašedesát let je v tom samém stanovisku rozsah "
        "třicet až šedesát sekund.", 4)
    return sl


def s05():
    sl = Slide(T, seed=431)
    art.split_bar(sl, "JAK SE TEN ČAS SKLÁDÁ", 4,
                  "15 S", "60 SEKUND CELKEM",
                  "DVĚ AŽ ČTYŘI OPAKOVÁNÍ TÉŽE POLOHY")
    sl.data_slide(
        "ACSM — ČAS NA SVALOVOU SKUPINU",
        "60 SEKUND",
        "TOLIK ČASU NA JEDNU SKUPINU",
        "Šedesát sekund protahování na jednu svalovou skupinu uvádí ACSM jako "
        "celkový čas. Skládá se ze dvou až čtyř opakování téže polohy.", 5)
    return sl


def s06():
    sl = Slide(T, seed=433)
    sl.logo()
    lines = ["AŤ VÍŠ, KOLIK", "ČASU TOMU DÁT."]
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
    print("okr na zelené          %.2f : 1" % contrast(T.accent, T.bg))
    print("zelená na okrové ploše %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na zelené         %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na zelené      %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
