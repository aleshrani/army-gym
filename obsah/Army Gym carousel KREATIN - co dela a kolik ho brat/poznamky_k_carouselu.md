# Carousel KREATIN: CO DĚLÁ A KOLIK HO BRÁT — interní poznámky

Datum: 2. 9. 2026 · šest slajdů 1080 × 1350.

**Nahrazuje díly KREATIN A (co o něm víme) a KREATIN B (jak ho brát)** — Alešovo
rozhodnutí 9/2026. Ty dva díly téma rozdělily a ani jeden neměl přínos i dávku
pohromadě. Zůstávají na disku, na feed už nejdou.

**Zadání k tomuto kusu:** má mluvit ke gymratovi — přínos a suplementace, ne obaly,
předpisy ani fyziologie pro fyziologii. A **dávka přepočítaná na tělesnou hmotnost**,
ne jedna odměrka pro všechny.

## Barevná kombinace

**černo-zlatá** (`BLACK_GOLD`): podklad `#000000`, akcent gold `#B08C45`,
sazba bone `#D9D6C7`, tlumené `#575E52`. Kreatinová řada ji drží napořád
(výjimka z rotace, schváleno 9/2026).

Spočítaný kontrast (ne odhad):

| Kombinace | Poměr | Limit |
|---|---|---|
| gold na černé | 6,68 : 1 | ≥ 3 : 1 |
| černá na gold ploše | 6,68 : 1 | ≥ 4,5 : 1 |
| bone na černé | 14,39 : 1 | — |
| tlumené `#575E52` na černé | 3,13 : 1 | jen malé popisky grafiky |

Popisek „+ 10 AŽ 20 %" na slajdu 03 leží **v akcentní ploše**, proto je v barvě
podkladu — 6,68 : 1, nad limitem 4,5 : 1.

## CTA logika

- **Slajd 06: uložení** — „PŘEPOČTI SI TO NA SVOJI VÁHU." + „ULOŽ SI TO."
  Věta nad plochou vychází z tématu (dávka podle váhy), ne z bariéry.
- **Popisek: otázka** — „Kolik gramů ti vyjde na tvoji váhu?" Nekryje se se slajdem 06.
- Popisek nemá žádné číslo ani dávku, jen lidskou větu a otázku.

## Čísla po slajdech

Všechno z jednoho dokumentu: **ISSN position stand ke kreatinu, JISSN 2017,
Kreider et al.** Ověřeno v plném textu.

| Slajd | Číslo | Doslovný podklad |
|---|---|---|
| 02 | zásoba ve svalu stoupne o 20 až 40 % | „dietary supplementation of creatine serves to increase muscle creatine and PCr by 20–40%"; z jídla je zásoba nasycená na 60–80 % |
| 03 | výkon po nasycení vyšší o 10 až 20 % | „After creatine loading, performance of high intensity and/or repetitive exercise is generally increased by 10–20% depending on the magnitude of increase in muscle PCr" |
| 04 | nasycení 0,3 g na kilo denně, 5 až 7 dní, ve čtyřech porcích | „ingest 5 g of creatine monohydrate (or approximately 0.3 g/kg body weight) four times daily for 5–7 days"; protokol 0,3 g/kg/den 5 dní je v dokumentu citovaný i u Greenwooda |
| 05 | udržování 3 až 5 g denně, u větších sportovců 5 až 10 g | „creatine stores can generally be maintained by ingesting 3–5 g/day, although some studies indicate that larger athletes may need to ingest as much as 5–10 g/day" |

Přepočty na slajdu 04 (0,3 g/kg, od 50 do 100 kg po pěti kilech, zadání Aleše 9/2026):
50 → 15 g · 55 → 16,5 g · 60 → 18 g · 65 → 19,5 g · 70 → 21 g · 75 → 22,5 g ·
80 → 24 g · 85 → 25,5 g · 90 → 27 g · 95 → 28,5 g · 100 → 30 g.
Gramáž se v generátoru počítá, nezadává se ručně — kdyby se měnil rozsah nebo krok,
stačí upravit `range(50, 101, 5)` v `kreatin_dose.py`.

## Na co si dát pozor při další revizi

- Na slajdu 02 je „+20 až 40 %" **relativní nárůst zásoby**, ne doplnění do sta
  procent. Grafika to proto kreslí jako **prodloužení pásu o třetinu jeho délky**,
  ne jako dolití zbytku nádoby — jinak by se to dalo rozporovat.
- ISSN uvádí udržovací dávku 3–5 g/den, ale citovaný protokol pracuje
  s 0,03 g/kg/den, což u 85 kg dává 2,55 g. **Ta dvě čísla se nemíchají do jedné
  věty**, na slajdu 05 je proto jen 3–5 g a 5–10 g u větších sportovců.
- Slovo „nejrychleji" a „nejlepší" v textech není, i když ISSN mluví o „most
  effective way" — brand to zakazuje.

## Grafika

Nové funkce v `svgart_kreatin_dose.py`, série v `kreatin_dose.py`.
Staré `svgart_*` soubory se nesahaly. Čtyři různé typy:

- 02 pás zásoby a jeho prodloužení, s rozpětím pod ním (`stacked_gain`)
- 03 dva sloupce, výchozí v obtahu a po nasycení plochou, se svorkou rozdílu
  a popiskem uvnitř plochy (`uplift_columns`)
- 04 dvousloupcová tabulka přepočtu na tělesnou hmotnost, jedenáct řádků
  (`weight_table_wide`; jednosloupcová `weight_table` zůstala v souboru nezměněná,
  na tři až čtyři řádky se pořád hodí)
- 05 osa v gramech s hlavní zónou v ploše a druhou zónou v obtahu (`two_zone_scale`)

## Historie zahozených pokusů (poučení je v zásobníku)

1. **VODA A POT** (ACSM, EFSA) — fyziologická čísla o vlastním těle jsou sporná
   i tehdy, když je uvádí instituce.
2. **KREATIN NA OBALU** (směrnice 2002/46/ES, nařízení 432/2012) — předpisové téma
   je pro lidi, co cvičí, úřední.
3. **KREATIN V JÍDLE** (obsah v mase, podíl ve svalu) — gymratovi to nic nedá,
   téma se vyhýbalo tomu, co ho zajímá: přínos a dávka.

**Souhrnné poučení:** institucionální nosič drží dál, ale **téma musí být to, co
člověk v gymu reálně řeší.** U doplňku to znamená přínos a dávkování, ne obal,
ne obsah v jídle a ne fyziologie sama pro sebe.
