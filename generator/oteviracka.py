# -*- coding: utf-8 -*-
"""Army Gym — OTEVÍRACÍ DOBA, příspěvek do feedu a story.

Časy podle zadání Aleše (9/2026):
  pondělí až středa   7:00 – 21:00
  čtvrtek a pátek     7:00 – 20:00
  sobota a nedělě     8:00 – 20:00

Barevná kombinace zeleno-okrová. Žádná cena, žádné masáže, žádný Vacushape.
CTA vychází z tématu: doba je referenční údaj, který si člověk chce mít po ruce,
takže „ulož si to".
"""
import os
from PIL import Image
from carousel_base import GREEN, OKR, BONE, Theme, contrast
from postbase import Post

OUT = os.path.dirname(os.path.abspath(__file__))

# zeleno-okrová, stejné hodnoty jako GREEN_OKR v carousel_base (ten se nesahá)
T = Theme("zeleno-okrová", GREEN, OKR, BONE, (152, 158, 142),
          [(37, 44, 29), (43, 51, 35), (48, 59, 41), (54, 65, 46), (59, 72, 52)],
          (0, 0, 0), 0.09)

ROWS = [("PONDĚLÍ — STŘEDA", "7:00 – 21:00"),
        ("ČTVRTEK — PÁTEK", "7:00 – 20:00"),
        ("SOBOTA — NEDĚLE", "8:00 – 20:00")]

PLACE = "SUTERÉN POLIKLINIKY MAZURSKÁ, PRAHA 8 — BOHNICE"


def feed():
    """1080 × 1350 do feedu."""
    p = Post(T, 1080, 1350, seed=211)
    p.logo(w=180)
    title = "OTEVÍRACÍ DOBA"
    ts = p.fit(title, 104, 900, True, 2)
    p.text(90, 258, title, ts, T.type, True, 2)
    end = p.hours_rows(ROWS, 430, 186, 34, 84, 900)
    assert end < 1010, "řádky lezou do patičky: %d" % end
    ps = p.fit(PLACE, 30, 900, True, 8)
    p.text(90, 1062, PLACE, ps, T.muted, True, 8)
    p.plate_text(540, 1146, "ULOŽ SI TO.", 60)
    p.text(90, 1276, "ARMYGYM.CZ", 20, T.muted, True, 6)
    return p


def story():
    """1080 × 1920 na story. Horních 250 a spodních 320 px zůstává prázdných."""
    p = Post(T, 1080, 1920, seed=223)
    p.logo(y=300, w=210)
    title = "OTEVÍRACÍ DOBA"
    ts = p.fit(title, 104, 900, True, 2)
    p.text(90, 500, title, ts, T.type, True, 2)
    end = p.hours_rows(ROWS, 690, 210, 34, 88, 900)
    assert end < 1360, "řádky lezou do bezpečné zóny: %d" % end
    ps = p.fit(PLACE, 30, 900, True, 8)
    p.text(90, 1410, PLACE, ps, T.muted, True, 8)
    p.plate_text(540, 1494, "ULOŽ SI TO.", 60)
    assert 1494 + 60 < 1600, "CTA leze do spodní bezpečné zóny"
    return p


def main():
    feed().save(os.path.join(OUT, "oteviraci_doba_feed_1080x1350.png"))
    story().save(os.path.join(OUT, "oteviraci_doba_story_1080x1920.png"))
    # náhled obojího vedle sebe
    a = Image.open(os.path.join(OUT, "oteviraci_doba_feed_1080x1350.png"))
    b = Image.open(os.path.join(OUT, "oteviraci_doba_story_1080x1920.png"))
    ah = 760
    aw = int(a.size[0] * ah / a.size[1])
    bh = 760
    bw = int(b.size[0] * bh / b.size[1])
    sheet = Image.new("RGB", (aw + bw + 24, ah + 16), (24, 24, 24))
    sheet.paste(a.resize((aw, ah), Image.LANCZOS), (8, 8))
    sheet.paste(b.resize((bw, bh), Image.LANCZOS), (aw + 16, 8))
    sheet.save(os.path.join(OUT, "_nahled_oteviracka.png"))
    print("okr na zelené         %.2f : 1" % contrast(T.accent, T.bg))
    print("zelená na okr ploše   %.2f : 1" % contrast(T.bg, T.accent))
    print("bone na zelené        %.2f : 1" % contrast(T.type, T.bg))
    print("tlumené na zelené     %.2f : 1" % contrast(T.muted, T.bg))


if __name__ == "__main__":
    main()
