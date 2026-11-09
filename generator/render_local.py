# -*- coding: utf-8 -*-
"""Lokalni render carouselu na Windows.

Generatory jsou psane na linuxove fonty (Liberation Sans Narrow), ktere na Windows
nejsou. Tenhle soubor je jen obalka: najde nejblizsi dostupny uzky rez pisma,
podstrci ho do carousel_base a spusti generator serie.

Arial Narrow je metricky kompatibilni s Liberation Sans Narrow, takze sazba
vyjde stejne siroka a rastr sedi.

ZADNY existujici soubor se nemeni — FONT_B a FONT_R se prepisou az za behu.

Pouziti:
    python render_local.py <modul> "<cilova slozka>"
    python render_local.py strecink "C:\\...\\Army Gym carousel STRECINK"
"""
import os
import sys
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

try:
    from PIL import Image  # noqa: F401
except ImportError:
    sys.exit("Chybi Pillow. Spust: python -m pip install pillow")

import carousel_base as cb

CAND_BOLD = [
    cb.FONT_B,
    r"C:\Windows\Fonts\ARIALNB.TTF",
    r"C:\Windows\Fonts\arialnb.ttf",
    r"C:\Windows\Fonts\LiberationSansNarrow-Bold.ttf",
    os.path.join(HERE, "LiberationSansNarrow-Bold.ttf"),
    r"C:\Windows\Fonts\arialbd.ttf",
]
CAND_REG = [
    cb.FONT_R,
    r"C:\Windows\Fonts\ARIALN.TTF",
    r"C:\Windows\Fonts\arialn.ttf",
    r"C:\Windows\Fonts\LiberationSansNarrow-Regular.ttf",
    os.path.join(HERE, "LiberationSansNarrow-Regular.ttf"),
    r"C:\Windows\Fonts\arial.ttf",
]


def pick(cands):
    for p in cands:
        if p and os.path.exists(p):
            return p
    return None


def main():
    fb, fr = pick(CAND_BOLD), pick(CAND_REG)
    if not fb or not fr:
        sys.exit("Nenasel jsem zadny uzky rez pisma. Nainstaluj Arial Narrow nebo "
                 "polozh LiberationSansNarrow-Bold/Regular.ttf vedle tohoto souboru.")
    cb.FONT_B, cb.FONT_R = fb, fr
    print("pismo bold:    %s" % fb)
    print("pismo regular: %s" % fr)
    if "arialbd" in fb.lower() or fb.lower().endswith("arial.ttf"):
        print("POZOR: bezi na sirokem Arialu, ne na uzkem rezu — sazba bude sirsi "
              "a nadpisy se budou fitovat mensi. Vysledek je jen na nahled.")

    module = sys.argv[1] if len(sys.argv) > 1 else "strecink"
    dest = sys.argv[2] if len(sys.argv) > 2 else None

    print("generator:     %s.py" % module)
    mod = __import__(module)
    mod.main()

    names = ["%02d.png" % i for i in range(1, 7)] + ["_nahled_vsech_slajdu.png"]
    missing = [n for n in names if not os.path.exists(os.path.join(HERE, n))]
    if missing:
        sys.exit("Chybi vyrenderovane soubory: %s" % ", ".join(missing))
    print("hotovo: 6 slajdu + kontaktni list")

    if dest:
        if not os.path.isdir(dest):
            os.makedirs(dest)
        for n in names:
            shutil.copy2(os.path.join(HERE, n), os.path.join(dest, n))
        print("zkopirovano do: %s" % dest)


if __name__ == "__main__":
    main()
