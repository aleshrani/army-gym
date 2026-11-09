# -*- coding: utf-8 -*-
"""Army Gym — carousel POŘADÍ CVIKŮ: KTERÝ PRVNÍ? (21. 10. 2026, směr „víc gym, míň věda").

Na slajdech žádné instituce. Zdroj v pozadí: ACSM position stand 2009 (Ratamess et al.,
Med Sci Sports Exerc 41(3):687–708) — pořadí cviků a pauzy; viz poznamky_k_carouselu.md.
Barevná kombinace: černo-zlatá. CTA slajd 06: follow. V popisku: uložení.
"""
import os
from PIL import Image
from carousel_base import Slide, BLACK_GOLD, W, contrast
import svgart_poradi as art

OUT = os.environ.get("OUTDIR", os.path.dirname(os.path.abspath(__file__)))
T = BLACK_GOLD


def cover():
    sl = Slide(T, seed=701)
    sl.logo()
    y, bh, gap = 462, 40, 20
    pw = (900 - gap) / 2
    sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + pw), sl.p(y + bh)],
                           radius=sl.p(8), fill=T.accent)
    sl.d.rounded_rectangle([sl.p(90 + pw + gap), sl.p(y), sl.p(990), sl.p(y + bh)],
                           radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["ŠEST CVIKŮ", "V PLÁNU.", "KTERÝ PRVNÍ?"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "ČTYŘI POZNÁMKY K POŘADÍ V JEDNOM TRÉNINKU."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=703)
    art.order_blocks(sl, "ŠEST CVIKŮ V JEDNOM TRÉNINKU", 6, [0, 1],
                     "PRVNÍ DVA NA ZAČÁTKU")
    sl.data_slide(
        "PŘÍKLAD TRÉNINKU — ZAČÁTEK",
        "1. A 2. CVIK",
        "NEJVĚTŠÍ SVALY JDOU NAPŘED",
        "Dřep, mrtvý tah nebo tlak na lavici se v gymu běžně řadí na začátek "
        "tréninku. Hýbou nohy, záda a hrudník a na těžké série máš nejvíc sil.", 2)
    return sl


def s03():
    sl = Slide(T, seed=709)
    art.two_part_bar(sl, "KOLIK KLOUBŮ SE V CVIKU HÝBE",
                     [("2 KLOUBY A VÍC", "DŘEP|TLAK NA LAVICI|VESLOVÁNÍ", 58),
                      ("1 KLOUB", "PŘEDKOP|BICEPS", 42)], 0,
                     "ČTENÍ ZLEVA DOPRAVA = POŘADÍ V TRÉNINKU")
    sl.data_slide(
        "PŘÍKLAD TRÉNINKU — KLOUBY",
        "2 KLOUBY A VÍC",
        "VÍCEKLOUBOVÉ CVIKY JDOU DŘÍV",
        "Dřep hýbe kyčlí i kolenem, tlak na lavici ramenem i loktem. Takové cviky "
        "se obvykle dělají dřív než cviky na jeden kloub, třeba bicepsový zdvih.", 3)
    return sl


def s04():
    sl = Slide(T, seed=719)
    art.plan_rows(sl, "PŘÍKLAD POŘADÍ V JEDNOM TRÉNINKU",
                  ["DŘEP", "TLAK NA LAVICI", "VESLOVÁNÍ", "TLAK NA RAMENA",
                   "BICEPSOVÝ ZDVIH", "TRICEPSOVÝ STAH"], 4,
                  "POSLEDNÍ DVA = MALÉ SVALY")
    sl.data_slide(
        "PŘÍKLAD TRÉNINKU — KONEC",
        "5. A 6. CVIK",
        "MALÉ SVALY NA KONCI",
        "Biceps, triceps nebo lýtka jsou menší svaly a v tréninku obvykle přicházejí "
        "na řadu jako poslední. Velké cviky už máš za sebou.", 4)
    return sl


def s05():
    sl = Slide(T, seed=727)
    art.pause_scale(sl, "ČAS MEZI DVĚMA SÉRIEMI", 150, [0, 30, 60, 90, 120, 150], 60, 120,
                    "60 AŽ 120 S", "OBVYKLÁ PAUZA U CVIČENÍ NA SVALY")
    sl.data_slide(
        "PŘÍKLAD TRÉNINKU — PAUZA",
        "1 AŽ 2 MIN",
        "PAUZA MEZI SÉRIEMI",
        "Mezi dvěma sériemi téhož cviku se při běžném cvičení na svaly obvykle "
        "odpočívá jednu až dvě minuty. Čas se dá měřit na hodinkách nebo na hodinách "
        "na zdi.", 5)
    return sl


def s06():
    sl = Slide(T, seed=733)
    sl.logo()
    lines = ["AŤ VÍŠ, CO JDE", "V TRÉNINKU PO ČEM."]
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
        im = Image.open(os.path.join(OUT, "%02d.png" % (i + 1))).resize((360, 450), Image.LANCZOS)
        sheet.paste(im, (8 + (i % 3) * 368, 8 + (i // 3) * 458))
    sheet.save(os.path.join(OUT, "_nahled_vsech_slajdu.png"))
    print("gold na černé          %.2f : 1" % contrast(T.accent, T.bg))
    print("černá na goldu         %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na černé          %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na černé       %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
