# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii KOFEIN (nové funkce, staré se nemění).

Grafika vždy v rámci x 90, y 250, š 900, v 390.
Kombinace zeleno-bone je monochromatická — akcent i sazba jsou bone,
takže hierarchii drží velikost, obtah a inverze, ne druhá barva.
"""

FX, FY, FW, FH = 90, 250, 900, 390


def day_span(sl, label_top, n_hours, note, span_label):
    """Řada hodin jednoho dne pod svorkou — ukazuje, na jak dlouhé okno
    se to číslo vztahuje. Bloky jen obtahem, svorka akcentem."""
    t = sl.t
    sl.text(FX, FY + 34, label_top, 24, t.muted, True, 10)

    # svorka přes celou šířku
    ytop = FY + 108
    sl.d.line([(sl.p(FX), sl.p(ytop)), (sl.p(FX + FW), sl.p(ytop))],
              fill=t.accent, width=sl.p(3))
    for x in (FX, FX + FW):
        sl.d.line([(sl.p(x), sl.p(ytop)), (sl.p(x), sl.p(ytop + 18))],
                  fill=t.accent, width=sl.p(3))
    sl.text(FX + FW / 2, ytop - 44, span_label, 30, t.accent, True, 8, align="c")

    gap = 7
    bw = (FW - gap * (n_hours - 1)) / float(n_hours)
    bh = 128
    y0 = FY + 162
    for i in range(n_hours):
        x0 = FX + i * (bw + gap)
        sl.d.rounded_rectangle([sl.p(x0), sl.p(y0), sl.p(x0 + bw), sl.p(y0 + bh)],
                               radius=sl.p(5), outline=t.muted, width=sl.p(2))
    # osa s hodinovými popisky
    ybase = y0 + bh + 14
    for h in (0, 6, 12, 18, 24):
        x = FX + FW * h / 24.0
        lab = "%d" % h
        w = sl.tw(lab, sl.font(26, True), 4) / sl.s
        sl.text(min(max(x - w / 2, FX), FX + FW - w), ybase, lab, 26, t.muted, True, 4)
    sl.text(FX, ybase + 46, note, 26, t.accent, True, 10)


def dose_scale(sl, label_top, vmax, ticks, pill_at, pill_text, note):
    """Skála v miligramech s jednou akcentní pilulkou na hodnotě od instituce."""
    t = sl.t
    sl.text(FX, FY + 16, label_top, 24, t.muted, True, 10)
    x1, x2 = FX + 10, FX + FW - 10
    ymid = FY + 168
    track_h = 62

    def X(v):
        return x1 + (x2 - x1) * v / float(vmax)

    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - track_h / 2),
                            sl.p(x2), sl.p(ymid + track_h / 2)],
                           radius=sl.p(track_h / 2), fill=t.camo[-1])
    sl.d.rounded_rectangle([sl.p(x1), sl.p(ymid - track_h / 2),
                            sl.p(x2), sl.p(ymid + track_h / 2)],
                           radius=sl.p(track_h / 2), outline=t.muted, width=sl.p(2))

    pw = 118
    cx = min(max(X(pill_at), x1 + pw), x2 - pw)
    sl.d.rounded_rectangle([sl.p(cx - pw), sl.p(ymid - 40), sl.p(cx + pw), sl.p(ymid + 40)],
                           radius=sl.p(40), fill=t.accent)
    w = sl.tw(pill_text, sl.font(46, True), 2) / sl.s
    sl.text(cx - w / 2, ymid - 34, pill_text, 46, t.bg, True, 2)

    ybase = ymid + track_h / 2 + 76
    sl.d.line([(sl.p(x1), sl.p(ybase)), (sl.p(x2), sl.p(ybase))], fill=t.muted, width=sl.p(2))
    for v in ticks:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 4) / sl.s
        sl.text(min(max(X(v) - w / 2, x1), x2 - w), ybase + 22, lab, 26, t.muted, True, 4)
    sl.text(FX, ybase + 66, note, 26, t.accent, True, 10)


def pre_workout_axis(sl, label_top, band_label, marks, end_label, note):
    """Časová osa před zátěží se zvýrazněným oknem. marks = [(podíl 0-1, popisek)]."""
    t = sl.t
    sl.text(FX, FY + 30, label_top, 24, t.muted, True, 10)
    x1, x2 = FX + 20, FX + FW - 20
    y = FY + 196
    band_from = x1 + (x2 - x1) * 0.5

    # celá osa jako tlumená dráha, na ní akcentní okno
    sl.d.rounded_rectangle([sl.p(x1), sl.p(y - 46), sl.p(x2), sl.p(y + 46)],
                           radius=sl.p(10), fill=t.camo[-1])
    sl.d.rounded_rectangle([sl.p(x1), sl.p(y - 46), sl.p(x2), sl.p(y + 46)],
                           radius=sl.p(10), outline=t.muted, width=sl.p(2))
    sl.d.rounded_rectangle([sl.p(band_from), sl.p(y - 46), sl.p(x2), sl.p(y + 46)],
                           radius=sl.p(10), fill=t.accent)
    w = sl.tw(band_label, sl.font(34, True), 2) / sl.s
    sl.text((band_from + x2) / 2 - w / 2, y - 24, band_label, 34, t.bg, True, 2)

    # osa
    sl.d.line([(sl.p(x1), sl.p(y + 82)), (sl.p(x2), sl.p(y + 82))],
              fill=t.muted, width=sl.p(2))
    for frac, lab in marks:
        x = x1 + (x2 - x1) * frac
        sl.d.line([(sl.p(x), sl.p(y + 82)), (sl.p(x), sl.p(y + 96))],
                  fill=t.muted, width=sl.p(2))
        w = sl.tw(lab, sl.font(24, True), 6) / sl.s
        sl.text(min(max(x - w / 2, FX), FX + FW - w), y + 106, lab, 24, t.muted, True, 6)
    # konec osy = trénink
    if end_label:
        w = sl.tw(end_label, sl.font(30, True), 6) / sl.s
        sl.text(x2 - w, y - 92, end_label, 30, t.accent, True, 6)
    sl.text(FX, y + 160, note, 26, t.accent, True, 10)


def moment_axis(sl, label_top, marks, pill_frac, pill_text, end_label, note):
    """Osa času před tréninkem s jednou akcentní pilulkou na okamžiku,
    který instituce uvádí. marks = [(podíl 0-1, popisek)]."""
    t = sl.t
    sl.text(FX, FY + 24, label_top, 24, t.muted, True, 10)
    x1, x2 = FX + 20, FX + FW - 20
    y = FY + 186
    th = 62

    sl.d.rounded_rectangle([sl.p(x1), sl.p(y - th / 2), sl.p(x2), sl.p(y + th / 2)],
                           radius=sl.p(th / 2), fill=t.camo[-1])
    sl.d.rounded_rectangle([sl.p(x1), sl.p(y - th / 2), sl.p(x2), sl.p(y + th / 2)],
                           radius=sl.p(th / 2), outline=t.muted, width=sl.p(2))

    # konec osy = trénink
    if end_label:
        sl.d.rounded_rectangle([sl.p(x2 - 8), sl.p(y - th / 2 - 14),
                                sl.p(x2), sl.p(y + th / 2 + 14)],
                               radius=sl.p(4), fill=t.accent)
        w = sl.tw(end_label, sl.font(28, True), 6) / sl.s
        sl.text(x2 - w, y - th / 2 - 62, end_label, 28, t.accent, True, 6)

    pw = 132
    cx = min(max(x1 + (x2 - x1) * pill_frac, x1 + pw), x2 - pw)
    sl.d.rounded_rectangle([sl.p(cx - pw), sl.p(y - 40), sl.p(cx + pw), sl.p(y + 40)],
                           radius=sl.p(40), fill=t.accent)
    w = sl.tw(pill_text, sl.font(44, True), 2) / sl.s
    sl.text(cx - w / 2, y - 32, pill_text, 44, t.bg, True, 2)

    ybase = y + th / 2 + 58
    sl.d.line([(sl.p(x1), sl.p(ybase)), (sl.p(x2), sl.p(ybase))],
              fill=t.muted, width=sl.p(2))
    for frac, lab in marks:
        x = x1 + (x2 - x1) * frac
        sl.d.line([(sl.p(x), sl.p(ybase)), (sl.p(x), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        w = sl.tw(lab, sl.font(24, True), 6) / sl.s
        sl.text(min(max(x - w / 2, FX), FX + FW - w), ybase + 22, lab, 24, t.muted, True, 6)
    sl.text(FX, ybase + 66, note, 26, t.accent, True, 10)
    assert ybase + 66 + 30 < 686, "osa leze do kickeru"


def source_bars(sl, label_top, rows, vmax, note):
    """Vodorovné bary pro tabulková data — rows = [(popisek, hodnota, text, akcent?)]."""
    t = sl.t
    sl.text(FX, FY + 6, label_top, 24, t.muted, True, 10)
    lx = FX
    bx1 = FX + 448
    bx2 = FX + FW - 96
    y0 = FY + 48
    step = 52
    bh = 32
    # jedna společná velikost popisků, ať řádky nevypadají rozbitě
    lsize = min(sl.fit(r[0], 24, 340, True, 4) for r in rows)
    for i, (lab, val, vtext, acc) in enumerate(rows):
        y = y0 + i * step
        wpx = (bx2 - bx1) * val / float(vmax)
        sl.text(lx, y - 2 + (24 - lsize) / 2, lab, lsize, t.muted, True, 4)
        if acc:
            sl.d.rounded_rectangle([sl.p(bx1), sl.p(y), sl.p(bx1 + wpx), sl.p(y + bh)],
                                   radius=sl.p(6), fill=t.accent)
        else:
            sl.d.rounded_rectangle([sl.p(bx1), sl.p(y), sl.p(bx1 + wpx), sl.p(y + bh)],
                                   radius=sl.p(6), outline=t.muted, width=sl.p(2))
        col = t.accent if acc else t.muted
        sl.text(bx1 + wpx + 16, y - 2, vtext, 30, col, True, 2)
    sl.text(FX, y0 + len(rows) * step + 16, note, 26, t.accent, True, 10)
