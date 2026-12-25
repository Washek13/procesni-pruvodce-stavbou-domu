---
name: planovat-praci
description: Týdenní běh „plánovačky“ – projít repozitář průvodce, najít nedodělky a chyby a připravit z nich úkoly do fronty práce (prace/fronta.yaml) pro denní včeličky.
---

# Týdenní plánování práce pro včeličky

Plánovačka práci **nedělá**, jen ji připravuje. Výstupem je aktualizovaná `prace/fronta.yaml`
(spravuje ji `skripty/fronta.py`) a krátké shrnutí týdne. Denní včeličky (skill `doplnit-krok`)
berou úkoly z fronty podle priority, jeden běh zvládne zhruba 2–3 úkoly.

## 1. Příprava
```bash
git checkout main && git pull --rebase origin main
pip install -q -r requirements.txt pytest
python skripty/fronta.py --vse
git log --since=8.days --stat --oneline | head -300
```

## 2. Vyhodnocení minulého týdne
- Úkoly ve stavu `hotovo`: zkontroluj namátkou commit (pole `beh`, `vysledek`), zda je práce opravdu hotová.
  Když ne, založ navazující úkol.
- Úkoly `probiha` déle než den: vrať je (`--vratit ID --poznamka "..."`).
- Úkoly, které čekají 3+ týdny a nikdo je nebere, zmenši nebo rozděl, případně dej `stav: odlozeno` s poznámkou proč.
- `python skripty/fronta.py --uklid --dny 28` smaže staré hotové úkoly.

## 3. Hledání nové práce
Projdi tyto zdroje a z každého nálezu udělej úkol (nebo ho přidej k existujícímu, ať nevznikají duplicity):

| Zdroj | Jak | Typ úkolu |
|---|---|---|
| Kontroly | `skripty/kontrola.sh` (vč. odkazů), CI: `gh api repos/Washek13/procesni-pruvodce-stavbou-domu/actions/runs?branch=main&per_page=10` | `oprava` |
| Návaznosti | `python skripty/navaznosti.py`, `python skripty/varianty.py --kontrola` | `oprava` |
| Rozpracované kroky | `python skripty/dalsi_krok.py --pocet 20 --klid 0 --klid-faze 0` | `doplneni` |
| Otevřené otázky | `grep -n "Otevřená otázka" kroky/*.md` | `overeni` / `hlidani` |
| Chybějící odhady | kroky bez polí `doba`/`naklady` (`python skripty/casova_osa.py --vypis`) | `doplneni` |
| Zastaralá data | kroky s „k <datu>“ nebo „stav k“ starším než ~4 týdny, nové předpisy ve Sbírce (`GET https://e-sbirka.gov.cz/sbr-cache/dokumenty-sbirky/%2Fsb%2F<rok>%2F<n>` – DOKUMENT_NENALEZEN = nevyšlo) | `hlidani` |
| Ověřené kroky | kroky `overeno`, které se dlouho neměnily nebo se jich týká nový předpis – namátková kontrola (2–3 týdně) | `overeni` |
| Správa | duplicity ve skriptech, chybějící testy, generátory webu a seznamů, README, `dokumenty.yaml` | `sprava` |
| Paměť projektu | soubor otevřených témat v paměti projektu (pokud je dostupná) | návrh se `--schvaleni` |

Pravidla úkolu:
- Jeden úkol = práce na jeden běh včeličky (~1 h). Větší věc rozděl.
- `popis` musí stačit sám o sobě: co přesně udělat, kde (soubory, kroky), podle čeho poznat hotovo, jaký zdroj použít.
- `kroky`: id dotčených kroků (kvůli souběhu se zámky kroků).
- Priorita: 90 rozbité CI / chyba ve faktech; 70 nová účinnost předpisu nebo vyšlý předpis; 50 doplnění dat;
  30 správa a vylepšení; 10 drobnosti.
- Weby, které cloud nenačte (egd.cz, gasnet.cz, ppdistribuce.cz, odok.gov.cz), nedávej včeličkám – zapiš je do shrnutí
  jako práci pro ruční vlákno s prohlížečem (skill `overit-blokovane-weby`).
- Velké nové celky (nové větve průvodce, nové funkce webu, přestavba dat) zakládej s `--schvaleni`: je to jen návrh,
  včeličky ho neberou, dokud ho Václav neschválí.
- Práci, která dává smysl až od určitého dne (účinnost předpisu), zakládej s `--od RRRR-MM-DD`; navazující části
  většího celku s `--po ID1,ID2` (nabídne se, až jsou ty úkoly hotové). Schválený návrh rozděl na úkoly po jednom běhu,
  původní návrh uzavři `--hotovo ID --poznamka "Schváleno, rozděleno na …"`.
- Nic neměň v krocích ani ve skriptech; pokud je oprava triviální (překlep), stejně ji dej do fronty.

```bash
python skripty/fronta.py --pridat --typ oprava --priorita 70 --kroky krok-a,krok-b \
  --nazev "Krátký název" --popis "Co, kde, podle čeho hotovo, zdroj."
python skripty/fronta.py --kontrola
```

## 4. Uložení
```bash
python skripty/fronta.py
git add prace/fronta.yaml
git commit -m "Plánovačka $(date -u +%Y-%m-%d): N nových úkolů, M hotových za týden"
git pull --rebase origin main && git push origin main
```
Při konfliktu ve `fronta.yaml` zachovej změny obou stran (včelička mohla mezitím převzít úkol).

## 5. Shrnutí
Na konci napiš česky: co se za týden udělalo, kolik úkolů je ve frontě a které tři jsou nejdůležitější,
návrhy čekající na Václavovo schválení a práci pro ruční vlákno s prohlížečem.
