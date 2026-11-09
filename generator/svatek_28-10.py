# -*- coding: utf-8 -*-
"""Army Gym — VE STŘEDU 28. 10. MÁME OTEVŘENO (Den vzniku samostatného
československého státu), příspěvek do feedu 1080 × 1350.

Vychází z odsouhlaseného svátečního postu 28. 9. (svatek_pondeli.py):
zeleno-bone, bone logo š. 300, titulek, řádek dne + velký čas s linkou,
adresa tlumeně, bone plocha se zelenou sazbou dole.
Zadání Aleše (10/2026): ne černo-zlatá, přidat českou vlajku.

Vlajka je státní symbol, kreslí se v oficiálních barvách a proporci 2 : 3
(zákon č. 3/1993 Sb.) — jediná výjimka z uzavřené palety, stejně jako fotka.
Paleta Army Gymu zůstává na všem ostatním.

Doba 8:00 – 20:00 podle Aleše (sváteční provoz; běžná středa je 7–21).
"""
import os
from carousel_base import GREEN, GREEN2, BONE, Theme, contrast
from postbase import Post

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "Army Gym OTEVRENO 28-10")

MUTED = (152, 158, 142)
T = Theme("zeleno-bone", GREEN, BONE, BONE, MUTED,
          [(37, 44, 29), (43, 51, 35), (48, 59, 41), (54, 65, 46), (59, 72, 52)],
          (0, 0, 0), 0.09)

# bone-zelená — světlá varianta (Aleš 10/2026: béžový podklad, zelený text).
# Stejná kombinace jako odsouhlasená cedulka zmrzliny (zmrzlina.py).
T_BONE = Theme("bone-zelená", BONE, GREEN, GREEN, GREEN2,
               [(206, 203, 187), (210, 207, 191), (214, 211, 196), (221, 218, 204), (225, 222, 209)],
               (48, 59, 41), 0.07)

# oficiální barvy vlajky ČR (sRGB podle Úřadu vlády)
CZ_WHITE, CZ_RED, CZ_BLUE = (255, 255, 255), (215, 20, 26), (17, 69, 126)

ROWS = [("DEN VZNIKU ČESKOSLOVENSKÉHO STÁTU", "8:00 – 20:00")]
PLACE = "SUTERÉN POLIKLINIKY MAZURSKÁ, PRAHA 8 — BOHNICE"
CTA = "DEJ SI SVÁTEČNÍ TRÉNINK."
LOGO_AR = 160.0 / 214.0


def flag(p, x, y, w, outline=None):
    """Vlajka ČR: horní bílý a dolní červený pruh, modrý klín do poloviny délky."""
    h = w * 2 / 3.0
    d = p.d
    d.rectangle([p.p(x), p.p(y), p.p(x + w), p.p(y + h / 2)], fill=CZ_WHITE)
    d.rectangle([p.p(x), p.p(y + h / 2), p.p(x + w), p.p(y + h)], fill=CZ_RED)
    d.polygon([(p.p(x), p.p(y)), (p.p(x + w / 2), p.p(y + h / 2)), (p.p(x), p.p(y + h))], fill=CZ_BLUE)
    if outline:   # na světlém podkladu by bílý pruh splynul — tenká tlumená linka
        d.rectangle([p.p(x), p.p(y), p.p(x + w), p.p(y + h)], outline=outline, width=max(1, p.p(2)))
    return h


def feed(T=T):
    p = Post(T, 1080, 1350, seed=2810)
    p.logo(x=90, y=60, w=300)
    assert 60 + 300 * LOGO_AR < 380, "logo leze do titulku"
    fw = 270
    fh = flag(p, 1080 - 90 - fw, 84, fw, outline=T.muted if T.bg == BONE else None)
    assert 84 + fh < 380, "vlajka leze do titulku"
    l1, l2 = "VE STŘEDU 28. 10.", "MÁME OTEVŘENO."
    ts = min(p.fit(l1, 118, 900, True, 2), p.fit(l2, 118, 900, True, 2))
    p.text(90, 450, l1, ts, T.type, True, 2)
    p.text(90, 450 + ts * 1.08, l2, ts, T.type, True, 2)
    y0 = 450 + ts * 2.16 + 90
    end = p.hours_rows(ROWS, y0, 300, 34, 170, 900)
    assert end < 1120, "řádek leze do adresy: %d" % end
    p.text(90, 1165, PLACE, p.fit(PLACE, 30, 900, True, 8), T.muted, True, 8)
    p.plate_text(540, 1235, CTA, 58)
    assert 1235 + 58 * 0.95 + 14 < 1350, "CTA přetéká plátno"
    return p, ts, y0, end


