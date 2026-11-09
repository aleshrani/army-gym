# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii CARDIO (verze 2, zjednodušená pro začátečníky).

Nové funkce. Staré soubory se nemění. Popisky se fitují přes sl.fit().
Grafika vždy v rámci x 90, y 250, š 900, v 390.

  scale_blocks — řada jedenácti bloků 0–10, dvě pásma (plné / obtažené)
  talk_bubbles — dvě bubliny s ukázkou, jak zní řeč při středním a vysokém tempu
  week_strip   — jeden pás rozdělený na pět dílů po 30 minutách
"""

FX, FY, FW, FH = 90, 250, 900, 390
KICKER_Y = 686


def _top(sl, s):
    sl.text(FX, FY, s, sl.fit(s, 24, FW, True, 10), sl.t.muted, True, 10)


def _rr(sl, x0, y0, x1, y1, fill=None, outline=None, width=3, r=10):
    if fill is not None:
        sl.d.rounded_rectangle([sl.p(x0), sl.p(y0), sl.p(x1), sl.p(y1)],
                               radius=sl.p(r), fill=fill)
    else:
        sl.d.rounded_rectangle([sl.p(x0), sl.p(y0), sl.p(x1), sl.p(y1)],
                               radius=sl.p(r), outline=outline, width=sl.p(width))


def _ctext(sl, cx, y, s, size, col, maxw, track=2):
    size = sl.fit(s, size, maxw, True, track)
    sl.text(cx, y, s, size, col, True, track, align="c")
    return size


def scale_blocks(sl, label_top, z_fill, z_line, lab_fill, lab_line, ends):
    t = sl.t
    _top(sl, label_top)
    n, gap = 11, 10.0
    bw = (FW - gap * (n - 1)) / n
    y0, bh = FY + 150, 96

    def bx(i):
        return FX + i * (bw + gap)

    for i in range(n):
        x = bx(i)
        if z_fill[0] <= i <= z_fill[1]:
            _rr(sl, x, y0, x + bw, y0 + bh, fill=t.accent, r=8)
            col = t.bg
        elif z_line[0] <= i <= z_line[1]:
            _rr(sl, x, y0, x + bw, y0 + bh, outline=t.accent, width=4, r=8)
            col = t.accent
        else:
            _rr(sl, x, y0, x + bw, y0 + bh, outline=t.muted, width=2, r=8)
            col = t.muted
        s = str(i)
        sz = sl.fit(s, 44, bw - 12, True, 0)
        sl.text(x + bw / 2, y0 + bh / 2 - sz * 0.62, s, sz, col, True, 0, align="c")
    # pilulky nad pásmy
    for (a, b), txt, filled in ((z_fill, lab_fill, True), (z_line, lab_line, False)):
        cx = (bx(a) + bx(b) + bw) / 2.0
        ps = sl.fit(txt, 28, 300, True, 4)
        pw = sl.tw(txt, sl.font(ps, True), 4) / sl.s + 36
        ph = ps + 22
        cx = min(max(cx, FX + pw / 2), FX + FW - pw / 2)
        py = y0 - 30 - ph
        if filled:
            _rr(sl, cx - pw / 2, py, cx + pw / 2, py + ph, fill=t.accent)
            col = t.bg
        else:
            _rr(sl, cx - pw / 2, py, cx + pw / 2, py + ph, outline=t.accent, width=3)
            col = t.accent
        sl.text(cx, py + ph / 2 - ps * 0.62, txt, ps, col, True, 4, align="c")
        assert py > FY + 34, "pilulka leze do popisku nad grafikou"
    # konce stupnice
    ly = y0 + bh + 22
    l, r = ends
    sl.text(FX, ly, l, sl.fit(l, 24, FW / 2 - 20, True, 8), t.muted, True, 8)
    sl.text(FX + FW, ly, r, sl.fit(r, 24, FW / 2 - 20, True, 8), t.muted, True, 8, align="r")
    assert ly + 30 < KICKER_Y, "stupnice leze do kickeru"


def _bubble(sl, x0, y0, x1, y1, filled, tail_x):
    t = sl.t
    if filled:
        _rr(sl, x0, y0, x1, y1, fill=t.accent, r=22)
        sl.d.polygon([(sl.p(tail_x), sl.p(y1 - 2)), (sl.p(tail_x + 40), sl.p(y1 - 2)),
                      (sl.p(tail_x + 4), sl.p(y1 + 34))], fill=t.accent)
    else:
        _rr(sl, x0, y0, x1, y1, outline=t.accent, width=4, r=22)
        sl.d.polygon([(sl.p(tail_x), sl.p(y1 - 2)), (sl.p(tail_x + 40), sl.p(y1 - 2)),
                      (sl.p(tail_x + 4), sl.p(y1 + 34))], fill=t.accent)


def talk_bubbles(sl, label_top, b1_head, b1_lines, b2_head, b2_text):
    t = sl.t
    _top(sl, label_top)
    # bublina 1 — střední tempo, plná, široká
    x0, y0, x1 = FX, FY + 64, FX + 600
    lh = 44
    y1 = y0 + 36 + len(b1_lines) * lh + 18
    _bubble(sl, x0, y0, x1, y1, True, x0 + 60)
    hs = sl.fit(b1_head, 22, x1 - x0 - 60, True, 8)
    sl.text(x0 + 30, y0 + 18, b1_head, hs, t.bg, True, 8)
    for i, ln in enumerate(b1_lines):
        s = sl.fit(ln, 34, x1 - x0 - 60, True, 1)
        sl.text(x0 + 30, y0 + 52 + i * lh, ln, s, t.bg, True, 1)
    # bublina 2 — vysoké tempo, obtažená, úzká, vpravo níž
    bx0, bx1 = FX + 560, FX + FW
    by0 = y1 + 50
    by1 = by0 + 112
    _bubble(sl, bx0, by0, bx1, by1, False, bx1 - 120)
    hs2 = sl.fit(b2_head, 22, bx1 - bx0 - 60, True, 8)
    sl.text(bx0 + 30, by0 + 18, b2_head, hs2, t.accent, True, 8)
    s2 = sl.fit(b2_text, 34, bx1 - bx0 - 60, True, 1)
    sl.text(bx0 + 30, by0 + 54, b2_text, s2, t.accent, True, 1)
    assert by1 + 34 < KICKER_Y - 20, "bubliny lezou do kickeru: %d" % by1


def week_strip(sl, label_top, n, part_lab, total_lab, note):
    t = sl.t
    _top(sl, label_top)
    gap = 10.0
    tw = FW - 0
    pw = (tw - gap * (n - 1)) / n
    y0, bh = FY + 110, 120
    for i in range(n):
        x = FX + i * (pw + gap)
        _rr(sl, x, y0, x + pw, y0 + bh, fill=t.accent, r=8)
        _ctext(sl, x + pw / 2, y0 + bh / 2 - 22, part_lab, 36, t.bg, pw - 24, 1)
    # závorka a součet
    yb = y0 + bh + 26
    sl.d.line([(sl.p(FX), sl.p(yb)), (sl.p(FX + FW), sl.p(yb))], fill=t.accent,
              width=sl.p(3))
    for x in (FX, FX + FW):
        sl.d.line([(sl.p(x), sl.p(yb - 14)), (sl.p(x), sl.p(yb))], fill=t.accent,
                  width=sl.p(3))
    cx = FX + FW / 2
    ps = sl.fit(total_lab, 34, 500, True, 4)
    pwid = sl.tw(total_lab, sl.font(ps, True), 4) / sl.s + 40
    ph = ps + 24
    py = yb + 22
    _rr(sl, cx - pwid / 2, py, cx + pwid / 2, py + ph, outline=t.accent, width=3)
    sl.text(cx, py + ph / 2 - ps * 0.62, total_lab, ps, t.accent, True, 4, align="c")
    sl.d.line([(sl.p(cx), sl.p(yb)), (sl.p(cx), sl.p(py))], fill=t.accent, width=sl.p(3))
    ny = py + ph + 30
    if note:
        sl.text(FX, ny, note, sl.fit(note, 24, FW, True, 10), t.muted, True, 10)
    assert ny + 30 < KICKER_Y, "pás leze do kickeru: %d" % ny
