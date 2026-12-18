#!/usr/bin/env python3
"""Rozhodovací body a varianty průvodce (data/varianty.yaml): kontrola a přehled docs/varianty.md.

Varianty (svépomoc / generální dodavatel, zděná stavba / dřevostavba, stavební úřad /
autorizovaný inspektor, tepelné čerpadlo / FVE…) se popisují centrálně v data/varianty.yaml.
Každá možnost může přidávat kroky (`kroky`) a popisovat dopady na jiné kroky (`dopady`).
Webová verze z toho ukazuje u každého kroku, jak ho jednotlivé varianty mění.

Použití:
    python skripty/varianty.py --kontrola   # jen kontrola dat (návratový kód 1 při chybě)
    python skripty/varianty.py              # kontrola + zapíše docs/varianty.md
    python skripty/varianty.py --krok penb  # jak varianty ovlivňují jeden krok
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

from generuj_diagram import KOREN, nacti_kroky

SOUBOR = KOREN / "data" / "varianty.yaml"
VYSTUP = KOREN / "docs" / "varianty.md"
ID_VZOR = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REPO_URL = "https://github.com/Washek13/procesni-pruvodce-stavbou-domu"
HLAVICKA = "<!-- Vygenerováno skriptem skripty/varianty.py z data/varianty.yaml. Needitujte ručně. -->\n"

POLE_ROZHODNUTI = {"id", "nazev", "popis", "rozhoduje_se_v", "vice_moznosti", "moznosti"}
POLE_MOZNOSTI = {"id", "nazev", "popis", "vhodne_kdyz", "vyhody", "rizika", "kroky", "dopady", "zdroje"}


def nacti(soubor: Path = SOUBOR) -> list[dict]:
    if not soubor.exists():
        return []
    data = yaml.safe_load(soubor.read_text(encoding="utf-8")) or {}
    return data.get("rozhodnuti") or []


def zkontroluj(rozhodnuti: list[dict], id_kroku: set[str]) -> list[str]:
    """Vrátí seznam chyb (prázdný = v pořádku)."""
    chyby: list[str] = []
    videna: set[str] = set()

    def krok_existuje(kde: str, kid) -> None:
        if kid not in id_kroku:
            chyby.append(f"{kde}: neznámý krok „{kid}“")

    def zdroje_ok(kde: str, zdroje) -> None:
        for z in zdroje or []:
            if not isinstance(z, dict) or not z.get("nazev") or not str(z.get("url", "")).startswith("http"):
                chyby.append(f"{kde}: zdroj musí mít nazev a url (http…): {z!r}")

    for i, r in enumerate(rozhodnuti):
        if not isinstance(r, dict):
            chyby.append(f"rozhodnuti[{i}]: má být slovník")
            continue
        rid = r.get("id", f"#{i}")
        kde = f"rozhodnutí {rid}"
        for pole in ("id", "nazev", "popis", "moznosti"):
            if not r.get(pole):
                chyby.append(f"{kde}: chybí pole {pole}")
        if not ID_VZOR.match(str(rid)):
            chyby.append(f"{kde}: id musí být malá písmena, číslice a pomlčky")
        if rid in videna:
            chyby.append(f"{kde}: duplicitní id")
        videna.add(rid)
        for nezname in set(r) - POLE_ROZHODNUTI:
            chyby.append(f"{kde}: neznámé pole {nezname}")
        for kid in r.get("rozhoduje_se_v") or []:
            krok_existuje(kde, kid)
        moznosti = r.get("moznosti") or []
        if len(moznosti) < 2:
            chyby.append(f"{kde}: potřebuje aspoň dvě možnosti")
        videne_m: set[str] = set()
        for j, m in enumerate(moznosti):
            if not isinstance(m, dict):
                chyby.append(f"{kde}, možnost #{j}: má být slovník")
                continue
            mid = m.get("id", f"#{j}")
            kde_m = f"{kde}/{mid}"
            for pole in ("id", "nazev", "popis"):
                if not m.get(pole):
                    chyby.append(f"{kde_m}: chybí pole {pole}")
            if not ID_VZOR.match(str(mid)):
                chyby.append(f"{kde_m}: id musí být malá písmena, číslice a pomlčky")
            if mid in videne_m:
                chyby.append(f"{kde_m}: duplicitní id možnosti")
            videne_m.add(mid)
            for nezname in set(m) - POLE_MOZNOSTI:
                chyby.append(f"{kde_m}: neznámé pole {nezname}")
            for pole in ("vyhody", "rizika", "kroky", "dopady", "zdroje"):
                if pole in m and not isinstance(m[pole], list):
                    chyby.append(f"{kde_m}: pole {pole} má být seznam")
            for kid in m.get("kroky") or []:
                krok_existuje(kde_m, kid)
            for d in m.get("dopady") or []:
                if not isinstance(d, dict) or not d.get("krok") or not d.get("text"):
                    chyby.append(f"{kde_m}: dopad musí mít krok a text: {d!r}")
                    continue
                krok_existuje(kde_m, d["krok"])
            zdroje_ok(kde_m, m.get("zdroje"))
    return chyby


def varianty_kroku(rozhodnuti: list[dict]) -> dict[str, list[dict]]:
    """{id kroku: [{rozhodnuti, moznost, nazev_rozhodnuti, nazev_moznosti, text, druh}]}.

    druh = "krok" (krok patří k variantě), "rozhodnuti" (v kroku se rozhoduje), "dopad".
    """
    vysledek: dict[str, list[dict]] = {}

    def pridej(kid: str, r: dict, m: dict | None, druh: str, text: str) -> None:
        vysledek.setdefault(kid, []).append({
            "rozhodnuti": r["id"], "nazev_rozhodnuti": str(r["nazev"]),
            "moznost": m["id"] if m else "", "nazev_moznosti": str(m["nazev"]) if m else "",
            "druh": druh, "text": str(text).strip(),
        })

    for r in rozhodnuti:
        for kid in r.get("rozhoduje_se_v") or []:
            nazvy = ", ".join(str(m["nazev"]) for m in r.get("moznosti") or [])
            pridej(kid, r, None, "rozhodnuti", f"Zde se rozhoduje: {nazvy}.")
        for m in r.get("moznosti") or []:
            for kid in m.get("kroky") or []:
                pridej(kid, r, m, "krok", str(m.get("popis", "")).strip())
            for d in m.get("dopady") or []:
                pridej(d["krok"], r, m, "dopad", d["text"])
    return vysledek


def odkaz_kroku(kid: str, nazvy: dict[str, str]) -> str:
    return f"[{nazvy.get(kid, kid)}](../kroky/{kid}.md)"


def vygeneruj_md(rozhodnuti: list[dict], nazvy: dict[str, str], web: bool = False) -> str:
    """Markdown přehledu; web=True vynechá HTML kotvy a hlavičku (záložka webové verze)."""
    data_odkaz = f"{REPO_URL}/blob/main/data/varianty.yaml" if web else "../data/varianty.yaml"
    r_ = [] if web else [HLAVICKA, "# Varianty a rozhodovací body\n"]
    r_ += [
          "> Průvodce drží všechny možnosti otevřené. U každého rozhodnutí najdete možnosti, jejich "
          "výhody a rizika, kroky, které varianta přidává, a jak mění ostatní kroky. Data jsou "
          f"v [data/varianty.yaml]({data_odkaz}). Orientační přehled, nenahrazuje právní radu.\n",
          "## Přehled\n", "| Rozhodnutí | Možnosti | Kde se rozhoduje |", "|---|---|---|"]
    for r in rozhodnuti:
        moznosti = " · ".join(str(m["nazev"]) for m in r["moznosti"])
        if r.get("vice_moznosti"):
            moznosti += " *(lze kombinovat)*"
        kde = ", ".join(odkaz_kroku(k, nazvy) for k in r.get("rozhoduje_se_v") or []) or "—"
        nazev = r["nazev"] if web else f"[{r['nazev']}](#{r['id']})"
        r_.append(f"| {nazev} | {moznosti} | {kde} |")
    r_.append("")
    for r in rozhodnuti:
        if not web:
            r_.append(f'<a id="{r["id"]}"></a>')
        r_ += [f"## {r['nazev']}\n", str(r["popis"]).strip() + "\n"]
        if r.get("vice_moznosti"):
            r_.append("*Možnosti lze kombinovat.*\n")
        for m in r["moznosti"]:
            r_ += [f"### {m['nazev']}\n", str(m["popis"]).strip() + "\n"]
            if m.get("vhodne_kdyz"):
                r_.append(f"**Vhodné, když:** {str(m['vhodne_kdyz']).strip()}\n")
            for pole, nadpis in (("vyhody", "Výhody"), ("rizika", "Rizika a na co si dát pozor")):
                if m.get(pole):
                    r_.append(f"**{nadpis}:**\n")
                    r_ += [f"- {str(x).strip()}" for x in m[pole]]
                    r_.append("")
            if m.get("kroky"):
                r_.append("**Kroky varianty:** " + ", ".join(odkaz_kroku(k, nazvy) for k in m["kroky"]) + "\n")
            if m.get("dopady"):
                r_.append("**Dopady na další kroky:**\n")
                r_ += [f"- {odkaz_kroku(d['krok'], nazvy)}: {str(d['text']).strip()}" for d in m["dopady"]]
                r_.append("")
            if m.get("zdroje"):
                r_.append("**Zdroje:**\n")
                for z in m["zdroje"]:
                    par = f", {z['paragraf']}" if z.get("paragraf") else ""
                    r_.append(f"- [{z['nazev']}]({z['url']}){par}")
                r_.append("")
    return "\n".join(r_).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--kontrola", action="store_true", help="jen zkontrolovat data")
    parser.add_argument("--krok", help="vypsat varianty, které ovlivňují daný krok")
    parser.add_argument("-o", "--vystup", type=Path, default=VYSTUP)
    args = parser.parse_args()

    kroky = nacti_kroky()
    nazvy = {k["id"]: str(k.get("nazev", k["id"])) for k in kroky}
    rozhodnuti = nacti()
    chyby = zkontroluj(rozhodnuti, set(nazvy))
    if chyby:
        print("Chyby v data/varianty.yaml:", *chyby, sep="\n  - ", file=sys.stderr)
        return 1
    if args.krok:
        for v in varianty_kroku(rozhodnuti).get(args.krok, []):
            moznost = f" / {v['nazev_moznosti']}" if v["nazev_moznosti"] else ""
            print(f"- [{v['druh']}] {v['nazev_rozhodnuti']}{moznost}: {v['text']}")
        return 0
    pocet_m = sum(len(r["moznosti"]) for r in rozhodnuti)
    if args.kontrola:
        print(f"OK: {len(rozhodnuti)} rozhodnutí, {pocet_m} možností bez chyb.")
        return 0
    args.vystup.parent.mkdir(parents=True, exist_ok=True)
    args.vystup.write_text(vygeneruj_md(rozhodnuti, nazvy), encoding="utf-8")
    print(f"Zapsáno {args.vystup.relative_to(KOREN)} ({len(rozhodnuti)} rozhodnutí, {pocet_m} možností).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
