#!/usr/bin/env python3
"""Vybere kroky průvodce, na kterých má smysl pracovat jako na dalších.

Slouží pro opakované automatické běhy („včeličky“), které průvodce doplňují
krok po kroku. Zároveň spravuje zámky, aby dva běhy nedělaly na stejném kroku.

Použití:
    python skripty/dalsi_krok.py                   # seznam kandidátů podle priority
    python skripty/dalsi_krok.py --pocet 2 --json  # strojově čitelný výstup
    python skripty/dalsi_krok.py --zamknout ID --beh NAZEV_BEHU
    python skripty/dalsi_krok.py --odemknout ID
    python skripty/dalsi_krok.py --zamky           # vypíše platné zámky

Zámek je soubor .vcelky/zamky/<id>.json. Aby platil i pro ostatní běhy, musí se
commitnout a pushnout do main (push, který neprojde kvůli konfliktu, znamená,
že krok mezitím zamkl někdo jiný). Zámek starší než --platnost hodin se ignoruje.

Priorita (vyšší = dřív):
  * chybějící krok, na který jiný krok odkazuje v zavisi_na (nový krok)  100 + 10 za každý odkaz
  * krok ve stavu rozpracovano                                           40
      + 20 bez primárního zdroje (e-Sbírka, zakonyprolidi.cz)
      + 10 za každou plánovanou změnu podloženou jen sekundárním zdrojem
      + 10 krátký text těla (< 400 znaků)
      +  5 méně než 2 zdroje
  * krok ve stavu overeno se nenabízí
Krok upravený v gitu během posledních --klid hodin se přeskočí (může na něm
pracovat jiné vlákno), stejně jako krok s platným zámkem.
Nový krok se nenabízí, pokud se ve fázi kroků, které na něj odkazují, během
posledních --klid-faze hodin cokoli měnilo: fázi nejspíš právě plní jiné vlákno,
které zámky nezná. Přepínač --bez-novych nové kroky vypne úplně.
"""
from __future__ import annotations

import re
import argparse
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

KOREN = Path(__file__).resolve().parent.parent
ADRESAR_KROKU = KOREN / "kroky"
ADRESAR_ZAMKU = KOREN / ".vcelky" / "zamky"

PRIMARNI_ZDROJE = ("e-sbirka.gov.cz", "zakonyprolidi.cz", "psp.cz/sqw/sbirka", "psp.cz/sqw/historie", "aspi.cz",
                   "eur-lex.europa.eu",
                   # stav nařízení vlády v legislativním procesu (výsledky jednání vlády, eKLEP)
                   "vlada.gov.cz/cz/media-centrum/aktualne/vysledky-jednani-vlady", "odok.gov.cz/portal/veklep",
                   # plán legislativních prací vlády (schválen usnesením vlády) – plánované termíny předpisů
                   "vlada.gov.cz/assets/ppov/lrv")


def nacti_kroky() -> dict[str, dict]:
    kroky = {}
    for soubor in sorted(ADRESAR_KROKU.glob("*.md")):
        text = soubor.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        _, hlavicka, telo = re.split(r"^---[ \t]*$", text, maxsplit=2, flags=re.M)
        data = yaml.safe_load(hlavicka) or {}
        data["_soubor"] = soubor
        data["_telo"] = telo.strip()
        kroky[data.get("id", soubor.stem)] = data
    return kroky


def je_primarni(url: str | None) -> bool:
    return bool(url) and any(p in url for p in PRIMARNI_ZDROJE)


