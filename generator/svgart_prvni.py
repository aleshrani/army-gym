# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii PRVNÍ TRÉNINK (nové funkce, staré soubory se nemění).

Grafika v rámci x 90, y 250, š 900, v 390. Žádný tvrdý assert na délku popisků — sl.fit().
  warm_bar  — pás ze dvou částí: rozcvička (plná) + cviky (obtah)
  two_col   — seznam deseti cviků ve dvou sloupcích, poslední řádky v akcentu
  rep_scale — osa s vyznačeným pásmem a jednotkou
  week_row  — sedm dní, vybrané plochou
"""
FX, FY, FW, FH = 90, 250, 900, 390
KICKER_Y = 686


def _label(sl, text):
    sl.text(FX, FY + 20, text, sl.fit(text, 24, FW, True, 10), sl.t.muted, True, 10)


def warm_bar(sl, label, left, right, note):
    t = sl.t
    _label(sl, label)
    y0, bh, gap = FY + 100, 170, 12
    wl = 390
    sl.d.rounded_rectangle([sl.p(FX), sl.p(y0), sl.p(FX + wl), sl.p(y0 + bh)],
                           radius=sl.p(10), fill=t.accent)
    sl.d.rounded_rectangle([sl.p(FX + wl + gap), sl.p(y0), sl.p(FX + FW), sl.p(y0 + bh)],
                           radius=sl.p(10), outline=t.muted, width=sl.p(3))
    s1 = min(sl.fit(l, 44, wl - 40, True, 2) for l in left)
    for k, l in enumerate(left):
        sl.text(FX + 22, y0 + 34 + k * 56, l, s1, t.bg, True, 2)
    wr = FW - wl - gap
    s2 = min(sl.fit(l, 44, wr - 40, True, 2) for l in right)
    for k, l in enumerate(right):
        sl.text(FX + wl + gap + 22, y0 + 34 + k * 56, l, s2, t.muted, True, 2)
    ny = y0 + bh + 44
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "pás leze do kickeru"


def two_col(sl, label, rows, hi_from, note):
    t = sl.t
    _label(sl, label)
    half = (len(rows) + 1) // 2
    gap = 36
    cw = (FW - gap) / 2.0
    rh, y0 = 50, FY + 70
    size = min(sl.fit(r, 30, cw - 90, True, 2) for r in rows)
    for i, r in enumerate(rows):
        col, row = divmod(i, half)
        x = FX + col * (cw + gap)
        y = y0 + row * rh
        if i >= hi_from:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y + 3), sl.p(x + cw), sl.p(y + rh - 3)],
                                   radius=sl.p(8), fill=t.accent)
            c = t.bg
        else:
            sl.d.line([(sl.p(x), sl.p(y)), (sl.p(x + cw), sl.p(y))], fill=t.camo[4], width=sl.p(2))
            c = t.type
        ty = y + rh / 2 - size * 0.66
        sl.text(x + 14, ty, "%d." % (i + 1), size, c, True, 2)
        sl.text(x + 74, ty, r, size, c, True, 2)
    ny = y0 + half * rh + 26
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "seznam leze do kickeru: %d" % ny


def rep_scale(sl, label, vmax, ticks, a, b, pill, unit, note):
    t = sl.t
    _label(sl, label)
    x1, x2 = FX + 10, FX + FW - 10
    ymid, th = FY + 170, 76

    def X(v):
        return x1 + (x2 - x1) * v / float(vmax)
    rr = sl.p(th / 2)
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - th / 2), sl.p(x2), sl.p(ymid + th / 2)],
                           radius=rr, fill=t.camo[0])
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - th / 2), sl.p(x2), sl.p(ymid + th / 2)],
                           radius=rr, outline=t.muted, width=sl.p(2))
    sl.d.rounded_rectangle([sl.p(X(a)), sl.p(ymid - th / 2), sl.p(X(b)), sl.p(ymid + th / 2)],
                           radius=rr, fill=t.accent)
    ps = sl.fit(pill, 34, X(b) - X(a) - 30, True, 2)
    w = sl.tw(pill, sl.font(ps, True), 2) / sl.s
    sl.text((X(a) + X(b)) / 2 - w / 2, ymid - ps * 0.64, pill, ps, t.bg, True, 2)
    yb = ymid + th / 2 + 34
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(yb)), (sl.p(X(v)), sl.p(yb + 12))], fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        lw = sl.tw(lab, sl.font(26, True), 3) / sl.s
        col = t.accent if v in (a, b) else t.muted
        sl.text(min(max(X(v) - lw / 2, FX), FX + FW - lw), yb + 22, lab, 26, col, True, 3)
    sl.text(FX + FW, yb + 62, unit, 22, t.muted, True, 10, align="r")
    ny = yb + 108
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "osa leze do kickeru: %d" % ny


def week_row(sl, label, days, filled, note):
    t = sl.t
    _label(sl, label)
    n = len(days)
    gap = 14
    bw = (FW - gap * (n - 1)) / float(n)
    y0, bh = FY + 90, 170
    for i, d in enumerate(days):
        x0 = FX + i * (bw + gap)
        box = [sl.p(x0), sl.p(y0), sl.p(x0 + bw), sl.p(y0 + bh)]
        if i in filled:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(8), outline=t.muted, width=sl.p(3))
            col = t.muted
        sz = sl.fit(d, 46, bw - 16, True, 2)
        w = sl.tw(d, sl.font(sz, True), 2) / sl.s
        sl.text(x0 + bw / 2 - w / 2, y0 + bh / 2 - sz * 0.66, d, sz, col, True, 2)
    ny = y0 + bh + 44
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "řada dnů leze do kickeru"
