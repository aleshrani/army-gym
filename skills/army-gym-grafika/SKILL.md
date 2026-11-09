---
name: "army-gym-grafika"
description: "Pravidla a technika tvorby grafiky pro Army Gym — zvlášť pro carousel, banner/tisk a příspěvek na sítě, včetně povinných otázek před začátkem, uzavřené palety barev, pravidel pro jednotný podklad a barevných kombinací pro jednotlivé série, práce s fotkami, logo asetů a generátoru v Pythonu. Použij vždy, když se pro Army Gym kreslí jakýkoli vizuál."
---

# Army Gym — grafika

Tón, pozicování, fakta o provozu, persony, filtr nerozpornosti a železné pravidlo o cenách
řeší skill `army-gym-brand`. **Ten si přečti první.** Tady je jen to, jak se vizuál kreslí,
a **každý formát má vlastní pravidla**.

---

## 0. PALETA JE UZAVŘENÁ — nejtvrdší pravidlo v celém skillu

Manuál u palety píše: *„Každá z barev je přesně definována a nesmí být zaměněna."*
Bere se to doslova. **Použije se pouze těchto šest barev:**

| Barva | HEX | Role |
|---|---|---|
| hlavní zelená | `#303B29` | podklad, maskáč |
| doplňková okr | `#F5AD17` | akcent na tmavém |
| sekundární zelená | `#575E52` | tlumené popisky, patička (jen na černé) |
| sekundární šedivá (bone) | `#D9D6C7` | sazba na tmavém, logo, akcent v zeleno-bone |
| černá | `#000000` | podklad, text na akcentní ploše |
| sekundární gold | `#B08C45` | druhý akcent na tmavém |

Všech šest je na straně **VIZUÁLNÍ IDENTITA – BAREVNOST** (strana 5 manuálu).
Gold tam je jako `ARMYGYM – SEKUNDÁRNÍ GOLD, RGB 176 140 69, #B08C45` — když
o něm padne dotaz, doloží se výřezem té strany, ne slovem.

**ZAKÁZÁNO — bez výjimky a bez diskuze:**

- **modrá, tyrkysová, teal, petrolová.** Nesouzní s grafikou Army Gym.
  Klient to jednou dostal a byl právem naštvaný.
- oranžová, červená, fialová, jakákoli další barva mimo tabulku
- vlastní namíchaný odstín „podobný" brandové barvě
- **maskáčové ilustrace na straně APLIKACE A POUŽITÍ (teal, oranžovo-žlutá)
  NEJSOU paleta.** Jsou to jen ukázky tisku na textil. Barvu si z nich nikdy neber.
- okr na bone podkladu
- **`#575E52` jako tlumený text na zelené** — má na ní jen 1,75 : 1 a je nečitelný.
  Minimum na zelené je `(152,158,142)`.

Když je potřeba odlišit dvě série, **kombinuje se jinak z těch šesti barev** —
nepřidává se sedmá.

## 0.1 PODKLAD MUSÍ BÝT JEDNOTNÝ

Maskáčové plochy se drží **v úzkém rozsahu okolo podkladové barvy**. Zelená sada
používá jen odstíny zelené (`#252C1D`–`#3B4834` kolem `#303B29`), černá sada jen
odstíny černé (`#050505`–`#15170F`). Když se na podklad dostane plocha o výrazně
jiném jasu (zelená plocha na černé), pozadí je rušivé a klient to odmítne.

- šrafování drží stejnou logiku: na zelené černé při krytí 0,09; na černé
  `#26261F` při krytí 0,26 — jen tolik, aby plocha nebyla mrtvá
- žádná plocha v podkladu nesmí soupeřit s datovou grafikou ani s textem

### Barevné kombinace — jedna série = jedna kombinace

Dvě série nesmí vypadat stejně. Každý carousel nebo kampaň si vybere jednu
kombinaci a **drží ji na všech slajdech**. Nemíchat dvě kombinace v jednom kusu
a nemíchat tři výrazné barvy (černá + okr + zelená naráz je ošklivá — klient to
odmítl).

