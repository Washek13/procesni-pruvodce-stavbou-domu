#!/usr/bin/env python3
"""Slovníček pojmů (data/slovnicek.yaml): kontrola a přehled docs/slovnicek.md.

Webová verze ukazuje slovníček jako záložku a v detailu kroku podtrhne první výskyt každého
pojmu; po klepnutí zobrazí jeho vysvětlení. Co se podtrhne, určuje pole `tvary`.

Použití:
    python skripty/slovnicek.py --kontrola   # jen kontrola dat (návratový kód 1 při chybě)
    python skripty/slovnicek.py              # kontrola + zapíše docs/slovnicek.md
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

import yaml

from generuj_diagram import KOREN, nacti_kroky

SOUBOR = KOREN / "data" / "slovnicek.yaml"
VYSTUP = KOREN / "docs" / "slovnicek.md"
HLAVICKA = "<!-- Vygenerováno skriptem skripty/slovnicek.py z data/slovnicek.yaml. Needitujte ručně. -->\n"
OKRUHY = {
    "urady": "Úřady a lidé kolem stavby",
    "pozemek": "Pozemek a katastr",
    "povoleni": "Povolování",
    "stavba": "Dokumentace, stavba a kolaudace",
    "site": "Sítě, voda a energie",
}
POVINNA = ("pojem", "okruh", "vysvetleni", "zdroje")
POLE = {*POVINNA, "zkratka", "tvary", "kroky"}


def nacti(soubor: Path = SOUBOR) -> list[dict]:
    if not soubor.exists():
        return []
    data = yaml.safe_load(soubor.read_text(encoding="utf-8")) or {}
    return data.get("pojmy") or []


def zkontroluj(pojmy: list[dict], id_kroku: set[str]) -> list[str]:
    """Vrátí seznam chyb (prázdný = v pořádku)."""
    chyby: list[str] = []
    nazvy: set[str] = set()
    tvary: dict[str, str] = {}
    for i, p in enumerate(pojmy):
        if not isinstance(p, dict):
            chyby.append(f"pojmy[{i}]: má být slovník")
            continue
        nazev = str(p.get("pojem") or f"#{i}")
        kde = f"pojem „{nazev}“"
        chyby += [f"{kde}: chybí pole {pole}" for pole in POVINNA if not p.get(pole)]
        chyby += [f"{kde}: neznámé pole {pole}" for pole in sorted(set(p) - POLE)]
        if nazev.lower() in nazvy:
            chyby.append(f"{kde}: duplicitní pojem")
        nazvy.add(nazev.lower())
        if p.get("okruh") and p["okruh"] not in OKRUHY:
            chyby.append(f"{kde}: neznámý okruh „{p['okruh']}“ (povolené: {', '.join(OKRUHY)})")
        spatne = [pole for pole in ("zdroje", "tvary", "kroky") if not isinstance(p.get(pole) or [], list)]
        chyby += [f"{kde}: pole {pole} má být seznam" for pole in spatne]
        if spatne:
            continue
        for z in p.get("zdroje") or []:
            if not isinstance(z, dict) or not z.get("nazev") or not str(z.get("url", "")).startswith("http"):
                chyby.append(f"{kde}: zdroj musí mít nazev a url (http…): {z!r}")
        chyby += [f"{kde}: neznámý krok „{k}“" for k in p.get("kroky") or [] if k not in id_kroku]
        for t in p.get("tvary") or []:
            if not re.fullmatch(r"[\w*]+(?: [\w*]+)*", str(t)) or not re.match(r"\w{2}", str(t)):
                chyby.append(f"{kde}: tvar „{t}“ smí mít jen slova, mezery a * a musí začínat aspoň dvěma písmeny")
            elif t in tvary:
                chyby.append(f"{kde}: tvar „{t}“ už má pojem „{tvary[t]}“")
            tvary.setdefault(t, nazev)
    return chyby


def _razeni(p: dict) -> str:
    text = unicodedata.normalize("NFD", str(p["pojem"]).lower())
    return "".join(z for z in text if not unicodedata.combining(z))


def serazene(pojmy: list[dict]) -> list[dict]:
    """Pojmy v pořadí přehledu: podle okruhů a v nich podle abecedy."""
    poradi = list(OKRUHY)
    return sorted(pojmy, key=lambda p: (poradi.index(p["okruh"]), _razeni(p)))


def vygeneruj_md(pojmy: list[dict], nazvy: dict[str, str]) -> str:
    r = [HLAVICKA, "# Slovníček pojmů\n",
         "> Zjednodušená vysvětlení pro stavebníka, ne přesné právní definice. Rozhoduje text předpisu, "
         "na který vede odkaz.\n"]
    okruh = None
    for p in serazene(pojmy):
        if p["okruh"] != okruh:
            r.append(("" if okruh is None else "\n") + f"## {OKRUHY[p['okruh']]}\n")
            okruh = p["okruh"]
        zkratka = f" ({p['zkratka']})" if p.get("zkratka") and p["zkratka"] != p["pojem"] else ""
        zdroje = "; ".join(f"[{z['nazev']}]({z['url']})" + (f", {z['paragraf']}" if z.get("paragraf") else "")
                           for z in p["zdroje"])
        kroky = ", ".join(f"[{nazvy[k]}](../kroky/{k}.md)" for k in p.get("kroky") or [])
        r.append(f"- **{p['pojem']}**{zkratka} – {str(p['vysvetleni']).strip()} *Předpis:* {zdroje}."
                 + (f" *V průvodci:* {kroky}." if kroky else ""))
    return "\n".join(r).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--kontrola", action="store_true", help="jen zkontrolovat data")
    parser.add_argument("-o", "--vystup", type=Path, default=VYSTUP)
    args = parser.parse_args()

    nazvy = {k["id"]: str(k.get("nazev", k["id"])) for k in nacti_kroky()}
    pojmy = nacti()
    chyby = zkontroluj(pojmy, set(nazvy))
    if chyby:
        print("Chyby v data/slovnicek.yaml:", *chyby, sep="\n  - ", file=sys.stderr)
        return 1
    if args.kontrola:
        print(f"OK: {len(pojmy)} pojmů bez chyb.")
        return 0
    args.vystup.parent.mkdir(parents=True, exist_ok=True)
    args.vystup.write_text(vygeneruj_md(pojmy, nazvy), encoding="utf-8")
    print(f"Zapsáno {args.vystup} ({len(pojmy)} pojmů).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
