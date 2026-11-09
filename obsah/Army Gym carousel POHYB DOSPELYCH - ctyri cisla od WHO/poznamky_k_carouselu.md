# Army Gym — carousel POHYB DOSPĚLÝCH: čtyři čísla přímo od WHO

Vyrobeno 26. 8. 2026 automatickým středečním během. Aleš u toho nebyl, téma jsem
tedy vybral sám ze zásobníku kandidátů — **„Doporučení WHO k pohybu dospělých"**.
Je to institucionální varianta tématu „frekvence cvičení", které Aleš chtěl a které
v původní podobě vypadlo právě proto, že stálo na doporučeních od nás a na srovnáních.
Tady nosí každý slajd WHO, která je na slajdu jmenovaná.

## Barevná kombinace

**Černo-okrová** (`BLACK_OKR`) — podle rotace v zásobníku byla na řadě.
Podklad `#000000`, akcent `#F5AD17`, sazba bone `#D9D6C7`, tlumené `#575E52`.
Maskáč v úzkém rozsahu `#050505`–`#15170F`, šrafování `#26261F` při krytí 0,26.

Spočítaný kontrast (ne odhad):

| Dvojice | Poměr | Požadavek |
|---|---|---|
| okr na černé | 10,87 : 1 | ≥ 3 : 1 ✓ |
| černá na okrové ploše | 10,87 : 1 | ≥ 4,5 : 1 ✓ |
| bone na černé | 14,39 : 1 | ✓ |
| tlumené `#575E52` na černé | 3,13 : 1 | drobné popisky, stejně jako u odsouhlasené série KREATIN |

## CTA logika

- **Slajd 06: uložení** („ULOŽ SI TO.") — podle rotace, naposledy byl na slajdu follow.
- **Popisek: otázka** („Kolik dní v týdnu se hýbeš ty?").
  Rotace popisků měla na řadě uložení, jenže uložení je na slajdu 06 a popisek
  nesmí opakovat CTA z posledního slajdu. Bere se tedy další v pořadí, otázka.
  Poslední popisek měl zprávy, takže se ani neopakuje.
  **Další popisek na řadě: zprávy.**

## Čísla po slajdech

| Slajd | Číslo | Co přesně říká | Zdroj |
|---|---|---|---|
| 02 | 150 až 300 minut za týden | středně intenzivní aerobní pohyb pro dospělé | WHO 2020 Guidelines on Physical Activity and Sedentary Behaviour, doporučení pro dospělé 18–64; Bull et al., Br J Sports Med 2020 |
| 03 | 2 dny v týdnu a víc | posilování všech hlavních svalových skupin ve střední nebo vyšší intenzitě | tamtéž |
| 04 | 3 dny v týdnu a víc | pestrý pohyb se zaměřením na funkční rovnováhu a sílu, dospělí nad 65 let | tamtéž, sekce pro starší dospělé |
| 05 | 10 minut | minimální délka bloku, kterou doporučení do roku 2020 obsahovalo a od roku 2020 už ne | tamtéž; WHO 2020 uvádí, že se počítají bloky jakékoli délky |

Všechna čtyři čísla jsou z jednoho dokumentu WHO, takže na slajdu vždy stojí instituce,
ne jednotlivá studie. Žádné srovnání dvou postupů, žádné „stačí / musíš / nejlepší",
slovo „metaanalýza" se nikde neobjevuje.

## Technika

Nové soubory (staré generátory se neměnily):

- `svgart_who.py` — nové datové grafiky: `scale_range` (skála s vyznačeným rozsahem),
  `week_blocks` (řada dnů, část plná), `label_plates` (dvě akcentní plochy s pojmem),
  `segments_sum` (pás poskládaný z bloků různé délky)
- `who_pohyb.py` — sestava šesti slajdů

`carousel_base.py` zůstal beze změny, `BLACK_OKR` v něm už byl připravený.

## Co je potřeba doříct

Téma vybral generátor bez Aleše. Když by radši jinou z variant, na řadě zůstávají
„Co znamenají čísla na etiketě" (Atwaterovy faktory) a „Kofein: co o něm říká EFSA".