| Kombinace | Podklad | Akcent | Sazba | Tlumené | Použito na |
|---|---|---|---|---|---|
| zeleno-okrová | `#303B29` | `#F5AD17` | bone | `(152,158,142)` | bílkoviny, etiketa |
| černo-zlatá | `#000000` | `#B08C45` | bone | `#575E52` | kreatin |
| černo-okrová | `#000000` | `#F5AD17` | bone | `#575E52` | pohyb dospělých / WHO |
| zeleno-bone | `#303B29` | bone | bone | `(152,158,142)` | spánek |
| okrová plotna | `#F5AD17` | — | černá / `#303B29` | — | banner, hlavní sdělení |

- **Monochromatická kombinace (zeleno-bone) nese hierarchii velikostí a inverzí** —
  bone plocha se zelenou sazbou (pilulka, sloupec, CTA na posledním slajdu).
- Kontrast si vždy **spočítej**, neodhaduj z náhledu: akcent na podkladu ≥ 3 : 1
  (velká sazba), text na akcentní ploše (číslo v baru, v pilulce) ≥ 4,5 : 1.
  Gold na černé = 6,7 : 1, černá na goldu = 6,7 : 1, bone na černé = 14 : 1,
  okr na černé = 10,9 : 1, bone na zelené = 8,1 : 1, okr na zelené = 6,1 : 1.

---

## 1. POSTUP — platí pro všechny formáty

1. **Přečti `army-gym-brand`.** Fakta o provozu se neodhadují a **filtr nerozpornosti
   (sekce 10) platí pro každé tvrzení ve vizuálu.**
2. **Zeptej se.** Každý formát má níž svůj seznam povinných otázek. Bez odpovědí se nekreslí.
3. **Copy první.** Napiš a nech schválit znění. Teprve pak grafika.
4. **Vyrenderuj náhled a sám si ho prohlédni** — přetečení, kolize, kontrast, ořezy fotek,
   a taky jestli podklad není rušivý. Až pak finální rozlišení.
5. **Nikde cena. Masáže ani Vacushape se neuvádí** (nejsou v nabídce).

### Typografie

USAAF Serial Bold/Regular, doplňkově USAAF Stencil; náhrada
`LiberationSansNarrow-Bold/Regular.ttf`. Verzálky, prostrkání 1–14 podle
velikosti (velký nadpis 1–2, malý popis 8–14).

**Zakázané tvary:** kruhy a kola jako dekorace · klipartové ikony s tenkým
obtahem · tmavá rušná fotka pod textem.

### Logo

Nikdy nekreslit symbol znovu — alfa maska oficiálního loga, přebarvitelná.
Vytažení z manuálu:

```bash
pdftoppm -r 400 -f 2 -l 2 -png "ArmyGym.cz - Manual.pdf" logopage
# strana 2 = cerne logo na bilem -> invert na alfa masku -> orez na bbox
```

Když manuál není po ruce, maska se dá vytáhnout i z odsouhlaseného slajdu
(výřez logo plochy, alfa z jasu). Hotová maska je v `_carousel_generator`.

**Logo musí ležet na jednobarevné ploše.** Bone logo přímo na světlé fotce zmizí —
buď se dá do černé/zelené hlavičky, nebo se pod něj položí plocha.

### Fotky — nejčastější zdroj ostudy

- Zdroj: složka s fotografiemi od klienta.
- **Nikdy neořezávat naslepo.** Ořez se nejdřív vyrenderuje jako kontaktní list
  v cílovém poměru stran a vizuálně se zkontroluje, že **nikomu nechybí hlava**.
  Široký pás (2:1 a víc) z krajinné fotky hlavy odřízne skoro vždy — používej
  spíš **portrétový nebo mírně na výšku rámec** (poměr 1,2 : 1 a víc na výšku).
- **Pro materiály u zdravotnického zařízení nikdy záběry s vojenskou dekorací** —
  v gymu jsou na stěnách pušky a válečné plakáty.
- Preferuj **smíšenou skupinu a různý věk**, tváře viditelné, denní světlo.
- Fotku jemně stmel s paletou (zelený závoj alfa ~25), ať nepůsobí jako stock.
- Ověřené použitelné záběry: `D1C00218.jpg` (kavárna) · `DSC00393_WEB.jpg`
  (trojice s kettlebelly, i starší žena) · `DSC00111_WEB.jpg` (dvě ženy, čistá hala) ·
  `DSC00170_WEB.jpg` (skupinová lekce) · `003__DSC03863-2_WEB.jpg` (dvě ženy venku) ·
  `005__DSC03900-2_WEB.jpg` (pár, battle rope) · `DSC00163_WEB.jpg` (dřevěná stěna).

