# -*- coding: utf-8 -*-
"""Army Gym — PROTEINOVÁ ZMRZLINA, prodejní cedulka na recepci (A4 na výšku).

Zadání Aleše (9/2026): stejný systém jako Flufík. Jeden kelímek cca 150 g:
283 kcal, bílkoviny 42,6 g, sacharidy 19 g, tuky 3,2 g (hodnoty od Aleše,
podle receptury). kJ = kcal × 4,184 (nařízení EU 1169/2011, příloha XIV).
Složení (Aleš 9/2026): jahody nebo lesní ovoce, tvaroh, protein, erytritol,
tmavá čokoláda. Bez ceny.

Kombinace bone-zelená: světlý podklad, zelená sazba, gold na dekor (viz T níž).
Slovo „zdravá" na cedulce záměrně není (brand: žádné vágní pojmy a zdravotní
tvrzení). Fotka: `_foto_produkty/zmrzlina.jpg`; dokud není, v pásu je složení.
"""
import os
from carousel_base import GREEN, GREEN2, BONE, GOLD, Theme, contrast
from postbase import Post
from recepce_foto import product_photo, photo_band, cutout

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "Army Gym ZMRZLINA recepce")
# bone-zelená — NOVÁ (Aleš 9/2026: černá ani zelená k červené zmrzlině nesedí,
# okrová plotna je zakázaná). Světlý podklad bone, sazba hlavní zelená (8,07 : 1),
# tlumené #575E52. Gold jen na netextové prvky (pás, šipky), protože
# jako text má na bone málo kontrastu. Maskáč v úzkém rozsahu kolem bone.
T = Theme("bone-zelená", BONE, GREEN, GREEN, GREEN2,
          [(206, 203, 187), (210, 207, 191), (214, 211, 196), (221, 218, 204), (225, 222, 209)],
          (48, 59, 41), 0.07)
DECO = GOLD
DW, DH = 1000, 1414
LOGO_AR = 160.0 / 214.0
DPI = 300
KCAL = 283
KJ = int(round(KCAL * 4.184))

SLOZENI = ["JAHODY NEBO LESNÍ OVOCE", "TVAROH", "PROTEIN", "ERYTRITOL", "TMAVÁ ČOKOLÁDA"]
NUTRI = [("ENERGIE", "%d KJ / %d KCAL" % (KJ, KCAL)),
         ("TUKY", "3,2 G"),
         ("SACHARIDY", "19 G"),
         ("BÍLKOVINY", "42,6 G")]


def chevron(p, x, y, s, col):
    p.d.polygon([(p.p(x), p.p(y)), (p.p(x + s * 0.55), p.p(y + s / 2)),
                 (p.p(x), p.p(y + s)), (p.p(x + s * 0.28), p.p(y + s / 2))], fill=col)


