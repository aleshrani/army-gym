# Protahování: čtyři čísla od ACSM — poznámky

Téma zadal Aleš 16. 9. 2026. **Stav: copy hotové, slajdy nevyrenderované** — viz `_STAV.md`.

## Oprava zásobníku

Zásobník měl v seznamu „nepoužívat" položku *strečink a prevence zranění*. Aleš
16. 9. 2026 upřesnil, že **strečink povolený je** — zakázané bylo jen navázání
na prevenci zranění, což je zdravotní tvrzení. Tenhle carousel proto mluví
**jen o čase a frekvenci**, o zraněních ani o bolesti svalů v něm není ani slovo.
Zásobník je opravený.

## Barevná kombinace

**Zeleno-okrová** (`GREEN_OKR`, podklad `#303B29`, akcent `#F5AD17`, sazba bone,
tlumené `(152,158,142)`). Rotace hlásila „černo-okrová nebo zeleno-okrová";
černo-okrovou si drží rozpracovaný slovník gymu, takže strečink bere zeleno-okrovou.
Naposledy byla u etikety 8/2026, odstup je dost velký. Nová `Theme` se nepřidávala.

Kontrasty (spočítané, `carousel_base.contrast`):

| dvojice | poměr | limit |
|---|---|---|
| okr na zelené (akcent na podkladu) | 6,1 : 1 | ≥ 3 : 1 |
| zelená na okrové ploše (text v pilulce, v pásu, v blocích) | 6,1 : 1 | ≥ 4,5 : 1 |
| bone na zelené (sazba) | 8,1 : 1 | ≥ 4,5 : 1 |
| `(152,158,142)` na zelené (tlumené popisky, patička) | 3,1 : 1 | ≥ 3 : 1 |

## CTA logika

- Téma je **referenční** — čísla, která si člověk chce mít po ruce → volá po uložení.
- Na slajdu 06 bylo naposledy (nakopávač, 9/2026) **follow**, v popisku **uložení**.
- Proto **slajd 06 = „ULOŽ SI TO."** a **popisek = otázka**. Rotace i téma sedí naráz.
- Centrovaná věta je k tématu a dosud nepoužitá: **„AŤ VÍŠ, KOLIK ČASU TOMU DÁT."**

## Čísla po slajdech a zdroje

| Slajd | Číslo | Co říká | Zdroj |
|---|---|---|---|
| 02 | 2 až 3 dny | tolik dní v týdnu a víc uvádí ACSM u cvičení na rozsah pohybu, pro hlavní svalové skupiny | ACSM's Guidelines for Exercise Testing and Prescription, kapitola k flexibilitě |
| 03 | 5 až 10 minut | lehčí pohyb jako rozcvička, protahuje se až po ní na zahřátém svalu | tamtéž, doporučení k rozcvičce |
| 04 | 10 až 30 s | výdrž v jedné poloze u dospělých; u lidí nad 65 let 30 až 60 s | tamtéž |
| 05 | 60 sekund | celkový čas protahování na jednu svalovou skupinu, poskládaný ze 2 až 4 opakování téže polohy | tamtéž |

Doplňkový zdroj do popisku: Med Sci Sports Exerc 2011 — Garber et al., stanovisko
ACSM ke skladbě cvičení.

## Filtr nerozpornosti — kontrola po bodech

1. **Nosič** — stanovisko ACSM na všech čtyřech slajdech. Žádná jednotlivá studie
   jako nosič.
2. **Kdo to říká je vidět** — ACSM je jmenovaná v kickeru každého datového slajdu.
3. **Žádné srovnání dvou postupů** — statický proti dynamickému strečinku se neřeší,
   protahování před tréninkem proti protahování po něm taky ne.
4. **Žádné rovnítko mezi živinami** — téma není výživa.
5. **Žádné „stačí", „musíš", „nejlepší", „zbytečné"** — projito slovo po slovu.
   Formulace je všude „ACSM uvádí", ne „máš".
6. **Není to fyziologické číslo o vlastním těle** — jsou to časy a frekvence
   ze stanoviska, ne měření na člověku. Stejná konstrukce, jaká prošla u WHO.
6b. **Mluví to k lidem, kteří cvičí** — protahování na konci tréninku řeší každý,
   kdo do gymu chodí.
7. **Poslední slajd navazuje na téma** — věta i CTA jsou o čase, ne brandová hláška.
8. Slovo „metaanalýza" se v textech neobjevuje.

**Navíc:** nikde není zdravotní tvrzení. Žádná zmínka o prevenci zranění, o bolesti
svalů ani o tom, co protahování „udělá" — jen kolik času tomu ACSM přisuzuje.

## Grafika po slajdech (žádný typ se neopakuje)

- 02 — **řada bloků**: sedm dní v týdnu, tři v akcentu.
- 03 — **vodorovná časová osa**: rozcvička plochou, protahování obtahem.
- 04 — **skála s doporučeným rozsahem**: hotová `two_zone_scale`, beze změny.
- 05 — **jeden pás rozdělený na části**: 4 × 15 s pod svorkou 60 sekund.

Grafika a text neříkají totéž: obrázek ukazuje **kolik a kdy**, text říká,
**čeho se to týká a odkud to je**.

## Generátor

`_carousel_generator/strecink.py` + `_carousel_generator/svgart_strecink.py`.
Slajd 04 sahá po hotové `two_zone_scale` ze `svgart_kreatin_dose.py`, kterou nemění.
Žádný starý soubor se neupravoval, nová `Theme` nevznikla.
