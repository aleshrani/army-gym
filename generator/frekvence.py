# -*- coding: utf-8 -*-
"""Army Gym — carousel FREKVENCE: kolik tréninku stačí na začátek.
Barevná kombinace: černo-okrová (BLACK_OKR). Šest slajdů 1080 × 1350.
"""
import os, sys
from PIL import Image
from carousel_base import Slide, BLACK_OKR, W, H, contrast
import svgart_freq as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = BLACK_OKR


def cover():
    sl = Slide(T, seed=3)
    sl.logo()
    # dekorativní pás — stejný systém jako odsouhlasené obálky
    bars = [0.40, 0.60, 0.80, 1.00]          # jedna barva, rostoucí délka
    y = 455
    for frac in bars:
        wpx = 900 * frac
        sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + wpx), sl.p(y + 26)],
                               radius=sl.p(6), fill=T.accent)
        y += 34
    lines = [("JAK SI POSKLÁDAT", T.accent), ("TRÉNINKOVÝ", T.type), ("TÝDEN", T.type)]
    size = min(sl.fit(t, 112, 900) for t, _ in lines)
    for i, (t, c) in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, c, True, 1)
    sl.text(90, 1077, "ČTYŘI ČÍSLA PRO PRVNÍ MĚSÍCE V GYMU.", 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.accent, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=7)
    art.week_blocks(sl, ["PO", "ÚT", "ST", "ČT", "PÁ", "SO", "NE"], [1, 4],
                    "TÝDEN", "DVA ZÁSAHY NA PARTII, MEZI NIMI PAUZA")
    sl.data_slide(
        "JAK ČASTO NA JEDNU PARTII",
        "2×",
        "ZA TÝDEN NA PARTII",
        "Když se partie dostane na řadu dvakrát v týdnu, přibere víc než při jednom tréninku. "
        "Na tom se shodlo deset studií. Podle toho se skládá celý týden.", 2)
    return sl


def s03():
    sl = Slide(T, seed=11)
    art.saturation(sl, [(0, "0"), (5, "5"), (10, "10"), (15, "15"), (20, "20")], 20,
                   10, "10 SÉRIÍ", "BLÍZKO MAXIMA", "SÉRIÍ NA PARTII ZA TÝDEN")
    sl.data_slide(
        "KOLIK SÉRIÍ NA PARTII",
        "10",
        "SÉRIÍ ZA TÝDEN",
        "Každá další série za týden přidá k přírůstku asi 0,37 %. Okolo desíti sérií na partii "
        "se ale křivka láme a další objem přidává mnohem méně.", 3)
    return sl


def s04():
    sl = Slide(T, seed=17)
    art.scale_pill(sl, "ZÁTĚŽ Z JEDNOHO MAXIMÁLNÍHO OPAKOVÁNÍ", [0, 20, 40, 60, 80, 100],
                   60, "60 %", 80, "PO LETECH TRÉNINKU", "% Z MAXIMA")
    sl.data_slide(
        "JAK TĚŽKÁ ZÁTĚŽ NA ZAČÁTKU",
        "60 %",
        "ZE SVÉHO MAXIMA",
        "U lidí bez tréninkové historie vyšel největší přírůstek síly při zátěži okolo 60 % "
        "maxima a čtyřech sériích na partii. Po letech tréninku se optimum posouvá k 80 %.", 4)
    return sl


def s05():
    sl = Slide(T, seed=23)
    art.hbars(sl, "", [("KRÁTKÁ PAUZA", 1, "1 MIN", False),
                       ("DELŠÍ PAUZA", 3, "3 MIN", True)],
              3, "VÍC SÍLY I SVALU ZA OSM TÝDNŮ")
    sl.data_slide(
        "PAUZA MEZI SÉRIEMI",
        "3 MINUTY",
        "NEŽ JDEŠ DO DALŠÍ SÉRIE",
        "V osmitýdenním pokusu přibrali muži při třech minutách pauzy víc síly i svalu než "
        "při jedné minutě. S delší pauzou uděláš v další sérii víc opakování.", 5)
    return sl


def s06():
    sl = Slide(T, seed=29)
    sl.logo()
    lines = [("POSKLÁDEJ SI TÝDEN", T.type), ("A PŘIJĎ TO ODCVIČIT.", T.type),
             ("ULOŽ SI TO.", T.accent)]
    size = min(sl.fit(t, 105, 900) for t, _ in lines)
    for i, (t, c) in enumerate(lines):
        sl.text(W / 2, 535 + i * 118, t, size, c, True, 1, align="c")
    sl.text(W / 2, 960, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10,
            align="c")
    sl.footer(6)
    return sl


def main():
    for i, fn in enumerate([cover, s02, s03, s04, s05, s06], start=1):
        p = os.path.join(OUT, "%02d.png" % i)
        fn().save(p)
        print("ok", p)
    # kontaktní list
    sheet = Image.new("RGB", (3 * 360 + 4 * 8, 2 * 450 + 3 * 8), (24, 24, 24))
    for i in range(6):
        im = Image.open(os.path.join(OUT, "%02d.png" % (i + 1))).resize((360, 450), Image.LANCZOS)
        sheet.paste(im, (8 + (i % 3) * 368, 8 + (i // 3) * 458))
    sheet.save(os.path.join(OUT, "_nahled_vsech_slajdu.png"))
    print("kontrast akcent/podklad %.2f : 1" % contrast(T.accent, T.bg))
    print("kontrast podklad-text na akcentu %.2f : 1" % contrast(T.bg, T.accent))
    print("kontrast sazba/podklad %.2f : 1" % contrast(T.type, T.bg))
    print("kontrast patička/podklad %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
