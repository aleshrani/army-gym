# Carousel SPÁNEK — čtyři čísla a jejich zdroj (8/2026)

## Třetí revize: jedno téma

Slajd o převodu litr = kilogram vypadl — s regenerací souvisel jen volně, byl to převod
jednotek, ne spánek. Carousel se tím zúžil na **jedno téma: spánek** (délka, cykly,
složení noci, kofein) a doplnil ho slajd o podílech stadií spánku. Tím drží i pravidlo
ze skillu „jedno téma na carousel".

## Proč je provedení jiné

Zadání po dvou revizích: **jen obecná a podložená tvrzení, u kterých se nedá oponovat.**
První verze stála na doporučeních („kolik stačí", „co je lepší"), druhá na jednotlivých
studiích — a jednotlivou studii jde vždycky přebít jinou studií nebo vlastní zkušeností
(„mně kofein spát nebrání"). Tenhle carousel proto drží čtyři pravidla:

1. **Žádná jednotlivá studie jako nosič sdělení.** Slajd stojí buď na **stanovisku
   instituce** (AASM + Sleep Research Society, EFSA, ACSM), na **popisu instituce**
   (NINDS a cykly spánku), nebo na **definici a převodu jednotek** (litr vody = kilogram).
2. **Instituce je jmenovaná přímo v textu slajdu.** Kdo chce oponovat, oponuje jí.
3. **Žádné srovnání dvou postupů** — žádné „krátký vs. dlouhý", „dvakrát vs. jednou".
4. **Žádné „stačí", „musíš", „nejlepší".** Slajd říká, co která instituce uvádí,
   ne co má člověk dělat.

Vypadlo proti druhé verzi: tvorba bílkovin ve svalu po tréninku (jedna studie z roku
1997 na netrénovaných) a měření spánku po 400 mg kofeinu (jedna studie, 12 účastníků).
Nahradily je cykly spánku podle NINDS a stanovisko EFSA ke kofeinu.

## Barevná kombinace

**Zeleno-bone** — podklad `#303B29`, akcent i sazba bone `#D9D6C7`, tlumené `(152,158,142)`,
maskáč jen v odstínech zelené. Kombinace je monochromatická, takže hierarchii nese
velikost písma a **inverze** (bone plocha se zelenou sazbou: pilulka, sloupce, CTA na 06).

Spočítaný kontrast:

| Pár | Poměr | Limit |
|---|---|---|
| bone na zelené | 8,07 : 1 | ≥ 3 : 1 |
| zelená sazba na bone ploše | 8,07 : 1 | ≥ 4,5 : 1 |
| tlumené labely na zelené | 4,27 : 1 | minimum čitelnosti na zelené |

Pozn.: zásobník u zeleno-bone uváděl tlumené `#575E52`, to má na zelené jen 1,75 : 1
a je nečitelné. Použil jsem `(152,158,142)`, což je podle skillu `army-gym-grafika`
minimum na zelené a používá to i odsouhlasená série BÍLKOVINY.

## CTA logika

- Slajd 06: **follow** („SLEDUJ NÁS." v inverzi na bone ploše) — minule bylo na slajdu uložení.
- Popisek: **zprávy** (masáž u Kuby) — rotace otázka → zprávy → uložení.
- Popisek nepřepisuje obsah slajdů a přidává informaci, která ve vizuálu není.

## Čísla po slajdech

| Slajd | Číslo | Co přesně říká | Zdroj |
|---|---|---|---|
| 02 | 7 hodin a víc | doporučená délka spánku pro dospělé podle společného stanoviska | AASM & Sleep Research Society, *J Clin Sleep Med* 2015;11(6):591–592 |
| 03 | 90 až 110 minut | délka jednoho cyklu spánku, za noc jich dospělý projde čtyři až šest | NINDS, *Brain Basics: Understanding Sleep* |
| 04 | 20 až 25 % | podíl REM na celkové délce spánku u dospělého (lehký N1 + N2 ≈ 55 %, hluboký N3 ≈ 20 %) | Institute of Medicine, *Sleep Disorders and Sleep Deprivation* (2006), kapitola Sleep Physiology |
| 05 | 400 mg za den / 200 mg jednorázově | příjem, který podle EFSA nevzbuzuje obavy u zdravých dospělých (netýká se těhotných) | EFSA NDA Panel, *Scientific Opinion on the safety of caffeine*, EFSA Journal 2015;13(5):4102 |

Číslo ze slajdu 02 je v tabulce ověřených hodnot ve skillu `army-gym-brand`,
zbytek je nově dohledaný.

## Technika

Generátor je uložený v `Fotografie/_carousel_generator`:
`carousel_base.py` (nová `Theme` **GREEN_BONE**, nová metoda `data_slide_mono`
pro monochromatickou kombinaci a `plate_text` pro inverzi) + `svgart_regen.py`
(skála se zónou, řada bloků s částí jen v obtahu, dvě plochy s popiskem,
poměr 1 : 1; nepoužité funkce `vbars` a `timeline` v souboru zůstaly) + `regenerace.py`.
Staré funkce ani odsouhlasené série jsem neupravoval.
