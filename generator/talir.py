# -*- coding: utf-8 -*-
"""Army Gym — carousel CO MÁ KOLIK BÍLKOVIN: ČTYŘI POTRAVINY (USDA).

Testovací naplánovaný běh 26. 9. 2026, téma vybral Claude (kandidát ze zásobníku
„Co má kolik bílkovin — jen tabulková data USDA, bez doporučení kolik jich jíst").
Nosič: USDA FoodData Central, jmenovaný na každém datovém slajdu.

Žádné doporučení, kolik bílkovin kdo má jíst, žádné srovnání dvou postupů,
žádné rovnítko mezi potravinami ani živinami, žádné zdravotní tvrzení.

Barevná kombinace: zeleno-okrová (GREEN_OKR) — další na řadě podle zásobníku.
CTA na slajdu 06: SLEDUJ NÁS. V popisku uložení.
Šest slajdů 1080 × 1350.
"""
import os
from PIL import Image
from carousel_base import Slide, GREEN_OKR, W, contrast
import svgart_talir as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = GREEN_OKR


def ds(sl, kicker, number, headline, body, idx):
    """data_slide + kontrola, že na konci řádku nezůstane jednopísmenné slovo."""
    for ln in sl.wrap(body, 37, 900, bold=False, track=0)[:-1]:
        assert len(ln.split()[-1]) > 1, "jednopísmenné slovo na konci řádku: %r" % ln
    sl.data_slide(kicker, number, headline, body, idx)


def cover():
    sl = Slide(T, seed=601)
    sl.logo()
    y, bh, gap = 462, 40, 20
    pw = (900 - 3 * gap) / 4
    for i in range(4):
        x = 90 + i * (pw + gap)
        if i == 0:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y), sl.p(x + pw), sl.p(y + bh)],
                                   radius=sl.p(8), fill=T.accent)
        else:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y), sl.p(x + pw), sl.p(y + bh)],
                                   radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["CO MÁ KOLIK", "BÍLKOVIN:", "ČTYŘI POTRAVINY"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "KUŘE, VEJCE, COTTAGE A ČOČKA PODLE USDA."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=609)
    art.portion_band(sl, "SLOŽENÍ JEDNÉ PORCE", 31, 100, "31 G BÍLKOVIN",
                     "OSTATNÍ SLOŽKY", "100 G PEČENÉHO KUŘECÍHO PRSA",
                     "VĚTŠINU ZBYTKU TVOŘÍ VODA")
    ds(sl, "USDA — KUŘECÍ PRSO", "31 G", "BÍLKOVIN VE 100 G PEČENÉHO PRSA",
       "Tolik uvádí americká databáze potravin USDA u kuřecího prsa bez kůže "
       "po upečení. Číslo platí pro maso zvážené až hotové.", 2)
    return sl


def s03():
    sl = Slide(T, seed=619)
    art.egg_stacks(sl, "SOUČET BÍLKOVIN PODLE POČTU VAJEC", 6.28, 4,
                   ["1 VEJCE", "2 VEJCE", "3 VEJCE", "4 VEJCE"], "%.0f G",
                   "JEDEN BLOK = JEDNO VEJCE BEZ SKOŘÁPKY")
    ds(sl, "USDA — VEJCE", "6 G", "BÍLKOVIN V JEDNOM VEJCI",
       "Tolik uvádí USDA u vejce, které bez skořápky váží padesát gramů. "
       "U nás tomu zhruba odpovídá vejce velikosti M.", 3)
    return sl


def s04():
    sl = Slide(T, seed=621)
    art.portion_table(sl, "POLOTUČNÝ COTTAGE — PORCE A BÍLKOVINY", "PORCE", "BÍLKOVINY",
                      [("100 G", "10 G"), ("150 G", "16 G"), ("200 G", "21 G")], 0,
                      "ZVÝRAZNĚNÝ ŘÁDEK JE Z USDA, OSTATNÍ JSOU PŘEPOČET")
    ds(sl, "USDA — COTTAGE", "10 G", "BÍLKOVIN VE 100 G COTTAGE",
       "Tolik uvádí USDA u polotučného cottage, tedy zrnitého sýra. "
       "Přesné číslo pro konkrétní kelímek najdeš v tabulce na obalu.", 4)
    return sl


def s05():
    sl = Slide(T, seed=631)
    art.state_bars(sl, "ČOČKA — BÍLKOVINY VE 100 G",
                   [("SUCHÁ", 24.6, "25 G", False), ("VAŘENÁ", 9.0, "9 G", True)],
                   25, "", "NA OBALU BÝVÁ ČÍSLO PRO SUCHOU")
    ds(sl, "USDA — ČOČKA", "9 G", "BÍLKOVIN VE 100 G VAŘENÉ ČOČKY",
       "Tolik uvádí USDA u vařené čočky. Při vaření nasaje vodu a přibere "
       "na váze, proto je číslo na sto gramů hotové nižší než u suché.", 5)
    return sl


def s06():
    sl = Slide(T, seed=633)
    sl.logo()
    lines = ["AŤ VÍŠ, CO MÁŠ", "NA TALÍŘI."]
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
    print("okr na zelené          %.2f : 1" % contrast(T.accent, T.bg))
    print("zelená na okrové ploše %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na zelené         %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na zelené      %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
