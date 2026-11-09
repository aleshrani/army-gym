# Slovník gymu: čtyři zápisy z tréninku (v2) — poznámky
Datum: 14. 10. 2026, naplánovaný běh (středa), Aleš u toho nebyl.

## Volba tématu
Dodělán rozpracovaný „Slovník gymu" (copy z 16. 9., tehdy nešlo renderovat). Je to čistá
gymová řeč — papírek s plánem — a nepotřebuje instituci na slajdu. Texty přepsané podle
nového směru: z kickerů zmizelo „NSCA —", obálka mluví o papírku s plánem.
Původní složka `Army Gym carousel SLOVNIK GYMU` (starý copy s NSCA) zůstala beze změny.

## Barva
zeleno-bone (`GREEN_BONE`) — po zeleno-okrové (Tréninkový týden) a bone-zelené (Cardio).
Kontrast bone na zelené 8,1 : 1 (výpočet skriptu), tlumené (152,158,142) na zelené ≥ 4,3 : 1.

## CTA
Slajd 06: ULOŽ SI TO (referenční slovník; minule follow). Popisek: otázka. Věta: „AŤ ROZUMÍŠ TOMU, CO MÁŠ V PLÁNU."

## Čísla a zdroje (jen zde, na slajdech nejsou)
| Slajd | Číslo | Zdroj |
|---|---|---|
| 02 | 3 × 10 = tři série po deseti opakováních | NSCA, Essentials of Strength Training and Conditioning |
| 03 | 1RM = 100 %, ze kterého se počítají procenta | NSCA, Essentials… |
| 04 | tempo 3–0–2–0 (spouštění, pauza dole, zvedání, pauza nahoře) | NASM, Tempo training; n1.training Understanding Tempo |
| 05 | RIR 2 = RPE 8, RPE 10 = 0 opakování v záloze | Zourdos et al., JSCR 2016; Helms et al., SCJ 2016 |

Poctivě: WebSearch v tomhle běhu vrátil jen seznam odkazů bez textu (NASM, Human Kinetics,
n1.training, vitruve). Jde o definice a zavedené konvence, ne o sporná čísla, ale
konkrétní strany NSCA a znění Zourdos/Helms jsem v běhu neotevřel — Aleš nebo další běh
může ověřit.

## Grafika
02 řada bloků · 03 sloupec 100 % · 04 časová osa · 05 tabulka RPE. Generátor `slovnik2.py` + upravený `svgart_slovnik.py`
(popisky nad grafikou se nově zmenšují přes fit místo assertu; slovník dosud nebyl nikdy publikován).

## Kontrola
Na slajdech není instituce, „studie" ani „metaanalýza". Žádná cena, žádné vyvracení.
Drobnost: na slajdu 04 jsou popisky pauz u osy hustě vedle sebe — dá se doladit.
