# -*- coding: utf-8 -*-
"""Army Gym — carousel ROZCVIČNÉ SÉRIE (4. 11. 2026, směr „víc gym, míň věda").
Na slajdech žádné instituce. Barva: černo-okrová. Slajd 06: follow. Popisek: uložení."""
import os
from PIL import Image
from carousel_base import Slide, BLACK_OKR, W, contrast
import svgart_prvni as p1
import svgart_rozcvicne as art

OUT = os.environ.get("OUTDIR", os.path.dirname(os.path.abspath(__file__)))
T = BLACK_OKR


def cover():
    sl = Slide(T, seed=901)
    sl.logo()
    y, bh, gap = 462, 40, 20
    pw = (900 - gap) / 2
    sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + pw), sl.p(y + bh)], radius=sl.p(8), fill=T.accent)
    sl.d.rounded_rectangle([sl.p(90 + pw + gap), sl.p(y), sl.p(990), sl.p(y + bh)],
                           radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["PRVNÍ CVIK.", "JAK SE K", "PRÁCI DOSTAT?"]
    size = min(sl.fit(t, 112, 900, True, 1) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "ČTYŘI ČÍSLA Z ROZCVIČNÝCH SÉRIÍ."
    sl.text(90, 1077, sub, sl.fit(sub, 37, 900, False, 0), T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=903)
    p1.warm_bar(sl, "PŘED PRVNÍM CVIKEM", ["3 ROZCVIČNÉ", "SÉRIE"], ["PRACOVNÍ", "SÉRIE"],
                "LEHČÍ NEŽ TA, CO ZAPOČÍTÁVÁŠ")
    sl.data_slide("ROZCVIČNÉ SÉRIE — KOLIK", "3", "ROZCVIČNÉ SÉRIE PŘED PRVNÍM CVIKEM",
                  "U prvního cviku v gymu se obvykle dělají tři lehčí série. Teprve potom "
                  "přijde pracovní série, která se počítá do plánu.", 2)
    return sl


def s03():
    sl = Slide(T, seed=909)
    p1.rep_scale(sl, "PRVNÍ ROZCVIČNÁ SÉRIE", 20, [0, 5, 10, 15, 20], 10, 15,
                 "10 AŽ 15", "OPAKOVÁNÍ", "PRÁZDNÁ TYČ NEBO LEHKÁ VÁHA")
    sl.data_slide("ROZCVIČNÉ SÉRIE — PRVNÍ", "10 AŽ 15", "OPAKOVÁNÍ NA LEHKOU ROZCVIČKU",
                  "První série bývá nejlehčí: prázdná tyč nebo malá váha. Cvik si projdeš "
                  "pomalu a bez námahy.", 3)
    return sl


def s04():
    sl = Slide(T, seed=919)
    art.ladder(sl, "PŘÍKLAD: PRACOVNÍ VÁHA 40 KG", [0.3, 0.5, 0.75, 1.0],
               ["ROZCVIČKA 1", "ROZCVIČKA 2", "ROZCVIČKA 3", "PRACOVNÍ"],
               ["TYČ", "20 KG", "30 KG", "40 KG"], "POLOVINA, PAK TŘI ČTVRTINY")
    sl.data_slide("ROZCVIČNÉ SÉRIE — VÁHA", "50 → 75", "PROCENT PRACOVNÍ VÁHY",
                  "Druhá série bývá zhruba na polovině pracovní váhy, třetí na třech čtvrtinách. "
                  "Opakování je míň: třeba pět, pak tři.", 4)
    return sl


def s05():
    sl = Slide(T, seed=927)
    art.sets_row(sl, "OD ROZCVIČKY K PRACOVNÍ SÉRII",
                 ["1. SÉRIE", "2. SÉRIE", "3. SÉRIE", "PRACOVNÍ"], "45–60 S",
                 "MEZI ROZCVIČNÝMI SÉRIEMI KRÁTKÁ PAUZA")
    sl.data_slide("ROZCVIČNÉ SÉRIE — PAUZA", "45 AŽ 60", "SEKUND PAUZY MEZI ROZCVIČNÝMI SÉRIEMI",
                  "Rozcvičné série jdou rychle za sebou. Obvyklá pauza je od 45 do 60 "
                  "sekund, na výměnu kotoučů a nádech.", 5)
    return sl


def s06():
    sl = Slide(T, seed=933)
    sl.logo()
    lines = ["AŤ VÍŠ, JAK SE", "K PRVNÍMU CVIKU DOSTAT."]
    size = min(sl.fit(t, 105, 900, True, 1) for t in lines)
    for i, t in enumerate(lines):
        sl.text(W / 2, 545 + i * 118, t, size, T.type, True, 1, align="c")
    sl.plate_text(W / 2, 800, "SLEDUJ NÁS.", 72)
    sl.text(W / 2, 980, "ARMY GYM — SUTERÉN POLIKLINIKY MAZURSKÁ", 28, T.type, True, 10, align="c")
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
    print("okr na černé %.2f" % contrast(T.accent, T.bg), "černá na okru %.2f" % contrast(T.bg, T.accent),
          "bone na černé %.2f" % contrast(T.type, T.bg), "tlumené %.2f" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
