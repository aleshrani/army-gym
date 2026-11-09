# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii PROTAHOVÁNÍ (ACSM).

Nové funkce. Staré soubory se nemění — odsouhlasené carousely na nich stojí.
Slajd 04 používá hotovou `two_zone_scale` ze `svgart_kreatin_dose` beze změny.

Grafika vždy v rámci x 90, y 250, š 900, v 390.
Kombinace zeleno-okrová: akcent okr #F5AD17, sazba bone, tlumené (152,158,142).

  week_blocks  — řada bloků (dny v týdnu)
  warmup_axis  — vodorovná časová osa ve minutách, dvě fáze
  split_bar    — jeden pás rozdělený na stejné části
"""

FX, FY, FW, FH = 90, 250, 900, 390


def week_blocks(sl, label_top, days, active, note):
    """Sedm bloků = dny v týdnu. `active` je seznam indexů, které jdou plochou,
    zbytek obtahem."""
    t = sl.t
    sl.text(FX, FY, label_top, sl.fit(label_top, 24, FW, True, 10), t.muted, True, 10)

    n = len(days)
    gap = 14.0
    bw = (FW - gap * (n - 1)) / float(n)
    y0, bh = FY + 110, 130
    for i, d in enumerate(days):
        x = FX + i * (bw + gap)
        if i in active:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y0), sl.p(x + bw), sl.p(y0 + bh)],
                                   radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle([sl.p(x), sl.p(y0), sl.p(x + bw), sl.p(y0 + bh)],
                                   radius=sl.p(8), outline=t.muted, width=sl.p(3))
            col = t.muted
        ds = sl.fit(d, 40, bw - 16, True, 2)
        sl.text(x + bw / 2, y0 + bh / 2 - ds * 0.64, d, ds, col, True, 2, align="c")

    sl.text(FX, y0 + bh + 34, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert y0 + bh + 34 + 30 < 686, "grafika leze do kickeru"


def warmup_axis(sl, label_top, total, phase1, phase2, lab1, lab2, axis_label):
    """Časová osa v minutách: první fáze plochou, druhá obtahem."""
    t = sl.t
    sl.text(FX, FY, label_top, sl.fit(label_top, 24, FW, True, 10), t.muted, True, 10)

    x1, x2 = FX + 20, FX + FW - 20
    y0, bh = FY + 140, 78

    def X(v):
        return x1 + (x2 - x1) * v / float(total)

    a1, a2 = phase1
    b1, b2 = phase2
    sl.d.rounded_rectangle([sl.p(X(a1)), sl.p(y0), sl.p(X(a2)), sl.p(y0 + bh)],
                           radius=sl.p(10), fill=t.accent)
    s1 = sl.fit(lab1, 34, X(a2) - X(a1) - 56, True, 4)
    sl.text((X(a1) + X(a2)) / 2, y0 + bh / 2 - s1 * 0.64, lab1, s1, t.bg, True, 4,
            align="c")
    sl.d.rounded_rectangle([sl.p(X(b1)), sl.p(y0), sl.p(X(b2)), sl.p(y0 + bh)],
                           radius=sl.p(10), outline=t.accent, width=sl.p(3))
    s2 = sl.fit(lab2, 34, X(b2) - X(b1) - 56, True, 4)
    sl.text((X(b1) + X(b2)) / 2, y0 + bh / 2 - s2 * 0.64, lab2, s2, t.accent, True, 4,
            align="c")

    ybase = y0 + bh + 48
    sl.d.line([(sl.p(x1), sl.p(ybase)), (sl.p(x2), sl.p(ybase))], fill=t.muted,
              width=sl.p(2))
    v = 0
    while v <= total:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(26, True), 4) / sl.s
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 22, lab, 26, t.muted,
                True, 4)
        v += 5
    sl.text(FX + FW, ybase + 60, axis_label, 22, t.muted, True, 10, align="r")
    assert ybase + 60 + 30 < 686, "osa leze do kickeru"


def split_bar(sl, label_top, parts, part_label, bracket, note):
    """Jeden pás rozdělený na `parts` stejných dílů. Nad pásem svorka
    s popiskem celku."""
    t = sl.t
    sl.text(FX, FY, label_top, sl.fit(label_top, 24, FW, True, 10), t.muted, True, 10)

    y0, bh = FY + 170, 116
    gap = 8.0
    pw = (FW - gap * (parts - 1)) / float(parts)

    # svorka nad pásem
    by = y0 - 34
    sl.d.line([(sl.p(FX), sl.p(by)), (sl.p(FX + FW), sl.p(by))], fill=t.type,
              width=sl.p(3))
    for x in (FX, FX + FW):
        sl.d.line([(sl.p(x), sl.p(by - 10)), (sl.p(x), sl.p(by + 10))], fill=t.type,
                  width=sl.p(3))
    bs = sl.fit(bracket, 32, FW - 60, True, 6)
    sl.text(FX + FW / 2, by - 48, bracket, bs, t.type, True, 6, align="c")

    ps = sl.fit(part_label, 46, pw - 20, True, 2)
    for i in range(parts):
        x = FX + i * (pw + gap)
        sl.d.rounded_rectangle([sl.p(x), sl.p(y0), sl.p(x + pw), sl.p(y0 + bh)],
                               radius=sl.p(8), fill=t.accent)
        sl.text(x + pw / 2, y0 + bh / 2 - ps * 0.64, part_label, ps, t.bg, True, 2,
                align="c")

    sl.text(FX, y0 + bh + 32, note, sl.fit(note, 26, FW, True, 10), t.accent, True, 10)
    assert by - 48 > FY + 30, "svorka leze do popisku nad grafikou"
    assert y0 + bh + 32 + 30 < 686, "pás leze do kickeru"
