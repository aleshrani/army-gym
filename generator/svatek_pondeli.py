# -*- coding: utf-8 -*-
"""Army Gym — V PONDĚLÍ 28. 9. MÁME OTEVŘENO (státní svátek), příspěvek do feedu.

Vizuál převzatý z odsouhlasené otevírací doby (oteviracka_bone.py):
zeleno-bone, bone logo šířky 300 přímo na zelené, řádek dne + velký čas
s linkou, adresa tlumeně, bone plocha se zelenou sazbou dole.
Okrová plotna se nepoužívá (_grafika_pravidla_doplnky.md).

Čas podle _fakta_o_provozu.md a armygym.cz (ověřeno 26. 9. 2026):
pondělí 7:00 – 21:00. Žádná cena, žádné masáže, žádný Vacushape.
"""
import os
from carousel_base import GREEN, BONE, Theme, contrast
from postbase import Post

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "Army Gym OTEVRENO PONDELI 28-9")

MUTED = (152, 158, 142)
T = Theme("zeleno-bone", GREEN, BONE, BONE, MUTED,
          [(37, 44, 29), (43, 51, 35), (48, 59, 41), (54, 65, 46), (59, 72, 52)],
          (0, 0, 0), 0.09)

ROWS = [("28. 9. — STÁTNÍ SVÁTEK", "7:00 – 21:00")]
PLACE = "SUTERÉN POLIKLINIKY MAZURSKÁ, PRAHA 8 — BOHNICE"
CTA = "PŘIJĎ SI ZACVIČIT."
LOGO_AR = 160.0 / 214.0


def feed():
    p = Post(T, 1080, 1350, seed=271)
    p.logo(x=90, y=60, w=300)
    assert 60 + 300 * LOGO_AR < 380, "logo leze do titulku"
    l1, l2 = "V PONDĚLÍ", "MÁME OTEVŘENO."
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
    path = p.save(os.path.join(OUT, "otevreno_pondeli_28-9_feed_1080x1350.png"))
    print(path)
    print("titulek %d, řádek od %.0f, linka %.0f" % (ts, y0, end))
    print("bone na zelené         %.2f : 1" % contrast(BONE, GREEN))
    print("zelená na bone ploše   %.2f : 1" % contrast(GREEN, BONE))
    print("tlumené na zelené      %.2f : 1" % contrast(MUTED, GREEN))


if __name__ == "__main__":
    main()
