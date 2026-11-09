# Nabírání svalů: čtyři čísla od ACSM — poznámky

Naplánovaný běh 26. 9. 2026. **Téma vybral Claude**, protože Aleš u toho nebyl.

## Proč tohle téma

- „Nabírání svalů" je v rozpisu úlohy mezi chtěnými tématy a v tabulce hotových není.
- Je to přesně to, co člověk v gymu řeší (filtr 6b): kolik opakování, kolik sérií,
  jak dlouhá pauza a kdy přidat váhu.
- Nosič je jeden a pojmenovaný na každém slajdu: **stanovisko ACSM k progresi
  v silovém tréninku** (Med Sci Sports Exerc 2009;41(3):687–708).
- Čísla jsou předpis zátěže, ne fyziologie těla (filtr 6) — nic o tom, kolik svalů
  kdo nabere nebo za jak dlouho.
- Žádné srovnání dvou postupů: pokročilé rozsahy ze stejného stanoviska (3–6 sérií,
  70–100 % 1RM) jsou záměrně venku, aby slajd nečetl „víc je líp".
  Frekvence (2–3 dny v týdnu) je venku kvůli poučení z odmítnutého carouselu FREKVENCE.
- Ostatní kandidáti: bílkoviny a strečink hotové, cardio by opakovalo 150 minut z WHO,
  hubnutí a regenerace se špatně drží mimo fyziologii těla.

## Barevná kombinace

**černo-zlatá** (`#000000` + `#B08C45`, sazba bone, tlumené `#575E52`) — v zásobníku
výslovně „další na řadě". Předchozí hotový (nakopávač) byl zeleno-bone, rozpracovaný
slovník gymu má černo-okrovou, takže se neslijí.
Pozor: černo-zlatá je zároveň barva kreatinové řady. Kdyby to Alešovi splývalo,
generátor jde přepnout na jinou kombinaci jedním řádkem (`T = ...` v `svaly.py`).

Kontrast (spočítaný): gold na černé 6,68 : 1 · černá na gold ploše 6,68 : 1 ·
bone na černé 14,39 : 1 · tlumené na černé 3,13 : 1.

## CTA logika

- Téma je referenční (čísla, která si člověk chce mít u lavičky) → **uložení**.
- Minule (nakopávač) byl na slajdu 06 follow a v popisku uložení → letos uložení
  na slajd 06, do popisku **otázka**. Neshodují se.
- Věta na slajdu 06: „AŤ TO MÁŠ PO RUCE MEZI SÉRIEMI." — k tématu, neopakuje žádnou
  z použitých vět.

## Čísla po slajdech

| Slajd | Číslo | Co přesně stanovisko uvádí | Kategorie důkazu | Zdroj |
|---|---|---|---|---|
| 02 | 8 až 12 opakování, 70–85 % z 1RM | „For novice and intermediate individuals, it is recommended that moderate loading be used (70–85% of 1 RM) for 8–12 repetitions per set" | A | ACSM, MSSE 2009 |
| 03 | 1 až 3 série na cvik | „… for one to three sets per exercise" (tatáž věta, hypertrofie, začátečníci a mírně pokročilí) | A | ACSM, MSSE 2009 |
| 04 | 1 až 2 min pauza | „1- to 2-min rest periods be used in novice and intermediate training" (hypertrofie) | C | ACSM, MSSE 2009 |
| 05 | +2 až 10 % zátěže | „a 2–10% (lower percent for small muscle mass exercises, higher percent increase for large muscle mass exercises) increase in load be applied when the individual can perform the current workload for one to two repetitions over the desired number on two consecutive training sessions" | B | ACSM, MSSE 2009, sekce Loading |

Poznámka ke slajdu 05: pravidlo 2–10 % stojí v obecné části o zatěžování (Loading);
sekce o hypertrofii na progresivní přetížení výslovně navazuje („progressive
overloading is necessary for … muscle fiber hypertrophy").

## Grafiky (každý slajd jiný typ)

02 skála 0–100 % z 1RM s pásmem · 03 řada bloků (série) · 04 časová osa v minutách ·
05 svislé sloupce (tři tréninky po sobě). Nové funkce jsou v `svgart_svaly.py`,
generátor `svaly.py`. Žádný existující soubor se neměnil.

Generátor navíc hlídá, aby na konci řádku v těle textu nezůstala jednopísmenná
předložka nebo spojka (v, k, u, a…).
