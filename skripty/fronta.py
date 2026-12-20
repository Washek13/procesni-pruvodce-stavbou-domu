#!/usr/bin/env python3
"""Fronta práce pro včeličky (prace/fronta.yaml).

Týdenní „plánovačka“ (skill planovat-praci) prochází repozitář a zakládá do fronty
úkoly: doplnění dat, opravy, ověření, správu skriptů a webu. Denní pracovní
včeličky (skill doplnit-krok) berou úkoly z fronty podle priority; když je fronta
prázdná, vrací se k výběru kroků skriptem dalsi_krok.py.

Použití:
    python skripty/fronta.py                        # přehled čekajících úkolů
    python skripty/fronta.py --vse                  # přehled všech úkolů
    python skripty/fronta.py --dalsi [--json]       # nejprioritnější úkol k převzetí
    python skripty/fronta.py --vzit ID --beh BEH    # převzít úkol (stav probiha)
    python skripty/fronta.py --hotovo ID --beh BEH --poznamka "co se udělalo"
    python skripty/fronta.py --vratit ID --poznamka "proč nedokončeno"
    python skripty/fronta.py --pridat --typ oprava --nazev "..." --popis "..." \
        [--kroky a,b] [--priorita 50] [--schvaleni]
    python skripty/fronta.py --uklid [--dny 28]     # smaže hotové úkoly starší než N dní
    python skripty/fronta.py --kontrola             # validace souboru (CI)

Převzetí úkolu musí být commitnuté a pushnuté do main, stejně jako zámky kroků.
Úkol ve stavu probiha starší než --platnost hodin se považuje za opuštěný a nabízí se znovu.
Úkol s „schvaleni: potreba“ je jen návrh pro Václava; včeličky ho neberou, dokud
ho Václav neschválí (pole se smaže nebo nastaví na „ano“).
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

KOREN = Path(__file__).resolve().parent.parent
SOUBOR = KOREN / "prace" / "fronta.yaml"

TYPY = ("doplneni", "overeni", "oprava", "sprava", "hlidani")
STAVY = ("ceka", "probiha", "hotovo", "odlozeno")
POVINNA = ("id", "typ", "nazev", "popis", "priorita", "stav", "zalozeno")


def ted() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def iso(d: datetime) -> str:
    return d.strftime("%Y-%m-%dT%H:%MZ")


def parsuj_cas(text) -> datetime | None:
    if not text:
        return None
    if isinstance(text, datetime):
        return text if text.tzinfo else text.replace(tzinfo=timezone.utc)
    s = str(text).replace("Z", "+00:00")
    try:
        d = datetime.fromisoformat(s)
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def nacti(soubor: Path = SOUBOR) -> dict:
    if not soubor.exists():
        return {"ukoly": []}
    data = yaml.safe_load(soubor.read_text(encoding="utf-8")) or {}
    data.setdefault("ukoly", [])
    return data


def uloz(data: dict, soubor: Path = SOUBOR) -> None:
    soubor.parent.mkdir(parents=True, exist_ok=True)
    hlavicka = (
        "# Fronta práce pro včeličky. Spravuje ji skripty/fronta.py a týdenní plánovačka\n"
        "# (skill .claude/skills/planovat-praci). Ručně upravovat lze, formát hlídá --kontrola.\n"
    )
    telo = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=110)
    soubor.write_text(hlavicka + telo, encoding="utf-8")


def zkontroluj(data: dict) -> list[str]:
    chyby = []
    ids = set()
    for i, u in enumerate(data.get("ukoly", [])):
        oznaceni = u.get("id", f"#{i}")
        for pole in POVINNA:
            if pole not in u:
                chyby.append(f"{oznaceni}: chybí pole '{pole}'")
        if u.get("id") in ids:
            chyby.append(f"{oznaceni}: duplicitní id")
        ids.add(u.get("id"))
        if u.get("typ") not in TYPY:
            chyby.append(f"{oznaceni}: neznámý typ '{u.get('typ')}' (povolené: {', '.join(TYPY)})")
        if u.get("stav") not in STAVY:
            chyby.append(f"{oznaceni}: neznámý stav '{u.get('stav')}' (povolené: {', '.join(STAVY)})")
        if not isinstance(u.get("priorita"), int):
            chyby.append(f"{oznaceni}: priorita musí být celé číslo")
        if not isinstance(u.get("kroky", []), list):
            chyby.append(f"{oznaceni}: kroky musí být seznam")
        if u.get("stav") == "probiha" and not u.get("beh"):
            chyby.append(f"{oznaceni}: stav probiha bez pole beh")
    return chyby


def je_k_dispozici(u: dict, platnost_h: float, nyni: datetime | None = None) -> bool:
    nyni = nyni or ted()
    if u.get("schvaleni") == "potreba":
        return False
    if u.get("stav") == "ceka":
        return True
    if u.get("stav") == "probiha":
        prevzato = parsuj_cas(u.get("prevzato"))
        return prevzato is None or nyni - prevzato > timedelta(hours=platnost_h)
    return False


def k_dispozici(data: dict, platnost_h: float, nyni: datetime | None = None) -> list[dict]:
    ukoly = [u for u in data["ukoly"] if je_k_dispozici(u, platnost_h, nyni)]
    return sorted(ukoly, key=lambda u: (-u.get("priorita", 0), str(u.get("zalozeno", ""))))


def najdi(data: dict, uid: str) -> dict:
    for u in data["ukoly"]:
        if u.get("id") == uid:
            return u
    raise SystemExit(f"Úkol '{uid}' ve frontě není.")


def nove_id(data: dict, nyni: datetime) -> str:
    zaklad = nyni.strftime("%Y%m%d")
    n = 1
    ids = {u.get("id") for u in data["ukoly"]}
    while f"u{zaklad}-{n:02d}" in ids:
        n += 1
    return f"u{zaklad}-{n:02d}"


def vypis(ukoly: list[dict]) -> None:
    if not ukoly:
        print("Ve frontě nic není.")
        return
    for u in ukoly:
        znacka = " [čeká na schválení]" if u.get("schvaleni") == "potreba" else ""
        kroky = f" ({', '.join(u['kroky'])})" if u.get("kroky") else ""
        print(f"{u['priorita']:>4}  {u['id']}  {u['stav']:<8} {u['typ']:<9} {u['nazev']}{kroky}{znacka}")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--soubor", type=Path, default=SOUBOR)
    p.add_argument("--vse", action="store_true", help="vypsat všechny úkoly")
    p.add_argument("--dalsi", action="store_true", help="vypsat úkol k převzetí")
    p.add_argument("--json", action="store_true")
    p.add_argument("--vzit", metavar="ID")
    p.add_argument("--hotovo", metavar="ID")
    p.add_argument("--vratit", metavar="ID")
    p.add_argument("--pridat", action="store_true")
    p.add_argument("--uklid", action="store_true")
    p.add_argument("--kontrola", action="store_true")
    p.add_argument("--beh", default="")
    p.add_argument("--poznamka", default="")
    p.add_argument("--typ", choices=TYPY)
    p.add_argument("--nazev")
    p.add_argument("--popis")
    p.add_argument("--kroky", default="")
    p.add_argument("--priorita", type=int, default=50)
    p.add_argument("--schvaleni", action="store_true", help="úkol je jen návrh, čeká na Václava")
    p.add_argument("--platnost", type=float, default=6.0, help="po kolika hodinách propadne převzetí")
    p.add_argument("--dny", type=int, default=28)
    a = p.parse_args(argv)

    data = nacti(a.soubor)
    nyni = ted()

    if a.kontrola:
        chyby = zkontroluj(data)
        for c in chyby:
            print(f"CHYBA {c}")
        print("Fronta je v pořádku." if not chyby else f"{len(chyby)} chyb ve frontě.")
        return 1 if chyby else 0

    if a.dalsi:
        volne = k_dispozici(data, a.platnost, nyni)
        if a.json:
            print(json.dumps(volne[0] if volne else None, ensure_ascii=False, default=str, indent=2))
        else:
            vypis(volne[:1])
        return 0

    if a.vzit:
        u = najdi(data, a.vzit)
        if not je_k_dispozici(u, a.platnost, nyni):
            print(f"Úkol {a.vzit} nelze převzít (stav {u.get('stav')}, beh {u.get('beh')}).", file=sys.stderr)
            return 1
        if not a.beh:
            raise SystemExit("--vzit potřebuje --beh")
        u.update(stav="probiha", beh=a.beh, prevzato=iso(nyni))
        uloz(data, a.soubor)
        print(f"Převzato: {a.vzit} ({a.beh})")
        return 0

    if a.hotovo:
        u = najdi(data, a.hotovo)
        u.update(stav="hotovo", hotovo=iso(nyni))
        if a.beh:
            u["beh"] = a.beh
        if a.poznamka:
            u["vysledek"] = a.poznamka
        uloz(data, a.soubor)
        print(f"Hotovo: {a.hotovo}")
        return 0

    if a.vratit:
        u = najdi(data, a.vratit)
        u["stav"] = "ceka"
        for pole in ("beh", "prevzato"):
            u.pop(pole, None)
        if a.poznamka:
            u.setdefault("poznamky", []).append(f"{iso(nyni)}: {a.poznamka}")
        uloz(data, a.soubor)
        print(f"Vráceno do fronty: {a.vratit}")
        return 0

    if a.pridat:
        if not (a.typ and a.nazev and a.popis):
            raise SystemExit("--pridat potřebuje --typ, --nazev a --popis")
        u = {"id": nove_id(data, nyni), "typ": a.typ, "nazev": a.nazev, "popis": a.popis,
             "kroky": [k.strip() for k in a.kroky.split(",") if k.strip()],
             "priorita": a.priorita, "stav": "ceka", "zalozeno": iso(nyni)}
        if a.schvaleni:
            u["schvaleni"] = "potreba"
        data["ukoly"].append(u)
        uloz(data, a.soubor)
        print(f"Přidáno: {u['id']}")
        return 0

    if a.uklid:
        hranice = nyni - timedelta(days=a.dny)
        pred = len(data["ukoly"])
        data["ukoly"] = [u for u in data["ukoly"]
                         if not (u.get("stav") == "hotovo" and (parsuj_cas(u.get("hotovo")) or nyni) < hranice)]
        uloz(data, a.soubor)
        print(f"Smazáno {pred - len(data['ukoly'])} hotových úkolů starších než {a.dny} dní.")
        return 0

    ukoly = data["ukoly"] if a.vse else [u for u in data["ukoly"] if u.get("stav") in ("ceka", "probiha")]
    vypis(sorted(ukoly, key=lambda u: (-u.get("priorita", 0), str(u.get("zalozeno", "")))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
