# Cardio: jaké tempo a jak dlouho — poznámky (verze 2)

**1. 10. 2026 předěláno na pokyn Aleše.** Verze 1 z naplánovaného běhu 30. 9.
(tepová rezerva, přepočet na tepy, Borgova škála 6–20) byla „hrozně odborná,
normální člověk se v tom skoro ztratí". Leží v podsložce
`_verze1 - moc odborna (nepouzivat)`, generátor `cardio.py`.

## Co se změnilo

- Pryč je všechno, co si člověk musí spočítat nebo co potřebuje hodinky:
  procenta tepové rezervy, výpočet tepů, škála od 6 do 20.
- Místo toho jsou dvě věci, které pozná každý na první pokus: **stupnice námahy
  od 0 do 10** a **test mluvením**. Obojí uvádí ACSM ve své infografice o intenzitě (2020).
- Slovo „intenzita" je v textech nahrazené slovem **„tempo"**.
- Délka zůstala (minuty za den) a přibyl týden (150 min), protože to je pro začátečníka
  nejsrozumitelnější číslo. Je to stejné číslo jako v carouselu WHO — dvě instituce
  se shodují, takže si carousely neodporují.

## Barevná kombinace

**bone-zelená — nová, na přání Aleše:** podklad bone `#D9D6C7`, písmo i akcent hlavní
zelená `#303B29`, tlumené `#575E52`. Okr na bone se podle manuálu nepoužívá, takže
kombinace je jednobarevná a hierarchii drží velikost písma a inverze (zelené plochy
se světlým písmem). Maskáč v rozsahu `(206,203,187)`–`(225,222,209)` okolo bone,
šrafování zelenou při krytí 0,06. Přidáno jako `BONE_GREEN` v `carousel_base.py`
(nic stávajícího se neměnilo, záloha `_zaloha_carousel_base_2026-10-01.py`).

Kontrast (spočítaný): zelená na bone 8,07 : 1 · bone na zelené ploše 8,07 : 1 ·
`#575E52` na bone 4,60 : 1 · zelená na nejsvětlejší a nejtmavší maskáčové ploše
8,73 a 7,23 : 1.

## CTA logika

- Téma je referenční → **uložení** na slajdu 06 („AŤ TO MÁŠ PO RUCE NA CARDIU.").
  Z „na páse" se stalo „na cardiu", aby věta nepředpokládala konkrétní stroj.
- V popisku **otázka** („Zvládneš na cardiu ještě povídat, nebo už jen funíš?").
- Minule (co má kolik bílkovin) follow na slajdu a uložení v popisku — nekoliduje.

## Čísla po slajdech

| Slajd | Číslo | Co přesně zdroj uvádí | Zdroj |
|---|---|---|---|
| 02 | 3–4 z 10 = střední tempo, 5–7 = vysoké | „Moderate intensity exercise is targeting an RPE of 3-4", „Vigorous exercise is an RPE of 5-7" | ACSM, Zuhl 2020, Tips for Monitoring Aerobic Exercise Intensity |
| 03 | celé věty = střední tempo, pár slov = vysoké | „Steady conversation is associated with moderate intensity aerobic exercise", „Vigorous intensity is an exercise intensity where only a few words are sustainable" | tamtéž |
| 04 | 30–60 min za den střední, 20–60 min vysoké | „30–60 min/d (150 min/wk) of purposeful moderate exercise, or 20–60 min/d (75 min/wk) of vigorous exercise" | ACSM, Garber et al., MSSE 2011, tabulka 2 |
| 05 | 150 min týdně střední, 75 min vysoké | tatáž věta | tamtéž |

Ukázka rozhovoru v bublinách na slajdu 03 je vymyšlená ilustrace, ne citát.

## Grafiky (každý slajd jiný typ)

02 řada bloků 0–10 se dvěma pásmy · 03 dvě bubliny s ukázkou řeči · 04 vodorovné bary ·
05 pás rozdělený na pět dílů po 30 minutách. Nové funkce v `svgart_cardio2.py`,
generátor `cardio2.py` (`python3 cardio2.py "<cílová složka>"`; lokálně
`render_local.py cardio2 "<cílová složka>"`).
