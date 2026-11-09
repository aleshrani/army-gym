# -*- coding: utf-8 -*-
"""Army Gym — carousel SLOVNÍK GYMU: ČTYŘI ZÁPISY Z TRÉNINKU.

Téma vybrané 16. 9. 2026 v naplánovaném běhu, kdy Aleš nebyl u toho.
Ze zásobníku — „Slovník gymu" tam visí jako kandidát od 8/2026 a Aleš ho dvakrát
zvažoval. Většina témat z rozpisu naplánované úlohy (frekvence, splity, strečink,
hubnutí) je v zásobníku výslovně zakázaná, proto padla volba na slovník.

Nosič: definice pojmů tak, jak je popisuje NSCA — tedy definice, což filtr
nerozpornosti povoluje (bod 1) a co nejde rozporovat vlastní zkušeností.
Žádné doporučení, žádné srovnání dvou postupů, žádné „stačí".

Barevná kombinace: černo-okrová (GREEN_BONE) — další v rotaci po zeleno-bone.
CTA na slajdu 06: ULOŽ SI TO (minule byl follow). V popisku otázka.

Šest slajdů 1080 × 1350.

POZOR: 16. 9. 2026 se tenhle soubor NEPODAŘILO SPUSTIT — linuxový workspace
(bash) byl kvůli windowsové aktualizaci nedostupný a Pillow nebyl po ruce.
Před publikací je nutné ho vyrenderovat a náhled zkontrolovat okem.
"""
import os
from PIL import Image
from carousel_base import Slide, GREEN_BONE, W, contrast
import svgart_slovnik as art

OUT = os.environ.get("OUTDIR", os.path.dirname(os.path.abspath(__file__)))
T = GREEN_BONE


def cover():
    sl = Slide(T, seed=311)
    sl.logo()
    y, bh, gap = 462, 40, 20
    pw = (900 - gap) / 2
    sl.d.rounded_rectangle([sl.p(90), sl.p(y), sl.p(90 + pw), sl.p(y + bh)],
                           radius=sl.p(8), fill=T.accent)
    sl.d.rounded_rectangle([sl.p(90 + pw + gap), sl.p(y), sl.p(990), sl.p(y + bh)],
                           radius=sl.p(8), outline=T.accent, width=sl.p(3))
    lines = ["SLOVNÍK GYMU:", "ČTYŘI ZÁPISY", "Z TRÉNINKU"]
    size = min(sl.fit(t, 112, 900) for t in lines)
    for i, t in enumerate(lines):
        sl.text(90, 630 + i * 126, t, size, T.type, True, 1)
    sub = "CO ZNAMENAJÍ ČÍSLA NA PAPÍRKU S PLÁNEM."
    assert sl.tw(sub, sl.font(37, False), 0) / sl.s <= 900, "podtitul obálky přetéká"
    sl.text(90, 1077, sub, 37, T.type, False)
    sl.text(90, 1188, "POSUŇ DÁL  →", 28, T.muted, True, 10)
    sl.footer()
    return sl


def s02():
    sl = Slide(T, seed=313)
    art.rep_blocks(sl, "JEDEN BLOK = JEDNO OPAKOVÁNÍ, MEZERA = PAUZA", 3, 10,
                   ["1. SÉRIE", "2. SÉRIE", "3. SÉRIE"],
                   "CELKEM TŘICET OPAKOVÁNÍ")
    sl.data_slide(
        "SLOVNÍK GYMU — SÉRIE",
        "3 × 10",
        "TŘI SÉRIE PO DESETI OPAKOVÁNÍCH",
        "Opakování je jeden pohyb tam a zpět. Série je skupina opakování za sebou "
        "bez pauzy. Číslo před křížkem říká počet sérií, číslo za ním počet "
        "opakování.", 2)
    return sl


def s03():
    sl = Slide(T, seed=317)
    art.percent_column(sl, "PROCENTA V PLÁNU SE POČÍTAJÍ Z TÉHLE HODNOTY",
                       "JEDNO OPAKOVÁNÍ", "100 %", [0, 25, 50, 75, 100],
                       ["ODSUD SE BEROU", "PROCENTA, KTERÁ", "V PLÁNU UVIDÍŠ"])
    sl.data_slide(
        "SLOVNÍK GYMU — ZÁTĚŽ",
        "1 RM",
        "VÁHA NA JEDNO OPAKOVÁNÍ",
        "Nejvyšší zátěž, se kterou uděláš jedno technicky čisté opakování. "
        "Bere se jako sto procent a procenta v tréninkovém plánu se počítají z ní.",
        3)
    return sl


def s04():
    sl = Slide(T, seed=331)
    art.tempo_axis(sl, "PŘÍKLAD ZÁPISU 3 – 0 – 2 – 0", 5, (0, 3), (3, 5),
                   "PAUZA DOLE", "PAUZA NAHOŘE", "SEKUNDY JEDNOHO OPAKOVÁNÍ")
    sl.data_slide(
        "SLOVNÍK GYMU — TEMPO",
        "4 ČÍSLA",
        "SEKUNDY ČTYŘ FÁZÍ OPAKOVÁNÍ",
        "Čísla jdou po sobě: spouštění, pauza dole, zvedání, pauza nahoře. "
        "Nula znamená, že se v té fázi pauza nedrží. Zápis se čte zleva doprava.",
        4)
    return sl


def s05():
    sl = Slide(T, seed=337)
    art.scale_table(sl, "ŠKÁLA RPE A OPAKOVÁNÍ V ZÁLOZE", "RPE",
                    "OPAKOVÁNÍ DO SELHÁNÍ",
                    [("RPE 10", "0 OPAKOVÁNÍ"), ("RPE 9", "1 OPAKOVÁNÍ"),
                     ("RPE 8", "2 OPAKOVÁNÍ"), ("RPE 7", "3 OPAKOVÁNÍ")], 2,
                    "ZVÝRAZNĚNÝ ŘÁDEK JE RIR 2")
    sl.data_slide(
        "SLOVNÍK GYMU — REZERVA",
        "RIR 2",
        "OPAKOVÁNÍ, KTERÁ BYS JEŠTĚ DAL",
        "RIR říká, kolik opakování ti v sérii zbývá do selhání. Na desetibodové "
        "škále RPE odpovídá RIR 2 osmičce a RPE 10 je nula zbývajících.", 5)
    return sl


def s06():
    sl = Slide(T, seed=347)
    sl.logo()
    lines = ["AŤ ROZUMÍŠ TOMU,", "CO MÁŠ V PLÁNU."]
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
    print("okr na černé           %.2f : 1" % contrast(T.accent, T.bg))
    print("černá na okrové ploše  %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na černé          %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na černé       %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
