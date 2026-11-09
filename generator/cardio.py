# -*- coding: utf-8 -*-
"""Army Gym — carousel CARDIO: ČTYŘI ČÍSLA OD ACSM.

Naplánovaný běh 30. 9. 2026, téma vybral Claude (Aleš u toho nebyl).
Nosičem je stanovisko ACSM ke kvantitě a kvalitě cvičení (Garber et al.,
Med Sci Sports Exerc 2011;43(7):1334–1359), jmenované na každém datovém slajdu.

Záměrně bez týdenních minut (150 min opakuje carousel WHO) a bez počtu dní
v týdnu (poučení z odmítnuté FREKVENCE). Řeší se intenzita a délka jednoho
tréninku — to, na co člověk kouká na páse nebo na rotopedu.

Barevná kombinace: černo-okrová (BLACK_OKR) — další na řadě podle zásobníku.
CTA na slajdu 06: ULOŽ SI TO. V popisku otázka.
Šest slajdů 1080 × 1350.
"""
import os
import sys
from PIL import Image
from carousel_base import Slide, BLACK_OKR, W, contrast
import svgart_cardio as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = BLACK_OKR


def _data(sl, kicker, number, headline, body, idx):
    for ln in sl.wrap(body, 37, 900, bold=False, track=0)[:-1]:
        last = ln.split()[-1]
        assert len(last) > 1, "jednopísmenné slovo na konci řádku: %r" % ln
    assert sl.tw(kicker, sl.font(28, True), 10) / sl.s <= 900, "kicker přetéká"
    sl.data_slide(kicker, number, headline, body, idx)


def cover():
    sl = Slide(T, seed=601)
    sl.logo()
    art.cover_bars(sl, y_base=560, filled=2)
    lines = ["CARDIO:", "ČTYŘI ČÍSLA", "OD ACSM"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "TEPOVKA, POCIT NÁMAHY A DÉLKA TRÉNINKU."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=607)
    art.zone_scale(sl, "INTENZITA JAKO PROCENTO TEPOVÉ REZERVY", (40, 60), (60, 90),
                   [0, 40, 60, 90], "STŘEDNÍ", "VYSOKÁ",
                   "",
                   "PLNÉ = STŘEDNÍ INTENZITA · OBTAŽENÉ = VYSOKÁ")
    _data(sl,
          "ACSM — STŘEDNÍ INTENZITA",
          "40 AŽ 59 %",
          "TEPOVÉ REZERVY",
          "Tak ACSM vymezuje střední intenzitu cardia. Tepová rezerva je rozdíl "
          "mezi maximální a klidovou tepovkou. Od 60 do 89 % ji ACSM řadí "
          "do vysoké intenzity.", 2)
    return sl


def s03():
    sl = Slide(T, seed=613)
    art.hr_strip(sl, "PŘÍKLAD: KLIDOVÁ TEPOVKA 60, MAXIMÁLNÍ 180", 60, 180, (108, 131),
                 "KLID", "REZERVA 120", "40–59 %",
                 "VYZNAČENÉ PÁSMO = STŘEDNÍ INTENZITA V PŘÍKLADU")
    _data(sl,
          "ACSM — PŘEPOČET NA TEPY",
          "108 AŽ 131",
          "TEPŮ ZA MINUTU V PŘÍKLADU",
          "Rezerva je tu 120 tepů a 40 až 59 % z ní dělá 48 až 71 tepů. "
          "Ty se přičtou ke klidové tepovce. Se svými čísly vyjde každému "
          "jiné pásmo.", 3)
    return sl


def s04():
    sl = Slide(T, seed=619)
    art.rpe_table(sl, "BORGOVA ŠKÁLA VNÍMANÉ NÁMAHY 6–20 PODLE ACSM",
                  [("POD 9", "VELMI LEHKÁ"),
                   ("9 AŽ 11", "LEHKÁ"),
                   ("12 AŽ 13", "STŘEDNÍ"),
                   ("14 AŽ 17", "VYSOKÁ"),
                   ("18 A VÍC", "TÉMĚŘ AŽ ÚPLNĚ MAXIMÁLNÍ")], 2)
    _data(sl,
          "ACSM — POCIT NÁMAHY",
          "12 AŽ 13",
          "NA ŠKÁLE OD 6 DO 20",
          "Takhle ACSM popisuje střední intenzitu podle toho, jak námahu sám "
          "vnímáš. Škála začíná na šestce a končí na dvacítce. Jde použít "
          "i bez hodinek.", 4)
    return sl


def s05():
    sl = Slide(T, seed=631)
    art.dur_bars(sl, "MINUTY CARDIA ZA DEN PODLE INTENZITY",
                 [("STŘEDNÍ", 30, 60, True), ("VYSOKÁ", 20, 60, False)],
                 60, [0, 10, 20, 30, 40, 50, 60], "MINUTY ZA DEN")
    _data(sl,
          "ACSM — DÉLKA CARDIA",
          "30 AŽ 60 MIN",
          "ZA DEN PŘI STŘEDNÍ INTENZITĚ",
          "Tolik času na cardio za den uvádí ACSM při střední intenzitě, "
          "tedy v pásmu z předchozích slajdů. Při vysoké intenzitě je rozsah "
          "20 až 60 minut.", 5)
    return sl


def s06():
    sl = Slide(T, seed=641)
    sl.logo()
    lines = ["AŤ TO MÁŠ PO RUCE", "NA PÁSE."]
    size = min(sl.fit(t, 105, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "ULOŽ SI TO.", 72)
    sl.text(W / 2, 980, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10,
            align="c")
    sl.footer(6)
    return sl


def main(out=None):
    out = out or OUT
    fns = [cover, s02, s03, s04, s05, s06]
    for i, fn in enumerate(fns, start=1):
        fn().save(os.path.join(out, "%02d.png" % i))
    sheet = Image.new("RGB", (3 * 360 + 4 * 8, 2 * 450 + 3 * 8), (24, 24, 24))
    for i in range(6):
        im = Image.open(os.path.join(out, "%02d.png" % (i + 1))).resize((360, 450),
                                                                        Image.LANCZOS)
        sheet.paste(im, (8 + (i % 3) * 368, 8 + (i // 3) * 458))
    sheet.save(os.path.join(out, "_nahled_vsech_slajdu.png"))
    print("okr na černé           %.2f : 1" % contrast(T.accent, T.bg))
    print("černá na okrové ploše  %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na černé          %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na černé       %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
