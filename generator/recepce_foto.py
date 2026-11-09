# -*- coding: utf-8 -*-
"""Army Gym — fotka produktu zapuštěná do podkladu (cedulky na recepci).

Fotky produktů leží v `../_foto_produkty/<nazev>.jpg`. Když soubor existuje,
cedulka ho použije, jinak jede náhradní obsah (ilustrace, složení).
Prolnutí je smoothstep, ne lineární rampa (jinak je vidět Machův pruh).
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FOTO_DIR = os.path.join(os.path.dirname(HERE), "_foto_produkty")


def product_photo(name):
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        f = os.path.join(FOTO_DIR, name + ext)
        if os.path.exists(f):
            return f
    return None


def photo_band(p, path, x0, y0, x1, y1, feather=90, focus_y=0.5):
    """Vloží fotku do obdélníku (designové jednotky), ořez na střed/focus_y,
    okraje prolnuté smoothstepem do podkladu."""
    W, H = p.p(x1) - p.p(x0), p.p(y1) - p.p(y0)
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    ox = (im.width - W) // 2
    oy = int((im.height - H) * focus_y)
    im = im.crop((ox, oy, ox + W, oy + H))
    f = max(1, p.p(feather))

    def ss(t):
        t = max(0.0, min(1.0, t))
        return t * t * (3 - 2 * t)
    col = [int(255 * ss(min(x, W - 1 - x) / f)) for x in range(W)]
    row = [ss(min(y, H - 1 - y) / f) for y in range(H)]
    mask = Image.new("L", (W, H))
    mask.putdata([int(c * r) for r in row for c in col])
    p.im.paste(im, (p.p(x0), p.p(y0)), mask)


def cutout(p, path, cx, y0, y1, max_w, shadow=True):
    """Vyříznutý produkt (PNG s alfou) vycentrovaný do pásu y0–y1, max šířka max_w.
    Pod něj jde měkký stín v černé (drží se u podkladu), ať produkt neplave."""
    from PIL import ImageFilter
    im = Image.open(path).convert("RGBA")
    H = p.p(y1 - y0)
    s = min(p.p(max_w) / im.width, H / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x = p.p(cx) - im.width // 2
    y = p.p(y0) + (H - im.height) // 2
    base = p.im.convert("RGBA")
    if shadow:
        a = im.split()[3]
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sh.putalpha(a.point(lambda v: int(v * 0.55)))
        pad = p.p(40)
        layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
        layer.paste(sh, (x + p.p(8), y + p.p(22)), sh)
        layer = layer.filter(ImageFilter.GaussianBlur(p.p(16)))
        base = Image.alpha_composite(base, layer)
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    layer.paste(im, (x, y), im)
    base = Image.alpha_composite(base, layer)
    p.im.paste(base.convert("RGB"))
    from PIL import ImageDraw
    p.d = ImageDraw.Draw(p.im)
