# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii FREKVENCE (nové funkce, staré se nemění).

Grafika vždy v rámci x 90, y 250, š 900, v 390.
"""
import math

FX, FY, FW, FH = 90, 250, 900, 390


def _dash_h(sl, x1, x2, y, col, dash=14, gap=10, w=2):
    x = x1
    while x < x2:
        sl.d.line([(sl.p(x), sl.p(y)), (sl.p(min(x + dash, x2)), sl.p(y))],
                  fill=col, width=sl.p(w))
        x += dash + gap


def _dash_v(sl, x, y1, y2, col, dash=12, gap=9, w=2):
    y = y1
    while y < y2:
        sl.d.line([(sl.p(x), sl.p(y)), (sl.p(x), sl.p(min(y + dash, y2)))],
                  fill=col, width=sl.p(w))
        y += dash + gap


def _grid(sl, ys, x1=FX, x2=FX + FW):
    for y in ys:
        sl.d.line([(sl.p(x1), sl.p(y)), (sl.p(x2), sl.p(y))],
                  fill=sl.t.muted, width=max(1, sl.p(1)))


def week_blocks(sl, labels, active, label_top, note):
    """Řada bloků = dny v týdnu. Aktivní dny akcentem, ostatní obtahem."""
    t = sl.t
    sl.text(FX, FY + 96, label_top, 24, t.muted, True, 10)
    n = len(labels)
    gap = 12
    bw = (FW - gap * (n - 1)) / n
    bh = 104
    y0 = FY + 156
    r = sl.p(8)
    for i, lab in enumerate(labels):
        x0 = FX + i * (bw + gap)
        box = [sl.p(x0), sl.p(y0), sl.p(x0 + bw), sl.p(y0 + bh)]
        if i in active:
            sl.d.rounded_rectangle(box, radius=r, fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle(box, radius=r, outline=t.muted, width=sl.p(2))
            col = t.muted
        f = sl.font(40, True)
        w = sl.tw(lab, f, 4)
        sl.text(x0 + bw / 2 - w / sl.s / 2 + 2, y0 + bh / 2 - 30, lab, 40, col, True, 4)
    sl.text(FX, y0 + bh + 34, note, 24, t.accent, True, 10)


def saturation(sl, x_ticks, x_max, mark_x, mark_label, plateau_label, axis_label):
    """Saturační křivka s prahovou značkou."""
    t = sl.t
    px1, px2 = FX + 46, FX + FW - 10
    py1, py2 = FY + 92, FY + 302          # top plató, baseline
    _grid(sl, [(py1 + py2) / 2, py2 + 0.0])

    def X(v):
        return px1 + (px2 - px1) * v / x_max

    def Y(v):
        return py2 - (py2 - py1) * v

    # osa Y
    sl.d.line([(sl.p(px1), sl.p(py1 - 30)), (sl.p(px1), sl.p(py2))],
              fill=t.muted, width=sl.p(2))
    # plató
    _dash_h(sl, px1, px2, py1, t.muted)
    sl.text(px1 + 16, py1 - 44, plateau_label, 24, t.type, True, 10)

    # křivka y = 1 - exp(-x/k)
    k = 4.2
    pts = []
    for i in range(0, 241):
        v = x_max * i / 240.0
        pts.append((sl.p(X(v)), sl.p(Y(1 - math.exp(-v / k)))))
    sl.d.line(pts, fill=t.accent, width=sl.p(6), joint="curve")

    # značka
    vy = 1 - math.exp(-mark_x / k)
    _dash_v(sl, X(mark_x), Y(vy), py2, t.accent)
    rr = sl.p(13)
    cx, cy = sl.p(X(mark_x)), sl.p(Y(vy))
    sl.d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=t.accent)
    wl = sl.tw(mark_label, sl.font(26, True), 8) / sl.s
    sl.text(X(mark_x) - wl / 2, Y(vy) - 62, mark_label, 26, t.type, True, 8)

    # ticks
    for v, lab in x_ticks:
        sl.d.line([(sl.p(X(v)), sl.p(py2)), (sl.p(X(v)), sl.p(py2 + 10))],
                  fill=t.muted, width=sl.p(2))
        f = sl.font(26, True)
        w = sl.tw(lab, f, 4) / sl.s
        sl.text(X(v) - w / 2, py2 + 20, lab, 26, t.muted, True, 4)
    sl.text(FX + FW, py2 + 58, axis_label, 22, t.muted, True, 10, align="r")


def scale_pill(sl, label_top, ticks, pill_at, pill_text, second_at, second_label, axis_label):
    """Skála 0–100 s pilulkou na doporučené hodnotě a druhou tlumenou značkou."""
    t = sl.t
    sl.text(FX, FY + 20, label_top, 24, t.muted, True, 10)
    x1, x2 = FX + 10, FX + FW - 10
    ymid = FY + 190
    track_h = 60

    def X(v):
        return x1 + (x2 - x1) * v / 100.0

    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - track_h / 2), sl.p(x2), sl.p(ymid + track_h / 2)],
                           radius=sl.p(track_h / 2), fill=(t.camo[-1]))
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - track_h / 2), sl.p(x2), sl.p(ymid + track_h / 2)],
                           radius=sl.p(track_h / 2), outline=t.muted, width=sl.p(2))

    # druhá, tlumená značka
    sl.d.rounded_rectangle([sl.p(X(second_at) - 44), sl.p(ymid - 32), sl.p(X(second_at) + 44),
                            sl.p(ymid + 32)], radius=sl.p(32), outline=t.muted, width=sl.p(3))
    f = sl.font(34, True)
    w = sl.tw("%d %%" % second_at, f, 2) / sl.s
    sl.text(X(second_at) - w / 2, ymid - 25, "%d %%" % second_at, 34, t.muted, True, 2)
    f2 = sl.font(22, True)
    w2 = sl.tw(second_label, f2, 8) / sl.s
    sl.text(min(X(second_at) - w2 / 2, FX + FW - w2), ymid + 52, second_label, 22, t.muted, True, 8)

    # hlavní pilulka
    pw = 92
    sl.d.rounded_rectangle([sl.p(X(pill_at) - pw), sl.p(ymid - 38), sl.p(X(pill_at) + pw),
                            sl.p(ymid + 38)], radius=sl.p(38), fill=t.accent)
    f = sl.font(44, True)
    w = sl.tw(pill_text, f, 2) / sl.s
    sl.text(X(pill_at) - w / 2, ymid - 33, pill_text, 44, t.bg, True, 2)
    wl = sl.tw("ZAČÁTEČNÍK", sl.font(22, True), 8) / sl.s
    sl.text(X(pill_at) - wl / 2, ymid - 96, "ZAČÁTEČNÍK", 22, t.accent, True, 8)

    # osa
    ybase = ymid + track_h / 2 + 90
    sl.d.line([(sl.p(x1), sl.p(ybase)), (sl.p(x2), sl.p(ybase))], fill=t.muted, width=sl.p(2))
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 4) / sl.s
        sl.text(X(v) - w / 2, ybase + 22, lab, 26, t.muted, True, 4)
    sl.text(FX + FW, ybase + 62, axis_label, 22, t.muted, True, 10, align="r")


def hbars(sl, label_top, rows, vmax, note):
    """Vodorovné bary: (popisek, hodnota, text hodnoty, akcent?)."""
    t = sl.t
    if label_top:
        sl.text(FX, FY + 8, label_top, 24, t.muted, True, 10)
    x1 = FX + 6
    x2 = FX + FW - 6
    bh = 76
    y0 = FY + 56
    step = 150
    for i, (lab, val, vtext, acc) in enumerate(rows):
        y = y0 + i * step
        wpx = (x2 - x1) * val / float(vmax)
        col = t.accent if acc else t.camo[-1]
        sl.text(x1, y - 36, lab, 24, t.muted, True, 8)
        sl.d.rounded_rectangle([sl.p(x1), sl.p(y), sl.p(x1 + wpx), sl.p(y + bh)],
                               radius=sl.p(8), fill=col)
        if not acc:
            sl.d.rounded_rectangle([sl.p(x1), sl.p(y), sl.p(x1 + wpx), sl.p(y + bh)],
                                   radius=sl.p(8), outline=t.muted, width=sl.p(2))
        vw = sl.tw(vtext, sl.font(42, True), 2) / sl.s
        if wpx > vw + 60:
            sl.text(x1 + 26, y + bh / 2 - 28, vtext, 42, t.bg if acc else t.type, True, 2)
        else:
            sl.text(x1 + wpx + 26, y + bh / 2 - 28, vtext, 42, t.accent if acc else t.type,
                    True, 2)
    sl.text(FX, y0 + step + bh + 54, note, 26, t.accent, True, 10)
