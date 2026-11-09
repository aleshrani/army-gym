# -*- coding: utf-8 -*-
"""Army Gym — carousel ETIKETA: na co se na obalu dívat a co to znamená.

Praktický průvodce, ne tabulka faktorů. Každý slajd říká, kde se na obalu dívat
a co ta věc znamená podle předpisu, který je na slajdu jmenovaný:
- pořadí složek — nařízení (EU) 1169/2011, článek 18
- jednotky energie — převod kcal a kJ
- nápisy o bílkovinách a o tuku — nařízení (ES) 1924/2006, příloha
- řádky „z toho" v povinné tabulce a definice nasycených mastných kyselin —
  nařízení (EU) 1169/2011, článek 30 a příloha I

Žádné srovnávání živin mezi sebou, žádné rovnítko, žádná rada od nás.

Sedm slajdů (rozšířeno o tuk a nasycené mastné kyseliny), 1080 × 1350.
Barevná kombinace: zeleno-okrová (GREEN_OKR).
"""
import os
from PIL import Image
from carousel_base import Slide, GREEN_OKR, W, contrast
import svgart_etiketa as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = GREEN_OKR
TOTAL = 7


def body_block(sl, kicker, number, headline, body, idx):
    """Stejný rastr jako carousel_base.data_slide, jen s patičkou na sedm slajdů.
    carousel_base se kvůli tomu nemění — má pevně total=6."""
    sl.logo()
    sl.text(90, 686, kicker, 28, sl.t.accent, True, 10)
    sl.text(90, 726, number, sl.fit(number, 146, 900), sl.t.accent, True, 0)
    sl.text(90, 886, headline, sl.fit(headline, 64, 900), sl.t.type, True, 1)
    lines = sl.wrap(body, 37, 900, bold=False, track=0)
    assert len(lines) <= 4, "tělo textu má %d řádků: %s" % (len(lines), lines)
    for i, ln in enumerate(lines):
        sl.text(90, 984 + i * 50, ln, 37, sl.t.type, False, 0)
    sl.footer(idx, TOTAL)


