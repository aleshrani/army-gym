# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii REGENERACE (nové funkce, staré se nemění).

Grafika vždy v rámci x 90, y 250, š 900, v 390.
Monochromatická kombinace: akcent = sazba (bone), tlumené labely (152,158,142).
"""

FX, FY, FW, FH = 90, 250, 900, 390


def scale_zone(sl, label_top, vmin, vmax, ticks, zone_from, pill_text, zone_label, axis_label):
    """Skála s vyznačenou zónou od hodnoty výš (např. 7 hodin a víc)."""
    t = sl.t
    sl.text(FX, FY + 26, label_top, 24, t.muted, True, 10)
    x1, x2 = FX + 10, FX + FW - 10
    ymid = FY + 176
    th = 62

    def X(v):
        return x1 + (x2 - x1) * (v - vmin) / float(vmax - vmin)

    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - th / 2), sl.p(x2), sl.p(ymid + th / 2)],
                           radius=sl.p(th / 2), fill=t.camo[0])
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - th / 2), sl.p(x2), sl.p(ymid + th / 2)],
                           radius=sl.p(th / 2), outline=t.muted, width=sl.p(2))
    # zóna
    sl.d.rounded_rectangle([sl.p(X(zone_from)), sl.p(ymid - th / 2), sl.p(x2),
                            sl.p(ymid + th / 2)], radius=sl.p(th / 2), fill=t.accent)
    wz = sl.tw(pill_text, sl.font(44, True), 2) / sl.s
    sl.text(X(zone_from) + 34, ymid - 33, pill_text, 44, t.bg, True, 2)
    sl.text(X(zone_from) + 34, ymid - 84, zone_label, 22, t.accent, True, 8)

    ybase = ymid + th / 2 + 56
    sl.d.line([(sl.p(x1), sl.p(ybase)), (sl.p(x2), sl.p(ybase))], fill=t.muted, width=sl.p(2))
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 4) / sl.s
        sl.text(X(v) - w / 2, ybase + 22, lab, 26, t.muted, True, 4)
    sl.text(FX + FW, ybase + 62, axis_label, 22, t.muted, True, 10, align="r")


def vbars(sl, label_top, rows, vmax, axis_label):
    """Svislé sloupce — (popisek pod osou, hodnota, text nad sloupcem)."""
    t = sl.t
    sl.text(FX, FY + 8, label_top, 24, t.muted, True, 10)
    ytop, ybase = FY + 96, FY + 306
    n = len(rows)
    gap = 44
    bw = (FW - gap * (n - 1)) / n
    for i, (lab, val, vtext) in enumerate(rows):
        x0 = FX + i * (bw + gap)
        h = (ybase - ytop) * val / float(vmax)
        sl.d.rounded_rectangle([sl.p(x0), sl.p(ybase - h), sl.p(x0 + bw), sl.p(ybase)],
                               radius=sl.p(8), fill=t.accent)
        w = sl.tw(vtext, sl.font(40, True), 2) / sl.s
        sl.text(x0 + bw / 2 - w / 2, ybase - h - 56, vtext, 40, t.accent, True, 2)
        wl = sl.tw(lab, sl.font(26, True), 6) / sl.s
        sl.text(x0 + bw / 2 - wl / 2, ybase + 22, lab, 26, t.muted, True, 6)
    sl.d.line([(sl.p(FX), sl.p(ybase)), (sl.p(FX + FW), sl.p(ybase))],
              fill=t.muted, width=sl.p(2))
    sl.text(FX + FW, ybase + 68, axis_label, 22, t.muted, True, 10, align="r")


def timeline(sl, label_top, points, note):
    """Časová osa se značkami — points = [(popisek, podpis)]."""
    t = sl.t
    sl.text(FX, FY + 40, label_top, 24, t.muted, True, 10)
    y = FY + 210
    x1, x2 = FX + 40, FX + FW - 40
    sl.d.line([(sl.p(x1), sl.p(y)), (sl.p(x2), sl.p(y))], fill=t.muted, width=sl.p(2))
    n = len(points)
    for i, (lab, sub) in enumerate(points):
        x = x1 + (x2 - x1) * i / float(n - 1)
        r = sl.p(17)
        sl.d.ellipse([sl.p(x) - r, sl.p(y) - r, sl.p(x) + r, sl.p(y) + r], fill=t.accent)
        w = sl.tw(lab, sl.font(40, True), 2) / sl.s
        sl.text(x - w / 2, y - 92, lab, 40, t.accent, True, 2)
        ws = sl.tw(sub, sl.font(24, True), 6) / sl.s
        sl.text(min(max(x - ws / 2, FX), FX + FW - ws), y + 40, sub, 24, t.muted, True, 6)
    sl.text(FX, y + 96, note, 26, t.accent, True, 10)


def block_row(sl, label_top, n, filled, block_label, note):
    """Řada bloků, část plná a část jen obtahem (např. 4 až 6 cyklů spánku)."""
    t = sl.t
    sl.text(FX, FY + 76, label_top, 24, t.muted, True, 10)
    gap = 14
    bw = (FW - gap * (n - 1)) / n
    bh = 112
    y0 = FY + 136
    for i in range(n):
        x0 = FX + i * (bw + gap)
        box = [sl.p(x0), sl.p(y0), sl.p(x0 + bw), sl.p(y0 + bh)]
        if i < filled:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(8), outline=t.muted, width=sl.p(3))
            col = t.muted
        lab = "%d" % (i + 1)
        w = sl.tw(lab, sl.font(34, True), 2) / sl.s
        sl.text(x0 + bw / 2 - w / 2, y0 + 20, lab, 34, col, True, 2)
        wl = sl.tw(block_label, sl.font(20, True), 4) / sl.s
        sl.text(x0 + bw / 2 - wl / 2, y0 + 68, block_label, 20, col, True, 4)
    sl.text(FX, y0 + bh + 42, note, 26, t.accent, True, 10)


def stacked_bar(sl, label_top, segs, highlight, note):
    """Jeden pás rozdělený na části — segs = [(název, podíl)], highlight = index plné části."""
    t = sl.t
    sl.text(FX, FY + 56, label_top, 24, t.muted, True, 10)
    total = float(sum(s[1] for s in segs))
    y0, bh = FY + 120, 118
    x = FX
    for i, (name, val) in enumerate(segs):
        w = FW * val / total
        box = [sl.p(x), sl.p(y0), sl.p(x + w), sl.p(y0 + bh)]
        if i == highlight:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(8), outline=t.muted, width=sl.p(3))
            col = t.muted
        size = sl.fit(name, 26, w - 16, True, 2)
        wl = sl.tw(name, sl.font(size, True), 2) / sl.s
        sl.text(x + w / 2 - wl / 2, y0 + bh / 2 - size * 0.6, name, size, col, True, 2)
        x += w
    sl.text(FX, y0 + bh + 46, note, 26, t.accent, True, 10)


def pair_plates(sl, label_top, items, note):
    """Dvě plochy vedle sebe s vlastním popiskem nad každou (bez rovnítka)."""
    t = sl.t
    sl.text(FX, FY + 20, label_top, 24, t.muted, True, 10)
    y0, bh = FY + 148, 104
    gapw = 40
    pw = (FW - gapw) / 2
    for i, (lab, val) in enumerate(items):
        xa = FX + i * (pw + gapw)
        sl.text(xa, y0 - 40, lab, 22, t.muted, True, 8)
        sl.d.rounded_rectangle([sl.p(xa), sl.p(y0), sl.p(xa + pw), sl.p(y0 + bh)],
                               radius=sl.p(10), fill=t.accent)
        size = sl.fit(val, 52, pw - 40, True, 2)
        w = sl.tw(val, sl.font(size, True), 2) / sl.s
        sl.text(xa + pw / 2 - w / 2, y0 + (bh - size) / 2 - 4, val, size, t.bg, True, 2)
    sl.text(FX, y0 + bh + 50, note, 26, t.accent, True, 10)


def equal_pair(sl, label_top, left, right, note):
    """Dvě stejně dlouhé plochy proti sobě — poměr 1 : 1."""
    t = sl.t
    sl.text(FX, FY + 20, label_top, 24, t.muted, True, 10)
    y0, bh = FY + 92, 92
    mid = FX + FW / 2
    gapw = 74
    for i, txt in enumerate([left, right]):
        if i == 0:
            xa, xb = FX, mid - gapw / 2
        else:
            xa, xb = mid + gapw / 2, FX + FW
        sl.d.rounded_rectangle([sl.p(xa), sl.p(y0), sl.p(xb), sl.p(y0 + bh)],
                               radius=sl.p(10), fill=t.accent)
        w = sl.tw(txt, sl.font(52, True), 2) / sl.s
        sl.text((xa + xb) / 2 - w / 2, y0 + 16, txt, 52, t.bg, True, 2)
    we = sl.tw("=", sl.font(60, True), 0) / sl.s
    sl.text(mid - we / 2, y0 + 10, "=", 60, t.accent, True, 0)
    sl.text(FX, y0 + bh + 56, note, 26, t.accent, True, 10)