def posledni_zmena(soubor: Path) -> float | None:
    """Unixový čas posledního commitu souboru, nebo None (necommitovaný soubor)."""
    try:
        vystup = subprocess.run(
            ["git", "log", "-1", "--format=%ct", "--", str(soubor)],
            cwd=KOREN, capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return float(vystup) if vystup else None


def platne_zamky(platnost_h: float) -> dict[str, dict]:
    zamky = {}
    if not ADRESAR_ZAMKU.exists():
        return zamky
    ted = time.time()
    for soubor in ADRESAR_ZAMKU.glob("*.json"):
        try:
            data = json.loads(soubor.read_text(encoding="utf-8"))
            zalozen = datetime.fromisoformat(data["zalozen"]).timestamp()
        except (ValueError, KeyError, json.JSONDecodeError):
            continue
        if ted - zalozen < platnost_h * 3600:
            zamky[soubor.stem] = data
    return zamky


def kandidati(klid_h: float, platnost_h: float, klid_faze_h: float = 12.0,
              bez_novych: bool = False) -> list[dict]:
    kroky = nacti_kroky()
    zamky = platne_zamky(platnost_h)
    ted = time.time()
    vysledek = []

    # 1) Chybějící kroky, na které se odkazuje.
    odkazy: dict[str, list[str]] = {}
    for kid, k in kroky.items():
        for dep in k.get("zavisi_na") or []:
            if dep not in kroky:
                odkazy.setdefault(dep, []).append(kid)
    zmeny = {kid: posledni_zmena(k["_soubor"]) for kid, k in kroky.items()}
    aktivni_faze = {
        k.get("faze") for kid, k in kroky.items()
        if zmeny[kid] is not None and ted - zmeny[kid] < klid_faze_h * 3600
    }
    for dep, odkud in odkazy.items():
        if bez_novych or dep in zamky:
            continue
        if any(kroky[o].get("faze") in aktivni_faze for o in odkud):
            continue
        vysledek.append({
            "id": dep,
            "akce": "vytvorit",
            "priorita": 100 + 10 * len(odkud),
            "duvody": [f"krok chybí, odkazuje na něj: {', '.join(sorted(odkud))}"],
            "soubor": f"kroky/{dep}.md",
        })

    # 2) Rozpracované kroky.
    for kid, k in kroky.items():
        if k.get("stav") == "overeno" or kid in zamky:
            continue
        zmena = zmeny[kid]
        if zmena is not None and ted - zmena < klid_h * 3600:
            continue
        priorita = 40
        duvody = ["stav rozpracovano"]
        zdroje = k.get("zdroje") or []
        if not any(je_primarni(z.get("url")) for z in zdroje if isinstance(z, dict)):
            priorita += 20
            duvody.append("chybí primární zdroj (e-Sbírka / zakonyprolidi.cz)")
        for zmena_pravni in k.get("planovane_zmeny") or []:
            if isinstance(zmena_pravni, dict) and not je_primarni(zmena_pravni.get("zdroj")):
                priorita += 10
                duvody.append("plánovaná změna neověřená v primárním zdroji: "
                              + str(zmena_pravni.get("popis", ""))[:80])
        if len(k["_telo"]) < 400:
            priorita += 10
            duvody.append("krátký podrobný text")
        if len(zdroje) < 2:
            priorita += 5
            duvody.append("méně než 2 zdroje")
        vysledek.append({
            "id": kid,
            "akce": "doplnit",
            "priorita": priorita,
            "duvody": duvody,
            "soubor": str(k["_soubor"].relative_to(KOREN)),
        })

    vysledek.sort(key=lambda x: (-x["priorita"], x["id"]))
    return vysledek


def zamknout(kid: str, beh: str) -> int:
    ADRESAR_ZAMKU.mkdir(parents=True, exist_ok=True)
    soubor = ADRESAR_ZAMKU / f"{kid}.json"
    data = {"id": kid, "beh": beh, "zalozen": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    soubor.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Zamčeno: {soubor.relative_to(KOREN)} (commitněte a pushněte, aby zámek platil)")
    return 0


def odemknout(kid: str) -> int:
    soubor = ADRESAR_ZAMKU / f"{kid}.json"
    if soubor.exists():
        soubor.unlink()
        print(f"Odemčeno: {soubor.relative_to(KOREN)}")
    else:
        print(f"Zámek {kid} neexistuje.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pocet", type=int, default=5, help="kolik kandidátů vypsat (výchozí 5)")
    parser.add_argument("--json", action="store_true", help="výstup v JSON")
    parser.add_argument("--klid", type=float, default=2.0,
                        help="přeskočit kroky změněné v posledních N hodinách (výchozí 2)")
    parser.add_argument("--platnost", type=float, default=3.0,
                        help="platnost zámku v hodinách (výchozí 3)")
    parser.add_argument("--klid-faze", type=float, default=12.0,
                        help="nenabízet nové kroky ve fázi změněné v posledních N hodinách (výchozí 12)")
    parser.add_argument("--bez-novych", action="store_true", help="nenabízet vytvoření nových kroků")
    parser.add_argument("--zamknout", metavar="ID", help="založit zámek na krok")
    parser.add_argument("--odemknout", metavar="ID", help="smazat zámek kroku")
    parser.add_argument("--beh", default="nepojmenovany-beh", help="název běhu do zámku")
    parser.add_argument("--zamky", action="store_true", help="vypsat platné zámky")
    args = parser.parse_args()

    if args.zamknout:
        return zamknout(args.zamknout, args.beh)
    if args.odemknout:
        return odemknout(args.odemknout)
    if args.zamky:
        zamky = platne_zamky(args.platnost)
        if args.json:
            print(json.dumps(zamky, ensure_ascii=False, indent=2))
        else:
            for kid, z in sorted(zamky.items()):
                print(f"{kid}: {z.get('beh')} od {z.get('zalozen')}")
            if not zamky:
                print("Žádné platné zámky.")
        return 0

    seznam = kandidati(args.klid, args.platnost, args.klid_faze, args.bez_novych)[: args.pocet]
    if args.json:
        print(json.dumps(seznam, ensure_ascii=False, indent=2))
        return 0
    if not seznam:
        print("Žádný kandidát: vše je ověřeno, zamčeno, nebo nedávno změněno.")
        return 0
    for i, k in enumerate(seznam, 1):
        print(f"{i}. [{k['priorita']}] {k['akce']} {k['id']} ({k['soubor']})")
        for d in k["duvody"]:
            print(f"     - {d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