### Zapouštění fotky do podkladu

Fotka se nikdy nerámuje — prolne se do podkladu pericí maskou.

- **Prolnutí nesmí být lineární rampa.** Ta má na obou koncích zlom a na velké
  ploše se ukáže jako viditelná vodorovná linka (Machův pruh). Použij smoothstep
  `t*t*(3-2t)`, pak hrana opravdu zmizí.
- Horní pero musí být **dlouhé** (na banneru 100 × 200 cm cca 250–300 designových
  jednotek z 2000). Krátké pero = viditelná hrana.
- Zároveň nesmí prolnutí dopadnout na obličeje. Když nad hlavami na fotce není
  místo, posuň okno výřezu, **nedotahuj fotce horní prostor** — rozmazaný pás
  nahoře je horší než hrana.

### Technika

`armygfx.py` — `Canvas(W, H, scale)`: navrhuje se v designových jednotkách, rendruje
v jakémkoli rozlišení. Metody: `text/block` s `align` a prostrkáním · `rect` · `poly`
(diagonální řezy) · `chev` · `tint` · `photo` / `photo_soft` · `logo` · `svg`.

- Funkce `fit()` zmenšuje písmo, dokud se nevejde do šířky. **Každý nadpis jí prožeň.**
  U kampaně z několika kusů dej `fit()` stejný startovní stupeň.
- **Dvě plochy vedle sebe musí mít společnou velikost písma** — `min(fit(a), fit(b))`.
  Když se každá fituje zvlášť, jedna vyjde větší a dvojice vypadá rozbitě.
- `svg(..., soft=0.3)` rasterizuje textury v nižším rozlišení a zvětší je —
  bez toho trvá tiskový render minuty.
- **Nikdy nekresli tenké linky a chevrony přes `svg()` na celou stranu** — každé
  volání rasterizuje celou plochu. Používej `rect` a `chev`.
- Tiskový render pouštěj **po jednom souboru**, jeden trvá 20–30 s.
- Do těla textu dej `assert` na počet řádků.

`pip install cairosvg --break-system-packages`

---

## 2. CAROUSEL na Instagram

**Povinné otázky:** téma · pro kterou personu · kolik slajdů ·
**jaké CTA na posledním slajdu** (odvozuje se z tématu, viz níž) ·
**jakou barevnou kombinaci** (jinou než měla předchozí série, a jen z tabulky výš).

- **1080 × 1350 px.**
- **Počet slajdů: obvykle 6, podle tématu klidně 7 nebo 8.** Rozhoduje obsah —
  když k tématu patří další věc, přidá se slajd, nezkracuje se vysvětlení.
  Vždycky ale obálka + datové slajdy + jeden závěrečný s CTA.
  `carousel_base.data_slide()` má patičku napevno na šest; u delší série se
  **nemění základ**, ale do souboru série se přidá vlastní `body_block()`
  se stejným rastrem a s `footer(idx, total)`.
- Podklad stejný na všech, **seed maskáče se mění po slajdu**, odstíny se drží
  u podkladové barvy. Horní akcentní pás 14 px.
- Logo na každém slajdu stejně: x 90, y 48, šířka 210, v barvě sazby.
- Grafika vždy v rámci x 90, y 250, š 900, v 390.
- Rastr textu: kicker y 686 (28) · číslo y 726 (146 akcent) ·
  headline y 886 (64 sazba) · tělo y 984 (37 sazba, řádkování 50, max 4 řádky).
  U monochromatické kombinace jde kicker tlumeně, jinak akcentem.
- Patička: `ARMYGYM.CZ` vlevo tlumeně, `02 / 07` vpravo akcentem (druhé číslo je
  celkový počet slajdů), baseline H−74.
- Jeden slajd = jedna myšlenka + jedno číslo + krátké vysvětlení proč, **bez políčka PROČ**.
- **Grafika a text pod ní nesmí říkat totéž.** Grafika ukazuje **kde** se dívat nebo
  jak to vypadá, text říká **co to znamená**. Když se text dá přečíst z obrázku,
  jeden z nich je zbytečný a slajd se přestaví.
