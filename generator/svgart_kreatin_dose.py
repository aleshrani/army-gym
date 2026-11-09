# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii KREATIN — PŘÍNOS A DÁVKA.

Nové funkce. Staré (svgart_freq, svgart_regen, svgart_who, svgart_etiketa)
se nemění — odsouhlasené carousely na nich stojí.

Grafika vždy v rámci x 90, y 250, š 900, v 390.
Kombinace černo-zlatá: akcent gold #B08C45, sazba bone, tlumené #575E52.
"""

FX, FY, FW, FH = 90, 250, 900, 390


def stacked_gain(sl, label_top, base_frac, base_label, add_label, axis_label):
    """Jeden pás plné zásoby: část, kterou drží jídlo, a nástavba navíc.
    Nástavba jde obtahem, aby nesoupeřila s plnou plochou."""
    t = sl.t
    sl.text(FX, FY + 44, label_top, 24, t.muted, True, 10)
    y0, bh = FY + 100, 130
    bw = FW * base_frac
    sl.d.rounded_rectangle([sl.p(FX), sl.p(y0), sl.p(FX + FW), sl.p(y0 + bh)],
                           radius=sl.p(10), outline=t.muted, width=sl.p(2))
    sl.d.rounded_rectangle([sl.p(FX), sl.p(y0), sl.p(FX + bw), sl.p(y0 + bh)],
                           radius=sl.p(10), fill=t.accent)
    bs = sl.fit(base_label, 40, bw - 56, True, 2)
    sl.text(FX + 28, y0 + bh / 2 - bs * 0.64, base_label, bs, t.bg, True, 2)
    # nástavba
    asz = sl.fit(add_label, 40, FW - bw - 40, True, 2)
    sl.text(FX + bw + (FW - bw) / 2, y0 + bh / 2 - asz * 0.64, add_label, asz,
            t.accent, True, 2, align="c")
    # šipka pod nástavbou
    ay = y0 + bh + 26
    sl.d.line([(sl.p(FX + bw), sl.p(ay)), (sl.p(FX + FW), sl.p(ay))],
              fill=t.accent, width=sl.p(3))
    for x in (FX + bw, FX + FW):
        sl.d.line([(sl.p(x), sl.p(ay - 9)), (sl.p(x), sl.p(ay + 9))],
                  fill=t.accent, width=sl.p(3))
    sl.text(FX + FW, ay + 34, axis_label, 22, t.muted, True, 10, align="r")
    assert ay + 34 + 30 < 686, "pás leze do kickeru"


def uplift_columns(sl, label_top, left_label, right_label, zone_label, note=""):
    """Dva sloupce: výchozí stav v obtahu a stav po nasycení plnou plochou,
    s vyznačeným pásmem navíc na jeho horní části."""
    t = sl.t
    sl.text(FX, FY + 8, label_top, 24, t.muted, True, 10)
    ybase = FY + 352
    h1 = 224
    h2 = 292
    cw = 300
    gap = 140
    x1 = FX + 60
    x2 = x1 + cw + gap
    # výchozí sloupec
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ybase - h1), sl.p(x1 + cw), sl.p(ybase)],
                           radius=sl.p(10), outline=t.muted, width=sl.p(3))
    sl.text(x1 + cw / 2, ybase + 14, left_label, 24, t.muted, True, 8, align="c")
    # sloupec po nasycení
    sl.d.rounded_rectangle([sl.p(x2), sl.p(ybase - h2), sl.p(x2 + cw), sl.p(ybase)],
                           radius=sl.p(10), fill=t.accent)
    sl.text(x2 + cw / 2, ybase + 14, right_label, 24, t.accent, True, 8, align="c")
    # pásmo navíc — svorka mezi sloupci, popisek nad pravým sloupcem
    bx = x2 - gap / 2
    sl.d.line([(sl.p(bx), sl.p(ybase - h2)), (sl.p(bx), sl.p(ybase - h1))],
              fill=t.type, width=sl.p(3))
    for yy in (ybase - h2, ybase - h1):
        sl.d.line([(sl.p(bx - 12), sl.p(yy)), (sl.p(bx + 12), sl.p(yy))],
                  fill=t.type, width=sl.p(3))
    # popisek pásma leží uvnitř horní části akcentního sloupce (černá na goldu 6,7 : 1)
    zs = sl.fit(zone_label, 40, cw - 40, True, 2)
    sl.text(x2 + cw / 2, ybase - h2 + 20, zone_label, zs, t.bg, True, 2, align="c")
    assert x2 + cw <= FX + FW, "pravý sloupec přetéká rámec"
    assert ybase - h2 >= FY + 40, "sloupec leze do popisku nad grafikou"
    if note:
        sl.text(FX, ybase + 56, note, 26, t.accent, True, 10)
        assert ybase + 56 + 30 < 686, "sloupce lezou do kickeru"
    assert ybase + 40 < 686, "osa sloupců leze do kickeru"


def weight_table(sl, label_top, rows, head_left, head_right, note):
    """Přepočet na tělesnou hmotnost. Vlevo váha, vpravo denní gramáž
    v akcentní ploše — tabulka se zvýrazněným sloupcem."""
    t = sl.t
    assert sl.tw(label_top, sl.font(24, True), 10) / sl.s <= FW, \
        "popisek nad tabulkou přetéká: %s" % label_top
    sl.text(FX, FY, label_top, 24, t.muted, True, 10)
    y = FY + 54
    sl.text(FX + 8, y, head_left, 22, t.muted, True, 8)
    sl.text(FX + FW - 8, y, head_right, 22, t.muted, True, 8, align="r")
    y += 40
    rh = 72
    lw = 300
    size = min(min(sl.fit(a, 46, lw - 30, True, 2) for a, b in rows),
               min(sl.fit(b, 46, FW - lw - 70, True, 2) for a, b in rows))
    for a, b in rows:
        sl.d.line([(sl.p(FX), sl.p(y)), (sl.p(FX + FW), sl.p(y))],
                  fill=t.camo[4], width=sl.p(2))
        sl.text(FX + 8, y + rh / 2 - size * 0.66, a, size, t.type, True, 2)
        sl.d.rounded_rectangle([sl.p(FX + lw), sl.p(y + 8), sl.p(FX + FW),
                                sl.p(y + rh - 8)], radius=sl.p(8), fill=t.accent)
        sl.text(FX + lw + 26, y + rh / 2 - size * 0.66, b, size, t.bg, True, 2)
        y += rh
    sl.text(FX, y + 18, note, 26, t.accent, True, 10)
    assert y + 18 + 30 < 686, "tabulka leze do kickeru: %d" % y


def weight_table_wide(sl, label_top, rows, head_left, head_right, cols=2):
    """Přepočet na tělesnou hmotnost ve dvou sloupcích — na víc řádků,
    než unese jednosloupcová `weight_table`. Vlevo váha, vpravo denní
    gramáž v akcentní ploše."""
    t = sl.t
    assert sl.tw(label_top, sl.font(24, True), 10) / sl.s <= FW, \
        "popisek nad tabulkou přetéká: %s" % label_top
    sl.text(FX, FY, label_top, 24, t.muted, True, 10)

    gap = 40
    colw = (FW - gap * (cols - 1)) / float(cols)
    lw = 168                      # pásmo pro váhu vlevo ve sloupci
    per = (len(rows) + cols - 1) // cols
    rh = 50
    y0 = FY + 68

    size = min(min(sl.fit(a, 34, lw - 24, True, 2) for a, b in rows),
               min(sl.fit(b, 34, colw - lw - 44, True, 2) for a, b in rows))

    for c in range(cols):
        cx = FX + c * (colw + gap)
        sl.text(cx + 4, FY + 38, head_left, 20, t.muted, True, 8)
        sl.text(cx + colw, FY + 38, head_right, 20, t.muted, True, 8, align="r")
        for i in range(per):
            k = c * per + i
            if k >= len(rows):
                break
            a, b = rows[k]
            y = y0 + i * rh
            sl.d.line([(sl.p(cx), sl.p(y)), (sl.p(cx + colw), sl.p(y))],
                      fill=t.camo[4], width=sl.p(2))
            sl.text(cx + 4, y + rh / 2 - size * 0.66, a, size, t.type, True, 2)
            sl.d.rounded_rectangle([sl.p(cx + lw), sl.p(y + 5), sl.p(cx + colw),
                                    sl.p(y + rh - 5)], radius=sl.p(6), fill=t.accent)
            sl.text(cx + lw + 20, y + rh / 2 - size * 0.66, b, size, t.bg, True, 2)

    ylast = y0 + per * rh
    assert ylast + 20 < 686, "tabulka leze do kickeru: %d" % ylast


def two_zone_scale(sl, label_top, vmin, vmax, ticks, a, b, c,
                   zone1_label, zone2_label, axis_label):
    """Osa v gramech s hlavní zónou v ploše a druhou zónou v obtahu."""
    t = sl.t
    sl.text(FX, FY + 34, label_top, 24, t.muted, True, 10)
    x1, x2 = FX + 10, FX + FW - 10
    ymid = FY + 196
    th = 66

    def X(v):
        return x1 + (x2 - x1) * (v - vmin) / float(vmax - vmin)

    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - th / 2), sl.p(x2), sl.p(ymid + th / 2)],
                           radius=sl.p(th / 2), fill=t.camo[0])
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - th / 2), sl.p(x2), sl.p(ymid + th / 2)],
                           radius=sl.p(th / 2), outline=t.muted, width=sl.p(2))
    # druhá zóna — obtahem
    sl.d.rounded_rectangle([sl.p(X(b)), sl.p(ymid - th / 2 - 6), sl.p(X(c)),
                            sl.p(ymid + th / 2 + 6)], radius=sl.p(14),
                           outline=t.muted, width=sl.p(3))
    sl.text(X(c), ymid + th / 2 + 30, zone2_label, 22, t.muted, True, 8, align="r")
    # hlavní zóna — plochou
    sl.d.rounded_rectangle([sl.p(X(a)), sl.p(ymid - th / 2 - 6), sl.p(X(b)),
                            sl.p(ymid + th / 2 + 6)], radius=sl.p(14), fill=t.accent)
    sl.text((X(a) + X(b)) / 2, ymid - th / 2 - 66, zone1_label, 30, t.accent, True, 2,
            align="c")
    ybase = ymid + th / 2 + 74
    sl.d.line([(sl.p(x1), sl.p(ybase)), (sl.p(x2), sl.p(ybase))], fill=t.muted,
              width=sl.p(2))
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 4) / sl.s
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 22, lab, 26, t.muted,
                True, 4)
    sl.text(FX + FW, ybase + 60, axis_label, 22, t.muted, True, 10, align="r")
    assert ybase + 60 + 30 < 686, "osa leze do kickeru"
