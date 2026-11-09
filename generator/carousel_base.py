# -*- coding: utf-8 -*-
"""Army Gym — carousel base (rastr, logo, patička, Theme).

Rekonstruováno 8/2026 podle odsouhlasených carouselů (BILKOVINY, KREATIN A/B)
a podle skillu army-gym-grafika. Hodnoty rastru jsou změřené v 03.png / 01.png / 06.png
z odsouhlasené série, takže nové série vypadají identicky.

Paleta je uzavřená — jen šest barev z manuálu.
"""
import os, math, random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 1080, 1350

# ---- paleta (uzavřená) ------------------------------------------------------
GREEN   = (48, 59, 41)     # #303B29
OKR     = (245, 173, 23)   # #F5AD17
GREEN2  = (87, 94, 82)     # #575E52
BONE    = (217, 214, 199)  # #D9D6C7
BLACK   = (0, 0, 0)        # #000000
GOLD    = (176, 140, 69)   # #B08C45

FONT_B = "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Regular.ttf"


class Theme:
    def __init__(self, name, bg, accent, type_col, muted, camo, hatch, hatch_a):
        self.name = name
        self.bg = bg
        self.accent = accent
        self.type = type_col
        self.muted = muted
        self.camo = camo
        self.hatch = hatch
        self.hatch_a = hatch_a


# zeleno-okrová — bílkoviny
GREEN_OKR = Theme("zeleno-okrová", GREEN, OKR, BONE, (152, 158, 142),
                  [(37, 44, 29), (43, 51, 35), (48, 59, 41), (54, 65, 46), (59, 72, 52)],
                  (0, 0, 0), 0.09)

# černo-zlatá — kreatin
BLACK_GOLD = Theme("černo-zlatá", BLACK, GOLD, BONE, GREEN2,
                   [(5, 5, 5), (9, 9, 9), (15, 16, 14), (18, 20, 13), (22, 24, 18)],
                   (38, 38, 31), 0.26)

# černo-okrová — NOVÁ (frekvence tréninku)
BLACK_OKR = Theme("černo-okrová", BLACK, OKR, BONE, GREEN2,
                  [(5, 5, 5), (9, 9, 9), (15, 16, 14), (18, 20, 13), (21, 23, 15)],
                  (38, 38, 31), 0.26)


# zeleno-bone — NOVÁ (regenerace). Akcent i sazba bone, tlumené (152,158,142),
# což je podle skillu army-gym-grafika minimum čitelnosti na zelené.
GREEN_BONE = Theme("zeleno-bone", GREEN, BONE, BONE, (152, 158, 142),
                   [(37, 44, 29), (43, 51, 35), (48, 59, 41), (54, 65, 46), (59, 72, 52)],
                   (0, 0, 0), 0.09)


