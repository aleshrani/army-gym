# Nakopávač: kolik kofeinu a kdy — poznámky k carouselu

Vyrobeno 9/2026. Šest slajdů 1080 × 1350.

## Proč tahle verze

První pokus (KOFEIN — čtyři čísla od EFSA) Aleš odmítl: *„jsme gym, tohle je moc
vědecké — kdybys to řešil s nakopávačema nebo energeťákama, tak okay."* Nosič se proto
přesunul od potravinového úřadu ke sportovní výživě: **ISSN, stanovisko ke kofeinu
a výkonu (JISSN 2021, Guest et al.)** — stejná instituce, na jaké stojí odsouhlasený
kreatin, a **dávka je přepočítaná na tělesnou hmotnost**.

Denní strop 400 mg od EFSA jde ven schválně: ISSN uvádí 3–6 mg/kg, což u těžšího
člověka vyjde nad 400 mg, a dvě čísla vedle sebe by se bila. Z EFSA zůstává jen
orientační obsah v nápojích na slajdu 05, kde o žádný strop nejde.

## Barevná kombinace

**Zeleno-bone** (`GREEN_BONE`): podklad `#303B29`, akcent i sazba bone `#D9D6C7`,
tlumené `(152,158,142)`, maskáč jen v odstínech zelené. Předchozí série byla
černo-zlatá — dvě černé kombinace po sobě by zdálky splynuly. Monochromatická
kombinace jede přes `data_slide_mono()`, kicker tedy tlumeně.

Spočítané kontrasty (ne odhad):

| Dvojice | Poměr |
|---|---|
| bone na zelené (akcent na podkladu) | 8,07 : 1 |
| zelená na bone ploše (text v pilulce, v tabulce a v CTA) | 8,07 : 1 |
| tlumené `(152,158,142)` na zelené | 4,27 : 1 |

Požadavek je akcent na podkladu ≥ 3 : 1 a text na akcentní ploše ≥ 4,5 : 1 — splněno.

## CTA logika

- **Slajd 06: „SLEDUJ NÁS."**, centrovaná věta „KOLIK TOHO JE, ZÁLEŽÍ NA TVOJÍ VÁZE."
- **Popisek: uložení** („Ulož si to, ať si to před dalším tréninkem přepočítáš na svoji váhu.")

Téma je referenční — tabulku podle váhy si člověk chce mít po ruce — takže uložení
do dvojice patří. Na slajdu 06 ale bylo uložení naposledy (kreatin, 9/2026), proto
se přesunulo do popisku, kde rotace zároveň volala po něčem jiném než po otázce.

## Čísla po slajdech

| Slajd | Číslo | Co říká | Grafika | Zdroj |
|---|---|---|---|---|
| 02 | 3 až 6 mg/kg | dávka na kilo tělesné hmotnosti, při které se podle ISSN výkon opakovaně zvedal | tabulka 50–100 kg ve dvou sloupcích | JISSN 2021, bod 3 stanoviska |
| 03 | 60 minut | nejběžnější načasování před cvičením; u jiných forem je ten čas kratší | časová osa s pilulkou na 60 minutách | tamtéž, bod 4 |
| 04 | 9 mg/kg | u velmi vysokých dávek popisuje ISSN vyšší výskyt nežádoucích účinků | osa 0–10 mg/kg, zóna 3–6 plochou, pásmo k 9 obtahem | tamtéž, bod 3 |
| 05 | 80 mg | orientační obsah v plechovce energetického nápoje 250 ml; káva 200 ml 90 mg, espresso 80 mg, čaj 50 mg, kola 40 mg | vodorovné bary přes pět nápojů | EFSA Journal 2015;13(5):4102 |

Čtyři různé typy grafiky, žádný se neopakuje. Grafika ukazuje **kde** nebo **kolik**,
text pod ní říká, **co to znamená**.

## Průchod filtrem nerozpornosti

- Nosičem je **stanovisko odborné společnosti**, ne jednotlivá studie.
- **ISSN a EFSA jsou jmenované v textu** každého slajdu, ne až ve zdrojích.
- **Žádné srovnání dvou postupů**, žádné rovnítko, žádné „stačí", „musíš", „nejlepší".
- Téma je gymové: odměrka před sérií, energeťák, načasování před tréninkem —
  ne obal, ne předpis, ne fyziologie sama pro sebe.
- Dávka je **přepočítaná na tělesnou hmotnost**, jak si Aleš vyžádal u kreatinu.
- Cena nikde, trenér ani nabídka v popisku nikde, hashtagy nikde.

## Generátor

`nakopavac.py` + `svgart_kofein.py` (nové funkce `moment_axis`, `source_bars`,
`day_span`, `dose_scale`). Slajdy 02 a 04 používají beze změny `weight_table_wide`
a `two_zone_scale` ze `svgart_kreatin_dose.py`. `carousel_base.py` se neměnil.
