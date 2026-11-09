# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii WHO — POHYB DOSPĚLÝCH.

Nové funkce, staré (svgart_regen, svgart_freq) se nemění.
Grafika vždy v rámci x 90, y 250, š 900, v 390.
Kombinace černo-okrová: akcent okr, sazba bone, tlumené #575E52.
"""

FX, FY, FW, FH = 90, 250, 900, 390


def scale_range(sl, label_top, vmin, vmax, ticks, a, b, pill_text, band_label, axis_label):
    """Skála s vyznačeným rozsahem od A do B (např. 150 až 300 minut)."""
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
    # vyznačený rozsah
    sl.d.rounded_rectangle([sl.p(X(a)), sl.p(ymid - th / 2), sl.p(X(b)),
                            sl.p(ymid + th / 2)], radius=sl.p(th / 2), fill=t.accent)
    size = sl.fit(pill_text, 44, (X(b) - X(a)) - 44, True, 2)
    w = sl.tw(pill_text, sl.font(size, True), 2) / sl.s
    sl.text((X(a) + X(b)) / 2 - w / 2, ymid - size * 0.72, pill_text, size, t.bg, True, 2)
    sl.text(X(a), ymid - 84, band_label, 22, t.accent, True, 8)

    ybase = ymid + th / 2 + 56
    sl.d.line([(sl.p(x1), sl.p(ybase)), (sl.p(x2), sl.p(ybase))], fill=t.muted, width=sl.p(2))
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 4) / sl.s
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 22, lab, 26, t.muted, True, 4)
    sl.text(FX + FW, ybase + 62, axis_label, 22, t.muted, True, 10, align="r")


def week_blocks(sl, label_top, n, filled, block_label, note):
    """Řada dnů v týdnu — část plná, část jen obtahem. Dny se nečíslují jménem,
    doporučení neurčuje, které to mají být."""
    t = sl.t
    sl.text(FX, FY + 70, label_top, 24, t.muted, True, 10)
    gap = 16
    bw = (FW - gap * (n - 1)) / n
    bh = 118
    y0 = FY + 130
    for i in range(n):
        x0 = FX + i * (bw + gap)
        box = [sl.p(x0), sl.p(y0), sl.p(x0 + bw), sl.p(y0 + bh)]
        if i < filled:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(8), outline=t.muted, width=sl.p(3))
            col = t.muted
        wl = sl.tw(block_label, sl.font(22, True), 4) / sl.s
        sl.text(x0 + bw / 2 - wl / 2, y0 + 40, block_label, 22, col, True, 4)
        num = "%d" % (i + 1)
        wn = sl.tw(num, sl.font(30, True), 2) / sl.s
        sl.text(x0 + bw / 2 - wn / 2, y0 + 66, num, 30, col, True, 2)
    sl.text(FX, y0 + bh + 44, note, 26, t.accent, True, 10)


def label_plates(sl, label_top, items, note):
    """Dvě akcentní plochy vedle sebe, v každé jeden pojem (bez čísel a bez rovnítka)."""
    t = sl.t
    sl.text(FX, FY + 44, label_top, 24, t.muted, True, 10)
    y0, bh = FY + 110, 128
    gapw = 40
    pw = (FW - gapw) / 2
    for i, txt in enumerate(items):
        xa = FX + i * (pw + gapw)
        sl.d.rounded_rectangle([sl.p(xa), sl.p(y0), sl.p(xa + pw), sl.p(y0 + bh)],
                               radius=sl.p(10), fill=t.accent)
        size = sl.fit(txt, 46, pw - 44, True, 2)
        w = sl.tw(txt, sl.font(size, True), 2) / sl.s
        sl.text(xa + pw / 2 - w / 2, y0 + (bh - size) / 2 - 6, txt, size, t.bg, True, 2)
    sl.text(FX, y0 + bh + 46, note, 26, t.accent, True, 10)


def segments_sum(sl, label_top, segs, note):
    """Jeden pás poskládaný z bloků různé délky — všechny se počítají stejně."""
    t = sl.t
    sl.text(FX, FY + 70, label_top, 24, t.muted, True, 10)
    total = float(sum(segs))
    gap = 12
    y0, bh = FY + 132, 104
    avail = FW - gap * (len(segs) - 1)
    x = FX
    for v in segs:
        w = avail * v / total
        sl.d.rounded_rectangle([sl.p(x), sl.p(y0), sl.p(x + w), sl.p(y0 + bh)],
                               radius=sl.p(8), fill=t.accent)
        lab = "%d" % v
        size = sl.fit(lab, 34, w - 12, True, 1)
        wl = sl.tw(lab, sl.font(size, True), 1) / sl.s
        if wl <= w - 8:
            sl.text(x + w / 2 - wl / 2, y0 + bh / 2 - size * 0.62, lab, size, t.bg, True, 1)
        x += w + gap
    sl.text(FX, y0 + bh + 30, "MINUT V JEDNOTLIVÝCH BLOCÍCH", 22, t.muted, True, 10)
    sl.text(FX, y0 + bh + 76, note, 26, t.accent, True, 10)
