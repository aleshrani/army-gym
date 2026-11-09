# -*- coding: utf-8 -*-
"""Grafiky pro sérii ROZCVIČNÉ SÉRIE (nové funkce). Rámec x 90, y 250, š 900, v 390.
  ladder    — schody: tři sloupce rozcvičných sérií a plný sloupec pracovní váhy
  sets_row  — série za sebou s pauzami mezi nimi
"""
FX, FY, FW, FH = 90, 250, 900, 390
KICKER_Y = 686


def _label(sl, text):
    sl.text(FX, FY + 20, text, sl.fit(text, 24, FW, True, 10), sl.t.muted, True, 10)


def ladder(sl, label, heights, names, vals, note):
    t = sl.t
    _label(sl, label)
    n = len(heights)
    gap = 18
    bw = (FW - gap * (n - 1)) / float(n)
    base = FY + 285
    maxh = 200
    for i, h in enumerate(heights):
        x0 = FX + i * (bw + gap)
        hh = maxh * h
        last = i == n - 1
        box = [sl.p(x0), sl.p(base - hh), sl.p(x0 + bw), sl.p(base)]
        if last:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.accent)
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(8), outline=t.muted, width=sl.p(3))
        vs = sl.fit(vals[i], 34, bw - 20, True, 1)
        w = sl.tw(vals[i], sl.font(vs, True), 1) / sl.s
        col = t.bg if last else t.type
        sl.text(x0 + bw / 2 - w / 2, base - hh / 2 - vs * 0.64, vals[i], vs, col, True, 1)
        ns = sl.fit(names[i], 22, bw, True, 4)
        w = sl.tw(names[i], sl.font(ns, True), 4) / sl.s
        sl.text(x0 + bw / 2 - w / 2, base + 16, names[i], ns, t.accent if last else t.muted, True, 4)
    ny = base + 16 + 30 + 40
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "schody leze do kickeru: %d" % ny


def sets_row(sl, label, names, pause, note):
    t = sl.t
    _label(sl, label)
    n = len(names)
    pw = 112
    bw = (FW - pw * (n - 1)) / float(n)
    y0, bh = FY + 110, 150
    for i, nm in enumerate(names):
        x0 = FX + i * (bw + pw)
        last = i == n - 1
        box = [sl.p(x0), sl.p(y0), sl.p(x0 + bw), sl.p(y0 + bh)]
        if last:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.accent)
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(8), outline=t.muted, width=sl.p(3))
        lines = nm.split(" ")
        s = min(sl.fit(l, 32, bw - 12, True, 1) for l in lines)
        for k, l in enumerate(lines):
            w = sl.tw(l, sl.font(s, True), 1) / sl.s
            sl.text(x0 + bw / 2 - w / 2, y0 + bh / 2 - s * 0.64 + (k - (len(lines) - 1) / 2.0) * (s * 1.25),
                    l, s, t.bg if last else t.type, True, 1)
        if i < n - 1:
            cx = x0 + bw + pw / 2
            sl.d.line([(sl.p(x0 + bw + 14), sl.p(y0 + bh / 2)), (sl.p(x0 + bw + pw - 14), sl.p(y0 + bh / 2))],
                      fill=t.accent, width=sl.p(4))
            ps = sl.fit(pause, 22, pw - 8, True, 1)
            w = sl.tw(pause, sl.font(ps, True), 1) / sl.s
            sl.text(cx - w / 2, y0 + bh / 2 + 16, pause, ps, t.accent, True, 1)
    ny = y0 + bh + 50
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "řada leze do kickeru: %d" % ny
