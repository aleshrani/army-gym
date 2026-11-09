# -*- coding: utf-8 -*-
"""Army Gym — carousel TRÉNINKOVÝ TÝDEN: ČTYŘI ČÍSLA OD ACSM.

Naplánovaný běh 7. 10. 2026, téma vybral Claude (Aleš u toho nebyl).
Pokrývá tři chtěná témata najednou — frekvenci, regeneraci a splity —
a stojí jen na stanoviscích ACSM, jmenovaných na každém datovém slajdu:
  02  2–3 dny v týdnu na každou svalovou skupinu   (Garber et al., MSSE 2011)
  03  48 hodin mezi tréninky téže partie           (Garber et al., MSSE 2011)
  04  8–10 cviků na hlavní svalové skupiny         (Haskell et al., MSSE 2007; ACSM 1998)
  05  4 dny = horní a dolní polovina, každá 2×     (Ratamess et al., MSSE 2009)
Žádné srovnání dvou postupů, žádné „stačí", žádné zdravotní tvrzení.

Barevná kombinace: zeleno-okrová (GREEN_OKR) — další na řadě podle zásobníku.
CTA na slajdu 06: SLEDUJ NÁS. V popisku uložení.
"""
import os
import sys
from PIL import Image
from carousel_base import Slide, GREEN_OKR, W, contrast
import svgart_tyden as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = GREEN_OKR


def ds(sl, kicker, number, headline, body, idx):
    for ln in sl.wrap(body, 37, 900, bold=False, track=0)[:-1]:
        assert len(ln.split()[-1]) > 1, "jednopísmenné slovo na konci řádku: %r" % ln
    assert sl.tw(kicker, sl.font(28, True), 10) / sl.s <= 900, "kicker přetéká"
    sl.data_slide(kicker, number, headline, body, idx)


def cover():
    sl = Slide(T, seed=801)
    sl.logo()
    art.cover_days(sl)
    lines = ["TRÉNINKOVÝ TÝDEN:", "ČTYŘI ČÍSLA", "OD ACSM"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "DNY, PAUZA, CVIKY A ROZDĚLENÍ TĚLA."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=809)
    art.week_row(sl, "PŘÍKLAD: JEDNA SVALOVÁ SKUPINA BĚHEM TÝDNE", (0, 2), (4,), "NOHY",
                 [(True, "2 DNY"), (False, "TŘETÍ DEN")])
    ds(sl, "ACSM — DNY V TÝDNU", "2 AŽ 3 DNY", "V TÝDNU NA KAŽDOU SVALOVOU SKUPINU",
       "Tolik dní v týdnu uvádí ACSM pro posilování každé hlavní svalové skupiny. "
       "Stejná partie tak přijde na řadu dvakrát až třikrát za týden.", 2)
    return sl


def s03():
    sl = Slide(T, seed=817)
    art.timeline(sl, "PAUZA MEZI DVĚMA TRÉNINKY NOHOU", 72,
                 [(0, "PO 18:00"), (24, "ÚT 18:00"), (48, "ST 18:00"), (72, "ČT 18:00")],
                 [(0, "NOHY", True), (24, "RAMENA", False), (48, "NOHY", True)],
                 (0, 48, "48 HODIN"))
    ds(sl, "ACSM — PAUZA MEZI TRÉNINKY", "48 HODIN", "MEZI TRÉNINKY STEJNÉ PARTIE",
       "Tolik času uvádí ACSM mezi dvěma tréninky stejné svalové skupiny. "
       "Hlídá se pro každou partii zvlášť.", 3)
    return sl


def s04():
    sl = Slide(T, seed=823)
    art.group_pills(sl, "HLAVNÍ SVALOVÉ SKUPINY PODLE ACSM",
                    ["NOHY", "BOKY", "ZÁDA", "HRUDNÍK", "RAMENA", "PAŽE", "TRUP"], 4)
    ds(sl, "ACSM — POČET CVIKŮ", "8 AŽ 10", "CVIKŮ NA HLAVNÍ SVALOVÉ SKUPINY",
       "Tolik cviků uvádí ACSM pro posilování celého těla v jednom tréninku. "
       "Dohromady mají zapojit všechny partie z obrázku.", 4)
    return sl


def s05():
    sl = Slide(T, seed=831)
    art.split_band(sl, "PŘÍKLAD: ČTYŘI TRÉNINKY ZA TÝDEN", "CELÉ TĚLO",
                   [("HORNÍ POLOVINA", "PO + ČT"), ("DOLNÍ POLOVINA", "ÚT + PÁ")])
    ds(sl, "ACSM — ROZDĚLENÝ TRÉNINK", "4 DNY", "KAŽDÁ POLOVINA TĚLA DVAKRÁT",
       "Takhle ACSM popisuje trénink rozdělený na horní a dolní polovinu těla. "
       "Každá svalová skupina tak za týden přijde na řadu dvakrát.", 5)
    return sl


def s06():
    sl = Slide(T, seed=839)
    sl.logo()
    lines = ["AŤ VÍŠ, JAK SE TÝDEN", "V GYMU SKLÁDÁ."]
    size = min(sl.fit(t, 105, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "SLEDUJ NÁS.", 72)
    sl.text(W / 2, 980, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10,
            align="c")
    sl.footer(6)
    return sl


def main(out=None):
    out = out or OUT
    if not os.path.isdir(out):
        os.makedirs(out)
    fns = [cover, s02, s03, s04, s05, s06]
    for i, fn in enumerate(fns, start=1):
        fn().save(os.path.join(out, "%02d.png" % i))
    sheet = Image.new("RGB", (3 * 360 + 4 * 8, 2 * 450 + 3 * 8), (24, 24, 24))
    for i in range(6):
        im = Image.open(os.path.join(out, "%02d.png" % (i + 1))).resize((360, 450),
                                                                        Image.LANCZOS)
        sheet.paste(im, (8 + (i % 3) * 368, 8 + (i // 3) * 458))
    sheet.save(os.path.join(out, "_nahled_vsech_slajdu.png"))
    print("okr na zelené          %.2f : 1" % contrast(T.accent, T.bg))
    print("zelená na okrové ploše %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na zelené         %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na zelené      %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
