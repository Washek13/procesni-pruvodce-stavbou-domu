#!/usr/bin/env python3
"""Vygeneruje Mermaid flowchart z kroků v adresáři kroky/.

Použití:
    python skripty/generuj_diagram.py            # zapíše DIAGRAM.md
    python skripty/generuj_diagram.py --kontrola # jen ověří data a skončí chybou, pokud něco nesedí
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

KOREN = Path(__file__).resolve().parent.parent
ADRESAR_KROKU = KOREN / "kroky"
VYSTUP = KOREN / "DIAGRAM.md"

POVINNA_POLE = ["id", "nazev", "faze", "popis", "vstupy", "vystupy", "zavisi_na", "zdroje"]

# Pořadí a popisky fází (podgrafy v diagramu). Neznámá fáze se přidá na konec.
FAZE = {
    "pozemek": "1. Pozemek",
    "priprava": "2. Příprava a projekt",
    "povoleni": "3. Povolení stavby",
    "realizace": "4. Realizace",
    "dokonceni": "5. Dokončení a kolaudace",
}


def nacti_kroky() -> list[dict]:
    kroky = []
    for soubor in sorted(ADRESAR_KROKU.glob("*.md")):
        text = soubor.read_text(encoding="utf-8")
        if not text.startswith("---"):
            raise ValueError(f"{soubor.name}: chybí YAML hlavička (--- na začátku)")
        _, hlavicka, _ = text.split("---", 2)
        data = yaml.safe_load(hlavicka) or {}
        data["_soubor"] = soubor.name
        kroky.append(data)
    return kroky


def zkontroluj(kroky: list[dict]) -> tuple[list[str], list[str]]:
    """Vrátí (chyby, varování). Chybějící závislost je jen varování,
    protože průvodce vzniká od konce a předchozí kroky ještě nemusí existovat."""
    chyby = []
    varovani = []
    ids = {}
    for k in kroky:
        for pole in POVINNA_POLE:
            if pole not in k:
                chyby.append(f"{k['_soubor']}: chybí pole '{pole}'")
        kid = k.get("id")
        if kid in ids:
            chyby.append(f"{k['_soubor']}: duplicitní id '{kid}' (také v {ids[kid]})")
        ids[kid] = k["_soubor"]
        if kid and k["_soubor"] != f"{kid}.md":
            chyby.append(f"{k['_soubor']}: název souboru má odpovídat id ('{kid}.md')")
    for k in kroky:
        for dep in k.get("zavisi_na") or []:
            if dep not in ids:
                varovani.append(f"{k['_soubor']}: závislost '{dep}' zatím neexistuje (v diagramu jako zástupný uzel)")
    # Detekce cyklů (DFS)
    graf = {k["id"]: list(k.get("zavisi_na") or []) for k in kroky if k.get("id")}
    stav: dict[str, int] = {}

    def dfs(uzel: str, cesta: list[str]) -> None:
        stav[uzel] = 1
        for dalsi in graf.get(uzel, []):
            if stav.get(dalsi) == 1:
                chyby.append("cyklus v závislostech: " + " -> ".join(cesta + [uzel, dalsi]))
            elif dalsi in graf and stav.get(dalsi) is None:
                dfs(dalsi, cesta + [uzel])
        stav[uzel] = 2

    for uzel in graf:
        if stav.get(uzel) is None:
            dfs(uzel, [])
    return chyby, varovani


def mermaid_text(s: str) -> str:
    return s.replace('"', "#quot;")


def uzel_id(kid: str) -> str:
    return kid.replace("-", "_")


def vygeneruj(kroky: list[dict]) -> str:
    radky = ["flowchart TD"]
    podle_faze: dict[str, list[dict]] = {}
    for k in kroky:
        podle_faze.setdefault(k["faze"], []).append(k)
    poradi = list(FAZE) + [f for f in podle_faze if f not in FAZE]
    for faze in poradi:
        if faze not in podle_faze:
            continue
        radky.append(f'  subgraph faze_{faze}["{mermaid_text(FAZE.get(faze, faze))}"]')
        for k in podle_faze[faze]:
            radky.append(f'    {uzel_id(k["id"])}["{mermaid_text(k["nazev"])}"]')
        radky.append("  end")
    existujici = {k["id"] for k in kroky}
    chybejici = sorted({d for k in kroky for d in (k.get("zavisi_na") or []) if d not in existujici})
    for dep in chybejici:
        radky.append(f'  {uzel_id(dep)}["{mermaid_text(dep)} (zatím chybí)"]:::chybi')
    if chybejici:
        radky.append("  classDef chybi stroke-dasharray: 5 5,fill:#f5f5f5,color:#888")
    for k in kroky:
        for dep in k.get("zavisi_na") or []:
            radky.append(f"  {uzel_id(dep)} --> {uzel_id(k['id'])}")
    for k in kroky:
        radky.append(f'  click {uzel_id(k["id"])} "kroky/{k["_soubor"]}"')
    return "\n".join(radky)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--kontrola", action="store_true", help="jen zkontrolovat data")
    parser.add_argument("--prisne", action="store_true", help="považovat varování za chyby")
    args = parser.parse_args()

    kroky = nacti_kroky()
    chyby, varovani = zkontroluj(kroky)
    if varovani:
        print("Varování:", *varovani, sep="\n  - ", file=sys.stderr)
        if args.prisne:
            chyby += varovani
    if chyby:
        print("Nalezené chyby:", *chyby, sep="\n  - ", file=sys.stderr)
        return 1
    if args.kontrola:
        print(f"OK: {len(kroky)} kroků bez chyb ({len(varovani)} varování).")
        return 0
    obsah = (
        "# Procesní diagram\n\n"
        "<!-- Soubor je generovaný skriptem skripty/generuj_diagram.py. Needitujte ručně. -->\n\n"
        "```mermaid\n" + vygeneruj(kroky) + "\n```\n"
    )
    VYSTUP.write_text(obsah, encoding="utf-8")
    print(f"Zapsáno {VYSTUP.relative_to(KOREN)} ({len(kroky)} kroků).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
