# -*- coding: utf-8 -*-
"""Army Gym — carousel NABÍRÁNÍ SVALŮ: ČTYŘI ČÍSLA OD ACSM.

Naplánovaný běh 26. 9. 2026, téma vybral Claude (Aleš u toho nebyl).
Nosičem je stanovisko ACSM k progresi v silovém tréninku (Med Sci Sports Exerc
2009;41(3):687–708), jmenované na každém datovém slajdu.

Žádné srovnání dvou postupů (začátečník vs. pokročilý, nízká vs. vysoká
opakování se neřeší), žádné zdravotní tvrzení, žádné „stačí" a „musíš".
Čísla jsou předpis zátěže, ne fyziologie těla.

Barevná kombinace: černo-zlatá (BLACK_GOLD) — další na řadě podle zásobníku.
CTA na slajdu 06: ULOŽ SI TO. V popisku otázka.
Šest slajdů 1080 × 1350.
"""
import os
from PIL import Image
from carousel_base import Slide, BLACK_GOLD, W, contrast
import svgart_svaly as art

OUT = os.path.dirname(os.path.abspath(__file__))
T = BLACK_GOLD


_orig_data_slide = Slide.data_slide


def _checked_data_slide(self, kicker, number, headline, body, idx):
    for ln in self.wrap(body, 37, 900, bold=False, track=0)[:-1]:
        last = ln.split()[-1]
        assert len(last) > 1, "jednopísmenné slovo na konci řádku: %r" % ln
    return _orig_data_slide(self, kicker, number, headline, body, idx)


def cover():
    sl = Slide(T, seed=501)
    sl.logo()
    y, bh, gap = 462, 40, 20
    pw = (900 - 2 * gap) / 3
    for i in range(3):
        x = 90 + i * (pw + gap)
        if i == 0:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y), sl.p(x + pw), sl.p(y + bh)],
                                   radius=sl.p(8), fill=T.accent)
        else:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y), sl.p(x + pw), sl.p(y + bh)],
                                   radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["NABÍRÁNÍ SVALŮ:", "ČTYŘI ČÍSLA", "OD ACSM"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "OPAKOVÁNÍ, SÉRIE, PAUZA A KDY PŘIDAT."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=509)
    art.pct_zone(sl, "ZÁTĚŽ JAKO PROCENTO Z 1RM", (70, 85), [0, 50, 70, 85, 100],
                 "70 AŽ 85 %", "PROCENTA Z 1RM",
                 "PÁSMO PRO ZAČÁTEČNÍKY A MÍRNĚ POKROČILÉ")
    _checked_data_slide(sl, 
        "ACSM — ZÁTĚŽ A OPAKOVÁNÍ",
        "8 AŽ 12",
        "OPAKOVÁNÍ V JEDNÉ SÉRII",
        "Tolik opakování v sérii uvádí ACSM pro nabírání svalů. Zátěž přitom "
        "leží ve vyznačeném pásmu. 1RM je váha, kterou zvedneš jen na jedno opakování.", 2)
    return sl


def s03():
    sl = Slide(T, seed=519)
    art.set_blocks(sl, "SÉRIE NA JEDEN CVIK",
                   ["1. SÉRIE", "2. SÉRIE", "3. SÉRIE"], "8–12", "OPAKOVÁNÍ", 1,
                   "ROZSAH OD JEDNÉ DO TŘÍ SÉRIÍ")
    _checked_data_slide(sl, 
        "ACSM — POČET SÉRIÍ",
        "1 AŽ 3",
        "SÉRIE NA JEDEN CVIK",
        "Tolik sérií na jeden cvik uvádí ACSM u začátečníků a mírně pokročilých. "
        "Každá z nich má svých osm až dvanáct opakování.", 3)
    return sl


def s04():
    sl = Slide(T, seed=521)
    art.rest_axis(sl, "ČAS OD POSLEDNÍHO OPAKOVÁNÍ SÉRIE", 3, (1, 2),
                  "SÉRIE", "ODPOČINEK", "DALŠÍ SÉRIE", "MINUTY",
                  "VYZNAČENÉ PÁSMO = ZAČÁTEK DALŠÍ SÉRIE")
    _checked_data_slide(sl, 
        "ACSM — PAUZA MEZI SÉRIEMI",
        "1 AŽ 2 MIN",
        "ODPOČINEK MEZI SÉRIEMI",
        "Tolik odpočinku mezi sériemi uvádí ACSM pro nabírání svalů. Týká se to "
        "začátečníků a mírně pokročilých. Pauza se počítá od posledního opakování série.", 4)
    return sl


def s05():
    sl = Slide(T, seed=531)
    art.step_cols(sl, "PŘÍKLAD: V PLÁNU 10 OPAKOVÁNÍ",
                  [("TRÉNINK 1", "12", "OPAKOVÁNÍ", "V PLÁNU 10", False, 200),
                   ("TRÉNINK 2", "12", "OPAKOVÁNÍ", "V PLÁNU 10", False, 200),
                   ("TRÉNINK 3", "+2–10 %", "ZÁTĚŽ", "", True, 262)])
    _checked_data_slide(sl, 
        "ACSM — PŘIDÁNÍ ZÁTĚŽE",
        "+2 AŽ 10 %",
        "O TOLIK SE PŘIDÁVÁ NA ZÁTĚŽI",
        "Přidává se podle ACSM, když dva tréninky po sobě uděláš o jedno až dvě "
        "opakování víc, než máš v plánu. Nižší procento se týká malých svalů, "
        "vyšší velkých.", 5)
    return sl


def s06():
    sl = Slide(T, seed=533)
    sl.logo()
    lines = ["AŤ TO MÁŠ PO RUCE", "MEZI SÉRIEMI."]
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
    print("gold na černé          %.2f : 1" % contrast(T.accent, T.bg))
    print("černá na gold ploše    %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na černé          %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na černé       %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
