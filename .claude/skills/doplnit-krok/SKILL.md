---
name: doplnit-krok
description: Postup jednoho běhu „včeličky“ – vzít úkol z fronty práce (nebo vybrat další krok průvodce), zamknout ho, udělat s odkazy, zkontrolovat a pushnout do main.
---

# Doplnění jednoho kroku průvodce

Použij při automatickém i ručním doplňování kroků v `kroky/`. Formát kroku je popsán v `README.md`.

## 0. Fronta práce (má přednost)
Úkoly připravuje týdenní plánovačka (skill `planovat-praci`) do `prace/fronta.yaml`.
```bash
git checkout main && git pull --rebase origin main
pip install -q -r requirements.txt
BEH="vcelka-$(date -u +%Y%m%dT%H%M)"
python skripty/fronta.py --dalsi
python skripty/fronta.py --vzit <uid> --beh "$BEH"
git add prace/fronta.yaml && git commit -m "Fronta: převzít <uid> ($BEH)" && git push origin main
```
- Úkol dělej podle jeho `popis`. Týká-li se kroků (`kroky`), zamkni je jako v bodě 2 a pracuj podle bodů 3–4.
- Úkol typu `sprava` (skripty, web, testy) zkontroluj celým `skripty/kontrola.sh --bez-odkazu`.
- Na konci `python skripty/fronta.py --hotovo <uid> --beh "$BEH" --poznamka "co se udělalo, co zbývá"`
  a commitni `prace/fronta.yaml` spolu s prací. Když úkol nejde dokončit (blokovaný web, nevydaný předpis),
  `--vratit <uid> --poznamka "proč"` (hlídací úkol, u kterého se nic nepohnulo, odlož přes `--od RRRR-MM-DD`, ať neblokuje frontu), nebo ho označ hotovo s tím, co zbývá, podle toho, co dává smysl.
- Úkol se `schvaleni: potreba` nikdy neber (skript ho ani nenabídne).
- Po dokončení vezmi další úkol z fronty. Když je fronta prázdná, pokračuj bodem 1.

## 1. Výběr kroku (když je fronta prázdná)
```bash
python skripty/generuj_diagram.py --kontrola
python skripty/dalsi_krok.py --pocet 5
```
Vyber první kandidát (případně i druhý, pokud je malý). Kandidáti se zámkem nebo nedávno změnění se nevypisují, nové kroky ve fázi, kterou někdo v posledních 12 h měnil, také ne.
Před volbou nového kroku projdi `git log --since=12.hours --oneline`: když jiné vlákno ten krok nebo jeho fázi zmiňuje, vezmi jiného kandidáta. Ověřování existujících kroků má přednost před zakládáním nových.

## 2. Zámek (ochrana proti souběhu)
```bash
BEH="${BEH:-vcelka-$(date -u +%Y%m%dT%H%M)}"
python skripty/dalsi_krok.py --zamknout <id> --beh "$BEH"
git add .vcelky && git commit -m "Zámek: <id> ($BEH)" && git push origin main
```
Pokud push neprojde: `git pull --rebase origin main`, znovu spusť `dalsi_krok.py` a ověř, že krok mezitím nezamkl nebo neupravil jiný běh. Když ano, vezmi jiného kandidáta.

## 3. Práce na kroku
- **vytvorit**: založ `kroky/<id>.md` podle formátu v README; fázi odvoď z kroků, které na něj odkazují. Nové závislosti (předchozí kroky) uveď v `zavisi_na`, i když ještě neexistují.
- **doplnit**: řeš důvody, které vypsal skript: primární zdroj (e-Sbírka `https://e-sbirka.gov.cz/sb/<rok>/<cislo>`, zakonyprolidi.cz), ověření plánovaných změn (zejména novela 215/2026 Sb.) v primárním textu, podrobnější postup, lhůty, poplatky.
- Weby, které cloud nenačte (egd.cz, ppdistribuce.cz, psp.cz aj.), nech na ruční vlákno s prohlížečem (skill `overit-blokovane-weby`) a zapiš je jako otevřenou otázku.
- Každé tvrzení podlož odkazem s paragrafem. Používej web; nic nevymýšlej. Co nejde ověřit, napiš do těla jako „Otevřená otázka“.
- `stav: overeno` nastav jen tehdy, když je každý zdroj i každá plánovaná změna ověřená v primárním zdroji.
- Odhad doby a nákladů: pokud krok nemá pole `doba` a `naklady` (formát v README) a čeká na něj odhad v `data/odhady-cekajici/`, vlož ho `python skripty/dopln_odhady.py --beh "$BEH" --jen <id> data/odhady-cekajici/*.yaml` a ověř ho (poplatky v sazebníku zákona 634/2004 Sb., lhůty v primárním textu). Nový krok rovnou doplň o orientační `doba` a `naklady` se zdroji.
- Vstupy a výstupy pojmenuj podle slovníku `dokumenty.yaml` (stejný dokument = stejný název), volitelný vstup začni „Případně“. `zavisi_na` jen přímé předchůdce. Ověř: `python skripty/navaznosti.py --krok <id>` a `python skripty/navaznosti.py` (krok nesmí přidat nový nesoulad).
- Respektuj volitelné varianty (např. studna × vodovod, ČOV × žumpa × kanalizace) jako samostatné větve.

## 4. Kontrola a push
```bash
python skripty/dalsi_krok.py --odemknout <id>
python skripty/generuj_diagram.py --kontrola
python skripty/generuj_diagram.py
python skripty/generuj_web.py
python skripty/casova_osa.py
python skripty/generuj_seznamy.py
git add -A kroky DIAGRAM.md docs .vcelky prace
git commit -m "Doplnit krok <id>: <co se změnilo>"
git pull --rebase origin main && git push origin main
```
Při konfliktu v `DIAGRAM.md` nebo `docs/index.html` je po rebase jen přegeneruj. Při konfliktu v kroku zachovej obě změny věcně.
