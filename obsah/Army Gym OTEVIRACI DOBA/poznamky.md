# Otevírací doba — interní poznámky

Datum: 3. 9. 2026 · dva kusy ze stejné sazby.

| Soubor | Rozměr | Kam |
|---|---|---|
| `oteviraci_doba_feed_1080x1350.png` | 1080 × 1350 | příspěvek do feedu |
| `oteviraci_doba_story_1080x1920.png` | 1080 × 1920 | story a highlights |
| `plakat_oteviraci_doba_A4.pdf` | 210 × 297 mm, 300 DPI | tisk na zeď v gymu |
| `plakat_oteviraci_doba_A3.pdf` | 297 × 420 mm, 300 DPI | tisk na zeď v gymu |
| `plakat_oteviraci_doba_A2.pdf` | 420 × 594 mm, 300 DPI | tisk na zeď v gymu |
| `plakat_oteviraci_doba_A3_300dpi.png` | 3508 × 4960 px | kdyby tiskárna nechtěla PDF |

## Časy (zadání Aleše, 9/2026)

| Dny | Doba |
|---|---|
| pondělí — středa | 7:00 – 21:00 |
| čtvrtek — pátek | 7:00 – 20:00 |
| sobota — nedělě | 8:00 – 20:00 |

Starší údaj Po–Pá 7:00–20:00 byla **prázdninová doba**. Na armygym.cz už je
přepsaná. Ve skillu `army-gym-brand` (sekce 9) pořád visí ta prázdninová —
tam je potřeba ji opravit. Aktuální verze je v `_fakta_o_provozu.md`.

## Barevná kombinace: zeleno-bone

**Důvod:** ve stejný den vychází černo-zlatý carousel o kreatinu, takže tenhle
post nesmí mít stejný podklad, jinak se ve feedu splyne. Zeleno-bone je
monochromatická a čistá — hierarchie jde velikostí a jednou inverzí
(bone plocha se zelenou sazbou na CTA).

- podklad hlavní zelená `#303B29`, maskáč jen v odstínech zelené
  (`#252C1D`–`#3B4834`), šrafování černé při krytí 0,09
- sazba i akcent bone `#D9D6C7`, tlumené `(152,158,142)`

Spočítaný kontrast (ne odhad):

| Kombinace | Poměr | Limit |
|---|---|---|
| bone na zelené | 8,07 : 1 | ≥ 4,5 : 1 |
| zelená na bone ploše (CTA) | 8,07 : 1 | ≥ 4,5 : 1 |
| tlumené na zelené | 4,27 : 1 | jen dny, adresa a linky |

## Zahozené verze

1. **zeleno-okrová s maskáčem** — první pokus, Aleš chtěl zkusit jinou kombinaci.
2. **okrová plotna** — Aleš ji **zakázal úplně**, i pro budoucí výstupy.
   Zapsáno v `_grafika_pravidla_doplnky.md`, protože skill `army-gym-grafika`
   ji pořád uvádí jako povolenou.

## Logo

Na Alešovo přání **výrazně větší**: feed šířka 300 (běžný post má 180),
story 330. Bone logo leží přímo na zelené (8,07 : 1), takže nepotřebuje
žádný pás pod sebou — na okru by zmizelo (1,32 : 1), což byl jeden z důvodů,
proč měla plotna zelenou hlavičku.

## Sazba

- Časy nesou hlavní velikost a mají **společnou velikost písma** přes všechny tři
  řádky, aby řada nebyla rozbitá. Dny jdou menší a tlumeně, pod každým řádkem linka.
- **Linka pod řádkem se počítá ze skutečné spodní hrany glyfů** (`font.getbbox`),
  ne z velikosti písma. První verze používala odhad `velikost × 1,18`, což u času
  o velikosti 92 sázelo linku o dvacet jednotek nízko a zasahovala do dne
  na dalším řádku. Teď je pod glyfy 24 jednotek a `assert` kontroluje, že mezi
  linkou a dalším řádkem zůstane aspoň 20 jednotek.
- Jedno sdělení na grafiku — žádný výčet služeb, žádná cena.
- **Story bezpečné zóny drží:** obsah končí na 1589, spodních 320 px zůstává
  prázdných. Ověřeno `assert`em, stejně jako to, že logo neleze do titulku.
- CTA „ULOŽ SI TO." vychází z tématu: otevírací doba je referenční údaj,
  který si člověk chce mít po ruce.

## Plakát do gymu

Zadání Aleše (9/2026): visí lokálně v gymu. Z toho plynou tři rozdíly proti postu:

- **žádné CTA** — kdo to čte, už uvnitř je, takže „ulož si to" tam nemá co dělat
  (škála CTA, stupeň 1 = žádné);
- **žádná adresa ani telefon** — jedno sdělení dominuje, navigační údaje jsou
  na plakátu uvnitř gymu balast. Zůstalo jen `ARMYGYM.CZ` v patičce;
- **maskáč ztlumený na 45 %** — na velkém formátu je v plné sytosti výraznější
  proti sazbě než na příspěvku a plocha pak působí rušivě.

Formát je A na výšku (poměr 1 : √2), navrženo v 1000 × 1414 designových
jednotkách, takže se dá vytisknout v jakékoli velikosti. Hotové jsou A4, A3 a A2
ve **300 DPI**; skutečné DPI kontroluje `assert`, aby z náhledu omylem nevyšlo PDF
s nepoužitelným rozlišením.

**Výška písma proti odstupu** (pravidlo ze skillu: vzdálenost v metrech ÷ 300 =
cm výšky písmene): čas má na A3 asi 3 cm, tedy čitelný z devíti metrů,
na A4 asi 2,1 cm, tedy ze šesti. Na zeď v gymu bohatě stačí A3.

## Popisek

Hook je na návrat z prázdnin („zpátky na značkách"), tělo nese časy lidsky
a „těšíme se na vás", CTA je uložení. Popisek nemá hashtagy, tři emoji,
žádnou cenu a končí značkou a místem.

## Technika

`postbase.py` — plátno `Post` pro formáty s jinou výškou než carousel.
**`carousel_base.py` se nesahalo**, jen se z něj importuje paleta, `Theme`
a výpočet kontrastu. Sazba je v `oteviracka_bone.py`; kdyby se doba měnila,
stačí přepsat `ROWS`.

Soubor `oteviracka.py` (první zeleno-okrová verze) zůstal v generátoru jako
záloha sazby. `oteviracka_okr.py` je smazaný — plotna je zakázaná.