def build(scale):
    p = Post(T, DW, DH, scale=scale, seed=517, camo_a=0.45)
    p.d.rectangle([0, 0, p.im.size[0], p.p(14) - 1], fill=DECO)
    X, MW = 80, DW - 160

    logo_w = 250
    p.logo(x=X, y=64, w=logo_w)
    p.text(DW - X, 92, "NA VYŽÁDÁNÍ", 30, T.accent, True, 8, align="r")
    p.text(DW - X, 132, "NA RECEPCI", 30, T.type, True, 8, align="r")
    assert 64 + logo_w * LOGO_AR < 272

    p.text(X, 292, "LEDOVÁ SVAČINA V KELÍMKU", 30, T.muted, True, 10)
    l1, l2 = "PROTEINOVÁ", "ZMRZLINA"
    ts = min(p.fit(l1, 136, MW, True, 3), p.fit(l2, 136, MW, True, 3))
    p.text(X - 4, 330, l1, ts, T.accent, True, 3)
    p.text(X - 4, 330 + ts * 0.98, l2, ts, T.accent, True, 3)
    ybot = 330 + ts * 0.98 + ts * 0.78
    assert ybot < 620, ybot
    # zlato (Aleš 9/2026): horní pás, šipky u složení, linky tabulky.
    # Krátké linky, spodní pás a plocha za kelímkem se mu nelíbily — nevracet.
    def gold_rule(x, y, w, h=5):
        p.d.rectangle([p.p(x), p.p(y), p.p(x + w), p.p(y + h)], fill=DECO)
    # pás pod titulkem: fotka (s podtitulem), nebo složení
    # (podtitul by bez fotky jen opakoval první řádek složení)
    foto = product_photo("zmrzlina")
    lw = 440 if foto else MW          # s fotkou jde složení do levého sloupce
    p.text(X, 660, "SLOŽENÍ", 26, T.accent, True, 8)
    y = 710
    ss = min(p.fit(s, 40, lw - 40, True, 3) for s in SLOZENI)
    for s in SLOZENI:
        chevron(p, X, y + 7, 28, DECO)
        p.text(X + 40, y, s, ss, T.type, True, 3)
        y += 52
    assert y < 1010, y
    if foto and foto.endswith(".png"):
        cutout(p, foto, 748, 596, 1062, 500)
    elif foto:
        photo_band(p, foto, 520, 640, DW, 1010, feather=60)

    # spodní blok
    ns = p.fit("42,6 G", 150, 380, True, 0)
    p.text(X - 4, 1070, "42,6 G", ns, T.accent, True, 0)
    # lehké zlaté podtržení čísla přes celou jeho šířku, pod čárkou
    fnt = p.font(ns, True)
    nb = fnt.getbbox("42,6 G")
    nw = p.tw("42,6 G", fnt, 0) / p.s
    uy = 1070 + nb[3] / p.s + 8
    p.d.rectangle([p.p(X - 4), p.p(uy), p.p(X - 4 + nw), p.p(uy + 4)], fill=DECO)
    assert uy + 4 < 1252, uy
    # Aleš 9/2026: zlatá vlevo dole jen jako lehké podtržení čísla.
    # Zlaté číslo, zlaté BÍLKOVIN ani zlatá plocha se mu nelíbily — nevracet.
    p.text(X, 1250, "BÍLKOVIN", 62, T.type, True, 3)
    p.text(X, 1332, "V JEDNOM KELÍMKU", 32, T.type, False, 6)

    tx, tr = 500, DW - X
    p.text(tx, 1082, "VÝŽIVOVÉ HODNOTY", 28, T.accent, True, 6)
    p.text(tx, 1120, "1 KELÍMEK = CCA 150 G", 22, T.type, False, 4)
    y = 1166
    for k, v in NUTRI:
        hl = k == "BÍLKOVINY"
        col = T.type
        if hl:   # inverze: bone plocha, zelená sazba
            p.d.rectangle([p.p(tx - 12), p.p(y - 5), p.p(tr + 12), p.p(y + 33)], fill=T.accent)
            col = T.bg
        p.text(tx, y, k, 27, col, True, 3)
        p.text(tr, y, v, 27, col, True, 2, align="r")
        y += 42
        p.d.line([(p.p(tx), p.p(y - 9)), (p.p(tr), p.p(y - 9))],
                 fill=DECO, width=max(1, p.p(2))) if not hl else None
    assert y < 1350, y

    note = "HODNOTY NA JEDEN KELÍMEK PODLE RECEPTURY."
    p.text(X, 1382, note, p.fit(note, 15, MW, False, 2), T.type, False, 2)
    return p


def main():
    import sys
    os.makedirs(OUT, exist_ok=True)
    build(1.0).save_raw(os.path.join(OUT, "_nahled_zmrzlina_A4.png"))
    if "--print" in sys.argv:
        px_w = int(round(210 / 25.4 * DPI))
        p = build(px_w / float(DW))
        real = p.im.size[0] / (210 / 25.4)
        assert abs(real - DPI) < 2, real
        p.save_pdf(os.path.join(OUT, "zmrzlina_A4_tisk.pdf"), DPI)
        p.save_raw(os.path.join(OUT, "zmrzlina_A4_300dpi.png"))
        print("tisk", p.im.size, "%.0f DPI" % real)
    for a, b, n in [(GREEN, BONE, "zelená/bone"), (GREEN2, BONE, "tlumené/bone"), (BONE, GREEN, "bone/zelená (řádek)"), (GOLD, BONE, "gold/bone (jen dekor)"), (GOLD, BONE, "gold/bone (podtržení)")]:
        print("%-16s %.2f : 1" % (n, contrast(a, b)))


if __name__ == "__main__":
    main()
