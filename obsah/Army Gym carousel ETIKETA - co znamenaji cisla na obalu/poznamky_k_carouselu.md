# Army Gym — carousel ETIKETA: na co se dívat a co to znamená

Vyrobeno 26. 8. 2026.

## Co se změnilo proti první verzi

První verze stavěla na převodních faktorech z přílohy XIV a měla slajd, kde stálo
**1 g bílkovin = 1 g sacharidů**. Rovnítko mezi dvěma živinami vypadá jako tvrzení,
že jsou zaměnitelné — a to je přesně ta diskuze, které se vyhýbáme. Slajd i celý
přístup vypadly.

Nová verze je **praktická**: kde se na obalu dívat, co která věc znamená a co musí
splnit nápis na přední straně. Každý slajd stojí na předpisu, který je na slajdu
jmenovaný, takže tam není nic k rozporování — jsou to podmínky, které výrobek
buď splňuje, nebo ne.

Funkce `equal_two` (dvě plochy s rovnítkem) je z generátoru odstraněná, aby se
omylem nepoužila znovu. Je to poznamenané i v hlavičce `svgart_etiketa.py`.

## Barevná kombinace

**Zeleno-okrová** (`GREEN_OKR`) — podle rotace byla na řadě, předchozí série byla
černo-okrová. Podklad `#303B29`, akcent `#F5AD17`, sazba bone `#D9D6C7`,
tlumené `(152, 158, 142)`. Maskáč v rozsahu `#252C1D`–`#3B4834`.

Spočítaný kontrast (ne odhad):

| Dvojice | Poměr | Požadavek |
|---|---|---|
| okr na zelené | 6,10 : 1 | ≥ 3 : 1 ✓ |
| zelená na okrové ploše | 6,10 : 1 | ≥ 4,5 : 1 ✓ |
| bone na zelené | 8,07 : 1 | ✓ |
| tlumené na zelené | 4,27 : 1 | ✓ |

## CTA logika

**CTA se volí podle tématu carouselu, ne podle rotace.** Rotace je jen pojistka proti
tomu, aby se dvakrát po sobě neopakovalo totéž.

- **Slajd 06: uložení** („ULOŽ SI TO." + „AŤ TO MÁŠ PO RUCE V OBCHODĚ.") — tohle je
  obsah, který si člověk ukládá, aby ho měl u regálu. Uložení sem sedí líp než follow.
- **Popisek: otázka** („Co na obalu čteš jako první ty?") — popisek ke carouselu
  komentuje jen téma, ne trenéra ani službu (zadání klienta 8/2026, zapsané
  do skillu `army-gym-brand`, sekce 4.3). První verze nabízela Zuzku a jídelníček
  na míru — to z popisku vypadlo.

## Čísla po slajdech

**Carousel má sedm slajdů** — rozšířený o tuk a o vysvětlení nasycených mastných
kyselin (zadání 8/2026). `carousel_base.py` má patičku napevno na šest, takže
`etiketa.py` má vlastní `body_block()` se stejným rastrem a s `footer(idx, 7)`.
Základ se kvůli tomu neměnil.

| Slajd | Číslo | Co přesně říká | Zdroj |
|---|---|---|---|
| 02 | 1. místo v seznamu | složení je seřazené sestupně podle hmotnosti, takže první surovina je v balení zastoupená nejvíc | nařízení (EU) 1169/2011, článek 18 |
| 03 | 4,184 kJ | jedna kilokalorie; energie se na obalu uvádí v obou jednotkách, proto jsou tam dvě čísla | nařízení (EU) 1169/2011, příloha XV; definice kilokalorie |
| 04 | 20 % | podmínka pro nápis „s vysokým obsahem bílkovin"; u nápisu „zdroj bílkovin" je to 12 % | nařízení (ES) 1924/2006, příloha |
| 05 | 3 g / 100 g | podmínka pro nápis „s nízkým obsahem tuku"; „bez tuku" je 0,5 g / 100 g. U tekutin platí 1,5 g / 100 ml (u polotučného mléka 1,8 g) — na slajd se vešlo jen „u tekutin jsou nižší" | tamtéž |
| 06 | řádky „z toho" | kde se v povinné tabulce dívat: nasycené mastné kyseliny jsou částí tuků, cukry částí sacharidů. Definice nasycených: mastné kyseliny bez dvojné vazby | nařízení (EU) 1169/2011, článek 30 a příloha I |

Kontrola převodu na slajdu 03: 2 000 ÷ 4,184 = 478,0 kcal. Sedí.

### Co se na slajdech 4 a 5 opravovalo

- **Slajd 04 vypadal jako obecné doporučení** — „20 % energie z bílkovin" se dalo
  číst tak, že tolik má mít každé jídlo. Teď je v grafice první ten nápis
  („S VYSOKÝM OBSAHEM BÍLKOVIN") a pás pod ním je podmínka pro něj. Nadpis zní
  „PODMÍNKA PRO TEN NÁPIS", ne „energie z bílkovin".
- **Slajd o cukrech měl grafiku a text o tomtéž** — obojí vypisovalo hranice pro
  nápisy o cukrech. Teď grafika ukazuje **kde** se dívat (povinná tabulka se
  zvýrazněnými řádky „z toho") a text říká **co ty řádky znamenají**.
- **Chyběl tuk a nasycené mastné kyseliny** — carousel se proto rozšířil na sedm
  slajdů. Tuk má vlastní slajd s podmínkami pro nápis, nasycené mastné kyseliny
  jsou vysvětlené na slajdu o řádcích „z toho" (definice z přílohy I nařízení).

Podmínky ze stejné přílohy, které se dají použít příště: „bez cukrů" 0,5 g / 100 g ·
„s nízkým obsahem cukrů" 5 g / 100 g · „zdroj vlákniny" 3 g / 100 g ·
„s vysokým obsahem vlákniny" 6 g / 100 g · „s nízkým obsahem nasycených tuků"
součet nasycených a trans nejvýš 1,5 g / 100 g · „light" znamená snížení
nejméně o 30 %.

## Technika

Nové soubory (staré generátory se neměnily):

- `svgart_etiketa.py` — `desc_bars` (sestupná řada pruhů = seznam složení),
  `unit_pair` (táž hodnota ve dvou jednotkách), `share_bar` (nápis z obalu a pod ním
  podmínka jako podíl na energii), `nutri_rows` (povinná tabulka se zvýrazněným
  řádkem), `claim_rows` (nápis a hranice — v téhle sérii nakonec nepoužité)
- `etiketa.py` — sestava šesti slajdů

`carousel_base.py` beze změny, `GREEN_OKR` v něm už byl.
