# Tréninkový týden: čtyři čísla od ACSM — poznámky

Naplánovaný běh 7. 10. 2026. **Téma vybral Claude sám** (Aleš u toho nebyl).

## Proč tohle téma

Ze seznamu chtěných témat byly hotové bílkoviny, strečink, cardio a nabírání svalů.
Zbývaly frekvence, regenerace, splity a hubnutí. Tenhle carousel spojuje první tři
do jednoho gymového tématu — jak se skládá tréninkový týden — a celý stojí na
stanoviscích ACSM, jmenovaných na každém slajdu. Hubnutí jsem nechal stranou:
čísla k němu jsou buď rada („deficit"), nebo fyziologie o vlastním těle,
a obojí filtr v zásobníku vyřazuje.

Filtr nerozpornosti: žádné srovnání dvou postupů (slajd 05 popisuje rozdělený
trénink, ale nestaví ho proti tréninku celého těla), žádné „stačí / musíš",
žádná jednotlivá studie jako nosič, nic se nepočítá ani neměří přístrojem.
Rozpisy na slajdech 02 a 05 jsou označené jako PŘÍKLAD a respektují 48 hodin ze slajdu 03.

## Barevná kombinace

**zeleno-okrová** (`GREEN_OKR`) — další na řadě podle zásobníku (po světlé bone-zelené tmavá).

Kontrast (spočítaný v generátoru): okr na zelené 6,10 : 1 · zelená na okrové ploše
6,10 : 1 · bone na zelené 8,07 : 1 · tlumené na zelené 4,27 : 1.

## CTA

- Slajd 06: **SLEDUJ NÁS.** — minule (cardio) bylo na slajdu uložení, takže follow.
  Věta nad ním: „AŤ VÍŠ, JAK SE TÝDEN V GYMU SKLÁDÁ."
- Popisek: **uložení** — téma je referenční (rozpis si člověk chce mít po ruce)
  a minule byla v popisku otázka. Neshoduje se se slajdem 06.

## Čísla po slajdech

| Slajd | Číslo | Co znamená | Zdroj |
|---|---|---|---|
| 02 | 2 až 3 dny | posilování každé hlavní svalové skupiny 2–3 dny v týdnu | ACSM, Garber et al., Med Sci Sports Exerc 2011;43(7):1334–59 |
| 03 | 48 hodin | aspoň 48 h mezi tréninky téže svalové skupiny | tamtéž |
| 04 | 8 až 10 cviků | 8–10 cviků na hlavní svalové skupiny (posilování celého těla); seznam skupin: hrudník, ramena, záda, boky, nohy, trup, paže | ACSM/AHA, Haskell et al., Med Sci Sports Exerc 2007;39(8):1423–34; ACSM, Pollock et al., MSSE 1998; skupiny podle Garber 2011 |
| 05 | 4 dny | rozdělení na horní a dolní polovinu těla, každá svalová skupina 2× týdně | ACSM, Ratamess et al., Med Sci Sports Exerc 2009;41(3):687–708 |

Pozn.: ACSM 2009 uvádí čtyři dny s rozdělením u středně pokročilých. Na slajdu to
záměrně není — slajd jen popisuje, jak rozdělený trénink vypadá, a nikoho nezařazuje.
Pokročilé varianty (4–6 dní, víc dílů) jsou venku.

## Generátor

`_carousel_generator/tyden.py` + `svgart_tyden.py` (nové soubory, nic starého se neměnilo).
Spuštění: `python3 tyden.py "<cílová složka>"`.
