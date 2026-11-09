# Army Gym: podklady, znalosti a nástroje

Soukromé repo s tím, co Aleš Česnek dělá pro Army Gym (Poliklinika Mazurská, Praha 8 – Bohnice): značka, marketing, obsah a generátor grafiky.

## Kde co je

| Složka | Obsah |
|---|---|
| `skills/` | Skilly pro Claude: `army-gym-brand` (tón, popisky, fakta), `army-gym-grafika` (paleta, rastr, technika), `army-gym-video` (scénáře, hooky, CTA) |
| `znalosti/` | Fakta o provozu, doplňky ke grafice, zásobník témat carouselů, souhrn rozhodnutí a scénář videa |
| `brand/` | Logo manuál (PDF), loga, doklad k sekundární zlaté |
| `marketing/` | Marketingové dokumenty, prezentace, scénáře videí, swipe file s hooky, návrhy bannerů |
| `provoz/` | Provozní řád, služby, ceník, cenovky, permanentky, samolepky, vouchery, kupóny Stokoruna |
| `akce/` | Vánoční party (2025 a 2026 včetně plakátu a pozvánky), Miss Agro, Mise 12.26 |
| `obsah/` | Hotové carousely, posty, cedulky na recepci, grafika do gymu, trika, náhledy |
| `generator/` | Python generátor grafiky (carousely, posty, plakáty, cedulky), fotky gymu a produktů, maska loga |

## Jak repo sestavit (zdroj pravdy jsou originální složky na disku)

Složka `Documents\Army Gym\_github` obsahuje jen texty, skilly a skript. Všechno ostatní
se bere z originálních složek skriptem `build_repo.sh`:

```bash
bash "$HOME/mnt/Army Gym/_github/build_repo.sh" "$HOME/mnt/Army Gym" "$HOME/mnt/ARMY GYM" "$HOME/repo/army-gym"
cd "$HOME/repo/army-gym" && git init -b main && git add -A && git commit -m "Army Gym podklady"
gh repo create aleshrani/army-gym --private --source . --push
```

| Repo | Odkud na disku |
|---|---|
| `skills/`, `README.md`, `znalosti/army-gym-souhrn.md`, `znalosti/scenar-video-zitra.md` | `Documents\Army Gym\_github` |
| `znalosti/_fakta_o_provozu.md`, `_grafika_pravidla_doplnky.md`, `_zasobnik_temat_carousely.md` | `Pictures\ARMY GYM\foto armygym\Fotografie` |
| `generator/` | `Pictures\ARMY GYM\foto armygym\Fotografie\_carousel_generator` (+ `_foto_produkty`, fotky `*.jpg` ze složky Fotografie) |
| `obsah/` | složky `Army Gym …` ve `Fotografie`, `Grafika Armygym\Grafika v gymu`, `TRIKO 2.1`, `navrhtriksquad`, `Claude outputs` |
| `brand/` | `Documents\Army Gym\ArmyGym.cz - Manual (1)(1).pdf`, `Pictures\ARMY GYM\Grafika Armygym\Loga` |
| `marketing/`, `provoz/`, `akce/` | `Documents\Army Gym` (soubory vyjmenované ve skriptu) a `Documents\Army Gym\vanocni party` |

## Generátor

```bash
pip install pillow cairosvg
cd generator
python svatek_28-10.py          # příklad: sváteční post
python zmrzlina.py --print      # příklad: cedulka A4 k tisku
```

Cesty `OUT` míří do sousední složky (`../`), na Linuxu se používá font
`LiberationSansNarrow`. Na Windows je `render_local.py`, který podstrčí Arial Narrow.

## Co v repu záměrně není

- Surové fotky a videa (Lidé, Vánoční focení, Miss Agro, rekonstrukce, Fotky_recepce, Před AI, FINAL, Produkty finál). Mají přes 2 GB, na GitHub se nehodí a jsou na nich lidé.
- Osobní a nesouvisející dokumenty: dohoda o mlčenlivosti, informované souhlasy, 3D modely, Planner theVLD.
