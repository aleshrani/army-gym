# Simulace času večera – Vánoční párty Army Gym (8. 10. 2026)

Časová simulace celého večera od srazu po vyhlášení: bloky 17:00–18:30 a 19:30–21:00, rotace týmů bez prodlev (tým i začíná na stanici i a po každém kole jde na stanici o jedna vyšší), 20 000 nasimulovaných večerů (Monte Carlo) a jeden detailní běh. Simulace měří čas, ne výkony týmů (pravidla a karty ověřila starší simulace v simulace-vecera.md). Všechny vstupy jsou odhady a ladí se na zkoušce, viz Předpoklady níž.

## Výsledek: jak dlouho akce trvá

- Od srazu 16:30 do konce vyhlášení: **5 h 14 min (konec 21:44, v 90 % případů do 21:47)**.
- Soutěž sama od 17:00 do konce: asi 4 h 45 min.
- Bloky drží přesně: blok 1 končí 18:30, blok 2 21:00. Posouvá se jen finále a vyhlášení: finále 21:08–21:28, vyhlášení do 21:44.
- Start bloku 2 v 19:30 se opozdí jen v 1 % případů (přestavba gymu stíhá), přestávka 60 min má rezervu.
- Kdo odejde ve 21:00, přijde o finále (to je asi 29 % všech bodů) a o vyhlášení. Proto jsou tombola a část cen jen pro přítomné (návrh v program-novorocni-party.md, sekce 10).

## Časový plán

| Čas | Co |
|---|---|
| 16:30 | Sraz (příchod, drinky, barevné pásky) |
| 16:45 | Odhalení týmů |
| 16:50 | Briefing, kapitáni táhnou Vánoční kila, tabulky kol |
| 16:58 | Týmy na svých stanicích |
| 17:00–18:30 | Blok 1, 6 kol po 15 min (START 17:05, 17:20, 17:35, 17:50, 18:05, 18:20, STOP o 10 min později) |
| 18:30–19:30 | Přestávka, jídlo, ~18:35 losování Novoročních karet, počítání bloku 1 (hotovo ~18:50), přestavba gymu (hotovo ~19:10) |
| 19:30–21:00 | Blok 2, 6 kol po 15 min (START 19:35, 19:50, 20:05, 20:20, 20:35, 20:50) |
| 21:00–21:08 | Rozhodčí na plank, lístky Zlatého souboje a Rošády, host dopočítá blok 2 |
| 21:08–21:28 | Finále, 5 soubojů (plank, strop 3 min, 34 % soubojů dojde do stropu) |
| 21:28–21:44 | Součet, vyhlášení, ceny |

Kolo 15 min: STOP (konec hry a zároveň signál k přesunu) → zápis výsledku a podpis kapitána → přesun → vysvětlení na stanici → START (hra 10 min). Na zápis, přesun a vysvětlení zbývá 5 min.

## Rotace (tým i začíná na stanici i)

Nikdo na nikoho nečeká: v každém kole jsou všech 6 týmů na 6 různých stanicích, každý tým projde všech 6 stanic bloku právě jednou (ověřeno ve skriptu). Tým 6 začíná na stanici 6 a pak jde na 1.

### Blok 1
| Tým | Kolo 1 | Kolo 2 | Kolo 3 | Kolo 4 | Kolo 5 | Kolo 6 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 3 | 4 | 5 | 6 |
| 2 | 2 | 3 | 4 | 5 | 6 | 1 |
| 3 | 3 | 4 | 5 | 6 | 1 | 2 |
| 4 | 4 | 5 | 6 | 1 | 2 | 3 |
| 5 | 5 | 6 | 1 | 2 | 3 | 4 |
| 6 | 6 | 1 | 2 | 3 | 4 | 5 |

### Blok 2
| Tým | Kolo 1 | Kolo 2 | Kolo 3 | Kolo 4 | Kolo 5 | Kolo 6 |
|---|---|---|---|---|---|---|
| 1 | 7 | 8 | 9 | 10 | 11 | 12 |
| 2 | 8 | 9 | 10 | 11 | 12 | 7 |
| 3 | 9 | 10 | 11 | 12 | 7 | 8 |
| 4 | 10 | 11 | 12 | 7 | 8 | 9 |
| 5 | 11 | 12 | 7 | 8 | 9 | 10 |
| 6 | 12 | 7 | 8 | 9 | 10 | 11 |

## Co simulace ukázala

**1. Kolo 12 min (původní plán) nestačí, 15 min je minimum.** Mimo samotnou hru (zápis, přesun, vysvětlení) tým průměrně potřebuje 5,1 min. Při tvrdé sirénách pak týmy ztrácejí hrací čas:

| Kolo | Ztráta hry na tým a blok | v 90 % případů do | Stanic, které kolo přetáhnou |
|---|---|---|---|
| 12 min | 13,2 min | 14,7 min | 92 % |
| 13 min | 8,0 min | 9,3 min | 81 % |
| 14 min | 3,8 min | 4,7 min | 58 % |
| **15 min** | **1,2 min** | **1,8 min** | **28 %** |
| 16 min | 0,2 min | 0,5 min | 7 % |

**2. Sirény musí být tvrdé.** Kdyby se čekalo na nejpomalejší stanici, jeden blok by trval průměrně 94,8 min (v 90 % případů do 97,2 min), takže by přetekl okno 90 min o ~5 min a za večer o ~10 min. Tvrdá STOP a START siréna drží bloky přesně, cena je ~1,2 min hry na tým.