- **Dva slajdy v jedné sérii nemají mít stejný typ grafiky.** Když se opakuje,
  jeden z nich se přestaví na jiný typ nebo se oba spojí do jednoho.
- Grafika datová: saturační křivka · vodorovné bary s prahovou čárou · svislé sloupce ·
  časová osa · skála s doporučeným rozsahem nebo se zónou · řada bloků (dny, cykly) ·
  jeden pás rozdělený na části · sestupná řada pruhů (pořadí) · tabulka nebo seznam
  se zvýrazněným řádkem · táž hodnota ve dvou jednotkách · nápis z obalu a pod ním
  podmínka. **Žádná falešná srovnání a podle filtru nerozpornosti ani pravdivá
  srovnání dvou postupů. Žádné rovnítko mezi dvěma živinami.**
- **Poslední slajd: centrovaná věta, žádný graf, jedno CTA.**

### CTA na posledním slajdu se vždycky odvodí z tématu

**Zadání klienta (8/2026): CTA se volí podle toho, o čem carousel je. Rotace CTA
je jen pojistka proti opakování — téma vždycky přebíjí rotaci.**
Podrobná tabulka je v `army-gym-brand`, sekce 4.6. Ve zkratce:

- referenční obsah, který si člověk chce mít po ruce → **„ULOŽ SI TO."**,
  a centrovaná věta nad plochou to má říct doslova („AŤ TO MÁŠ PO RUCE V OBCHODĚ.")
- téma, kde nás zajímá zkušenost lidí → otázku nechat do popisku, na slajd dát follow
- téma navázané na konkrétní službu → **„NAPIŠ NÁM."**

**CTA na posledním slajdu a CTA v popisku se nikdy neshodují.**

- **Jedno téma na carousel.** Nepřilepovat k tématu cizí slajd — a u každého slajdu
  si odpovědět „jak tohle souvisí s tématem obálky?". Když odpověď zabere víc než
  větu, slajd jde ven.

Stavba kódu: `carousel_base.py` (rastr, logo, patička, `Theme`, výpočet kontrastu)
+ soubory s datovými grafikami (`svgart*.py`) + soubor na sérii. **Odsouhlasený carousel
nikdy neupravuj kvůli nové sérii** — přidávej nové funkce a nové `Theme`, neměň staré.
Generátor žije ve složce klienta v `_carousel_generator`, protože pracovní složka se
mezi sezeními maže. Vedle generátoru žije `_zasobnik_temat_carousely.md` — hotová témata,
kandidáti, rotace barev a poučení z odmítnutých kusů. **Čte se před každým carouselem
a po každém se aktualizuje.**

Kontaktní list na konci: mřížka podle počtu slajdů (u sedmi 4 × 2), náhled se
**vždycky prohlédne okem** — přetečení, kolize popisků, kontrast, rušivý podklad.

**Tenhle systém je odladěný a klientem odsouhlasený — neměň ho při práci na jiných formátech.**

---

## 3. BANNER A TISK (roll-up, fasáda, plakát)

**Povinné otázky:** rozměr v cm a typ (roll-up / fasáda / plakát) · kde bude viset
a z jaké vzdálenosti ho lidi uvidí · **otevírací doba** · co kromě loga, adresy a doby
musí být · kolik návrhů · jde o akvizici (lákat nové), nebo o navigaci (navést dovnitř).

### Dohledané principy, na kterých to stojí

- **3sekundové pravidlo:** kolemjdoucí dá banneru maximálně 3 s, takže **jedno sdělení
  dominuje** a všechno ostatní je mu podřízené. Výčty služeb hlavní sdělení zabijí.
- **Nejlepší kontrast na odstup je černá na okrové.** Nejhorší šedá na bílé.
- **Výška písma:** vzdálenost v metrech ÷ 300 = cm výšky písmene (minimum).
- **Hierarchie:** logo a hlavní sdělení nahoře, kde padne pohled první.
- **Hlavní bariéra u posilovny není cena, ale ostych a strach z posuzování.**
  Akviziční sdělení proto bariéru snižuje a nabízí nejmenší možný první krok.

### Poučení ze stávajícího roll-upu u Polikliniky Mazurská

Otevírací doba na něm byla **přelepená papírem** a text ležel na tmavé rušné fotce nářadí.
Z toho plyne: doba patří na kontrastní blok, ne na fotku · pod textem nikdy rušná fotka ·
adresa a suterén mají vlastní pásmo.

### Odladěná kompozice banneru na výšku (1000 × 2000 = 100 × 200 cm)

Klientem odsouhlasená sestava: **zelený maskáčový podklad, fotka zapuštěná
dlouhým prolnutím, titulek na čisté ploše, patička jako mřížka tří sloupců.**

| Pásmo | Y | Obsah |
|---|---|---|
| hlavička | 60–160 | logo bone vlevo (š 200), vpravo `BOHNICE` okr 30 + `MAZURSKÁ 484/2` bone 26 |
| titulek | 238–~430 | dva řádky stencilem `fit()` start 126 · pod ním okrová věta 50 · podtitul 30 |
| fotka | vlastní pás | zapuštěná, horní pero 250–300, spodní 80–190, zelený závoj alfa 40–46 |
| patička | 1636–1830 | tři sloupce: dny + časy · služby ve dvou řádcích · `WWW.ARMYGYM.CZ` okr 46 |

- **Adresa do patičky nepatří** — lámala zarovnání sloupců. Je nahoře u loga.
- Velikosti písma jsou **shodné na všech kusech kampaně**.
- Render: náhled scale 1,0 · tisk scale 3,937 = **100 DPI při 1:1** (3937 × 7874 px).
- PDF: `Image.save(..., "PDF", resolution=šířka/(100/2,54))`, ať stránka měří přesně
  100 × 200 cm. **Nikdy nedělej PDF z náhledu** — z 887 px vyjde 22 DPI.

### Odsouhlasené koncepty (kampaň tří kusů, jeden systém)

1. **FORMA** — „NEMUSÍŠ BÝT / VE FORMĚ" + „STAČÍ PŘIJÍT."
2. **ČÍSLO** — „TADY NEJSI / JEN ČÍSLO" + „NEMUSÍŠ BÝT VE FORMĚ."
3. **ČÍSLO / fotka nahoře** — stejné sdělení, fotka od horní hrany, text pod ní.

**Kavárna se na akvizičních materiálech nesmí zapomenout** — je to nejnižší schůdný
první krok a odlišuje nás.

**Masáže už v nabídce nejsou a Vacushape se neuvádí — ani na tisku, ani jinde.**

---

## 4. PŘÍSPĚVEK NA SÍTĚ (single post, story, grafika do gymu)

**Povinné otázky:** kanál (IG feed / story / FB / TikTok cover) · jde o lekci, komunitní
akci, službu, nebo obsahový tip · je k tomu fotka nebo video · jaké CTA.

- Formáty: feed 1080 × 1350 · story a reel cover 1080 × 1920 · FB 1200 × 1500.
- **Story bezpečná zóna:** horních 250 px a spodních 320 px nechat prázdných.
- Logo bone, šířka 180 (feed) / 210 (story), vlevo nahoře.
- **Jedno sdělení na grafiku.** Nemíchat lekci a komunitní akci.
- Lekce: název podle výsledku (`KONDICE BEZ NUDY`, `PEVNÝ STŘED`), trenér do podtitulu,
  den a čas velkým číslem, `ZÁPIS PŘES ZPRÁVY` — **nikdy „zapiš se"**.
- Komunitní akce: datum velkým číslem, `POSLEDNÍ ČTVRTEK V MĚSÍCI, 18:00`,
  zdarma pro permanentkáře — **bez částky pro ostatní**.
- **CTA i tady vychází z tématu grafiky** (viz `army-gym-brand`, 4.6).
- Nikdy hashtagy vypálené do grafiky.

---

## 5. Otevřené věci

- `USAAF_Serial_Stencil.ttf` má prázdné glyfy — jede se `USAAF_Stencil.ttf`
  a česká diakritika se dokresluje geometricky (`czstencil.py`).
- oficiální vektorové logo (dokud není, alfa maska z manuálu nebo z hotového slajdu)

