# -*- coding: utf-8 -*-
"""Army Gym — SÝROVÉ CHIPSY (dříve Flufík), prodejní cedulka na recepci (A4 na výšku).

Zadání Aleše (9/2026): podpora prodeje Flufíku na recepci. Flufík = eidam 30 %
v plátcích, nakrájený, z horkovzdušky, posypaný pizza kořením. Jedna porce =
65 g (dřív celé balení 100 g). Bez ceny (pravidlo brandu drží i tady).

Nutriční hodnoty: etiketa Jihočeský eidam 30 % plátky 100 g (Madeta).
Koření v nich není započítané.

Fotka produktu neexistuje a stock servery jsou ze sítě blokované, proto je
produkt nakreslený jako plochá ilustrace čistě z palety (okr, gold, zelená,
černá). Až bude fotka, dá se místo ilustrace vložit funkcí `photo_band()`.

Kombinace zeleno-okrová. Navrhuje se v 1000 × 1414 (poměr A), tisk 300 DPI.
"""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
from carousel_base import GREEN, OKR, BONE, BLACK, GOLD, GREEN_OKR, contrast
from postbase import Post
from recepce_foto import product_photo, photo_band, cutout

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "Army Gym SYROVE CHIPSY recepce")
T = GREEN_OKR
DW, DH = 1000, 1414
LOGO_AR = 160.0 / 214.0
DPI = 300

# Aleš 9/2026: porce 65 g. Přepočet z etikety na 100 g × 0,65
# (kJ/kcal na celé číslo, makroživiny a sůl na desetiny).
PORCE_G = 65
_K = PORCE_G / 100.0
_E100 = dict(kj=1105, kcal=265, tuky=16, sach=1.2, bilk=29, sul=1.5)
def _cz(x): return ("%.1f" % x).replace(".", ",")
BILK = _cz(_E100["bilk"] * _K) + " G"
# Aleš 9/2026: bílkoviny zaokrouhlit na 20 g (přesně 18,85 g) — na čísle i v tabulce
BILK = "20 G"
NUTRI = [("ENERGIE", "%d KJ / %d KCAL" % (round(_E100["kj"] * _K), round(_E100["kcal"] * _K))),
         ("TUKY", _cz(_E100["tuky"] * _K) + " G"),
         ("SACHARIDY", _cz(_E100["sach"] * _K) + " G"),
         ("BÍLKOVINY", BILK),
         ("SŮL", _cz(_E100["sul"] * _K) + " G")]