**3. Čas mimo hru je to, na čem to stojí.** Citlivost ztráty hrací doby na tým a blok: o 0,5 min kratší než odhad 0,6 min, základ 1,2 min, o 0,5 min delší 2,2 min, o 1 min delší 3,8 min. Pomocník na stanicích s delším resetem (3, 8, 9, 11), který píše zápis a resetuje za rozhodčího, srazí ztrátu na 0,3 min. Karta stanice s vysvětlením do 1 min dělá totéž. Zkouška změří skutečné číslo.

**4. Opozdilci.** V modelu přijdou po 17:00 průměrně 3 z 30 lidí a aspoň jeden téměř vždy. Pravidlo „v 17:00 se začíná, nečeká se“ drží start 17:00 a konec 21:44. Kdyby se čekalo na posledního, blok 1 by začal průměrně v 17:28 (90 % do 17:34), 27 lidí by čekalo půl hodiny, přestávka by se zkrátila z 60 na ~35 min, a konec by byl 21:49, ve 10 % případů až 22:03 a po 22:14 ve 1 %. Proto je na plakátu sraz 16:30 a věta, že tým začne bez opozdilce.

**5. Kratší přestávka by večer zkrátila, ale s rizikem.** Start bloku 2 v 19:15 (přestávka 45 min) dá konec ~21:30, ale v ~22 % případů se start opozdí (průměrně o ~1 min), protože přestavba gymu (odhad 38 ± 9 min) a počítání bloku 1 nestíhají. Start 19:00 už se opozdí v 82 % případů o ~9 min. Doporučení: nechat 19:30, případně 19:15 až po zkoušce přestavby.

## Předpoklady (odhady k ověření na zkoušce)

- Čas mimo hru na stanici (zápis + přesun + vysvětlení): průměr 5,1 min, směrodatná odchylka 1,0 min. Přesun 0,4–2 min, vysvětlení 0,6–3 min (+0,8 min u stanic s fíglem 2, 8, 9, 11, +0,4 min když tým hraje kartu), zápis a reset 0,8–3 min (+0,7 min u stanic 3, 8, 9, 11).
- Délka hry: stanice 2, 5, 6, 7, 12 plných 10 min, ostatní o něco kratší (Vis 7,5, Potopa 9, Bench 8,5, Drž hubu 8,5, Útěk z šatny 8,5 ± 2, Střílení 9, Minové pole 8,5 ± 2 min), strop vždy 10 min.
- Příchod: sraz 16:30, 65 % lidí přijde mezi −5 a +15 min, 25 % mezi 15 a 30 min, 10 % mezi 30 a 60 min po 16:30.
- Přestavba gymu 38 ± 9 min (aspoň 25), počítání bloku 1 13–23 min, losování karet 15–20 min po konci bloku, finále: vyvolání a zápis 1–2,5 min na souboj plus plank (čas týmu s mediánem 85 s, strop 180 s), součet 3–6 min, vyhlášení 9–14 min.
- Počítá se se 30 hráči v 6 týmech, personál ~11 (6 rozhodčích, host, asistent, zbytek pomocníci).

## Detailní běh (seed 1008)

Do 17:00 dorazilo 29 z 30 (jeden v 17:02, tým začal ve čtyřech do příchodu).

**Blok 1**

| START | Kolo | Tým → stanice | Přetečení kola |
|---|---|---|---|
| 17:05 | 1 | T1→1 T2→2 T3→3 T4→4 T5→5 T6→6 | T2 +0,5, T3 +0,4, T6 +0,3 min |
| 17:20 | 2 | T1→2 T2→3 T3→4 T4→5 T5→6 T6→1 | T1 +0,5, T4 +0,1, T5 +0,2 min |
| 17:35 | 3 | T1→3 T2→4 T3→5 T4→6 T5→1 T6→2 | T1 +0,4, T3 +0,4, T6 +0,2 min |
| 17:50 | 4 | T1→4 T2→5 T3→6 T4→1 T5→2 T6→3 | T5 +0,1 min |
| 18:05 | 5 | T1→5 T2→6 T3→1 T4→2 T5→3 T6→4 | bez přetečení |
| 18:20 | 6 | T1→6 T2→1 T3→2 T4→3 T5→4 T6→5 | bez přetečení |

**Blok 2**

| START | Kolo | Tým → stanice | Přetečení kola |
|---|---|---|---|
| 19:35 | 1 | T1→7 T2→8 T3→9 T4→10 T5→11 T6→12 | T1 +0,3, T2 +0,1, T3 +0,3, T5 +1,0 min |
| 19:50 | 2 | T1→8 T2→9 T3→10 T4→11 T5→12 T6→7 | T4 +1,4 min |
| 20:05 | 3 | T1→9 T2→10 T3→11 T4→12 T5→7 T6→8 | bez přetečení |
| 20:20 | 4 | T1→10 T2→11 T3→12 T4→7 T5→8 T6→9 | T2 +0,6 min |
| 20:35 | 5 | T1→11 T2→12 T3→7 T4→8 T5→9 T6→10 | T5 +1,1 min |
| 20:50 | 6 | T1→12 T2→7 T3→8 T4→9 T5→10 T6→11 | T1 +0,3 min |

Přetečení kola znamená, že tým nestihl vysvětlení a zápis do 5 min před sirénou START nebo STOP a hra se mu o tolik zkrátí (siréna se kvůli tomu neposouvá).
