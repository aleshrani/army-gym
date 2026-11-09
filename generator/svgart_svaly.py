# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii NABÍRÁNÍ SVALŮ: ČTYŘI ČÍSLA OD ACSM.

Nové funkce. Staré soubory se nemění — odsouhlasené carousely na nich stojí.
Popisky se nefitují assertem, ale přes sl.fit() — text se sám zmenší.
Assert zůstává jen na to, co by lezlo do kickeru nebo mimo rámec.

Grafika vždy v rámci x 90, y 250, š 900, v 390.
Kombinace černo-zlatá: akcent gold #B08C45, sazba bone, tlumené #575E52.

  pct_zone    — skála 0–100 % z 1RM s vyznačeným pásmem a pilulkou
  set_blocks  — řada bloků (série na jeden cvik), první plochou, další obtahem
  rest_axis   — časová osa v minutách od konce série, pásmo začátku další série
  step_cols   — svislé sloupce, tři tréninky po sobě, třetí s přidanou zátěží
"""

FX, FY, FW, FH = 90, 250, 900, 390
KICKER_Y = 686


def _top(sl, s):
    sl.text(FX, FY, s, sl.fit(s, 24, FW, True, 10), sl.t.muted, True, 10)


def _ctext(sl, cx, y, s, size, col, maxw, track=2):
    size = sl.fit(s, size, maxw, True, track)
    sl.text(cx, y, s, size, col, True, track, align="c")
    return size


def pct_zone(sl, label_top, zone, ticks, pill_text, axis_label, note):
    t = sl.t
    _top(sl, label_top)
    x1, x2 = FX + 20, FX + FW - 20

    def X(v):
        return x1 + (x2 - x1) * v / 100.0

    a, b = zone
    ybar, bh = FY + 170, 60
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ybar), sl.p(x2), sl.p(ybar + bh)],
                           radius=sl.p(10), outline=t.muted, width=sl.p(2))
    sl.d.rounded_rectangle([sl.p(X(a)), sl.p(ybar), sl.p(X(b)), sl.p(ybar + bh)],
                           radius=sl.p(10), fill=t.accent)
    # pilulka nad pásmem
    ps = sl.fit(pill_text, 36, 400, True, 2)
    pw = sl.tw(pill_text, sl.font(ps, True), 2) / sl.s + 52
    ph = ps + 26
    cx = (X(a) + X(b)) / 2.0
    cx = min(max(cx, FX + pw / 2), FX + FW - pw / 2)
    py = ybar - 40 - ph
    sl.d.rounded_rectangle([sl.p(cx - pw / 2), sl.p(py), sl.p(cx + pw / 2), sl.p(py + ph)],
                           radius=sl.p(10), fill=t.accent)
    sl.text(cx, py + ph / 2 - ps * 0.62, pill_text, ps, t.bg, True, 2, align="c")
    zc = (X(a) + X(b)) / 2.0
    sl.d.line([(sl.p(zc), sl.p(py + ph)), (sl.p(zc), sl.p(ybar))], fill=t.accent,
              width=sl.p(3))
    assert py > FY + 34, "pilulka leze do popisku nad grafikou"
    # osa
    ybase = ybar + bh + 16
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d %%" % v
        w = sl.tw(lab, sl.font(26, True), 3) / sl.s
        col = t.accent if v in zone else t.muted
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 22, lab, 26, col, True, 3)
    sl.text(FX + FW, ybase + 64, axis_label, sl.fit(axis_label, 22, FW, True, 10),
            t.muted, True, 10, align="r")
    ny = ybase + 108
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "skála leze do kickeru: %d" % ny


def set_blocks(sl, label_top, labels, inner, inner_sub, n_solid, note):
    t = sl.t
    _top(sl, label_top)
    n = len(labels)
    gap = 30.0
    bw = (FW - gap * (n - 1)) / float(n)
    y0, bh = FY + 80, 200
    for i, lab in enumerate(labels):
        x = FX + i * (bw + gap)
        if i < n_solid:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y0), sl.p(x + bw), sl.p(y0 + bh)],
                                   radius=sl.p(10), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y0), sl.p(x + bw), sl.p(y0 + bh)],
                                   radius=sl.p(10), outline=t.accent, width=sl.p(3))
            col = t.accent
        cx = x + bw / 2
        _ctext(sl, cx, y0 + 24, lab, 28, col, bw - 30, 6)
        _ctext(sl, cx, y0 + 68, inner, 76, col, bw - 30, 1)
        _ctext(sl, cx, y0 + 156, inner_sub, 22, col, bw - 30, 8)
    ny = y0 + bh + 34
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "bloky lezou do kickeru"


def rest_axis(sl, label_top, total, zone, set_label, rest_label, zone_label,
              axis_label, note):
    t = sl.t
    _top(sl, label_top)
    sw = 150
    x0 = FX + sw + 24
    x1 = FX + FW - 20

    def X(v):
        return x0 + (x1 - x0) * v / float(total)

    y0, bh = FY + 110, 96
    # blok série vlevo
    sl.d.rounded_rectangle([sl.p(FX), sl.p(y0), sl.p(FX + sw), sl.p(y0 + bh)],
                           radius=sl.p(10), outline=t.type, width=sl.p(3))
    ss = sl.fit(set_label, 30, sw - 24, True, 4)
    sl.text(FX + sw / 2, y0 + bh / 2 - ss * 0.64, set_label, ss, t.type, True, 4, align="c")
    a, b = zone
    # odpočinek od nuly do konce pásma obtahem
    sl.d.rounded_rectangle([sl.p(X(0)), sl.p(y0), sl.p(X(b)), sl.p(y0 + bh)],
                           radius=sl.p(10), outline=t.accent, width=sl.p(3))
    rs = sl.fit(rest_label, 30, X(a) - X(0) - 30, True, 4)
    sl.text((X(0) + X(a)) / 2, y0 + bh / 2 - rs * 0.64, rest_label, rs, t.accent, True, 4,
            align="c")
    # pásmo začátku další série plochou
    sl.d.rounded_rectangle([sl.p(X(a)), sl.p(y0), sl.p(X(b)), sl.p(y0 + bh)],
                           radius=sl.p(10), fill=t.accent)
    zs = sl.fit(zone_label, 34, X(b) - X(a) - 30, True, 2)
    sl.text((X(a) + X(b)) / 2, y0 + bh / 2 - zs * 0.64, zone_label, zs, t.bg, True, 2,
            align="c")
    # osa
    ybase = y0 + bh + 40
    sl.d.line([(sl.p(X(0)), sl.p(ybase)), (sl.p(X(total)), sl.p(ybase))], fill=t.muted,
              width=sl.p(2))
    for v in range(0, total + 1):
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 3) / sl.s
        col = t.accent if v in zone else t.muted
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 22, lab, 26, col, True, 3)
    sl.text(FX + FW, ybase + 64, axis_label, sl.fit(axis_label, 22, FW, True, 10),
            t.muted, True, 10, align="r")
    ny = ybase + 108
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "osa leze do kickeru: %d" % ny


def step_cols(sl, label_top, cols, note=""):
    """cols = [(nadpis nad sloupcem, velké číslo, řádek 1, řádek 2, plný?, výška)]"""
    t = sl.t
    _top(sl, label_top)
    n = len(cols)
    gap = 60.0
    cw = (FW - gap * (n - 1)) / float(n)
    ybase = FY + 340
    for i, (head, big, l1, l2, filled, h) in enumerate(cols):
        x = FX + i * (cw + gap)
        top = ybase - h
        if filled:
            sl.d.rounded_rectangle([sl.p(x), sl.p(top), sl.p(x + cw), sl.p(ybase)],
                                   radius=sl.p(10), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle([sl.p(x), sl.p(top), sl.p(x + cw), sl.p(ybase)],
                                   radius=sl.p(10), outline=t.accent, width=sl.p(3))
            col = t.accent
        cx = x + cw / 2
        _ctext(sl, cx, top - 40, head, 26, t.type, cw, 8)
        bs = sl.fit(big, 72, cw - 30, True, 1)
        n_lines = (1 if l1 else 0) + (1 if l2 else 0)
        block = bs + (16 + 22 + (n_lines - 1) * 32 if n_lines else 0)
        yb = top + (h - block) / 2.0 - bs * 0.12
        sl.text(cx, yb, big, bs, col, True, 1, align="c")
        yy = yb + bs + 16
        if l1:
            _ctext(sl, cx, yy, l1, 22, col, cw - 30, 8)
        if l2:
            _ctext(sl, cx, yy + 32, l2, 22, col, cw - 30, 8)
        assert yb > top and yb + block <= ybase, "text přetéká sloupec %d" % i
        assert top - 40 > FY + 34, "nadpis sloupce leze do popisku nad grafikou"
    sl.d.line([(sl.p(FX), sl.p(ybase)), (sl.p(FX + FW), sl.p(ybase))], fill=t.muted,
              width=sl.p(2))
    if note:
        ny = ybase + 22
        sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
        assert ny + 30 < KICKER_Y, "sloupce lezou do kickeru"
