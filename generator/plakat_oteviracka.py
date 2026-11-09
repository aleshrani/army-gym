# -*- coding: utf-8 -*-
"""Army Gym — OTEVÍRACÍ DOBA jako plakát do gymu.

Zadání Aleše (9/2026): visí lokálně v gymu, takže **žádné CTA** — kdo to čte,
už uvnitř je. Z téhož důvodu tam není adresa ani telefon; jedno sdělení dominuje.

Formát je A na výšku (poměr 1 : √2), navrhuje se v 1000 × 1414 designových
jednotkách a rendruje v jakémkoli rozlišení. Hotové jsou A4, A3 a A2 ve 300 DPI.

Barevná kombinace zeleno-bone, stejná jako u příspěvku, aby plakát a post
patřily k sobě. Okrová plotna je zakázaná (viz `_grafika_pravidla_doplnky.md`),
takže nejlepší tiskový kontrast na odstup drží bone na zelené — 8,07 : 1.

Výška písma podle pravidla ze skillu (vzdálenost v metrech ÷ 300 = cm výšky):
čas má na A3 asi 3 cm, což pokryje čtení z devíti metrů. Na A4 asi 2,1 cm,
tedy šest metrů.
"""
import os
from carousel_base import GREEN, BONE, Theme, contrast
from postbase import Post

OUT = os.path.dirname(os.path.abspath(__file__))

MUTED = (152, 158, 142)

T = Theme("zeleno-bone", GREEN, BONE, BONE, MUTED,
          [(37, 44, 29), (43, 51, 35), (48, 59, 41), (54, 65, 46), (59, 72, 52)],
          (0, 0, 0), 0.09)

ROWS = [("PONDĚLÍ — STŘEDA", "7:00 – 21:00"),
        ("ČTVRTEK — PÁTEK", "7:00 – 20:00"),
        ("SOBOTA — NEDĚLE", "8:00 – 20:00")]

# designové jednotky plakátu (poměr A na výšku)
DW, DH = 1000, 1414
LOGO_AR = 160.0 / 214.0

# formáty: název, šířka v mm, výška v mm
FORMATS = [("A4", 210.0, 297.0), ("A3", 297.0, 420.0), ("A2", 420.0, 594.0)]
DPI = 300


def poster(scale):
    # maskáč jde na velkém formátu ztlumený — v plné sytosti soupeří se sazbou
    p = Post(T, DW, DH, scale=scale, seed=263, camo_a=0.45)

    logo_w = 380
    p.logo(x=80, y=110, w=logo_w)
    assert 110 + logo_w * LOGO_AR < 480, "logo leze do titulku"

    title = "OTEVÍRACÍ DOBA"
    ts = p.fit(title, 108, DW - 160, True, 2)
    p.text(80, 500, title, ts, T.type, True, 2)

    end = p.hours_rows(ROWS, 690, 200, 40, 100, DW - 160, x=80)
    assert end < 1290, "řádky lezou do patičky: %d" % end

    p.text(80, 1330, "ARMYGYM.CZ", 30, T.muted, True, 10)
    return p


def main():
    # náhled na obrazovku
    poster(1.4).save_raw(os.path.join(OUT, "_nahled_plakat.png"))

    # tisk — po jednom souboru, každý chvíli trvá
    for name, wmm, hmm in FORMATS:
        px_w = int(round(wmm / 25.4 * DPI))
        s = px_w / float(DW)
        p = poster(s)
        px = p.im.size
        real_dpi = px[0] / (wmm / 25.4)
        assert abs(real_dpi - DPI) < 2, "DPI nesedí: %.1f" % real_dpi
        p.save_pdf(os.path.join(OUT, "plakat_oteviraci_doba_%s.pdf" % name), DPI)
        if name == "A3":
            p.save_raw(os.path.join(OUT, "plakat_oteviraci_doba_A3_300dpi.png"))
        print("%s  %.0f × %.0f mm  %d × %d px  %.0f DPI"
              % (name, wmm, hmm, px[0], px[1], real_dpi))

    print("bone na zelené      %.2f : 1" % contrast(BONE, GREEN))
    print("tlumené na zelené   %.2f : 1" % contrast(MUTED, GREEN))


if __name__ == "__main__":
    main()
