#!/usr/bin/env bash
# Sestaví repo aleshrani/army-gym z originálních složek na disku.
# Použití:  bash build_repo.sh "<cesta k Documents/Army Gym>" "<cesta k Pictures/ARMY GYM>" "<cílová složka>"
# V Cowork device_bash typicky:
#   bash "$HOME/mnt/Army Gym/_github/build_repo.sh" "$HOME/mnt/Army Gym" "$HOME/mnt/ARMY GYM" "$HOME/repo/army-gym"
set -euo pipefail
D="$1"; P="$2"; R="$3"
F="$P/foto armygym/Fotografie"
G="$D/_github"
rm -rf "$R"; mkdir -p "$R"/{brand,marketing,provoz,akce/miss-agro,akce/vanocni-party/2025,obsah,generator/fotky-gymu,znalosti,skills}

# texty a skilly ze složky _github
cp "$G/README.md" "$R/"
cp "$G/army-gym-souhrn.md" "$G/scenar-video-zitra.md" "$R/znalosti/"
cp -r "$G/skills/." "$R/skills/"
cp "$G/build_repo.sh" "$R/"

# znalosti (pravidla, fakta, zásobník) — leží vedle generátoru
cp "$F/_fakta_o_provozu.md" "$F/_grafika_pravidla_doplnky.md" "$F/_zasobnik_temat_carousely.md" "$R/znalosti/"

# brand
cp "$D/ArmyGym.cz - Manual (1)(1).pdf" "$R/brand/ArmyGym.cz - Manual.pdf"
rsync -a "$P/Grafika Armygym/Loga/" "$R/brand/loga/"
cp "$F/doklad_gold_je_v_manualu.png" "$R/brand/"

# marketing
for f in "Marketing Army Gym.docx" "Marketing_Army_Gym_strukturovane_opraveno.docx" "ArmyGym_Marketing_Final.pptx" \
         "AG myšlenková mapa.pdf" "1,000 Viral Hooks (PBL).pdf" "Scénáře Luba a Majkl.docx" "Scénář Happy Hours.docx" \
         "ArmyGym FAMILY.docx" "navrh_banneru_1.png" "navrh_banneru_2.png" "plakat_solarium.png" "11.png"; do
  cp "$D/$f" "$R/marketing/"; done

# provoz
for f in "Army Gym provozní řád.pdf" "Army Gym služby.pdf" "Ceník AG-1.pdf" "Cenovky AG.pdf" "Permice AG2.pdf" \
         "SCHODY tady!.pdf" "Samolepky AG.pdf" "Voucher 2022.pdf-1.pdf" "Stokoruna reklama.pdf" "Stokoruna reklama - X0062020170.pdf"; do
  cp "$D/$f" "$R/provoz/"; done

# akce
cp "$D/ARMY GYM - MISE 12.26 - PROTOKOL.pdf" "$D/Otázky, kvíz a disciplíny AG.docx" "$R/akce/" 2>/dev/null || true
cp "$D/missagro.docx" "$D/Miss_Agro_2026_Checklist_FINAL.xlsx" "$R/akce/miss-agro/" 2>/dev/null || true
rsync -a --exclude '*.jpeg' --exclude 'plakát final vánoční party.pdf' --exclude 'pozvánka final vánoční party.pdf' "$D/vanocni party/" "$R/akce/vanocni-party/"
cp "$D/vanocni party/plakát final vánoční party.pdf" "$D/vanocni party/pozvánka final vánoční party.pdf" "$R/akce/vanocni-party/2025/"

# obsah (hotové carousely, posty, cedulky, grafika do gymu, trika)
rsync -a --exclude '_*' --exclude '*.jpg' --exclude '*.JPG' --exclude 'doklad_gold*' "$F/" "$R/obsah/"
rsync -a "$P/Grafika Armygym/Grafika v gymu/" "$R/obsah/grafika-v-gymu/"
rsync -a "$P/Grafika Armygym/TRIKO 2.1/" "$R/obsah/triko/"
rsync -a "$P/navrhtriksquad/" "$R/obsah/navrh-triko-squad/"
rsync -a "$P/Claude outputs/" "$R/obsah/claude-nahledy/"

# generátor + fotky gymu a produktů
rsync -a --exclude '__pycache__' --exclude '*.png' "$F/_carousel_generator/" "$R/generator/"
cp "$F/_carousel_generator/_asset_logo_mask.png" "$R/generator/"
rsync -a "$F/_foto_produkty/" "$R/generator/foto_produkty/"
find "$F" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' \) -exec cp {} "$R/generator/fotky-gymu/" \;

# úklid
find "$R" -name desktop.ini -delete
printf '__pycache__/\n*.pyc\n.DS_Store\nThumbs.db\ndesktop.ini\n' > "$R/.gitignore"
du -sh "$R"; find "$R" -type f | wc -l; find "$R" -type f -size +95M -print
