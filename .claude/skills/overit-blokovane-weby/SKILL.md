---
name: overit-blokovane-weby
description: Ověření zdrojů, které cloud nenačte (403, reset spojení, certifikát), přes vestavěný prohlížeč na Václavově počítači a oprava kroků.
---

# Ověření blokovaných webů přes vestavěný prohlížeč

Použij, když `kontrola_odkazu.py` hlásí NEOVERENO nebo krok uvádí „web blokuje automatický přístup“.
Funguje jen ve vláknu, které má připojený počítač (nástroje `Claude_Browser__browser_repl`).
Hodinová včelička v cloudu tyto weby nenačte, proto se to dělá ručně spuštěným vláknem.

## 1. Seznam blokovaných odkazů a kroků
```bash
python skripty/kontrola_odkazu.py --podrobne | grep NEOVERENO
grep -rn -i "neověřen\|blokuj\|403" kroky | grep -i "web\|egd\|gasnet\|ppd\|hzs\|sfzp"
```
Dotčené kroky zamkni (`dalsi_krok.py --zamknout <id> --beh vcelka-prohlizec-...`), commitni a pushni zámek.

## 2. Čtení v prohlížeči
- Stránku čti jako text: `await tab.page.goto(url)` a `tab.page.locator("main").first().innerText()`
  (když `main` chybí, `body`). Odkazy na PDF vypiš přes `locator("a").evaluateAll(...)`.
- Přepínače a záložky (např. „přípojka neexistuje“) proklikni, jinak čteš jen výchozí variantu.
- Cookie lištu odmítni (tlačítko „Odmítnout“).
- PDF nejdřív zkus stáhnout z cloudu `curl -A "Mozilla/5.0"` (gasnet.cz PDF jde, egd.cz a ppdistribuce.cz ne).
  Existenci souboru ověříš v prohlížeči `fetch(url)` z úvodní stránky téhož webu (status, typ, velikost).
- **e-Sbírka nepotřebuje prohlížeč:** přílohy, které jsou jen v PDF (formuláře, mapy), i čerstvé předpisy „v digitalizaci“
  stáhne z cloudu `stahni_predpis.py 429/2024 --prilohy <adresář>` a `stahni_predpis.py 298/2026 --pdf <soubor>`.
- **egd.cz:** obsah oddílu „Co se bude dít po podání žádosti“ je v rozbalovacích odkazech (`getByRole("link", {name})`), bez
  prokliknutí se nepřečte. Menu je v `body` celé, text ber až za hláškou „Rozumím“ / „děkujeme za pochopení“.
- **PDF a DOCX čti přímo ve stránce**, bez stahování na disk: vlož do `browser_repl` obsah
  `skripty/prohlizec/cteni_dokumentu.js` a volej `await pdfText(tab, url)` (pole stránek) nebo
  `await docxText(tab, url)`. Tab musí být otevřený na stejném webu jako soubor (CORS). Ověřeno
  21. 12. 2026 na egd.cz, ppdistribuce.cz a odok.gov.cz (eKLEP). Výsledek do konzole nevypisuj celý,
  hledej v něm (`indexOf`, regex) a vypiš jen potřebné oddíly.
- Skenované PDF (bez textu, např. rozhodnutí ERÚ) otevři v novém tabu `browser.tabs.create(url)`
  a čti ze `tab.screenshot()`, stránky posouvej `tab.scroll(...)`.
- **eKLEP / ODok** (odok.gov.cz, z cloudu blokováno): materiál `…/portal/veklep/material/<PID>/`,
  záložka Verze, přílohy `ma_` (text předpisu), `zd_` (důvodová zpráva); usnesení vlády
  `…/portal/zvlady/usneseni/<rok>/<číslo>/` (DOCX přes `…/services/download/attachment/<rok>/<číslo>/docx/`);
  jednání vlády `…/portal/zvlady/jednani-detail/<datum>/` se „Záznamem z jednání“ (co se při schválení změnilo).
  Hledání materiálů: `…/portal/veklep/hledat` (pole „Zadejte název materiálu“ + Enter).
- Do zdroje u webové stránky piš `paragraf: "<oddíl stránky> (načteno <datum>)"`.

## 3. Ověř i právní předpis, na který web odkazuje
Řády a stránky distributorů citují aktuální vyhlášky. Když citují jinou než krok, ověř to v e-Sbírce
(`skripty/stahni_predpis.py`), hlavně zrušovací ustanovení nového předpisu. Metadata e-Sbírky
u zrušeného předpisu nemusí mít `datumZruseni` (příklad: vyhl. 62/2011 Sb. zrušená § 16 vyhl. 488/2021 Sb.).

## 4. Kontrola a push
Jako v `doplnit-krok` krok 4: odemknout, `bash skripty/kontrola.sh`, přegenerovat, `bash skripty/pushni.sh`.
V názvu zdroje v YAML nepoužívej „: “ (dvojtečku s mezerou) bez uvozovek.
