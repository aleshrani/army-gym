# -*- coding: utf-8 -*-
"""Army Gym — plátno pro jednotlivé příspěvky (feed, story, FB).

Carousel má napevno 1080 × 1350, proto má vlastní `Slide` v `carousel_base.py`.
Tenhle soubor je pro formáty s jinou výškou. **Carousel base se nesahá** —
paleta, Theme a výpočet kontrastu se z něj jen importují.

Story bezpečná zóna: horních 250 px a spodních 320 px zůstává prázdných.
"""
import os
import math
import random
from PIL import Image, ImageDraw, ImageFont

from carousel_base import (GREEN, OKR, GREEN2, BONE, BLACK, GOLD, Theme,  # noqa: F401
                           contrast, FONT_B, FONT_R)

HERE = os.path.dirname(os.path.abspath(__file__))


class Post:
    """Plátno v designových jednotkách, render v jakémkoli rozlišení."""

    def __init__(self, theme, w, h, scale=2, seed=1, flat=False, camo_a=1.0):
        """flat=True nechá plochu jednobarevnou bez maskáče a bez horního pásu.
        camo_a ztlumí maskáčové plochy — na velkém formátu jsou proti sazbě
        výraznější než na příspěvku, takže se u tisku ztlumují."""
        self.t = theme
        self.s = scale
        self.W = w
        self.H = h
        self.im = Image.new("RGB", (int(round(w * scale)), int(round(h * scale))),
                            theme.bg)
        self.d = ImageDraw.Draw(self.im)
        if not flat:
            self._camo(seed, camo_a)

    # -- geometrie ---------------------------------------------------------
    def p(self, v):
        return int(round(v * self.s))

    def font(self, size, bold=True):
        return ImageFont.truetype(FONT_B if bold else FONT_R, self.p(size))

    # -- podklad -----------------------------------------------------------
    def _camo(self, seed, camo_a=1.0):
        """Stejná logika jako u carouselu, jen rozsahy jdou z výšky plátna,
        aby maskáč pokryl i vyšší formát."""
        W, H = self.W, self.H
        ca = max(0, min(255, int(round(255 * camo_a))))
        rnd = random.Random(seed * 977 + 13)
        n = int(round(16 * H / 1350.0))
        ov = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for _ in range(n):
            cx = rnd.uniform(-100, W + 100)
            cy = rnd.uniform(-60, H + 60)
            rw = rnd.uniform(120, 420)
            rh = rnd.uniform(90, 320)
            rot = rnd.uniform(0, math.pi)
            pts = []
            k = rnd.choice([4, 4, 5])
            for i in range(k):
                a = 2 * math.pi * i / k + rnd.uniform(-0.35, 0.35)
                x = math.cos(a) * rw * rnd.uniform(0.6, 1.0)
                y = math.sin(a) * rh * rnd.uniform(0.6, 1.0)
                xr = x * math.cos(rot) - y * math.sin(rot)
                yr = x * math.sin(rot) + y * math.cos(rot)
                pts.append((self.p(cx + xr), self.p(cy + yr)))
            od.polygon(pts, fill=rnd.choice(self.t.camo) + (ca,))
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
        while size > 10:
            if self.tw(s, self.font(size, bold), track) <= self.p(maxw):
                return size
            size -= 2
        return size

    # -- prvky -------------------------------------------------------------
    def logo(self, col=None, x=90, y=48, w=180):
        col = col or self.t.type
        m = Image.open(os.path.join(HERE, "_asset_logo_mask.png")).convert("L")
        tw = self.p(w)
        th = int(round(m.size[1] * tw / m.size[0]))
        m = m.resize((tw, th), Image.LANCZOS)
        self.im.paste(Image.new("RGB", m.size, col), (self.p(x), self.p(y)), m)

    def plate_text(self, cx, y, s, size, pad_x=34, pad_y=14, radius=10):
        f = self.font(size, True)
        w = self.tw(s, f, 1) / self.s
        self.d.rounded_rectangle([self.p(cx - w / 2 - pad_x), self.p(y - pad_y),
                                  self.p(cx + w / 2 + pad_x),
                                  self.p(y + size * 0.95 + pad_y)],
                                 radius=self.p(radius), fill=self.t.accent)
        self.text(cx, y, s, size, self.t.bg, True, 1, align="c")

    def hours_rows(self, rows, y0, rh, day_size, time_size, maxw, x=90):
        """Řádky otevírací doby. Dny v sazbě, čas akcentem, pod každým řádkem
        tlumená linka. Časy mají společnou velikost písma, aby řada držela.

        Pozice linky se počítá ze **skutečné spodní hrany glyfů** (`getbbox`),
        ne z velikosti písma. Odhad `size * 1,18` sázel linku o dvacet jednotek
        nízko a u větších časů zasahovala do dne na dalším řádku.
        """
        ts = min(self.fit(t, time_size, maxw, True, 2) for _, t in rows)
        ds = min(self.fit(d, day_size, maxw, True, 8) for d, _ in rows)
        fd, ft = self.font(ds, True), self.font(ts, True)
        dbot = max(fd.getbbox(d)[3] for d, _ in rows) / float(self.s)
        tbot = max(ft.getbbox(t)[3] for _, t in rows) / float(self.s)
        ly = y0
        for i, (days, time) in enumerate(rows):
            y = y0 + i * rh
            self.text(x, y, days, ds, self.t.type, True, 8)
            ty = y + dbot + 16
            self.text(x, ty, time, ts, self.t.accent, True, 2)
            ly = ty + tbot + 24
            self.d.line([(self.p(x), self.p(ly)), (self.p(x + maxw), self.p(ly))],
                        fill=self.t.muted, width=self.p(2))
            if i + 1 < len(rows):
                assert ly + 20 <= y0 + (i + 1) * rh, \
                    "linka pod %d. řádkem zasahuje do dalšího řádku" % (i + 1)
        return ly

    def save(self, path):
        self.im.resize((self.W, self.H), Image.LANCZOS).save(path)
        return path

    def save_raw(self, path):
        """Uloží render v plném rozlišení, ve kterém byl nakreslený —
        pro tisk, kde se dolů nepřevzorkovává."""
        self.im.save(path)
        return path

    def save_pdf(self, path, dpi):
        """PDF v přesném fyzickém rozměru. Nikdy nedělat PDF z náhledu —
        z malého plátna vyjde nepoužitelné DPI."""
        self.im.save(path, "PDF", resolution=float(dpi))
        return path
