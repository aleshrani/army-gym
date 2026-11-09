# -*- coding: utf-8 -*-
"""Army Gym — OTEVÍRACÍ DOBA, verze zeleno-bone.

Okrová plotna je na Alešův pokyn (9/2026) zakázaná — viz `_grafika_pravidla_doplnky.md`.
Tohle je čistá monochromatická kombinace: zelený podklad, sazba i akcent bone,
hierarchie jde velikostí a jednou inverzí (bone plocha se zelenou sazbou).

Proti černo-zlatému carouselu, který vychází ve stejný den, se odliší podkladem.

Logo je bone přímo na zeleném podkladu (kontrast 8,07 : 1), takže nepotřebuje
žádný pás pod sebou, a je výrazně větší než u běžného postu.

Časy: pondělí–středa 7:00–21:00 · čtvrtek–pátek 7:00–20:00 ·
sobota–nedělě 8:00–20:00.
"""
import os
from PIL import Image
from carousel_base import GREEN, BONE, Theme, contrast
from postbase import Post

OUT = os.path.dirname(os.path.abspath(__file__))

MUTED = (152, 158, 142)          # minimum čitelnosti na zelené podle skillu

T = Theme("zeleno-bone", GREEN, BONE, BONE, MUTED,
          [(37, 44, 29), (43, 51, 35), (48, 59, 41), (54, 65, 46), (59, 72, 52)],
          (0, 0, 0), 0.09)

ROWS = [("PONDĚLÍ — STŘEDA", "7:00 – 21:00"),
        ("ČTVRTEK — PÁTEK", "7:00 – 20:00"),
        ("SOBOTA — NEDĚLE", "8:00 – 20:00")]

PLACE = "SUTERÉN POLIKLINIKY MAZURSKÁ, PRAHA 8 — BOHNICE"
LOGO_AR = 160.0 / 214.0


def feed():
    """1080 × 1350 do feedu."""
    p = Post(T, 1080, 1350, seed=241)
    p.logo(x=90, y=60, w=300)
    assert 60 + 300 * LOGO_AR < 380, "logo leze do titulku"
    title = "OTEVÍRACÍ DOBA"
    p.text(90, 400, title, p.fit(title, 110, 900, True, 2), T.type, True, 2)
    end = p.hours_rows(ROWS, 590, 186, 34, 92, 900)
    assert end < 1160, "řádky lezou do adresy: %d" % end
    p.text(90, 1180, PLACE, p.fit(PLACE, 30, 900, True, 8), T.muted, True, 8)
    p.plate_text(540, 1250, "ULOŽ SI TO.", 58)
    assert 1250 + 58 * 0.95 + 14 < 1350, "CTA přetéká plátno"
    return p


def story():
    """1080 × 1920 na story. Horních 250 a spodních 320 px zůstává prázdných."""
    p = Post(T, 1080, 1920, seed=251)
    p.logo(x=90, y=300, w=330)
    assert 300 + 330 * LOGO_AR < 660, "logo leze do titulku"
    title = "OTEVÍRACÍ DOBA"
    p.text(90, 680, title, p.fit(title, 110, 900, True, 2), T.type, True, 2)
    end = p.hours_rows(ROWS, 860, 190, 34, 96, 900)
    assert end < 1450, "řádky lezou do adresy: %d" % end
    p.text(90, 1470, PLACE, p.fit(PLACE, 30, 900, True, 8), T.muted, True, 8)
    p.plate_text(540, 1520, "ULOŽ SI TO.", 58)
    assert 1520 + 58 * 0.95 + 14 < 1600, "CTA leze do spodní bezpečné zóny"
    return p


def main():
    feed().save(os.path.join(OUT, "bone_feed_1080x1350.png"))
    story().save(os.path.join(OUT, "bone_story_1080x1920.png"))
    a = Image.open(os.path.join(OUT, "bone_feed_1080x1350.png"))
    b = Image.open(os.path.join(OUT, "bone_story_1080x1920.png"))
    ah = bh = 760
    aw = int(a.size[0] * ah / a.size[1])
    bw = int(b.size[0] * bh / b.size[1])
    sheet = Image.new("RGB", (aw + bw + 24, ah + 16), (24, 24, 24))
    sheet.paste(a.resize((aw, ah), Image.LANCZOS), (8, 8))
    sheet.paste(b.resize((bw, bh), Image.LANCZOS), (aw + 16, 8))
    sheet.save(os.path.join(OUT, "_nahled_bone.png"))
    print("bone na zelené         %.2f : 1" % contrast(BONE, GREEN))
    print("zelená na bone ploše   %.2f : 1" % contrast(GREEN, BONE))
    print("tlumené na zelené      %.2f : 1" % contrast(MUTED, GREEN))


if __name__ == "__main__":
    main()
