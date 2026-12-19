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
- Do zdroje u webové stránky piš `paragraf: "<oddíl stránky> (načteno <datum>)"`.

## 3. Ověř i právní předpis, na který web odkazuje
Řády a stránky distributorů citují aktuální vyhlášky. Když citují jinou než krok, ověř to v e-Sbírce
(`skripty/stahni_predpis.py`), hlavně zrušovací ustanovení nového předpisu. Metadata e-Sbírky
u zrušeného předpisu nemusí mít `datumZruseni` (příklad: vyhl. 62/2011 Sb. zrušená § 16 vyhl. 488/2021 Sb.).

## 4. Kontrola a push
Jako v `doplnit-krok` krok 4: odemknout, `bash skripty/kontrola.sh`, přegenerovat, `bash skripty/pushni.sh`.
V názvu zdroje v YAML nepoužívej „: “ (dvojtečku s mezerou) bez uvozovek.