# ---- kontrast ---------------------------------------------------------------
def _lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = (_lin(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# ---- plátno -----------------------------------------------------------------
class Slide:
    def __init__(self, theme, scale=2, seed=1):
        self.t = theme
        self.s = scale
        self.im = Image.new("RGB", (W * scale, H * scale), theme.bg)
        self.d = ImageDraw.Draw(self.im)
        self.seed = seed
        self._camo(seed)

    # -- geometrie ---------------------------------------------------------
    def p(self, v):
        return int(round(v * self.s))

    def font(self, size, bold=True):
        return ImageFont.truetype(FONT_B if bold else FONT_R, self.p(size))

    # -- podklad -----------------------------------------------------------
    def _camo(self, seed):
        rnd = random.Random(seed * 977 + 13)
        ov = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for _ in range(16):
            cx = rnd.uniform(-100, W + 100)
            cy = rnd.uniform(-60, H + 60)
            rw = rnd.uniform(120, 420)
            rh = rnd.uniform(90, 320)
            rot = rnd.uniform(0, math.pi)
            pts = []
            n = rnd.choice([4, 4, 5])
            for i in range(n):
                a = 2 * math.pi * i / n + rnd.uniform(-0.35, 0.35)
                x = math.cos(a) * rw * rnd.uniform(0.6, 1.0)
                y = math.sin(a) * rh * rnd.uniform(0.6, 1.0)
                xr = x * math.cos(rot) - y * math.sin(rot)
                yr = x * math.sin(rot) + y * math.cos(rot)
                pts.append((self.p(cx + xr), self.p(cy + yr)))
            col = rnd.choice(self.t.camo)
            od.polygon(pts, fill=col + (255,))
        self.im.paste(Image.alpha_composite(self.im.convert("RGBA"), ov).convert("RGB"))
        # šrafování
        ov = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        a = int(round(self.t.hatch_a * 255))
        step = self.p(26)
        for x in range(-self.im.size[1], self.im.size[0] + self.im.size[1], step):
            od.line([(x, 0), (x + self.im.size[1], self.im.size[1])],
                    fill=self.t.hatch + (a,), width=max(1, self.p(1)))
        self.im.paste(Image.alpha_composite(self.im.convert("RGBA"), ov).convert("RGB"))
        # horní akcentní pás
        self.d.rectangle([0, 0, self.im.size[0], self.p(14) - 1], fill=self.t.accent)

    # -- text --------------------------------------------------------------
    def tw(self, text, font, track=0):
        w = 0
        for i, ch in enumerate(text):
            w += self.d.textlength(ch, font=font)
            if i < len(text) - 1:
                w += self.p(track)
        return w

    def text(self, x, y, s, size, col, bold=True, track=0, align="l"):
        f = self.font(size, bold)
        w = self.tw(s, f, track)
        px = self.p(x)
        if align == "c":
            px = self.p(x) - w / 2
        elif align == "r":
            px = self.p(x) - w
        cx = px
        for ch in s:
            self.d.text((cx, self.p(y)), ch, font=f, fill=col)
            cx += self.d.textlength(ch, font=f) + self.p(track)
        return w / self.s

    def fit(self, s, size, maxw, bold=True, track=0):
        """Zmenšuje písmo, dokud se řádek nevejde do šířky."""
        while size > 10:
            if self.tw(s, self.font(size, bold), track) <= self.p(maxw):
                return size
            size -= 2
        return size

    def wrap(self, s, size, maxw, bold=False, track=0):
        f = self.font(size, bold)
        words, lines, cur = s.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if self.tw(t, f, track) <= self.p(maxw):
                cur = t
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    # -- prvky -------------------------------------------------------------
    def logo(self, col=None, x=90, y=48, w=210):
        col = col or self.t.type
        m = Image.open(os.path.join(HERE, "_asset_logo_mask.png")).convert("L")
        tw = self.p(w)
        th = int(round(m.size[1] * tw / m.size[0]))
        m = m.resize((tw, th), Image.LANCZOS)
        patch = Image.new("RGB", m.size, col)
        self.im.paste(patch, (self.p(x), self.p(y)), m)

    def footer(self, idx=None, total=6):
        self.text(90, H - 74, "ARMYGYM.CZ", 20, self.t.muted, True, 6)
        if idx:
            self.text(W - 90, H - 74, "%02d / %02d" % (idx, total), 20,
                      self.t.accent, True, 6, align="r")

    # -- kompletní datový slajd -------------------------------------------
    def data_slide(self, kicker, number, headline, body, idx):
        self.logo()
        self.text(90, 686, kicker, 28, self.t.accent, True, 10)
        self.text(90, 726, number, self.fit(number, 146, 900), self.t.accent, True, 0)
        self.text(90, 886, headline, self.fit(headline, 64, 900), self.t.type, True, 1)
        lines = self.wrap(body, 37, 900, bold=False, track=0)
        assert len(lines) <= 4, "tělo textu má %d řádků: %s" % (len(lines), lines)
        for i, ln in enumerate(lines):
            self.text(90, 984 + i * 50, ln, 37, self.t.type, False, 0)
        self.footer(idx)

    def data_slide_mono(self, kicker, number, headline, body, idx):
        """Varianta pro monochromatickou kombinaci (akcent = sazba):
        kicker jde tlumeně, aby hierarchie držela bez druhé barvy."""
        self.logo()
        self.text(90, 686, kicker, 28, self.t.muted, True, 10)
        self.text(90, 726, number, self.fit(number, 146, 900), self.t.accent, True, 0)
        self.text(90, 886, headline, self.fit(headline, 64, 900), self.t.type, True, 1)
        lines = self.wrap(body, 37, 900, bold=False, track=0)
        assert len(lines) <= 4, "tělo textu má %d řádků: %s" % (len(lines), lines)
        for i, ln in enumerate(lines):
            self.text(90, 984 + i * 50, ln, 37, self.t.type, False, 0)
        self.footer(idx)

    def plate_text(self, cx, y, s, size, pad_x=34, pad_y=14, radius=10):
        """Text v inverzi — sazba v barvě podkladu na akcentní ploše."""
        f = self.font(size, True)
        w = self.tw(s, f, 1) / self.s
        self.d.rounded_rectangle([self.p(cx - w / 2 - pad_x), self.p(y - pad_y),
                                  self.p(cx + w / 2 + pad_x), self.p(y + size * 0.95 + pad_y)],
                                 radius=self.p(radius), fill=self.t.accent)
        self.text(cx, y, s, size, self.t.bg, True, 1, align="c")

    def save(self, path):
        out = self.im.resize((W, H), Image.LANCZOS)
        out.save(path)
        return path


# bone-zelená — NOVÁ (cardio, 10/2026, na přání Aleše: světlý podklad, zelené písmo).
# Podklad bone #D9D6C7, akcent i sazba hlavní zelená #303B29, tlumené #575E52.
# Okr na bone se podle manuálu nepoužívá. Maskáč jen v úzkém rozsahu okolo bone.
BONE_GREEN = Theme("bone-zelená", BONE, GREEN, GREEN, GREEN2,
                   [(206, 203, 187), (211, 208, 193), (217, 214, 199), (221, 218, 204),
                    (225, 222, 209)],
                   (48, 59, 41), 0.06)
