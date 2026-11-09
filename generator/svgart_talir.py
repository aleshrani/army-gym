# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii CO MÁ KOLIK BÍLKOVIN (USDA FoodData).

Nové funkce. Staré soubory se nemění — odsouhlasené carousely na nich stojí.
Popisky se fitují přes sl.fit(), assert jen na to, co leze do kickeru nebo z rámce.

Grafika vždy v rámci x 90, y 250, š 900, v 390.
Kombinace zeleno-okrová: akcent okr #F5AD17, sazba bone, tlumené (152,158,142).

  portion_band  — jeden pás 100 g rozdělený na podíl bílkovin a zbytek
  egg_stacks    — sloupky z bloků, jeden blok = jedno vejce, nad nimi součet
  portion_table — tabulka porcí se zvýrazněným řádkem
  state_bars    — vodorovné bary, táž potravina ve dvou stavech
"""

FX, FY, FW, FH = 90, 250, 900, 390
KICKER_Y = 686


def _top(sl, s):
    sl.text(FX, FY, s, sl.fit(s, 24, FW, True, 10), sl.t.muted, True, 10)


def _note(sl, y, s):
    sl.text(FX, y, s, sl.fit(s, 26, FW, True, 10), sl.t.accent, True, 10)
    assert y + 30 < KICKER_Y, "grafika leze do kickeru: %d" % y


def portion_band(sl, label_top, part, total, part_label, rest_label, bracket, note):
    t = sl.t
    _top(sl, label_top)
    y0, bh = FY + 170, 116
    pw = FW * part / float(total)
    by = y0 - 34
    sl.d.line([(sl.p(FX), sl.p(by)), (sl.p(FX + FW), sl.p(by))], fill=t.type, width=sl.p(3))
    for x in (FX, FX + FW):
        sl.d.line([(sl.p(x), sl.p(by - 10)), (sl.p(x), sl.p(by + 10))], fill=t.type,
                  width=sl.p(3))
    bs = sl.fit(bracket, 30, FW - 60, True, 6)
    sl.text(FX + FW / 2, by - 46, bracket, bs, t.type, True, 6, align="c")
    assert by - 46 > FY + 30, "svorka leze do popisku nad grafikou"
    sl.d.rounded_rectangle([sl.p(FX), sl.p(y0), sl.p(FX + FW), sl.p(y0 + bh)],
                           radius=sl.p(10), outline=t.muted, width=sl.p(2))
    sl.d.rounded_rectangle([sl.p(FX), sl.p(y0), sl.p(FX + pw), sl.p(y0 + bh)],
                           radius=sl.p(10), fill=t.accent)
    ps = sl.fit(part_label, 40, pw - 40, True, 2)
    sl.text(FX + pw / 2, y0 + bh / 2 - ps * 0.64, part_label, ps, t.bg, True, 2, align="c")
    rs = sl.fit(rest_label, 30, FW - pw - 60, True, 6)
    sl.text(FX + pw + (FW - pw) / 2, y0 + bh / 2 - rs * 0.64, rest_label, rs, t.muted,
            True, 6, align="c")
    _note(sl, y0 + bh + 32, note)


def egg_stacks(sl, label_top, per, n, unit_labels, fmt, note=""):
    t = sl.t
    _top(sl, label_top)
    gap = 60.0
    cw = (FW - gap * (n - 1)) / float(n)
    ybase = FY + 290
    bh, bg = 38, 7
    for k in range(1, n + 1):
        x = FX + (k - 1) * (cw + gap)
        for j in range(k):
            yb = ybase - j * (bh + bg)
            sl.d.rounded_rectangle([sl.p(x), sl.p(yb - bh), sl.p(x + cw), sl.p(yb)],
                                   radius=sl.p(8), fill=t.accent)
        top = ybase - k * (bh + bg) + bg
        val = fmt % (per * k)
        vs = sl.fit(val, 44, cw, True, 2)
        sl.text(x + cw / 2, top - vs - 14, val, vs, t.type, True, 2, align="c")
        assert top - vs - 14 > FY + 34, "součet leze do popisku nad grafikou"
        lab = unit_labels[k - 1]
        sl.text(x + cw / 2, ybase + 18, lab, sl.fit(lab, 24, cw, True, 6), t.muted, True, 6,
                align="c")
    sl.d.line([(sl.p(FX), sl.p(ybase + 2)), (sl.p(FX + FW), sl.p(ybase + 2))],
              fill=t.muted, width=sl.p(2))
    if note:
        _note(sl, ybase + 60, note)


def portion_table(sl, label_top, head_l, head_r, rows, hi, note):
    t = sl.t
    _top(sl, label_top)
    y = FY + 54
    sl.text(FX + 8, y, head_l, 22, t.muted, True, 8)
    sl.text(FX + FW - 8, y, head_r, 22, t.muted, True, 8, align="r")
    y += 40
    rh = 72
    size = min(min(sl.fit(a, 44, 560, True, 2) for a, b in rows),
               min(sl.fit(b, 44, 260, True, 2) for a, b in rows))
    for i, (a, b) in enumerate(rows):
        if i == hi:
            sl.d.rounded_rectangle([sl.p(FX), sl.p(y + 6), sl.p(FX + FW), sl.p(y + rh - 6)],
                                   radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.line([(sl.p(FX), sl.p(y + rh - 2)), (sl.p(FX + FW), sl.p(y + rh - 2))],
                      fill=t.muted, width=sl.p(1))
            col = t.type
        sl.text(FX + 24, y + rh / 2 - size * 0.66, a, size, col, True, 2)
        sl.text(FX + FW - 24, y + rh / 2 - size * 0.66, b, size, col, True, 2, align="r")
        y += rh
    _note(sl, y + 22, note)


def state_bars(sl, label_top, rows, vmax, axis_label, note):
    """rows = [(popisek, hodnota, text hodnoty, plný?)]"""
    t = sl.t
    _top(sl, label_top)
    lw = 230
    x0 = FX + lw
    x1 = FX + FW - 130
    y = FY + 80
    bh, gap = 86, 34
    ls = min(sl.fit(r[0], 36, lw - 24, True, 4) for r in rows)
    for lab, val, vtxt, filled in rows:
        w = (x1 - x0) * val / float(vmax)
        if filled:
            sl.d.rounded_rectangle([sl.p(x0), sl.p(y), sl.p(x0 + w), sl.p(y + bh)],
                                   radius=sl.p(10), fill=t.accent)
        else:
            sl.d.rounded_rectangle([sl.p(x0), sl.p(y), sl.p(x0 + w), sl.p(y + bh)],
                                   radius=sl.p(10), outline=t.accent, width=sl.p(3))
        sl.text(FX, y + bh / 2 - ls * 0.64, lab, ls, t.type, True, 4)
        vs = sl.fit(vtxt, 46, 120, True, 2)
        sl.text(x0 + w + 20, y + bh / 2 - vs * 0.64, vtxt, vs, t.accent, True, 2)
        y += bh + gap
    if axis_label:
        sl.text(FX + FW, y - 10, axis_label, sl.fit(axis_label, 22, FW, True, 10), t.muted,
                True, 10, align="r")
    _note(sl, y + 34, note)
