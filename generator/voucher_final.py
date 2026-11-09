#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Army Gym - darkovy poukaz na cviceni s Lubou, FINALNI verze (navrh 1 - pas).

Zmeny podle klienta:
- format z 210 x 99 mm na 148 x 70 mm (predchozi byl sirokz jako cela A4)
- pisma u vypisovanych poli vyrazne vetsi (3,3 mm misto 2,5 mm)
- maskac na pozadi vyraznejsi, ale ne prehnany
- logo vetsi na lici i na rubu

Format: 148 x 70 mm cisty, 3 mm spad -> 154 x 76 mm, 300 DPI.
Na A4 se vejdou ctyri kusy pod sebou (4 x 70 = 280 mm).
"""

import os
import sys

import voucher as V
from voucher import BLACK, BONE, GREEN, OKR, Card, fields, mm

# preformatovani sdileneho modulu na mensi kus
V.TRIM_W, V.TRIM_H = 148.0, 70.0
V.W_MM = V.TRIM_W + 2 * V.BLEED
V.H_MM = V.TRIM_H + 2 * V.BLEED

TRIM_W, TRIM_H, BLEED = V.TRIM_W, V.TRIM_H, V.BLEED
W_MM, H_MM = V.W_MM, V.H_MM
FB, FR, DPI = V.FB, V.FR, V.DPI

OUT = "/sessions/dreamy-jolly-curie/mnt/outputs/poukazy"
os.makedirs(OUT, exist_ok=True)

# maskac: vyraznejsi rozptyl odstinu okolo hlavni zelene, ale porad textura
CAMO = ["#28301F", "#3A4732", "#222A1A", "#3E4B36"]
M = 10.0                       # levy okraj
MESTO = "MAZURSKÁ 484/2, BOHNICE  ·  SUTERÉN POLIKLINIKY  ·  ARMYGYM.CZ"


def lic():
    c = Card(GREEN)
    c.camo(CAMO, seed=11, n=16, op=0.70)
    c.hatch(BLACK, 0.12, gap_mm=1.9, sw=0.2, seed=6)

    c.logo(TRIM_W - 9, 6.5, 34, BONE, align="r")

    f, s = c.fit("DÁRKOVÝ POUKAZ", FB, 92, 10.6)
    c.text(M, 9, "DÁRKOVÝ POUKAZ", f, BONE, s * 0.02)
    c.text(M, 9 + s * 1.32, "CVIČENÍ S LUBOU", c.font(FB, 5.4), OKR, 0.36)

    c.rect(M, 31.5, 42, 0.8, OKR)
    fields(c, M, 36, TRIM_W - 2 * M, BONE, (152, 158, 142), gap=8.2, lab=3.3)

    c.text(M, 63, MESTO, c.font(FR, 2.5), BONE, 0.2)
    return c


def rub():
    c = Card(GREEN)
    c.camo(CAMO, seed=23, n=16, op=0.70)
    c.hatch(BLACK, 0.12, gap_mm=1.9, sw=0.2, seed=9)
    h = c.logo(TRIM_W / 2, 8, 58, BONE, align="c")
    c.text(TRIM_W / 2, 8 + h + 4.5, "BOHNICE", c.font(FB, 3.4), OKR, 1.5,
           align="c")
    return c


if __name__ == "__main__":
    a, b = lic().img, rub().img
    a.save(f"{OUT}/final_lic.png", dpi=(DPI, DPI))
    b.save(f"{OUT}/final_rub.png", dpi=(DPI, DPI))
    a.save(f"{OUT}/ArmyGym_poukaz_Luba_148x70.pdf", "PDF", resolution=DPI,
           save_all=True, append_images=[b])
    print(f"{a.size[0]} x {a.size[1]} px  =  {W_MM} x {H_MM} mm se spadem")
