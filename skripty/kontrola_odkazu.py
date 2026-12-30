#!/usr/bin/env python3
"""Zkontroluje dostupnost odkazů (URL) v krocích průvodce a v dokumentaci.

Prochází:
  * kroky/*.md – pole zdroje[].url, planovane_zmeny[].zdroj a odkazy v textu,
  * README.md, docs/*.md a dokumenty.yaml – odkazy v textu.

Odkazy na e-Sbírku (https://e-sbirka.gov.cz/sb/<rok>/<cislo>...) se neověřují
stažením stránky (je to JavaScriptová aplikace, která vrací 200 pro cokoli),
ale přes veřejné API: existuje-li předpis s daným číslem a rokem. Tím se
odhalí i překlep v čísle předpisu.

Výsledek každého odkazu:
  OK          – odpověď 2xx/3xx (u e-Sbírky předpis existuje),
  CHYBA       – 404/410 (i po opakovaném pokusu), neexistující doména, neplatná URL,
                neexistující předpis,
  NEOVERENO   – server automatické klienty blokuje nebo má dočasnou potíž
                (401/403/405/408/423/425/429/5xx, timeout);
                odkaz může fungovat v prohlížeči, chyba to není.

Použití:
  python skripty/kontrola_odkazu.py                # přehled, návratový kód 1 při CHYBA
  python skripty/kontrola_odkazu.py --podrobne     # i seznam NEOVERENO a OK
  python skripty/kontrola_odkazu.py --json         # strojově čitelný výstup
  python skripty/kontrola_odkazu.py --jen kroky/penb.md
  python skripty/kontrola_odkazu.py --cache 24     # znovu použije výsledky mladší než 24 h

Cache se ukládá do .vcelky/odkazy-cache.json (v .gitignore).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

KOREN = Path(__file__).resolve().parent.parent
CACHE = KOREN / ".vcelky" / "odkazy-cache.json"
UA = "Mozilla/5.0 (X11; Linux x86_64) kontrola-odkazu-pruvodce/1.0"
RE_URL = re.compile(r"https?://(?:[^\s<>\"'`\(\)\[\]\{\}]|\([^\s<>\"'`\(\)]*\))+")
RE_ESBIRKA = re.compile(r"^https?://(?:www\.)?e-sbirka\.gov\.cz/(?:eli/cz/)?sb/(\d{4})/(\d+)")
ESBIRKA_API = "https://e-sbirka.gov.cz/sbr-cache/dokumenty-sbirky/{kod}"
BLOKOVANE_KODY = {401, 403, 405, 406, 408, 423, 425, 429, 451}
PAUZA_PRED_OPAKOVANIM = 5  # sekund, než se 404/410 zkusí znovu


# Odkazy, které zatím záměrně nefungují (např. web, který teprve bude zapnut).
VYJIMKY = {
    "https://washek13.github.io/procesni-pruvodce-stavbou-domu/",  # GitHub Pages zapne Václav
}
# Odkazy do vlastního repozitáře se neověřují: repozitář je soukromý, takže anonymní
# dotaz (i z GitHub Actions) dostane 404, přestože odkaz po přihlášení funguje.
VYJIMKY_PREDPONY = (
    "https://github.com/washek13/procesni-pruvodce-stavbou-domu",
    "https://washek13.github.io/procesni-pruvodce-stavbou-domu",
    "https://raw.githubusercontent.com/washek13/procesni-pruvodce-stavbou-domu",
)


def je_vyjimka(url: str) -> bool:
    return url in VYJIMKY or url.lower().startswith(VYJIMKY_PREDPONY)


def vycisti(url: str) -> str:
    return url.rstrip(".,;:!?*_")


def zakoduj(url: str) -> str:
    """Převede znaky mimo ASCII (diakritika v cestě) na %XX."""
    return urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%~")


def najdi_odkazy(soubory: list[Path]) -> dict[str, set[str]]:
    """Vrátí {url: {soubor, ...}}."""
    odkazy: dict[str, set[str]] = {}

    def pridej(url, soubor):
        if not url or not isinstance(url, str):
            return
        url = vycisti(url.strip())
        if "..." in url or je_vyjimka(url) or not re.match(r"https?://[^/\s]+", url):
            return
        odkazy.setdefault(url, set()).add(str(soubor.relative_to(KOREN)))

    for soubor in soubory:
        text = soubor.read_text(encoding="utf-8")
        if soubor.parent.name == "kroky" and text.startswith("---"):
            m = re.match(r"^---\n(.*?)\n---\s*\n", text, re.S)
            data = (yaml.safe_load(m.group(1)) if m else None) or {}
            for z in data.get("zdroje") or []:
                pridej((z or {}).get("url"), soubor)
            for z in data.get("planovane_zmeny") or []:
                pridej((z or {}).get("zdroj"), soubor)
        for url in RE_URL.findall(text):
            pridej(url, soubor)
    return odkazy


def over_esbirku(rok: str, cislo: str) -> tuple[str, str]:
    kod = urllib.parse.quote(f"/sb/{rok}/{cislo}", safe="")
    try:
        with urllib.request.urlopen(
            urllib.request.Request(ESBIRKA_API.format(kod=kod), headers={"User-Agent": UA}), timeout=30
        ) as r:
            meta = json.load(r)
        nazev = (meta.get("nazev") or meta.get("citace") or "").strip()
        return "OK", f"předpis {cislo}/{rok} Sb. existuje" + (f": {nazev[:70]}" if nazev else "")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return "CHYBA", f"předpis {cislo}/{rok} Sb. v e-Sbírce neexistuje"
        return "NEOVERENO", f"API e-Sbírky vrátilo {e.code}"
    except Exception as e:  # noqa: BLE001
        return "NEOVERENO", f"API e-Sbírky: {e.__class__.__name__}"


def over_url(url: str) -> tuple[str, str]:
    m = RE_ESBIRKA.match(url)
    if m:
        return over_esbirku(m.group(1), m.group(2))
    kontext = ssl.create_default_context()
    posledni = ""
    metody = ["HEAD", "GET"]
    for metoda in metody:
        req = urllib.request.Request(zakoduj(url), method=metoda, headers={"User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=25, context=kontext) as r:
                return "OK", f"{r.status}"
        except urllib.error.HTTPError as e:
            posledni = f"HTTP {e.code}"
            if e.code in (404, 410):
                if metoda == "HEAD":
                    continue  # některé servery HEAD neumí; zkusit GET
                if len(metody) == 2:
                    metody.append("GET")  # 404 může být přechodná; po pauze ještě jednou
                    time.sleep(PAUZA_PRED_OPAKOVANIM)
                    continue
                return "CHYBA", posledni
            if metoda == "HEAD":
                continue
            if e.code in BLOKOVANE_KODY or e.code >= 500:
                return "NEOVERENO", posledni
            return "CHYBA", posledni
        except urllib.error.URLError as e:
            duvod = e.reason
            if isinstance(duvod, socket.gaierror):
                return "CHYBA", f"neznámá doména ({duvod})"
            posledni = f"{duvod}"
        except (TimeoutError, socket.timeout):
            posledni = "timeout"
        except (ValueError, UnicodeError) as e:
            return "CHYBA", f"neplatná URL ({e})"
        except Exception as e:  # noqa: BLE001
            posledni = e.__class__.__name__
    return "NEOVERENO", posledni or "bez odpovědi"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--jen", nargs="*", help="kontrolovat jen tyto soubory")
    ap.add_argument("--podrobne", action="store_true", help="vypsat i NEOVERENO a OK")
    ap.add_argument("--json", action="store_true", help="výstup jako JSON")
    ap.add_argument("--cache", type=float, default=0, metavar="HODIN",
                    help="použít uložené výsledky mladší než HODIN (výchozí 0 = vše znovu)")
    ap.add_argument("--vlakna", type=int, default=8)
    a = ap.parse_args()

    if a.jen:
        soubory = [KOREN / s if not Path(s).is_absolute() else Path(s) for s in a.jen]
    else:
        soubory = sorted((KOREN / "kroky").glob("*.md")) + sorted((KOREN / "docs").glob("*.md"))
        soubory += [KOREN / "README.md", KOREN / "dokumenty.yaml"]
    soubory = [s for s in soubory if s.exists()]
    odkazy = najdi_odkazy(soubory)

    cache = {}
    if CACHE.exists():
        try:
            cache = json.loads(CACHE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cache = {}
    ted = time.time()
    vysledky: dict[str, tuple[str, str]] = {}
    k_overeni = []
    for url in odkazy:
        c = cache.get(url)
        if c and a.cache and ted - c["cas"] < a.cache * 3600 and c["stav"] != "NEOVERENO":
            vysledky[url] = (c["stav"], c["detail"])
        else:
            k_overeni.append(url)

    with concurrent.futures.ThreadPoolExecutor(max_workers=a.vlakna) as ex:
        for url, vysl in zip(k_overeni, ex.map(over_url, k_overeni)):
            vysledky[url] = vysl
            cache[url] = {"stav": vysl[0], "detail": vysl[1], "cas": ted}

    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")

    radky = [
        {"url": u, "stav": s, "detail": d, "soubory": sorted(odkazy[u])}
        for u, (s, d) in sorted(vysledky.items(), key=lambda x: (x[1][0], x[0]))
    ]
    pocty = {s: sum(1 for r in radky if r["stav"] == s) for s in ("OK", "CHYBA", "NEOVERENO")}
    if a.json:
        print(json.dumps({"pocty": pocty, "odkazy": radky}, ensure_ascii=False, indent=1))
    else:
        print(f"Odkazů: {len(radky)}  OK: {pocty['OK']}  CHYBA: {pocty['CHYBA']}  "
              f"NEOVERENO (server blokuje automatické klienty): {pocty['NEOVERENO']}")
        for stav in ("CHYBA", "NEOVERENO", "OK"):
            if stav != "CHYBA" and not a.podrobne:
                continue
            for r in radky:
                if r["stav"] == stav:
                    print(f"  [{stav}] {r['url']} – {r['detail']}  ({', '.join(r['soubory'])})")
    return 1 if pocty["CHYBA"] else 0


if __name__ == "__main__":
    sys.exit(main())
