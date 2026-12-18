#!/usr/bin/env python3
"""Doplní do kroků nepovinná pole `doba` a `naklady` ze souboru s odhady.

Mění jen hlavičku kroku: nová pole vloží jako text před řádek `stav:` (nebo před
uzavírací `---`), ostatní obsah kroku nechá beze změny. Krok, který pole už má,
přeskočí (pokud není --prepsat), stejně jako krok s platným zámkem jiného běhu
(.vcelky/zamky/<id>.json, viz skripty/dalsi_krok.py).

Formát vstupního souboru (YAML):
    <id-kroku>:
      doba: {min: 7, obvykle: 14, max: 30, poznamka: ..., zdroj: ...}
      naklady:
        - {polozka: ..., typ: poplatek, min: 1000, max: 1000, zdroj: ...}

Použití:
    python skripty/dopln_odhady.py odhady.yaml [dalsi.yaml ...]
    python skripty/dopln_odhady.py --beh MUJ_BEH odhady.yaml   # zámky tohoto běhu nevadí
    python skripty/dopln_odhady.py --jen penb odhady.yaml      # jen vybrané kroky
    python skripty/dopln_odhady.py --prepsat odhady.yaml       # nahradí existující pole
"""
from __future__ import annotations

import re
import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generuj_diagram import ADRESAR_KROKU, KOREN, zkontroluj_odhady  # noqa: E402

ADRESAR_ZAMKU = KOREN / ".vcelky" / "zamky"
PORADI_DOBY = ["min", "obvykle", "max", "zakonna_lhuta", "volitelne", "poznamka", "zdroj"]
PORADI_NAKLADU = ["polozka", "typ", "min", "max", "volitelne", "poznamka", "zdroj"]


def zamek_jineho_behu(kid: str, beh: str | None, platnost_h: float) -> str | None:
    soubor = ADRESAR_ZAMKU / f"{kid}.json"
    if not soubor.exists():
        return None
    try:
        data = json.loads(soubor.read_text(encoding="utf-8"))
        zalozen = datetime.fromisoformat(data["zalozen"]).timestamp()
    except (ValueError, KeyError):
        return None
    if time.time() - zalozen > platnost_h * 3600 or data.get("beh") == beh:
        return None
    return data.get("beh", "?")


def serad(d: dict, poradi: list[str]) -> dict:
    return {k: d[k] for k in poradi if k in d} | {k: v for k, v in d.items() if k not in poradi}


class _Odsazeny(yaml.SafeDumper):
    """Odsadí položky seznamů stejně jako ostatní kroky (`  - nazev: ...`)."""

    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)


def yaml_blok(odhad: dict) -> str:
    data = {}
    if "doba" in odhad:
        data["doba"] = serad(odhad["doba"], PORADI_DOBY)
    if "naklady" in odhad:
        data["naklady"] = [serad(n, PORADI_NAKLADU) for n in odhad["naklady"] or []]
    return yaml.dump(data, Dumper=_Odsazeny, allow_unicode=True, sort_keys=False, width=100)


def odstran_pole(radky: list[str], pole: set[str]) -> list[str]:
    """Odstraní z hlavičky klíče nejvyšší úrovně `pole` i s jejich odsazeným obsahem."""
    vysledek, preskakuj = [], False
    for r in radky:
        if r and not r[0].isspace() and not r.startswith("-"):
            preskakuj = r.split(":", 1)[0] in pole
        if not preskakuj:
            vysledek.append(r)
    return vysledek


def dopln(soubor: Path, odhad: dict, prepsat: bool) -> bool:
    text = soubor.read_text(encoding="utf-8")
    _, hlavicka, telo = re.split(r"^---[ \t]*$", text, maxsplit=2, flags=re.M)
    data = yaml.safe_load(hlavicka) or {}
    odhad = {k: v for k, v in odhad.items() if k in ("doba", "naklady")}
    if not prepsat:
        odhad = {k: v for k, v in odhad.items() if k not in data}
    if not odhad:
        return False
    radky = hlavicka.strip("\n").split("\n")
    if prepsat:
        radky = odstran_pole(radky, set(odhad))
    vlozit = yaml_blok(odhad).rstrip("\n").split("\n")
    pozice = next((i for i, r in enumerate(radky) if r.startswith("stav:")), len(radky))
    radky[pozice:pozice] = vlozit
    novy = "---\n" + "\n".join(radky) + "\n---" + telo
    kontrola = yaml.safe_load(re.split(r"^---[ \t]*$", novy, maxsplit=2, flags=re.M)[1])
    if any(kontrola.get(k) != data.get(k) for k in data if k not in odhad):
        raise RuntimeError(f"{soubor.name}: vložení by změnilo jiná pole, přeskakuji")
    soubor.write_text(novy, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("soubory", nargs="+", type=Path, help="YAML soubory s odhady")
    parser.add_argument("--beh", help="název běhu; vlastní zámky nebrání úpravě")
    parser.add_argument("--platnost", type=float, default=3.0, help="platnost zámku v hodinách")
    parser.add_argument("--jen", nargs="+", metavar="ID", help="doplnit jen tyto kroky")
    parser.add_argument("--prepsat", action="store_true", help="nahradit existující doba/naklady")
    args = parser.parse_args()

    odhady: dict[str, dict] = {}
    for s in args.soubory:
        odhady |= yaml.safe_load(s.read_text(encoding="utf-8")) or {}

    zmeneno, preskoceno = [], []
    for kid, odhad in sorted(odhady.items()):
        if args.jen and kid not in args.jen:
            continue
        soubor = ADRESAR_KROKU / f"{kid}.md"
        if not soubor.exists():
            preskoceno.append(f"{kid}: krok neexistuje")
            continue
        chyby = zkontroluj_odhady({"_soubor": f"{kid} (odhad)", **odhad})
        if chyby:
            preskoceno += chyby
            continue
        beh = zamek_jineho_behu(kid, args.beh, args.platnost)
        if beh:
            preskoceno.append(f"{kid}: zamčeno během {beh}")
            continue
        try:
            if dopln(soubor, odhad, args.prepsat):
                zmeneno.append(kid)
        except RuntimeError as e:
            preskoceno.append(str(e))
    print(f"Doplněno {len(zmeneno)} kroků: {', '.join(zmeneno) or '-'}")
    if preskoceno:
        print("Přeskočeno:", *preskoceno, sep="\n  - ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