def piece(p, cx, cy, size, rot, rnd):
    """Jeden nafouklý kousek sýra: stín, zlatý bok, okrový vršek, opečená místa,
    koření. Tvar = superelipsa s nízkofrekvenčním šumem."""
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    amp = [rnd.uniform(0.02, 0.05) for _ in range(3)]

    def outline(scale, dx=0, dy=0):
        pts = []
        for i in range(72):
            a = 2 * math.pi * i / 72
            c, s = math.cos(a), math.sin(a)
            r = (abs(c) ** 3.2 + abs(s) ** 3.2) ** (-1 / 3.2)
            r *= 1 + sum(amp[k] * math.sin((k + 2) * a + ph[k]) for k in range(3))
            x, y = c * r * size / 2 * scale, s * r * size / 2 * scale * 0.92
            xr = x * math.cos(rot) - y * math.sin(rot)
            yr = x * math.sin(rot) + y * math.cos(rot)
            pts.append((p.p(cx + xr + dx), p.p(cy + yr + dy)))
        return pts

    # stín — černá s průhledností, rozmazaná (drží se u podkladu)
    sh = Image.new("RGBA", p.im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon(outline(1.02, 6, size * 0.12), fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(p.p(9)))
    p.im.paste(Image.alpha_composite(p.im.convert("RGBA"), sh).convert("RGB"))
    p.d = ImageDraw.Draw(p.im)
    # bok a vršek
    p.d.polygon(outline(1.0, 0, size * 0.07), fill=GOLD)
    p.d.polygon(outline(0.97, 0, -size * 0.01), fill=OKR)
    # opečená místa (gold)
    for _ in range(rnd.randint(3, 6)):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(0, 0.3) * size
        bx, by = cx + math.cos(a) * d, cy + math.sin(a) * d
        rw, rh = rnd.uniform(0.05, 0.11) * size, rnd.uniform(0.03, 0.07) * size
        p.d.ellipse([p.p(bx - rw), p.p(by - rh), p.p(bx + rw), p.p(by + rh)], fill=GOLD)
    # koření — oregano (zelená) a pepř (černá)
    for _ in range(int(size * 0.28)):
        a = rnd.uniform(0, 6.28); d = math.sqrt(rnd.random()) * 0.36 * size
        sx, sy = cx + math.cos(a) * d, cy + math.sin(a) * d
        col = GREEN if rnd.random() < 0.72 else BLACK
        k = rnd.uniform(1.6, 4.2)
        ang = rnd.uniform(0, 6.28)
        tri = [(p.p(sx + math.cos(ang + j * 2.1) * k * rnd.uniform(0.6, 1.3)),
                p.p(sy + math.sin(ang + j * 2.1) * k * rnd.uniform(0.6, 1.3))) for j in range(3)]
        p.d.polygon(tri, fill=col)


def illustration(p, y0, y1):
    rnd = random.Random(29)
    # hromádka kousků — zadní řada menší a výš, přední větší
    spots = [(215, 0.30, 120), (395, 0.18, 132), (590, 0.26, 124), (780, 0.20, 118),
             (300, 0.62, 150), (500, 0.66, 158), (700, 0.60, 146),
             (140, 0.78, 118), (860, 0.80, 122)]
    H = y1 - y0
    for x, fy, s in sorted(spots, key=lambda t: t[1]):
        piece(p, x + rnd.uniform(-10, 10), y0 + fy * H, s, rnd.uniform(-0.5, 0.5), rnd)


def build(scale):
    p = Post(T, DW, DH, scale=scale, seed=412, camo_a=0.45)
    X, MW = 80, DW - 160

    # hlavička
    logo_w = 250
    p.logo(x=X, y=64, w=logo_w)
    p.text(DW - X, 92, "NA VYŽÁDÁNÍ", 30, T.accent, True, 8, align="r")
    p.text(DW - X, 132, "NA RECEPCI", 30, T.type, True, 8, align="r")
    assert 64 + logo_w * LOGO_AR < 272

    # titulek
    p.text(X, 292, "PROTEINOVÁ VARIANTA CHIPSŮ", 30, T.muted, True, 10)
    NAME = "SÝROVÉ CHIPSY"   # Aleš 9/2026: přejmenováno z „Flufík" (znělo dětsky)
    ts = p.fit(NAME, 214, MW, True, 3)
    p.text(X - 6, 322 + (214 - ts) * 0.55, NAME, ts, T.accent, True, 3)
    sub = "EIDAM 30 % Z HORKOVZDUŠKY S PIZZA KOŘENÍM"
    p.text(X, 536, sub, p.fit(sub, 50, MW, True, 2), T.type, True, 2)

    # fotka (_foto_produkty/flufik.jpg), dokud není, ilustrace z palety
    foto = product_photo("flufik")
    if foto and foto.endswith(".png"):
        cutout(p, foto, DW / 2, 590, 972, 960)
    elif foto:
        photo_band(p, foto, 0, 640, DW, 960, feather=80)
    else:
        illustration(p, 640, 930)

    # levý sloupec — hlavní číslo
    ns = p.fit(BILK, 190, 380, True, 0)
    p.text(X - 4, 1000 + (190 - ns) * 0.75, BILK, ns, T.accent, True, 0)   # menší číslo sedne k BÍLKOVIN
    p.text(X, 1200, "BÍLKOVIN", 62, T.type, True, 3)
    p.text(X, 1272, "V JEDNÉ PORCI", 34, T.muted, True, 6)

    # pravý sloupec — tabulka
    tx, tr = 500, DW - X
    p.text(tx, 1004, "VÝŽIVOVÉ HODNOTY", 28, T.accent, True, 6)
    p.text(tx, 1042, "1 PORCE = %d G" % PORCE_G, 22, T.muted, True, 4)
    y = 1088
    rh = 46   # Aleš 9/2026: bez řádků „z toho", tabulka dorovnaná k levému bloku
    for i, (k, v) in enumerate(NUTRI):
        hl = k == "BÍLKOVINY"
        col = T.accent if hl else T.type
        sub_row = k.startswith("  ")
        p.text(tx + (18 if sub_row else 0), y, k.strip(), 22 if sub_row else 27,
               T.muted if sub_row else col, not sub_row, 3)
        p.text(tr, y, v, 27, col, True, 2, align="r")
        y += rh
        p.d.line([(p.p(tx), p.p(y - 8)), (p.p(tr), p.p(y - 8))],
                 fill=T.muted if not hl else T.accent, width=max(1, p.p(1.2)))
    assert y < 1356, "tabulka leze do patičky: %d" % y

    # patička
    # patička s poznámkou o etiketě smazána na pokyn Aleše (9/2026)
    return p


def main():
    os.makedirs(OUT, exist_ok=True)
    build(1.0).save_raw(os.path.join(OUT, "_nahled_syrove_chipsy_A4.png"))
    import sys
    if "--print" in sys.argv:
        px_w = int(round(210 / 25.4 * DPI))
        p = build(px_w / float(DW))
        real = p.im.size[0] / (210 / 25.4)
        assert abs(real - DPI) < 2, real
        p.save_pdf(os.path.join(OUT, "syrove_chipsy_A4_tisk.pdf"), DPI)
        p.save_raw(os.path.join(OUT, "syrove_chipsy_A4_300dpi.png"))
        print("tisk", p.im.size, "%.0f DPI" % real)
    for a, b, n in [(OKR, GREEN, "okr/zelená"), (BONE, GREEN, "bone/zelená"),
                    ((152, 158, 142), GREEN, "tlumené/zelená"), (GREEN, OKR, "zelená/okr (koření)")]:
        print("%-22s %.2f : 1" % (n, contrast(a, b)))


if __name__ == "__main__":
    main()
