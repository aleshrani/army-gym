# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii POŘADÍ CVIKŮ (nové funkce, staré soubory se nemění).

Grafika vždy v rámci x 90, y 250, š 900, v 390. Kombinace černo-zlatá.
Žádný tvrdý assert na délku popisků — sl.fit() zmenší text sám.

  order_blocks — šest bloků za sebou, vybrané plochou (pozice cviku v tréninku)
  two_part_bar — jeden pás ze dvou částí s nadpisem a řádkem cviků
  plan_rows    — seznam šesti cviků s vyznačenými posledními řádky
  pause_scale  — osa sekund s vyznačeným pásmem pauzy
"""
FX, FY, FW, FH = 90, 250, 900, 390
KICKER_Y = 686


def order_blocks(sl, label_top, n, filled, note):
    t = sl.t
    sl.text(FX, FY + 20, label_top, sl.fit(label_top, 24, FW, True, 10), t.muted, True, 10)
    gap = 14
    bw = (FW - gap * (n - 1)) / float(n)
    bh, y0 = 150, FY + 90
    for i in range(n):
        x0 = FX + i * (bw + gap)
        box = [sl.p(x0), sl.p(y0), sl.p(x0 + bw), sl.p(y0 + bh)]
        if i in filled:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(8), outline=t.muted, width=sl.p(3))
            col = t.muted
        lab = "%d" % (i + 1)
        w = sl.tw(lab, sl.font(64, True), 2) / sl.s
        sl.text(x0 + bw / 2 - w / 2, y0 + 30, lab, 64, col, True, 2)
        w2 = sl.tw("CVIK", sl.font(20, True), 6) / sl.s
        sl.text(x0 + bw / 2 - w2 / 2, y0 + 112, "CVIK", 20, col, True, 6)
    ny = y0 + bh + 44
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "bloky lezou do kickeru"


def two_part_bar(sl, label_top, parts, hi, note):
    """parts = [(nadpis, řádek cviků, podíl šířky)], hi = index plné části."""
    t = sl.t
    sl.text(FX, FY + 20, label_top, sl.fit(label_top, 24, FW, True, 10), t.muted, True, 10)
    total = float(sum(p[2] for p in parts))
    y0, bh = FY + 90, 232
    x = FX
    gap = 12
    for i, (head, sub, share) in enumerate(parts):
        w = FW * share / total - (gap if i == 0 else 0)
        box = [sl.p(x), sl.p(y0), sl.p(x + w), sl.p(y0 + bh)]
        if i == hi:
            sl.d.rounded_rectangle(box, radius=sl.p(10), fill=t.accent)
            c1 = c2 = t.bg
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(10), outline=t.muted, width=sl.p(3))
            c1, c2 = t.type, t.muted
        hs = sl.fit(head, 44, w - 36, True, 2)
        sl.text(x + 18, y0 + 28, head, hs, c1, True, 2)
        lines = sub.split("|")
        ss = min(sl.fit(l, 26, w - 36, True, 3) for l in lines)
        for k, l in enumerate(lines):
            sl.text(x + 18, y0 + 100 + k * 40, l, ss, c2, True, 3)
        x += w + gap
    ny = y0 + bh + 46
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "pás leze do kickeru"


def plan_rows(sl, label_top, rows, hi_from, note):
    t = sl.t
    sl.text(FX, FY, label_top, sl.fit(label_top, 24, FW, True, 10), t.muted, True, 10)
    y, rh = FY + 44, 46
    size = min(sl.fit(r, 32, FW - 120, True, 2) for r in rows)
    for i, r in enumerate(rows):
        if i >= hi_from:
            sl.d.rounded_rectangle([sl.p(FX), sl.p(y + 3), sl.p(FX + FW), sl.p(y + rh - 3)],
                                   radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.line([(sl.p(FX), sl.p(y)), (sl.p(FX + FW), sl.p(y))],
                      fill=t.camo[4], width=sl.p(2))
            col = t.type
        sl.text(FX + 16, y + rh / 2 - size * 0.66, "%d." % (i + 1), size, col, True, 2)
        sl.text(FX + 90, y + rh / 2 - size * 0.66, r, size, col, True, 2)
        y += rh
    sl.text(FX, y + 18, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert y + 18 + 30 < KICKER_Y, "seznam leze do kickeru: %d" % y


def pause_scale(sl, label_top, vmax, ticks, a, b, pill, note):
    t = sl.t
    sl.text(FX, FY + 20, label_top, sl.fit(label_top, 24, FW, True, 10), t.muted, True, 10)
    x1, x2 = FX + 10, FX + FW - 10
    ymid, th = FY + 170, 76

    def X(v):
        return x1 + (x2 - x1) * v / float(vmax)

    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - th / 2), sl.p(x2), sl.p(ymid + th / 2)],
                           radius=sl.p(th / 2), fill=t.camo[0])
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - th / 2), sl.p(x2), sl.p(ymid + th / 2)],
                           radius=sl.p(th / 2), outline=t.muted, width=sl.p(2))
    sl.d.rounded_rectangle([sl.p(X(a)), sl.p(ymid - th / 2), sl.p(X(b)), sl.p(ymid + th / 2)],
                           radius=sl.p(th / 2), fill=t.accent)
    ps = sl.fit(pill, 34, X(b) - X(a) - 40, True, 2)
    w = sl.tw(pill, sl.font(ps, True), 2) / sl.s
    sl.text((X(a) + X(b)) / 2 - w / 2, ymid - ps * 0.64, pill, ps, t.bg, True, 2)
    yb = ymid + th / 2 + 34
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(yb)), (sl.p(X(v)), sl.p(yb + 12))], fill=t.muted,
                  width=sl.p(2))
        lab = "%d" % v
        lw = sl.tw(lab, sl.font(26, True), 3) / sl.s
        col = t.accent if v in (a, b) else t.muted
        sl.text(min(max(X(v) - lw / 2, FX), FX + FW - lw), yb + 22, lab, 26, col, True, 3)
    sl.text(FX + FW, yb + 62, "SEKUNDY", 22, t.muted, True, 10, align="r")
    ny = yb + 108
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "osa leze do kickeru: %d" % ny
