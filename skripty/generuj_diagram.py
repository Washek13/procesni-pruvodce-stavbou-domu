#!/usr/bin/env python3
"""Vygeneruje Mermaid flowchart z kroků v adresáři kroky/.

Použití:
    python skripty/generuj_diagram.py            # zapíše DIAGRAM.md
    python skripty/generuj_diagram.py --kontrola # jen ověří data a skončí chybou, pokud něco nesedí

Diagram zvýrazní kritickou cestu (nejdelší řetězec povinných kroků) a hrany
k volitelným krokům kreslí čárkovaně. Kontrola návazností vstupů a výstupů je
ve skriptu skripty/navaznosti.py; --kontrola vypíše její souhrn jako varování.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import navaznosti  # noqa: E402

KOREN = Path(__file__).resolve().parent.parent
ADRESAR_KROKU = KOREN / "kroky"
VYSTUP = KOREN / "DIAGRAM.md"

POVINNA_POLE = ["id", "nazev", "faze", "popis", "vstupy", "vystupy", "zavisi_na", "zdroje"]

# Nepovinná pole s orientačními odhady (viz README, „Doba a náklady“).
TYPY_NAKLADU = {"poplatek", "sluzba", "stavba", "pozemek", "jine"}
KLICE_DOBY = {"min", "max", "obvykle", "zakonna_lhuta", "poznamka", "zdroj", "volitelne"}
KLICE_NAKLADU = {"polozka", "typ", "min", "max", "zdroj", "poznamka", "volitelne"}


def zkontroluj_odhady(k: dict) -> list[str]:
    """Zkontroluje nepovinná pole doba a naklady jednoho kroku. Vrátí seznam chyb."""
    chyby = []
    s = k.get("_soubor", k.get("id"))

    def je_cislo(x) -> bool:
        return isinstance(x, int) and not isinstance(x, bool) and x >= 0

    doba = k.get("doba")
    if doba is not None:
        if not isinstance(doba, dict):
            chyby.append(f"{s}: 'doba' má být slovník (min, max, obvykle, ...)")
        else:
            for klic in set(doba) - KLICE_DOBY:
                chyby.append(f"{s}: neznámý klíč 'doba.{klic}'")
            for klic in ("min", "max"):
                if not je_cislo(doba.get(klic)):
                    chyby.append(f"{s}: 'doba.{klic}' má být nezáporné celé číslo (dny)")
            if "obvykle" in doba and not je_cislo(doba["obvykle"]):
                chyby.append(f"{s}: 'doba.obvykle' má být nezáporné celé číslo (dny)")
            hodnoty = [doba.get("min"), doba.get("obvykle", doba.get("min")), doba.get("max")]
            if all(je_cislo(h) for h in hodnoty) and not hodnoty[0] <= hodnoty[1] <= hodnoty[2]:
                chyby.append(f"{s}: má platit doba.min <= doba.obvykle <= doba.max")
    naklady = k.get("naklady")
    if naklady is not None:
        if not isinstance(naklady, list):
            chyby.append(f"{s}: 'naklady' má být seznam položek")
        else:
            for i, n in enumerate(naklady):
                kde = f"{s}: naklady[{i}]"
                if not isinstance(n, dict):
                    chyby.append(f"{kde} má být slovník")
                    continue
                for klic in set(n) - KLICE_NAKLADU:
                    chyby.append(f"{kde}: neznámý klíč '{klic}'")
                for klic in ("polozka", "zdroj"):
                    if not n.get(klic):
                        chyby.append(f"{kde}: chybí '{klic}'")
                if n.get("typ") not in TYPY_NAKLADU:
                    chyby.append(f"{kde}: 'typ' má být jedno z {sorted(TYPY_NAKLADU)}")
                if not (je_cislo(n.get("min")) and je_cislo(n.get("max"))):
                    chyby.append(f"{kde}: 'min' a 'max' mají být nezáporná celá čísla (Kč)")
                elif n["min"] > n["max"]:
                    chyby.append(f"{kde}: 'min' je větší než 'max'")
    return chyby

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
        chyby += zkontroluj_odhady(k)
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


def je_volitelny(k: dict) -> bool:
    return bool(k.get("volitelny")) or "volitelne" in navaznosti.normalizuj(k.get("nazev", ""))


def vygeneruj(kroky: list[dict], cesta: list[str]) -> str:
    radky = ["flowchart TD"]
    na_ceste = set(cesta)
    hrany_cesty = set(zip(cesta, cesta[1:]))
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
    volitelne = {k["id"] for k in kroky if je_volitelny(k)}
    index_hrany = 0
    tlusta = []
    for k in kroky:
        for dep in k.get("zavisi_na") or []:
            sipka = "-.->" if (dep in volitelne or k["id"] in volitelne) else "-->"
            radky.append(f"  {uzel_id(dep)} {sipka} {uzel_id(k['id'])}")
            if (dep, k["id"]) in hrany_cesty:
                tlusta.append(str(index_hrany))
            index_hrany += 1
    if na_ceste:
        radky.append("  classDef kriticka fill:#fff3cd,stroke:#d39e00,stroke-width:2px")
        radky.append("  class " + ",".join(uzel_id(x) for x in cesta) + " kriticka")
    if volitelne:
        radky.append("  classDef volitelny fill:#f8f9fa,stroke:#999,stroke-dasharray: 3 3")
        radky.append("  class " + ",".join(uzel_id(x) for x in sorted(volitelne - na_ceste)) + " volitelny")
    if tlusta:
        radky.append(f"  linkStyle {','.join(tlusta)} stroke:#d39e00,stroke-width:3px")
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
    slovnik = navaznosti.nacti_slovnik()
    kroky_n = navaznosti.nacti_kroky(slovnik)
    if not chyby:
        nalezy = navaznosti.analyzuj(kroky_n, slovnik)
        nesoulad = [n for n in nalezy if n.druh != "nadbytecna"]
        if nesoulad or len(nalezy) > len(nesoulad):
            varovani.append(f"návaznosti: {len(nesoulad)} nesouladů vstupů/výstupů, "
                            f"{len(nalezy) - len(nesoulad)} nadbytečných hran (podrobně: python skripty/navaznosti.py)")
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
    cesta = navaznosti.kriticka_cesta(kroky_n)
    nazvy = {k["id"]: k["nazev"] for k in kroky}
    seznam_cesty = "\n".join(
        f"{i}. [{nazvy[kid]}](kroky/{kid}.md)" for i, kid in enumerate(cesta, 1))
    obsah = (
        "# Procesní diagram\n\n"
        "<!-- Soubor je generovaný skriptem skripty/generuj_diagram.py. Needitujte ručně. -->\n\n"
        "Žlutě je zvýrazněná **kritická cesta** – nejdelší řetězec povinných kroků, bez kterých se\n"
        "k zápisu domu do katastru nedostanete. Čárkované uzly a šipky jsou volitelné kroky a větve.\n"
        "Uzel v diagramu je odkaz na popis kroku.\n\n"
        "```mermaid\n" + vygeneruj(kroky, cesta) + "\n```\n\n"
        f"## Kritická cesta ({len(cesta)} kroků)\n\n" + seznam_cesty + "\n"
    )
    VYSTUP.write_text(obsah, encoding="utf-8")
    print(f"Zapsáno {VYSTUP.relative_to(KOREN)} ({len(kroky)} kroků).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
