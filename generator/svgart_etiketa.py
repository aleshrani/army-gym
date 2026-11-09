# -*- coding: utf-8 -*-
"""Datové grafiky pro sérii ETIKETA — na co se na obalu dívat a co to znamená.

Nové funkce, staré soubory (svgart_freq, svgart_regen, svgart_who) se nemění.
Grafika vždy v rámci x 90, y 250, š 900, v 390.
Kombinace zeleno-okrová: akcent okr, sazba bone, tlumené (152, 158, 142).

Pozn.: funkce s rovnítkem mezi dvěma živinami tu schválně není. Postavit vedle sebe
gram bílkovin a gram sacharidů vypadá jako tvrzení, že jsou zaměnitelné, a přesně
to je ta kontroverze, které se vyhýbáme.
"""

FX, FY, FW, FH = 90, 250, 900, 390


def desc_bars(sl, label_top, rows, note):
    """Sestupná řada pruhů — seznam složení. rows = [(text, podíl šířky, zvýraznit)]."""
    t = sl.t
    sl.text(FX, FY + 24, label_top, 24, t.muted, True, 10)
    bh, gap = 42, 10
    y = FY + 68
    for txt, frac, hi in rows:
        w = FW * frac
        box = [sl.p(FX), sl.p(y), sl.p(FX + w), sl.p(y + bh)]
        if hi:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.accent)
            col = t.bg
        else:
            sl.d.rounded_rectangle(box, radius=sl.p(8), fill=t.camo[0],
                                   outline=t.muted, width=sl.p(2))
            col = t.muted
        size = sl.fit(txt, 26, w - 32, True, 4)
        sl.text(FX + 18, y + (bh - size) / 2 - 2, txt, size, col, True, 4)
        y += bh + gap
    sl.text(FX, y + 14, note, 26, t.accent, True, 10)


def share_bar(sl, label_top, claim, share, seg_label, rest_label, note):
    """Nápis z obalu a pod ním podmínka: pás jako 100 % energie s vyznačeným podílem.
    Nápis je v grafice schválně první, ať je vidět, že jde o podmínku pro ten nápis,
    a ne o obecné doporučení."""
    t = sl.t
    sl.text(FX, FY + 12, label_top, 24, t.muted, True, 10)
    cs = sl.fit(claim, 36, FW - 90, True, 2)
    cwidth = sl.tw(claim, sl.font(cs, True), 2) / sl.s + 60
    sl.d.rounded_rectangle([sl.p(FX), sl.p(FY + 50), sl.p(FX + cwidth), sl.p(FY + 116)],
                           radius=sl.p(10), fill=t.accent)
    sl.text(FX + 30, FY + 50 + (66 - cs) / 2 - 3, claim, cs, t.bg, True, 2)
    y0, bh = FY + 158, 108
    ws = FW * share / 100.0
    sl.d.rounded_rectangle([sl.p(FX), sl.p(y0), sl.p(FX + FW), sl.p(y0 + bh)],
                           radius=sl.p(10), fill=t.camo[0], outline=t.muted, width=sl.p(2))
    sl.d.rounded_rectangle([sl.p(FX), sl.p(y0), sl.p(FX + ws), sl.p(y0 + bh)],
                           radius=sl.p(10), fill=t.accent)
    size = sl.fit(seg_label, 44, ws - 24, True, 2)
    w = sl.tw(seg_label, sl.font(size, True), 2) / sl.s
    sl.text(FX + ws / 2 - w / 2, y0 + (bh - size) / 2 - 4, seg_label, size, t.bg, True, 2)
    wr = sl.tw(rest_label, sl.font(24, True), 6) / sl.s
    sl.text(FX + ws + (FW - ws) / 2 - wr / 2, y0 + bh / 2 - 16, rest_label, 24,
            t.muted, True, 6)
    sl.text(FX, y0 + bh + 22, "CELÝ PÁS = ENERGETICKÁ HODNOTA VÝROBKU", 22, t.muted, True, 8)
    sl.text(FX, y0 + bh + 66, note, 26, t.accent, True, 10)


def nutri_rows(sl, label_top, rows, note):
    """Povinná tabulka na obalu se zvýrazněným řádkem.
    rows = [(text, odsazení 0/1, zvýraznit)]. Buňky zůstávají prázdné — žádná
    vymyšlená čísla."""
    t = sl.t
    sl.text(FX, FY + 18, label_top, 24, t.muted, True, 10)
    rh = 40
    y = FY + 56
    for txt, ind, hi in rows:
        x = FX + (46 if ind else 0)
        if hi:
            sl.d.rounded_rectangle([sl.p(FX), sl.p(y - 4), sl.p(FX + FW), sl.p(y + rh - 8)],
                                   radius=sl.p(8), fill=t.accent)
            sl.text(x + 16, y + 2, txt, 26, t.bg, True, 5)
        else:
            col = t.type if not ind else t.muted
            sl.text(x, y + 2, txt, 24, col, True, 5)
            sl.d.line([(sl.p(FX), sl.p(y + rh - 10)), (sl.p(FX + FW), sl.p(y + rh - 10))],
                      fill=t.muted, width=sl.p(1))
        y += rh
    sl.text(FX, y + 10, note, 26, t.accent, True, 10)


def claim_rows(sl, label_top, rows, note):
    """Nápis z obalu v akcentní ploše a vedle něj hranice, kterou musí splnit."""
    t = sl.t
    sl.text(FX, FY + 34, label_top, 24, t.muted, True, 10)
    pw, bh, gap = 470, 100, 28
    y = FY + 84
    size = min(sl.fit(c, 34, pw - 36, True, 2) for c, _ in rows)
    for claim, limit in rows:
        sl.d.rounded_rectangle([sl.p(FX), sl.p(y), sl.p(FX + pw), sl.p(y + bh)],
                               radius=sl.p(10), fill=t.accent)
        w = sl.tw(claim, sl.font(size, True), 2) / sl.s
        sl.text(FX + pw / 2 - w / 2, y + (bh - size) / 2 - 4, claim, size, t.bg, True, 2)
        ls = sl.fit(limit, 32, FW - pw - 40, True, 3)
        sl.text(FX + pw + 34, y + (bh - ls) / 2 - 4, limit, ls, t.type, True, 3)
        y += bh + gap
    sl.text(FX, y + 16, note, 26, t.accent, True, 10)


def unit_pair(sl, label_top, items, note):
    """Táž hodnota ve dvou jednotkách — (popisek nad plochou, hodnota)."""
    t = sl.t
    sl.text(FX, FY + 30, label_top, 24, t.muted, True, 10)
    y0, bh = FY + 148, 116
    gapw = 40
    pw = (FW - gapw) / 2
    size = min(sl.fit(v, 58, pw - 44, True, 2) for _, v in items)
    for i, (lab, val) in enumerate(items):
        xa = FX + i * (pw + gapw)
        sl.text(xa, y0 - 42, lab, 22, t.muted, True, 8)
        sl.d.rounded_rectangle([sl.p(xa), sl.p(y0), sl.p(xa + pw), sl.p(y0 + bh)],
                               radius=sl.p(10), fill=t.accent)
        w = sl.tw(val, sl.font(size, True), 2) / sl.s
        sl.text(xa + pw / 2 - w / 2, y0 + (bh - size) / 2 - 8, val, size, t.bg, True, 2)
    sl.text(FX, y0 + bh + 46, note, 26, t.accent, True, 10)
