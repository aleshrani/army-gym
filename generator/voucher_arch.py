#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Army Gym - osazovaci arch: 4x darkovy poukaz na jednu A4, oboustranne.

Klic k tomu, aby to slo strihat nuzkama:

1. Poukazy lezi NATESNO pod sebou, bez mezer. Jeden strih tedy deli dva
   poukazy naraz a po obou stranach rezu je zelene pozadi - i kdyz se strih
   o dva milimetry mine, nikde nevznikne bily pruh.
2. Kolem celeho bloku je jeste 3 mm pozadi navic (spad). Vnejsi strih proto
   taky nemusi byt presny.
3. Rezove znacky lezi v bilem okraji, ktery se pri strihani odstrihne.

Blok: 4 x 70 = 280 mm na vysku, 148 mm na sirku, plus 3 mm spad dokola,
tedy 154 x 286 mm. Na A4 (210 x 297) je vycentrovany - proto rub sedi na lic
i pri obraceni po delsi hrane.
"""

import os

from PIL import Image, ImageDraw

import voucher as V
import voucher_final as F

DPI = V.DPI
A4_W, A4_H = 210.0, 297.0
CW, CH = F.TRIM_W, F.TRIM_H          # 148 x 70 mm cisty poukaz
BLEED = V.BLEED                      # 3 mm
ROWS = 4

OUT = "/sessions/dreamy-jolly-curie/mnt/outputs/poukazy"
os.makedirs(OUT, exist_ok=True)


def mm(v):
    return v * DPI / 25.4


BLOCK_W, BLOCK_H = CW, CH * ROWS
X0 = (A4_W - BLOCK_W) / 2            # 31,0 mm
Y0 = (A4_H - BLOCK_H) / 2            # 8,5 mm


def sheet(card_img, marks=True):
    """Vysadi ctyri kusy pod sebe. Kazdy se vklada VCETNE spadu, takze se
    rady o 3 mm prekryvaji a mezi nimi nikde neni bila."""
    page = Image.new("RGB", (round(mm(A4_W)), round(mm(A4_H))), (255, 255, 255))
    for i in range(ROWS):
        # levy horni roh spadove verze = cisty roh minus spad
        x = round(mm(X0 - BLEED))
        y = round(mm(Y0 + i * CH - BLEED))
        page.paste(card_img, (x, y))

    if marks:
        d = ImageDraw.Draw(page)
        w = max(1, round(mm(0.2)))
        # vodorovne rezy - znacky do bocnich okraju (28 mm, uplne bezpecne)
        for k in range(ROWS + 1):
            y = mm(Y0 + k * CH)
            d.line([(mm(X0 - 10), y), (mm(X0 - 5), y)], fill=(0, 0, 0), width=w)
            d.line([(mm(X0 + CW + 5), y), (mm(X0 + CW + 10), y)],
                   fill=(0, 0, 0), width=w)
        # svisle rezy - znacky nahore a dole, 4 az 7 mm od hrany papiru
        for x in (mm(X0), mm(X0 + CW)):
            d.line([(x, mm(Y0 - 5)), (x, mm(Y0 - 2))], fill=(0, 0, 0), width=w)
            d.line([(x, mm(Y0 + BLOCK_H + 2)), (x, mm(Y0 + BLOCK_H + 5))],
                   fill=(0, 0, 0), width=w)
    return page


if __name__ == "__main__":
    lic = F.lic().img
    rub = F.rub().img
    p1 = sheet(lic, marks=True)
    p2 = sheet(rub, marks=False)
    p1.save(f"{OUT}/arch_lic.png", dpi=(DPI, DPI))
    p2.save(f"{OUT}/arch_rub.png", dpi=(DPI, DPI))
    p1.save(f"{OUT}/ArmyGym_poukaz_Luba_ARCH_A4_4kusy.pdf", "PDF",
            resolution=DPI, save_all=True, append_images=[p2])
    print(f"arch {p1.size[0]} x {p1.size[1]} px = A4 pri {DPI} DPI")
    print(f"blok {BLOCK_W} x {BLOCK_H} mm, spad {BLEED} mm, "
          f"okraje {X0} mm po stranach, {Y0} mm nahore a dole")