def cover():
    sl = Slide(T, seed=11)
    sl.logo()
    bars = [0.34, 0.62, 0.88, 1.00]
    y = 455
    for frac in bars:
        sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + 900 * frac), sl.p(y + 26)],
                               radius=sl.p(6), fill=T.accent)
        y += 34
    lines = ["ETIKETA:", "NA CO SE DÍVAT", "A CO TO ZNAMENÁ"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sl.text(90, 1077, "POŘADÍ SUROVIN, JEDNOTKY, NÁPISY A ŘÁDKY V TABULCE.", 37, T.type,
            False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=19)
    art.desc_bars(sl, "SEZNAM SLOŽENÍ NA OBALU",
                  [("1. SUROVINA — TÉ JE V BALENÍ NEJVÍC", 1.00, True),
                   ("2. SUROVINA", 0.74, False),
                   ("3. SUROVINA", 0.52, False),
                   ("4. SUROVINA", 0.34, False),
                   ("5. SUROVINA", 0.22, False)],
                  "SEŘAZENO SESTUPNĚ PODLE HMOTNOSTI")
    body_block(sl,
               "NAŘÍZENÍ EU 1169/2011, ČLÁNEK 18",
               "1. V POŘADÍ",
               "TOHO JE V BALENÍ NEJVÍC",
               "Složení je na obalu seřazené sestupně podle hmotnosti. Co stojí v seznamu "
               "první, toho je uvnitř nejvíc. Co je poslední, toho nejmíň.", 2)
    return sl


def s03():
    sl = Slide(T, seed=27)
    art.unit_pair(sl, "TÁŽ ENERGIE VE DVOU JEDNOTKÁCH",
                  [("V KILOKALORIÍCH", "1 KCAL"), ("V KILOJOULECH", "4,184 KJ")],
                  "OBĚ JEDNOTKY JSOU NA OBALU POVINNÉ")
    body_block(sl,
               "PŘEVOD JEDNOTEK ENERGIE",
               "4,184 KJ",
               "JE JEDNA KILOKALORIE",
               "Proto jsou u energie na obalu dvě čísla a to v kilojoulech je vyšší. "
               "Údaj 2 000 kJ odpovídá zhruba 478 kcal.", 3)
    return sl


def s04():
    sl = Slide(T, seed=33)
    art.share_bar(sl, "ABY SMĚL BÝT NA OBALU NÁPIS", "„S VYSOKÝM OBSAHEM BÍLKOVIN“",
                  20, "20 %", "ZBYTEK ENERGIE",
                  "MUSÍ VÝROBEK SPLNIT TUHLE PODMÍNKU")
    body_block(sl,
               "NAŘÍZENÍ ES 1924/2006",
               "20 %",
               "PODMÍNKA PRO TEN NÁPIS",
               "Nápis „s vysokým obsahem bílkovin“ smí výrobek nést, když z něj bílkoviny "
               "dodávají alespoň pětinu energie. U nápisu „zdroj bílkovin“ je to 12 %.", 4)
    return sl


def s05():
    sl = Slide(T, seed=39)
    art.claim_rows(sl, "CO MUSÍ SPLNIT NÁPIS O TUKU",
                   [("„S NÍZKÝM OBSAHEM TUKU“", "NEJVÝŠ 3 G / 100 G"),
                    ("„BEZ TUKU“", "NEJVÝŠ 0,5 G / 100 G")],
                   "PEVNÉ POTRAVINY, HRANICE NA 100 GRAMŮ")
    body_block(sl,
               "STEJNÉ NAŘÍZENÍ O TVRZENÍCH",
               "3 G",
               "TUKU NA 100 GRAMŮ",
               "Do téhle hranice smí výrobek nést nápis „s nízkým obsahem tuku“. "
               "U nápisu „bez tuku“ je hranice 0,5 g na 100 g. U tekutin jsou nižší.", 5)
    return sl


def s06():
    sl = Slide(T, seed=43)
    art.nutri_rows(sl, "POVINNÁ TABULKA NA ZADNÍ STRANĚ",
                   [("ENERGIE", 0, False),
                    ("TUKY", 0, False),
                    ("Z TOHO NASYCENÉ MASTNÉ KYSELINY", 1, True),
                    ("SACHARIDY", 0, False),
                    ("Z TOHO CUKRY", 1, True),
                    ("BÍLKOVINY", 0, False),
                    ("SŮL", 0, False)],
                   "NASYCENÉ POD TUKY, CUKRY POD SACHARIDY")
    body_block(sl,
               "KDE SE V TABULCE DÍVAT",
               "Z TOHO",
               "ČÁST TOHO, CO JE NA ŘÁDKU NAD",
               "Nasycené mastné kyseliny jsou podle nařízení mastné kyseliny bez dvojné "
               "vazby a jsou částí tuků. Cukry jsou stejně tak částí sacharidů.", 6)
    return sl


def s07():
    sl = Slide(T, seed=51)
    sl.logo()
    lines = ["AŤ TO MÁŠ PO RUCE", "V OBCHODĚ."]
    size = min(sl.fit(t, 105, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "ULOŽ SI TO.", 72)
    sl.text(W / 2, 980, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10,
            align="c")
    sl.footer(TOTAL, TOTAL)
    return sl


def main():
    fns = [cover, s02, s03, s04, s05, s06, s07]
    for i, fn in enumerate(fns, start=1):
        fn().save(os.path.join(OUT, "%02d.png" % i))
    cols, rows = 4, 2
    sheet = Image.new("RGB", (cols * 360 + (cols + 1) * 8, rows * 450 + (rows + 1) * 8),
                      (24, 24, 24))
    for i in range(len(fns)):
        im = Image.open(os.path.join(OUT, "%02d.png" % (i + 1))).resize((360, 450),
                                                                        Image.LANCZOS)
        sheet.paste(im, (8 + (i % cols) * 368, 8 + (i // cols) * 458))
    sheet.save(os.path.join(OUT, "_nahled_vsech_slajdu.png"))
    print("okr na zelené         %.2f : 1" % contrast(T.accent, T.bg))
    print("zelená na okr ploše   %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na zelené        %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na zelené     %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
