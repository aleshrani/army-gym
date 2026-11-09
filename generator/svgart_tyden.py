# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii TRÉNINKOVÝ TÝDEN (ACSM), 7. 10. 2026.

Nové funkce. Staré soubory se nemění — odsouhlasené carousely na nich stojí.
Popisky se fitují přes sl.fit(), assert jen na to, co leze do kickeru nebo z rámce.

Grafika vždy v rámci x 90, y 250, š 900, v 390.

  cover_days   — sedm malých bloků na obálku (dny v týdnu)
  week_row     — řada sedmi dní, plné bloky = trénink jedné partie, obrys = rozsah
  timeline     — časová osa v hodinách se dvěma tréninky téže partie a svorkou
  group_pills  — mřížka štítků se svalovými skupinami
  split_band   — jeden pás (tělo) rozdělený na dvě části, pod každou dny
"""

FX, FY, FW, FH = 90, 250, 900, 390
KICKER_Y = 686
DAYS = ["PO", "ÚT", "ST", "ČT", "PÁ", "SO", "NE"]


def _top(sl, s):
    sl.text(FX, FY, s, sl.fit(s, 24, FW, True, 10), sl.t.muted, True, 10)


def _note(sl, y, s):
    if not s:
        return
    sl.text(FX, y, s, sl.fit(s, 26, FW, True, 10), sl.t.accent, True, 10)
    assert y + 30 < KICKER_Y, "grafika leze do kickeru: %d" % y


def _box(sl, x0, y0, x1, y1, filled, col=None, r=10, w=3):
    col = col or sl.t.accent
    if filled:
        sl.d.rounded_rectangle([sl.p(x0), sl.p(y0), sl.p(x1), sl.p(y1)],
                               radius=sl.p(r), fill=col)
    else:
        sl.d.rounded_rectangle([sl.p(x0), sl.p(y0), sl.p(x1), sl.p(y1)],
                               radius=sl.p(r), outline=col, width=sl.p(w))


def cover_days(sl, y=462, filled=(0, 2), outlined=(4,)):
    t = sl.t
    gap, bh = 16, 40
    bw = (FW - gap * 6) / 7.0
    for i in range(7):
        x = FX + i * (bw + gap)
        if i in filled:
            _box(sl, x, y, x + bw, y + bh, True, r=8)
        elif i in outlined:
            _box(sl, x, y, x + bw, y + bh, False, r=8)
        else:
            _box(sl, x, y, x + bw, y + bh, False, t.muted, r=8, w=2)


def week_row(sl, label_top, filled, outlined, cell_txt, legend):
    """filled/outlined = indexy dní 0–6; cell_txt = text do plného bloku."""
    t = sl.t
    _top(sl, label_top)
    gap = 14
    bw = (FW - gap * 6) / 7.0
    y0, bh = FY + 96, 150
    ds = min(sl.fit(d, 34, bw - 16, True, 4) for d in DAYS)
    cs = sl.fit(cell_txt, 30, bw - 16, True, 2)
    for i, d in enumerate(DAYS):
        x = FX + i * (bw + gap)
        if i in filled:
            _box(sl, x, y0, x + bw, y0 + bh, True)
            sl.text(x + bw / 2, y0 + bh / 2 - cs * 0.64, cell_txt, cs, t.bg, True, 2,
                    align="c")
        elif i in outlined:
            _box(sl, x, y0, x + bw, y0 + bh, False)
            sl.text(x + bw / 2, y0 + bh / 2 - cs * 0.64, cell_txt, cs, t.accent, True, 2,
                    align="c")
        else:
            _box(sl, x, y0, x + bw, y0 + bh, False, t.muted, w=2)
        sl.text(x + bw / 2, y0 + bh + 18, d, ds, t.type, True, 4, align="c")
    # legenda
    ly = y0 + bh + 18 + ds + 36
    lx = FX
    ls = 24
    for filled_flag, txt in legend:
        _box(sl, lx, ly, lx + 34, ly + 26, filled_flag, r=5, w=3)
        lw = sl.text(lx + 48, ly, txt, ls, t.muted, True, 8)
        lx += 48 + lw + 50
    assert lx - 50 <= FX + FW, "legenda přetéká"
    assert ly + 30 < KICKER_Y, "legenda leze do kickeru"


def timeline(sl, label_top, hours, ticks, events, bracket, note=""):
    """ticks = [(hodina, popisek)]; events = [(hodina, text, plný?)]"""
    t = sl.t
    _top(sl, label_top)
    ax = FY + 280
    x0, x1 = FX + 20, FX + FW - 20

    def X(h):
        return x0 + (x1 - x0) * h / float(hours)

    sl.d.line([(sl.p(x0), sl.p(ax)), (sl.p(x1), sl.p(ax))], fill=t.muted, width=sl.p(3))
    ts = min(sl.fit(lab, 22, 200, True, 6) for h, lab in ticks)
    for h, lab in ticks:
        sl.d.line([(sl.p(X(h)), sl.p(ax - 10)), (sl.p(X(h)), sl.p(ax + 10))],
                  fill=t.muted, width=sl.p(3))
        al = "c"
        xx = X(h)
        if h == 0:
            al, xx = "l", X(h) - 4
        elif h == hours:
            al, xx = "r", X(h) + 4
        sl.text(xx, ax + 22, lab, ts, t.muted, True, 6, align=al)
    # události
    bw, bh = 196, 82
    ey = ax - 30 - bh
    es = min(sl.fit(txt, 30, bw - 20, True, 2) for h, txt, f in events)
    for h, txt, filled in events:
        bx = min(max(X(h) - bw / 2, FX), FX + FW - bw)
        col = t.accent if filled else t.muted
        _box(sl, bx, ey, bx + bw, ey + bh, filled, col)
        sl.d.line([(sl.p(X(h)), sl.p(ey + bh)), (sl.p(X(h)), sl.p(ax))], fill=col,
                  width=sl.p(3))
        sl.text(bx + bw / 2, ey + bh / 2 - es * 0.64, txt, es, t.bg if filled else t.muted,
                True, 2, align="c")
    # svorka nad událostmi
    h0, h1, btxt = bracket
    by = ey - 40
    sl.d.line([(sl.p(X(h0)), sl.p(by)), (sl.p(X(h1)), sl.p(by))], fill=t.type, width=sl.p(3))
    for h in (h0, h1):
        sl.d.line([(sl.p(X(h)), sl.p(by - 10)), (sl.p(X(h)), sl.p(by + 10))], fill=t.type,
                  width=sl.p(3))
    bs = sl.fit(btxt, 30, X(h1) - X(h0) - 20, True, 6)
    sl.text((X(h0) + X(h1)) / 2, by - bs - 14, btxt, bs, t.type, True, 6, align="c")
    assert by - bs - 14 > FY + 30, "svorka leze do popisku nad grafikou"
    _note(sl, ax + 22 + ts + 40, note)


def group_pills(sl, label_top, groups, per_row, note=""):
    t = sl.t
    _top(sl, label_top)
    gap = 18
    pw = (FW - gap * (per_row - 1)) / float(per_row)
    ph = 92
    size = min(sl.fit(g, 38, pw - 30, True, 4) for g in groups)
    y = FY + 70
    rows = [groups[i:i + per_row] for i in range(0, len(groups), per_row)]
    for r in rows:
        rw = len(r) * pw + (len(r) - 1) * gap
        x = FX + (FW - rw) / 2
        for g in r:
            _box(sl, x, y, x + pw, y + ph, True)
            sl.text(x + pw / 2, y + ph / 2 - size * 0.64, g, size, t.bg, True, 4, align="c")
            x += pw + gap
        y += ph + gap
    _note(sl, y + 24, note)


def split_band(sl, label_top, bracket, parts, note=""):
    """parts = [(název části, dny pod ní)]"""
    t = sl.t
    _top(sl, label_top)
    y0, bh = FY + 150, 116
    by = y0 - 34
    sl.d.line([(sl.p(FX), sl.p(by)), (sl.p(FX + FW), sl.p(by))], fill=t.type, width=sl.p(3))
    for x in (FX, FX + FW):
        sl.d.line([(sl.p(x), sl.p(by - 10)), (sl.p(x), sl.p(by + 10))], fill=t.type,
                  width=sl.p(3))
    bs = sl.fit(bracket, 30, FW - 60, True, 6)
    sl.text(FX + FW / 2, by - 46, bracket, bs, t.type, True, 6, align="c")
    assert by - 46 > FY + 30, "svorka leze do popisku nad grafikou"
    gap = 14
    pw = (FW - gap * (len(parts) - 1)) / float(len(parts))
    ns = min(sl.fit(n, 38, pw - 40, True, 3) for n, d in parts)
    ds = min(sl.fit(d, 34, pw - 20, True, 6) for n, d in parts)
    for i, (name, days) in enumerate(parts):
        x = FX + i * (pw + gap)
        _box(sl, x, y0, x + pw, y0 + bh, True)
        sl.text(x + pw / 2, y0 + bh / 2 - ns * 0.64, name, ns, t.bg, True, 3, align="c")
        sl.text(x + pw / 2, y0 + bh + 26, days, ds, t.type, True, 6, align="c")
    _note(sl, y0 + bh + 26 + ds + 44, note)
