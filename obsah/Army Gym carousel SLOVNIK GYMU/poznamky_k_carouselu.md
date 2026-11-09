# Slovník gymu: čtyři zápisy z tréninku — poznámky

**Stav: COPY HOTOVÉ, SLAJDY NEVYRENDEROVANÉ.** Viz `_STAV.md`.
Datum: 16. 9. 2026, naplánovaný běh bez Aleše.

## Volba tématu

V rozpisu naplánované úlohy jsou návrhy: bílkoviny, frekvence cvičení, regenerace,
hubnutí, cardio, strečink, tréninkové splity, hubnutí tuků, nabírání svalů.
Ze zásobníku ale platí, že **frekvence, splity, krátký vs. dlouhý trénink, strečink
a prevence zranění i hubnutí s kalorickým deficitem jsou výslovně zakázané** — na těch
carousely už jednou padly. Bílkoviny (kolik, kdy a z čeho) i pohyb podle WHO jsou hotové.

Zůstal kandidát, který v zásobníku visí od 8/2026 a Aleš ho dvakrát zvažoval:
**slovník gymu**. Mluví přímo k lidem u železa, stojí na definicích (nejbezpečnější
nosič podle filtru) a nikdo ho nemůže rozporovat vlastní zkušeností.

## Barevná kombinace

**Černo-okrová** (`BLACK_OKR`, podklad `#000000`, akcent `#F5AD17`, sazba bone,
tlumené `#575E52`). Rotace v zásobníku hlásí „další na řadě: černo-okrová nebo
zeleno-okrová", minule byla zeleno-bone, takže černá dvakrát po sobě nehrozí.
Theme už v `carousel_base.py` existuje, nová se nepřidávala.

Kontrasty (spočítané, ne odhadnuté — `carousel_base.contrast`):

| dvojice | poměr | limit |
|---|---|---|
| okr na černé (akcent na podkladu) | 10,9 : 1 | ≥ 3 : 1 |
| černá na okrové ploše (text v pilulce, v baru, ve zvýrazněném řádku) | 10,9 : 1 | ≥ 4,5 : 1 |
| bone na černé (sazba) | 14,0 : 1 | ≥ 4,5 : 1 |
| `#575E52` na černé (patička, tlumené popisky) | 3,1 : 1 | ≥ 3 : 1 |

## CTA logika

- **Téma je referenční** — slovník si člověk chce mít po ruce → volá po uložení.
- Na slajdu 06 bylo naposledy (nakopávač, 9/2026) **follow**, v popisku **uložení**.
- Proto: **slajd 06 = „ULOŽ SI TO."**, **popisek = otázka.** Rotace i téma sedí naráz.
- Centrovaná věta na slajdu 06 je k tématu a dosud nepoužitá:
  **„AŤ ROZUMÍŠ TOMU, CO MÁŠ V PLÁNU."**

## Čísla po slajdech a zdroje

| Slajd | Číslo | Co říká | Zdroj |
|---|---|---|---|
| 02 | 3 × 10 | tři série po deseti opakováních; série = skupina opakování za sebou bez pauzy | NSCA, Essentials of Strength Training and Conditioning (kap. Program Design for Resistance Training) |
| 03 | 1 RM | nejvyšší zátěž na jedno technicky čisté opakování, bere se jako 100 % | NSCA, Essentials of Strength Training and Conditioning + protokol testování 1RM podle NSCA |
| 04 | 4 čísla | zápis tempa: sekundy spouštění, pauzy dole, zvedání a pauzy nahoře (např. 3–0–2–0) | Sports Med 2021 — Wilk et al., přehled tempa a jeho zápisu; NSCA/ACE popis čtyřmístného zápisu |
| 05 | RIR 2 | dvě opakování do selhání; na škále RPE 1–10 odpovídá RPE 8, RPE 10 = 0 RIR | Strength and Conditioning Journal 2016 — Helms et al.; J Strength Cond Res 2016 — Zourdos et al. |

## Filtr nerozpornosti — kontrola po bodech

1. **Nosič**: všechny čtyři slajdy nesou **definici pojmu**, ne doporučení. Definice
   filtr povoluje výslovně. Jednotlivá studie není nosičem ani na jednom slajdu —
   Zourdos i Wilk jsou jen ve zdrojích.
2. **Kdo to říká je vidět**: NSCA je jmenovaná v kickeru na každém datovém slajdu.
3. **Žádné srovnání dvou postupů** — nikde.
4. **Žádné rovnítko mezi živinami** — téma není výživa.
5. **Žádné „stačí", „musíš", „nejlepší", „zbytečné"** — projito slovo po slovu.
   Na slajdu 03 je „nejvyšší zátěž", což je součást definice, ne hodnocení.
6. **Není to fyziologické číslo o vlastním těle** — jsou to zápisy a definice,
   ty buď platí, nebo ne.
6b. **Mluví to k lidem, kteří cvičí** — ano, tohle jsou čtyři věci, které člověk
   potká v prvním týdnu u železa. Žádný předpis ani článek nařízení v textu slajdu.
7. **Poslední slajd navazuje na téma** — věta i CTA jsou o plánu, ne brandová hláška.
8. Slovo „metaanalýza" se v textech neobjevuje.

## Grafika po slajdech (žádný typ se neopakuje)

- 02 — **řada bloků ve skupinách**: tři skupiny po deseti blocích, mezera = pauza.
- 03 — **svislý sloupec s procentní osou**: plná hodnota = 100 %.
- 04 — **vodorovná časová osa**: dvě fáze v sekundách, nulové pauzy jako značky.
- 05 — **tabulka se zvýrazněným řádkem**: RPE 10–7 proti opakováním do selhání.

Grafika a text pod ní neříkají totéž: obrázek ukazuje, **jak ten zápis vypadá**,
text říká, **co znamená**.

## Generátor

`_carousel_generator/slovnik.py` + `_carousel_generator/svgart_slovnik.py`.
Staré soubory se neměnily, nová `Theme` se nepřidávala (černo-okrová už existovala).
