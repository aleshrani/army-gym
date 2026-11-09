# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii SLOVNÍK GYMU.

Nové funkce. Staré soubory (svgart_freq, svgart_regen, svgart_who, svgart_etiketa,
svgart_kreatin_dose, svgart_kofein) se nemění — odsouhlasené carousely na nich stojí.

Grafika vždy v rámci x 90, y 250, š 900, v 390.
Kombinace černo-okrová: akcent okr #F5AD17, sazba bone, tlumené #575E52.

Čtyři různé typy grafiky, aby se v sérii žádný neopakoval:
  rep_blocks      — řada bloků ve skupinách (série a opakování)
  percent_column  — svislý sloupec s procentní osou (1RM)
  tempo_axis      — vodorovná časová osa se dvěma fázemi (tempo)
  scale_table     — tabulka se zvýrazněným řádkem (RPE a RIR)
"""

FX, FY, FW, FH = 90, 250, 900, 390


def rep_blocks(sl, label_top, groups, reps, group_labels, note):
    """Skupiny malých bloků: jedna skupina = jedna série, jeden blok = opakování.
    Mezera mezi skupinami je pauza."""
    t = sl.t
    lt_size = sl.fit(label_top, 24, FW, True, 10)
    sl.text(FX, FY, label_top, lt_size, t.muted, True, 10)

    ggap = 39.0
    gin = 6.0
    gw = (FW - ggap * (groups - 1)) / float(groups)
    bw = (gw - gin * (reps - 1)) / float(reps)
    assert bw > 8, "bloky jsou moc úzké: %.1f" % bw

    y0, bh = FY + 120, 120
    for g in range(groups):
        gx = FX + g * (gw + ggap)
        for r in range(reps):
            x = gx + r * (bw + gin)
            sl.d.rounded_rectangle([sl.p(x), sl.p(y0), sl.p(x + bw), sl.p(y0 + bh)],
                                   radius=sl.p(4), fill=t.accent)
        lab = group_labels[g]
        sl.text(gx + gw / 2, y0 + bh + 18, lab, 22, t.muted, True, 8, align="c")

    assert FX + (groups - 1) * (gw + ggap) + gw <= FX + FW + 0.5, "skupiny přetékají rámec"
    sl.text(FX, y0 + bh + 68, note, 26, t.accent, True, 10)
    assert y0 + bh + 68 + 30 < 686, "grafika leze do kickeru"


def percent_column(sl, label_top, col_label, col_value, ticks, side_lines):
    """Svislý sloupec = plná hodnota (100 %). Vlevo procentní osa,
    vpravo dvouřádkový popisek, co se z té hodnoty počítá."""
    t = sl.t
    lt_size = sl.fit(label_top, 24, FW, True, 10)
    sl.text(FX, FY, label_top, lt_size, t.muted, True, 10)

    ytop, ybot = FY + 66, FY + 372
    cx1, cx2 = FX + 250, FX + 530

    # procentní osa vlevo
    for v in ticks:
        yy = ybot - (ybot - ytop) * v / 100.0
        sl.d.line([(sl.p(FX + 190), sl.p(yy)), (sl.p(cx1 - 10), sl.p(yy))],
                  fill=t.muted, width=sl.p(2))
        sl.text(FX + 180, yy - 14, "%d %%" % v, 22, t.muted, True, 4, align="r")

    sl.d.rounded_rectangle([sl.p(cx1), sl.p(ytop), sl.p(cx2), sl.p(ybot)],
                           radius=sl.p(10), fill=t.accent)
    vs = sl.fit(col_value, 62, cx2 - cx1 - 30, True, 2)
    sl.text((cx1 + cx2) / 2, ytop + 26, col_value, vs, t.bg, True, 2, align="c")
    ls = sl.fit(col_label, 30, cx2 - cx1 - 30, True, 4)
    sl.text((cx1 + cx2) / 2, ytop + 26 + vs * 1.15, col_label, ls, t.bg, True, 4,
            align="c")

    for i, ln in enumerate(side_lines):
        assert sl.tw(ln, sl.font(26, True), 6) / sl.s <= FX + FW - (cx2 + 40), \
            "boční popisek přetéká: %s" % ln
        sl.text(cx2 + 40, ytop + 40 + i * 40, ln, 26, t.muted, True, 6)

    assert ybot < 686, "sloupec leze do kickeru"


def tempo_axis(sl, label_top, seconds, phase1, phase2, pause_lo, pause_hi, axis_label):
    """Časová osa jednoho opakování: první fáze plochou, druhá obtahem,
    nulové pauzy jako svislé značky na hranách."""
    t = sl.t
    lt_size = sl.fit(label_top, 24, FW, True, 10)
    sl.text(FX, FY, label_top, lt_size, t.muted, True, 10)

    x1, x2 = FX + 20, FX + FW - 20
    total = float(seconds)
    y0, bh = FY + 130, 78

    def X(v):
        return x1 + (x2 - x1) * v / total

    a1, a2 = phase1
    b1, b2 = phase2
    sl.d.rounded_rectangle([sl.p(X(a1)), sl.p(y0), sl.p(X(a2)), sl.p(y0 + bh)],
                           radius=sl.p(10), fill=t.accent)
    sl.text((X(a1) + X(a2)) / 2, y0 + bh / 2 - 22, "%g s" % (a2 - a1), 42, t.bg,
            True, 2, align="c")
    sl.d.rounded_rectangle([sl.p(X(b1)), sl.p(y0), sl.p(X(b2)), sl.p(y0 + bh)],
                           radius=sl.p(10), outline=t.accent, width=sl.p(3))
    sl.text((X(b1) + X(b2)) / 2, y0 + bh / 2 - 22, "%g s" % (b2 - b1), 42, t.accent,
            True, 2, align="c")

    # nulové pauzy — svislé značky s nulou nad osou
    for v, lab in ((a2, pause_lo), (b2, pause_hi)):
        sl.d.line([(sl.p(X(v)), sl.p(y0 - 22)), (sl.p(X(v)), sl.p(y0 + bh + 22))],
                  fill=t.type, width=sl.p(3))
        sl.text(X(v), y0 - 62, "0", 34, t.type, True, 0, align="c")
        sl.text(X(v), y0 - 96, lab, 20, t.muted, True, 8, align="c")

    # osa v sekundách
    ybase = y0 + bh + 54
    sl.d.line([(sl.p(x1), sl.p(ybase)), (sl.p(x2), sl.p(ybase))], fill=t.muted,
              width=sl.p(2))
    v = 0
    while v <= total:
        sl.d.line([(sl.p(X(v)), sl.p(ybase)), (sl.p(X(v)), sl.p(ybase + 12))],
                  fill=t.muted, width=sl.p(2))
        lab = "%d" % v
        w = sl.tw(lab, sl.font(24, True), 4) / sl.s
        sl.text(min(max(X(v) - w / 2, FX), FX + FW - w), ybase + 20, lab, 24, t.muted,
                True, 4)
        v += 1
    sl.text(FX + FW, ybase + 56, axis_label, 22, t.muted, True, 10, align="r")
    assert y0 - 96 > FY + 30, "značky pauz lezou do popisku nad grafikou"
    assert ybase + 56 + 30 < 686, "osa leze do kickeru"


def scale_table(sl, label_top, head_left, head_right, rows, hi, note):
    """Tabulka se zvýrazněným řádkem. rows = [(vlevo, vpravo), ...],
    hi = index řádku, který jde v akcentní ploše."""
    t = sl.t
    lt_size = sl.fit(label_top, 24, FW, True, 10)
    sl.text(FX, FY, label_top, lt_size, t.muted, True, 10)
    sl.text(FX + 8, FY + 44, head_left, 22, t.muted, True, 8)
    sl.text(FX + FW - 8, FY + 44, head_right, 22, t.muted, True, 8, align="r")

    y = FY + 90
    rh = 64
    size = min(min(sl.fit(a, 40, 300, True, 2) for a, b in rows),
               min(sl.fit(b, 40, 480, True, 2) for a, b in rows))
    for i, (a, b) in enumerate(rows):
        if i == hi:
            sl.d.rounded_rectangle([sl.p(FX), sl.p(y + 5), sl.p(FX + FW),
                                    sl.p(y + rh - 5)], radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.line([(sl.p(FX), sl.p(y)), (sl.p(FX + FW), sl.p(y))],
                      fill=t.camo[4], width=sl.p(2))
            col = t.type
        sl.text(FX + 16, y + rh / 2 - size * 0.66, a, size, col, True, 2)
        sl.text(FX + FW - 16, y + rh / 2 - size * 0.66, b, size, col, True, 2,
                align="r")
        y += rh

    sl.text(FX, y + 18, note, 26, t.accent, True, 10)
    assert y + 18 + 30 < 686, "tabulka leze do kickeru: %d" % y
