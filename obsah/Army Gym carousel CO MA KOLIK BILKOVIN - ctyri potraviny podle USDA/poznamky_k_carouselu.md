# Co má kolik bílkovin: čtyři potraviny podle USDA — poznámky

Testovací naplánovaný běh 26. 9. 2026 (ruční spuštění po vytvoření úlohy).
**Téma vybral Claude** — Aleš u toho nebyl.

## Proč tohle téma

- V zásobníku je dvakrát jako kandidát: „Co má kolik bílkovin — jen tabulková data
  USDA, bez doporučení, kolik jich kdo má jíst." Bílkoviny jsou mezi chtěnými tématy.
- Carousel o bílkovinách z 8/2026 řešil dávku (kolik, kdy). Tabulku potravin neměl.
- Nosič je databáze USDA, jmenovaná na každém slajdu. Čísla jsou tabulková data
  o potravině, ne o lidském těle (filtr 6), a nic se nedoporučuje.
- Žádné rovnítko mezi potravinami („5 vajec = 100 g kuřete") ani mezi živinami.

## ⚠️ Oprava ověřeného čísla ve skillu

Ve skillu `army-gym-brand` (sekce 8) stojí **„Tvaroh polotučný ~12 g / 100 g — USDA"**.
USDA tvaroh v databázi nemá. Nejbližší položka je cottage 2 % a ta má
**11,81 g na porci 4 oz (113 g), tedy asi 10,4 g na 100 g** (USDA NAL, tabulka
bílkovin). Dvanáctka je nejspíš hodnota na porci, ne na 100 g. Proto je v carouselu
**cottage s 10 g** místo tvarohu. **Doporučuju řádek ve skillu opravit.**

Tuňák ve vlastní šťávě vypadl, protože USDA má dvě verze položky (19,4 a 25,5 g)
a číslo by šlo rozporovat.

## Barevná kombinace

**zeleno-okrová** (`#303B29` + `#F5AD17`) — podle zásobníku další na řadě po
černo-zlatém carouselu o nabírání svalů.
Kontrast (spočítaný): okr na zelené 6,10 : 1 · zelená na okrové ploše 6,10 : 1 ·
bone na zelené 8,07 : 1 · tlumené na zelené 4,27 : 1.

## CTA logika

- Téma je referenční (tabulka, kterou chce mít člověk po ruce) → uložení.
- Minule (nabírání svalů) bylo uložení na slajdu 06 → podle poučení z nakopávače
  se uložení **přesouvá do popisku** a na slajd 06 jde **follow** („SLEDUJ NÁS.").
- Věta na slajdu 06: „AŤ VÍŠ, CO MÁŠ NA TALÍŘI." — k tématu, neopakuje žádnou z použitých.

## Čísla po slajdech

| Slajd | Číslo | Položka v USDA FoodData Central | Hodnota |
|---|---|---|---|
| 02 | 31 g / 100 g | Chicken, broilers or fryers, breast, meat only, cooked, roasted | 31,0 g (ověřeno už dřív, tabulka ve skillu) |
| 03 | 6 g / vejce | Egg, whole, raw, fresh — 1 large (50 g) | 6,28 g (USDA NAL, tabulka bílkovin) |
| 03 | 13 / 19 / 25 g | součet za 2 / 3 / 4 vejce | 6,28 × počet, zaokrouhleno |
| 04 | 10 g / 100 g | Cheese, cottage, lowfat, 2% milkfat | 11,81 g / 113 g = 10,4 g / 100 g |
| 04 | 16 / 21 g | 150 g / 200 g cottage | přepočet z 10,45 g / 100 g |
| 05 | 9 g / 100 g | Lentils, mature seeds, cooked, boiled, without salt | 9,02 g (ověřeno dřív) |
| 05 | 25 g / 100 g | Lentils, raw | 24,63 g |

Vejce: USDA „large" je 50 g bez skořápky; evropské M (53–63 g ve skořápce) má bez
skořápky zhruba totéž, proto je na slajdu „zhruba odpovídá".

## Grafiky (každý slajd jiný typ)

02 pás rozdělený na části · 03 sloupky z bloků (jeden blok = jedno vejce) ·
04 tabulka se zvýrazněným řádkem · 05 vodorovné bary (suchá a vařená).
Nové funkce v `svgart_talir.py`, generátor `talir.py`. Existující soubory beze změny.
