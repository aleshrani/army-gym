#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Army Gym - darkovy poukaz na cviceni s Lubou. Pet navrhu, tisk do PDF.

Format: 210 x 99 mm cisty (DL pas), 3 mm spad na vsech stranach -> 216 x 105 mm.
Na A4 na vysku se vejdou presne tri kusy na sebe (3 x 99 = 297 mm).
Rozliseni 300 DPI.

Kazdy navrh = dvoustrankove PDF: 1. strana lic, 2. strana rub.
Rub je vzdy barevna plocha na spad + logo (podminka od klienta).

Barvy vyhradne z palety manualu (viz skill army-gym-grafika):
  hlavni zelena #303B29 | doplnkova okr #F5AD17 | sekundarni zelena #575E52
  bone #D9D6C7 | cerna #000000 | sekundarni gold #B08C45
"""

import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

DPI = 300
BLEED = 3.0                     # mm
TRIM_W, TRIM_H = 210.0, 99.0    # mm
W_MM, H_MM = TRIM_W + 2 * BLEED, TRIM_H + 2 * BLEED

OUT = "/sessions/dreamy-jolly-curie/mnt/outputs/poukazy"
os.makedirs(OUT, exist_ok=True)

FB = "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Regular.ttf"
LOGO = Image.open("/sessions/dreamy-jolly-curie/mnt/outputs/logo_alpha.png").convert("L")

GREEN = (48, 59, 41)
OKR = (245, 173, 23)
GREEN2 = (87, 94, 82)
BONE = (217, 214, 199)
BLACK = (0, 0, 0)
GOLD = (176, 140, 69)

MESTO = "MAZURSKÁ 484/2, BOHNICE  ·  SUTERÉN POLIKLINIKY  ·  ARMYGYM.CZ"


def mm(v):
    return v * DPI / 25.4


class Card:
    """Kreslici plocha v milimetrech. Pocatek je v LEVEM HORNIM ROHU CISTEHO
    formatu, takze spad lezi v zapornych souradnicich a rozvrzeni se pocita
    v realnych milimetrech hotoveho poukazu."""

    def __init__(self, bg):
        self.img = Image.new("RGB", (round(mm(W_MM)), round(mm(H_MM))), bg)
        self.d = ImageDraw.Draw(self.img)
        self.off = mm(BLEED)

    def xy(self, x, y):
        return (self.off + mm(x), self.off + mm(y))

    def rect(self, x, y, w, h, col):
        x0, y0 = self.xy(x, y)
        self.d.rectangle([x0, y0, x0 + mm(w), y0 + mm(h)], fill=col)

    def poly(self, pts, col):
        self.d.polygon([self.xy(*p) for p in pts], fill=col)

    def font(self, path, size_mm):
        return ImageFont.truetype(path, round(mm(size_mm)))

    def tw(self, s, f, track_mm=0):
        return sum(self.d.textlength(c, font=f) for c in s) \
            + mm(track_mm) * max(0, len(s) - 1)

    def text(self, x, y, s, f, col, track_mm=0, align="l"):
        w = self.tw(s, f, track_mm)
        px, py = self.xy(x, y)
        if align == "r":
            px -= w
        elif align == "c":
            px -= w / 2
        for ch in s:
            self.d.text((px, py), ch, font=f, fill=col)
            px += self.d.textlength(ch, font=f) + mm(track_mm)

    def fit(self, s, path, max_w_mm, start_mm, track_f=0.02):
        """Zmensuje pismo, dokud se veta nevejde do sirky."""
        size = start_mm
        while size > 2:
            f = self.font(path, size)
            if self.tw(s, f, size * track_f) <= mm(max_w_mm):
                return f, size
            size -= 0.2
        return self.font(path, 2), 2

    def line(self, x, y, w, col, weight=0.35):
        self.rect(x, y, w, weight, col)

    def logo(self, x, y, w_mm, col, align="l"):
        w = round(mm(w_mm))
        h = round(w * LOGO.height / LOGO.width)
        lg = LOGO.resize((w, h), Image.LANCZOS)
        px, py = self.xy(x, y)
        if align == "r":
            px -= w
        elif align == "c":
            px -= w / 2
        self.img.paste(Image.new("RGB", (w, h), col), (round(px), round(py)), lg)
        return h / (DPI / 25.4)

    def camo(self, colors, seed, n=18, op=0.5, clip=None):
        """Jemny maskac. Na malem formatu musi byt plochy MALE a tlumene -
        velke plotny delaly rusive pozadi a pod logem dva tony.

        clip = (x, y, w, h) v mm: maskac se vykresli jen do teto plochy
        (napr. jen do barevneho panelu, ne pres svetlou cast poukazu).
        """
        rnd = random.Random(seed)
        lay = Image.new("RGB", self.img.size)
        lay.paste(self.img)
        d = ImageDraw.Draw(lay)
        for i in range(n):
            cx = rnd.uniform(-mm(10), self.img.width + mm(10))
            cy = rnd.uniform(-mm(10), self.img.height + mm(10))
            r = rnd.uniform(mm(7), mm(21))
            k = rnd.randint(5, 8)
            pts = []
            for j in range(k):
                a = 2 * math.pi * j / k + rnd.uniform(-0.3, 0.3)
                rr = r * rnd.uniform(0.45, 1.25)
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.7))
            d.polygon(pts, fill=colors[i % len(colors)])
        mask = Image.new("L", self.img.size, 0)
        md = ImageDraw.Draw(mask)
        if clip:
            x0, y0 = self.xy(clip[0], clip[1])
            md.rectangle([x0, y0, x0 + mm(clip[2]), y0 + mm(clip[3])],
                         fill=round(255 * op))
        else:
            md.rectangle([0, 0, self.img.width, self.img.height],
                         fill=round(255 * op))
        self.img = Image.composite(lay, self.img, mask)
        self.d = ImageDraw.Draw(self.img)

    def hatch(self, col, op, gap_mm=2.2, sw=0.22, ang=58, seed=4):
        lay = Image.new("RGB", self.img.size)
        lay.paste(self.img)
        d = ImageDraw.Draw(lay)
        t = math.tan(math.radians(ang))
        rnd = random.Random(seed)
        H = self.img.height
        x = -H * t - mm(gap_mm)
        while x < self.img.width + mm(gap_mm):
            ln = rnd.uniform(0.45, 1.0)
            y1 = (1 - ln) * H * rnd.random()
            y2 = min(H, y1 + ln * H)
            d.line([(x, y1), (x + (y2 - y1) * t, y2)], fill=col,
                   width=max(1, round(mm(sw))))
            x += mm(gap_mm)
        self.img = Image.blend(self.img, lay, op)
        self.d = ImageDraw.Draw(self.img)


# ---------------------------------------------------------------- pole k vypsani

def fields(c, x, y, w, col_lab, col_line, gap=9.0, lab=2.5, two=True):
    """Linky k rucnimu vypsani. Vraci y pod poslednim radkem."""
    fl = c.font(FB, lab)
    px_mm = DPI / 25.4

    def row(name, x0, x_end, yy):
        """Popisek vlevo, linka az na SPOLECNOU pravou hranu - jinak linky
        konci na jinem miste podle delky popisku a blok se rozsype."""
        c.text(x0, yy, name, fl, col_lab, 0.28)
        ls = x0 + c.tw(name, fl, 0.28) / px_mm + 2.2
        c.line(ls, yy + lab * 1.15, x_end - ls, col_line)

    if two:
        colw = w / 2
        row("PRO", x, x + colw - 6, y)
        row("Č.", x + colw, x + w, y)
        row("POČET HODIN", x, x + colw - 6, y + gap)
        row("PLATNOST DO", x + colw, x + w, y + gap)
        row("PODPIS", x, x + colw - 6, y + 2 * gap)
        return y + 2 * gap + lab * 1.6
    for i, name in enumerate(("PRO", "Č.", "POČET HODIN", "PLATNOST DO", "PODPIS")):
        row(name, x, x + w, y + i * gap)
    return y + 4 * gap + lab * 1.6


def cislo(c, x, y, col):
    f = c.font(FR, 2.2)
    c.text(x, y, "Č.", f, col, 0.2)


# ---------------------------------------------------------------- 1. PÁS
def n1_lic():
    c = Card(GREEN)
    c.camo(["#2A3222", "#374331", "#252C1D", "#3B4834"], seed=11, n=18, op=0.55)
    c.hatch(BLACK, 0.10, seed=6)

    c.logo(TRIM_W - 14, 12, 30, BONE, align="r")

    f, s = c.fit("DÁRKOVÝ POUKAZ", FB, 118, 15)
    c.text(14, 14, "DÁRKOVÝ POUKAZ", f, BONE, s * 0.02)
    c.text(14, 14 + s * 1.28, "CVIČENÍ S LUBOU", c.font(FB, 7.4), OKR, 0.5)

    c.line(14, 47, 60, OKR, 0.9)
    fields(c, 14, 55, TRIM_W - 28, BONE, GREEN2, gap=9.5)

    c.text(14, TRIM_H - 10, MESTO, c.font(FR, 2.4), BONE, 0.22)
    return c


def n1_rub():
    c = Card(GREEN)
    c.camo(["#2A3222", "#374331", "#252C1D", "#3B4834"], seed=23, n=18, op=0.55)
    c.hatch(BLACK, 0.10, seed=9)
    h = c.logo(TRIM_W / 2, TRIM_H / 2 - 16, 44, BONE, align="c")
    c.text(TRIM_W / 2, TRIM_H / 2 - 16 + h + 6, "BOHNICE", c.font(FB, 3.2),
           OKR, 1.4, align="c")
    return c


# ---------------------------------------------------------------- 2. DĚLENÝ
def n2_lic():
    c = Card(BONE)
    # levy panel je zeleny, prava plocha bone - okr se na bone nepouziva
    c.rect(-BLEED, -BLEED, 62 + BLEED, TRIM_H + 2 * BLEED, GREEN)
    c.camo(["#2A3222", "#374331", "#252C1D"], seed=31, n=14, op=0.5,
           clip=(-BLEED, -BLEED, 62 + BLEED, TRIM_H + 2 * BLEED))

    h = c.logo(31, 28, 36, BONE, align="c")
    c.text(31, 28 + h + 5, "BOHNICE", c.font(FB, 3.0), OKR, 1.4, align="c")

    f, s = c.fit("DÁRKOVÝ", FB, 120, 11.5)
    c.text(74, 14, "DÁRKOVÝ", f, GREEN, s * 0.02)
    c.text(74, 14 + s * 1.16, "POUKAZ", f, GREEN, s * 0.02)
    c.text(74, 14 + s * 2.55, "CVIČENÍ S LUBOU", c.font(FB, 6.2), GREEN, 0.45)

    # pet radku pod sebou potrebuje celou vysku, adresa proto lezi
    # v zelenem panelu vlevo, ne pod linkami
    fields(c, 74, 55, TRIM_W - 74 - 14, GREEN, GREEN2, gap=8.6, two=False)
    c.text(31, 84, "MAZURSKÁ 484/2", c.font(FR, 2.4), BONE, 0.22, align="c")
    c.text(31, 89, "ARMYGYM.CZ", c.font(FR, 2.4), BONE, 0.22, align="c")
    return c


def n2_rub():
    c = Card(GREEN)
    c.camo(["#2A3222", "#374331", "#252C1D", "#3B4834"], seed=37, n=18, op=0.55)
    c.hatch(BLACK, 0.10, seed=12)
    h = c.logo(TRIM_W / 2, 22, 40, BONE, align="c")
    c.rect(-BLEED, 22 + h + 7, W_MM, 0.8, OKR)
    c.text(TRIM_W / 2, 22 + h + 13, "ARMYGYM.CZ", c.font(FB, 3.4), OKR, 1.6,
           align="c")
    return c


# ---------------------------------------------------------------- 3. DIAGONÁLA
def n3_lic():
    c = Card(BLACK)
    c.camo(["#0A0A0A", "#121310", "#050505", "#15170F"], seed=41, n=18, op=0.55)
    c.hatch("#26261F", 0.26, seed=15)

    # okrovy klin zdola - navazuje na diagonalni rez z banneru
    c.poly([(-BLEED, TRIM_H + BLEED), (-BLEED, 62), (TRIM_W + BLEED, 44),
            (TRIM_W + BLEED, TRIM_H + BLEED)], OKR)

    c.logo(TRIM_W - 14, 11, 28, BONE, align="r")
    f, s = c.fit("DÁRKOVÝ POUKAZ", FB, 112, 14)
    c.text(14, 13, "DÁRKOVÝ POUKAZ", f, BONE, s * 0.02)
    c.text(14, 13 + s * 1.24, "CVIČENÍ S LUBOU", c.font(FB, 7.0), OKR, 0.5)

    fields(c, 14, 68, TRIM_W - 28, BLACK, BLACK, gap=8.4)
    c.text(TRIM_W - 14, TRIM_H - 9, "ARMYGYM.CZ  ·  MAZURSKÁ 484/2, BOHNICE",
           c.font(FR, 2.4), BLACK, 0.22, align="r")
    return c


def n3_rub():
    c = Card(BLACK)
    c.camo(["#0A0A0A", "#121310", "#050505", "#15170F"], seed=53, n=18, op=0.55)
    c.hatch("#26261F", 0.26, seed=18)
    c.poly([(-BLEED, TRIM_H + BLEED), (-BLEED, 74), (TRIM_W + BLEED, 58),
            (TRIM_W + BLEED, TRIM_H + BLEED)], OKR)
    c.logo(TRIM_W / 2, 20, 40, BONE, align="c")
    return c


# ---------------------------------------------------------------- 4. PLOTNA
def n4_lic():
    c = Card(OKR)
    # cerna na okrove je podle manualu nejlepsi kontrast na odstup
    c.logo(TRIM_W - 14, 12, 30, GREEN, align="r")

    f, s = c.fit("DÁRKOVÝ POUKAZ", FB, 116, 15)
    c.text(14, 14, "DÁRKOVÝ POUKAZ", f, BLACK, s * 0.02)
    c.rect(14, 14 + s * 1.30, 34, 1.1, BLACK)
    c.text(14, 14 + s * 1.30 + 5, "CVIČENÍ S LUBOU", c.font(FB, 7.4), GREEN, 0.5)

    fields(c, 14, 60, TRIM_W - 28, BLACK, BLACK, gap=9.2)
    c.text(14, TRIM_H - 10, MESTO, c.font(FR, 2.4), GREEN, 0.22)
    return c


def n4_rub():
    c = Card(GREEN)
    c.camo(["#2A3222", "#374331", "#252C1D", "#3B4834"], seed=59, n=18, op=0.55)
    c.hatch(BLACK, 0.10, seed=21)
    h = c.logo(TRIM_W / 2, TRIM_H / 2 - 17, 44, OKR, align="c")
    c.text(TRIM_W / 2, TRIM_H / 2 - 17 + h + 6, "BOHNICE", c.font(FB, 3.2),
           BONE, 1.4, align="c")
    return c


# ---------------------------------------------------------------- 5. PRUH
def n5_lic():
    c = Card(BLACK)
    c.camo(["#0A0A0A", "#121310", "#050505", "#15170F"], seed=61, n=18, op=0.55)
    c.hatch("#26261F", 0.26, seed=24)

    # zlaty pruh nahore nese logo a nadpis
    c.rect(-BLEED, -BLEED, W_MM, 30 + BLEED, GOLD)
    c.logo(TRIM_W - 14, 4, 26, BLACK, align="r")
    f, s = c.fit("DÁRKOVÝ POUKAZ", FB, 100, 12.5)
    c.text(14, 8, "DÁRKOVÝ POUKAZ", f, BLACK, s * 0.02)

    c.text(14, 38, "CVIČENÍ S LUBOU", c.font(FB, 8.0), GOLD, 0.55)
    fields(c, 14, 56, TRIM_W - 28, BONE, GOLD, gap=9.2)
    c.text(14, TRIM_H - 9, MESTO, c.font(FR, 2.4), GREEN2, 0.22)
    return c


def n5_rub():
    c = Card(BLACK)
    c.camo(["#0A0A0A", "#121310", "#050505", "#15170F"], seed=67, n=18, op=0.55)
    c.hatch("#26261F", 0.26, seed=27)
    c.rect(-BLEED, -BLEED, W_MM, 8 + BLEED, GOLD)
    c.rect(-BLEED, TRIM_H - 8, W_MM, 8 + BLEED, GOLD)
    h = c.logo(TRIM_W / 2, TRIM_H / 2 - 18, 42, GOLD, align="c")
    c.text(TRIM_W / 2, TRIM_H / 2 - 18 + h + 5, "ARMYGYM.CZ",
           c.font(FB, 3.2), BONE, 1.6, align="c")
    return c


NAVRHY = [
    ("1_pas", "zeleno-okrová", n1_lic, n1_rub),
    ("2_deleny", "zelená a bone", n2_lic, n2_rub),
    ("3_diagonala", "černo-okrová", n3_lic, n3_rub),
    ("4_plotna", "okrová plotna", n4_lic, n4_rub),
    ("5_pruh", "černo-zlatá", n5_lic, n5_rub),
]

if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for tag, popis, lic, rub in NAVRHY:
        if only and not tag.startswith(only):
            continue
        a, b = lic().img, rub().img
        a.save(f"{OUT}/poukaz_{tag}_lic.png", dpi=(DPI, DPI))
        b.save(f"{OUT}/poukaz_{tag}_rub.png", dpi=(DPI, DPI))
        a.save(f"{OUT}/ArmyGym_poukaz_{tag}.pdf", "PDF", resolution=DPI,
               save_all=True, append_images=[b])
        print(f"{tag} ({popis}): {a.size[0]}x{a.size[1]} px", flush=True)