def main():
    os.makedirs(OUT, exist_ok=True)
    p, ts, y0, end = feed()
    path = p.save(os.path.join(OUT, "otevreno_28-10_feed_1080x1350.png"))
    print(path)
    print("titulek %d, řádek od %.0f, linka %.0f" % (ts, y0, end))
    print("bone na zelené         %.2f : 1" % contrast(BONE, GREEN))
    print("zelená na bone ploše   %.2f : 1" % contrast(GREEN, BONE))
    print("tlumené na zelené      %.2f : 1" % contrast(MUTED, GREEN))
    pb = feed(T_BONE)[0]
    print(pb.save(os.path.join(OUT, "otevreno_28-10_instagram_prispevek_1080x1350_bezova.png")))
    print("zelená na bone         %.2f : 1" % contrast(GREEN, BONE))
    print("tlumená zelená na bone %.2f : 1" % contrast(GREEN2, BONE))


def story(T=T_BONE):
    """Story 1080 × 1920 — bezpečná zóna: horních 250 a spodních 320 px prázdných."""
    W, H = 1080, 1920
    p = Post(T, W, H, seed=2811)
    p.logo(x=90, y=270, w=300)
    fw = 270
    fh = flag(p, W - 90 - fw, 294, fw, outline=T.muted if T.bg == BONE else None)
    l1, l2 = "VE STŘEDU 28. 10.", "MÁME OTEVŘENO."
    ts = min(p.fit(l1, 118, 900, True, 2), p.fit(l2, 118, 900, True, 2))
    ty = 700
    p.text(90, ty, l1, ts, T.type, True, 2)
    p.text(90, ty + ts * 1.08, l2, ts, T.type, True, 2)
    y0 = ty + ts * 2.16 + 110
    end = p.hours_rows(ROWS, y0, 300, 34, 170, 900)
    p.text(90, end + 80, PLACE, p.fit(PLACE, 30, 900, True, 8), T.muted, True, 8)
    cy = 1480
    p.plate_text(540, cy, CTA, 58)
    assert end + 80 + 40 < cy - 30, "adresa leze do CTA"
    assert cy + 58 * 0.95 + 14 < H - 320, "CTA v nebezpečné zóně"
    return p


A4_W, A4_H = 1000, 1414


def a4(scale, T=T_BONE):
    """A4 na výšku do gymu. Visí uvnitř, takže bez CTA a bez adresy
    (stejně jako plakat_oteviracka.py), dole jen web."""
    p = Post(T, A4_W, A4_H, scale=scale, seed=2812, camo_a=0.6)
    p.logo(x=80, y=100, w=330)
    fw = 300
    fh = flag(p, A4_W - 80 - fw, 124, fw, outline=T.muted if T.bg == BONE else None)
    assert 124 + fh < 470
    l1, l2 = "VE STŘEDU 28. 10.", "MÁME OTEVŘENO."
    ts = min(p.fit(l1, 120, A4_W - 160, True, 2), p.fit(l2, 120, A4_W - 160, True, 2))
    p.text(80, 520, l1, ts, T.type, True, 2)
    p.text(80, 520 + ts * 1.08, l2, ts, T.type, True, 2)
    y0 = 520 + ts * 2.16 + 110
    end = p.hours_rows(ROWS, y0, 320, 36, 180, A4_W - 160, x=80)
    assert end < 1280, end
    p.text(80, 1330, "ARMYGYM.CZ", 30, T.muted, True, 10)
    return p


def extra():
    st = story()
    print(st.save(os.path.join(OUT, "otevreno_28-10_story_1080x1920_bezova.png")))
    a4(1.0).save_raw(os.path.join(OUT, "_nahled_A4_bezova.png"))
    dpi = 300
    px_w = int(round(210 / 25.4 * dpi))
    p = a4(px_w / float(A4_W))
    real = p.im.size[0] / (210 / 25.4)
    assert abs(real - dpi) < 2, real
    p.save_pdf(os.path.join(OUT, "otevreno_28-10_A4_tisk_bezova.pdf"), dpi)
    p.save_raw(os.path.join(OUT, "otevreno_28-10_A4_300dpi_bezova.png"))
    print("A4", p.im.size, "%.0f DPI" % real)


if __name__ == "__main__":
    import sys
    extra() if "--extra" in sys.argv else main()
