# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii CARDIO: ČTYŘI ČÍSLA OD ACSM.

Nové funkce. Staré soubory se nemění — odsouhlasené carousely na nich stojí.
Popisky se nefitují assertem, ale přes sl.fit() — text se sám zmenší.
Assert zůstává jen na to, co by lezlo do kickeru nebo mimo rámec.

Grafika vždy v rámci x 90, y 250, š 900, v 390.

  cover_bars  — pět svislých pruhů rostoucí výšky (intenzita), jeden plný
  zone_scale  — skála 0–100 % tepové rezervy se dvěma pásmy (plné / obtažené)
  hr_strip    — jeden pás rozdělený na části: klidová tepovka + rezerva, vyznačené pásmo
  rpe_table   — tabulka stupňů Borgovy škály se zvýrazněným řádkem
  dur_bars    — vodorovné bary na ose 0–60 minut
"""

FX, FY, FW, FH = 90, 250, 900, 390
KICKER_Y = 686


def _top(sl, s):
    sl.text(FX, FY, s, sl.fit(s, 24, FW, True, 10), sl.t.muted, True, 10)


def _ctext(sl, cx, y, s, size, col, maxw, track=2):
    size = sl.fit(s, size, maxw, True, track)
    sl.text(cx, y, s, size, col, True, track, align="c")
    return size


def _rr(sl, x0, y0, x1, y1, fill=None, outline=None, width=3, r=10):
    if fill is not None:
        sl.d.rounded_rectangle([sl.p(x0), sl.p(y0), sl.p(x1), sl.p(y1)],
                               radius=sl.p(r), fill=fill)
    else:
        sl.d.rounded_rectangle([sl.p(x0), sl.p(y0), sl.p(x1), sl.p(y1)],
                               radius=sl.p(r), outline=outline, width=sl.p(width))


def cover_bars(sl, y_base=560, filled=2):
    t = sl.t
    n, gap = 5, 22
    bw = 58
    x0 = FX
    for i in range(n):
        h = 40 + i * 34
        x = x0 + i * (bw + gap)
        if i == filled:
            _rr(sl, x, y_base - h, x + bw, y_base, fill=t.accent, r=8)
        else:
            _rr(sl, x, y_base - h, x + bw, y_base, outline=t.accent, width=3, r=8)


def zone_scale(sl, label_top, z1, z2, ticks, pill1, pill2, axis_label, note):
    t = sl.t
    _top(sl, label_top)
    x1, x2 = FX + 20, FX + FW - 20

    def X(v):
        return x1 + (x2 - x1) * v / 100.0

    ybar, bh = FY + 170, 60
    _rr(sl, x1, ybar, x2, ybar + bh, outline=t.muted, width=2)
    _rr(sl, X(z2[0]), ybar, X(z2[1]), ybar + bh, outline=t.accent, width=4)
    _rr(sl, X(z1[0]), ybar, X(z1[1]), ybar + bh, fill=t.accent)
    # pilulky nad pásmy
    for (a, b), txt, filled in ((z1, pill1, True), (z2, pill2, False)):
        maxw = X(b) - X(a) + (40 if filled else 0)
        ps = sl.fit(txt, 30, max(maxw - 30, 60), True, 2)
        pw = sl.tw(txt, sl.font(ps, True), 2) / sl.s + 36
        ph = ps + 22
        cx = (X(a) + X(b)) / 2.0
        cx = min(max(cx, FX + pw / 2), FX + FW - pw / 2)
        py = ybar - 34 - ph
        if filled:
            _rr(sl, cx - pw / 2, py, cx + pw / 2, py + ph, fill=t.accent)
            col = t.bg
        else:
            _rr(sl, cx - pw / 2, py, cx + pw / 2, py + ph, outline=t.accent, width=3)
            col = t.accent
        sl.text(cx, py + ph / 2 - ps * 0.62, txt, ps, col, True, 2, align="c")
        sl.d.line([(sl.p(cx), sl.p(py + ph)), (sl.p(cx), sl.p(ybar))], fill=t.accent,
                  width=sl.p(3))
        assert py > FY + 34, "pilulka leze do popisku nad grafikou"
    ybase = ybar + bh + 16
    hi = set(z1) | set(z2)
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d %%" % v
        w = sl.tw(lab, sl.font(26, True), 3) / sl.s
        col = t.accent if v in hi else t.muted
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 22, lab, 26, col, True, 3)
    if axis_label:
        sl.text(FX + FW, ybase + 64, axis_label, sl.fit(axis_label, 22, FW, True, 10),
                t.muted, True, 10, align="r")
    ny = ybase + (108 if axis_label else 80)
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "skála leze do kickeru: %d" % ny


def hr_strip(sl, label_top, rest, hrmax, zone, lab_rest, lab_res, pill, note):
    t = sl.t
    _top(sl, label_top)
    x1, x2 = FX, FX + FW

    def X(v):
        return x1 + (x2 - x1) * v / float(hrmax)

    y0, bh = FY + 150, 100
    # klidová část
    _rr(sl, X(0), y0, X(rest) - 6, y0 + bh, outline=t.muted, width=3)
    s = sl.fit(lab_rest, 26, X(rest) - X(0) - 30, True, 6)
    sl.text((X(0) + X(rest) - 6) / 2, y0 + bh / 2 - s * 0.64, lab_rest, s, t.muted, True, 6,
            align="c")
    # rezerva
    _rr(sl, X(rest) + 6, y0, X(hrmax), y0 + bh, outline=t.accent, width=3)
    a, b = zone
    _rr(sl, X(a), y0, X(b), y0 + bh, fill=t.accent, r=6)
    # popisek rezervy vpravo od pásma
    rs = sl.fit(lab_res, 26, X(hrmax) - X(b) - 30, True, 6)
    sl.text((X(b) + X(hrmax)) / 2, y0 + bh / 2 - rs * 0.64, lab_res, rs, t.accent, True, 6,
            align="c")
    # pilulka nad pásmem
    ps = sl.fit(pill, 30, 360, True, 2)
    pw = sl.tw(pill, sl.font(ps, True), 2) / sl.s + 36
    ph = ps + 22
    cx = (X(a) + X(b)) / 2.0
    py = y0 - 34 - ph
    _rr(sl, cx - pw / 2, py, cx + pw / 2, py + ph, fill=t.accent)
    sl.text(cx, py + ph / 2 - ps * 0.62, pill, ps, t.bg, True, 2, align="c")
    sl.d.line([(sl.p(cx), sl.p(py + ph)), (sl.p(cx), sl.p(y0))], fill=t.accent,
              width=sl.p(3))
    assert py > FY + 34, "pilulka leze do popisku nad grafikou"
    # osa s tepy
    ybase = y0 + bh + 16
    for v in (0, rest, a, b, hrmax):
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 3) / sl.s
        col = t.accent if v in zone else t.muted
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 22, lab, 26, col, True, 3)
    sl.text(FX + FW, ybase + 64, "TEPY ZA MINUTU", 22, t.muted, True, 10, align="r")
    ny = ybase + 108
    sl.text(FX, ny, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert ny + 30 < KICKER_Y, "pás leze do kickeru: %d" % ny


def rpe_table(sl, label_top, rows, hi_idx):
    """rows = [(hodnota, název)]"""
    t = sl.t
    _top(sl, label_top)
    y0 = FY + 52
    rh, gap = 58, 8
    vw = 260
    for i, (val, name) in enumerate(rows):
        y = y0 + i * (rh + gap)
        if i == hi_idx:
            _rr(sl, FX, y, FX + FW, y + rh, fill=t.accent, r=8)
            col = t.bg
        else:
            _rr(sl, FX, y, FX + FW, y + rh, outline=t.muted, width=2, r=8)
            col = t.type
        vs = sl.fit(val, 32, vw - 40, True, 2)
        sl.text(FX + 30, y + rh / 2 - vs * 0.6, val, vs, col if i == hi_idx else t.accent,
                True, 2)
        ns = sl.fit(name, 28, FW - vw - 40, True, 8)
        sl.text(FX + vw, y + rh / 2 - ns * 0.6, name, ns, col, True, 8)
    yend = y0 + len(rows) * (rh + gap)
    assert yend < FY + FH + 20, "tabulka přetéká rámec: %d" % yend
    assert yend + 20 < KICKER_Y, "tabulka leze do kickeru"


def dur_bars(sl, label_top, rows, vmax, ticks, axis_label):
    """rows = [(název, od, do, plný?)]"""
    t = sl.t
    _top(sl, label_top)
    lw = 180
    x0, x1 = FX + lw, FX + FW - 10

    def X(v):
        return x0 + (x1 - x0) * v / float(vmax)

    y = FY + 80
    bh, gap = 84, 44
    for name, a, b, filled in rows:
        ns = sl.fit(name, 30, lw - 24, True, 6)
        sl.text(FX, y + bh / 2 - ns * 0.62, name, ns, t.type, True, 6)
        _rr(sl, X(0), y, X(vmax), y + bh, outline=t.muted, width=2)
        lab = "%d–%d MIN" % (a, b)
        if filled:
            _rr(sl, X(a), y, X(b), y + bh, fill=t.accent)
            col = t.bg
        else:
            _rr(sl, X(a), y, X(b), y + bh, outline=t.accent, width=4)
            col = t.accent
        ls = sl.fit(lab, 34, X(b) - X(a) - 30, True, 2)
        sl.text((X(a) + X(b)) / 2, y + bh / 2 - ls * 0.64, lab, ls, col, True, 2, align="c")
        y += bh + gap
    ybase = y - gap + 18
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 3) / sl.s
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 22, lab, 26, t.muted, True, 3)
    ay = ybase + 64
    sl.text(FX + FW, ay, axis_label, sl.fit(axis_label, 22, FW, True, 10), t.muted, True, 10,
            align="r")
    assert ay + 30 < KICKER_Y, "bary lezou do kickeru: %d" % ay
