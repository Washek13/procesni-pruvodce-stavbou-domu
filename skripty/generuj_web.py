#!/usr/bin/env python3
"""Vygeneruje statickou webovou stránku průvodce (docs/index.html) z kroků v adresáři kroky/.

Stránka je jeden soubor bez závislostí a bez build kroku: data kroků jsou vložená jako JSON,
rozvržení diagramu, filtry a detail kroku obstarává vložený JavaScript.

Použití:
    python skripty/generuj_web.py                 # zapíše docs/index.html
    python skripty/generuj_web.py -o jiny.html    # jiný výstupní soubor
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import generuj_seznamy
import navaznosti
import slovnicek
import varianty
from generuj_diagram import FAZE, KOREN, je_volitelny, nacti_kroky, zkontroluj

VYSTUP = KOREN / "docs" / "index.html"
SABLONA = Path(__file__).resolve().parent / "web_sablona.html"
REPO_URL = "https://github.com/Washek13/procesni-pruvodce-stavbou-domu"

# Závorka s „volitelné“ se z názvu v uzlu odstraní, protože ji nahradí štítek.
ZAVORKA_VOLITELNE = re.compile(r"\s*\((?:[^()]*,\s*)?volitelné(?:\s*[–-]\s*([^()]*))?\)", re.IGNORECASE)


def kratky_nazev(nazev: str) -> str:
    def nahrad(m: re.Match) -> str:
        return f" ({m.group(1).strip()})" if m.group(1) else ""

    return ZAVORKA_VOLITELNE.sub(nahrad, nazev).strip()


def telo_kroku(soubor: str) -> str:
    text = (KOREN / "kroky" / soubor).read_text(encoding="utf-8")
    return re.split(r"^---[ \t]*$", text, maxsplit=2, flags=re.M)[2].strip()


def priprav_data(kroky: list[dict], kriticka: list[str]) -> dict:
    rozhodnuti = varianty.nacti()
    pojmy = slovnicek.serazene(slovnicek.nacti())
    podle_kroku = varianty.varianty_kroku(rozhodnuti)
    vystup = []
    for k in kroky:
        nazev = str(k.get("nazev", k["id"]))
        vystup.append({
            "id": k["id"],
            "nazev": nazev,
            "kratky": kratky_nazev(nazev),
            "faze": k.get("faze", ""),
            "popis": str(k.get("popis") or "").strip(),
            "vstupy": [str(x) for x in k.get("vstupy") or []],
            "vystupy": [str(x) for x in k.get("vystupy") or []],
            "zavisi_na": [str(x) for x in k.get("zavisi_na") or []],
            "zdroje": [
                {"nazev": str(z.get("nazev", "")), "url": str(z.get("url", "")),
                 "paragraf": str(z.get("paragraf") or "")}
                for z in k.get("zdroje") or [] if isinstance(z, dict)
            ],
            "planovane_zmeny": [
                {"popis": str(z.get("popis", "")), "ucinnost": str(z.get("ucinnost") or ""),
                 "zdroj": str(z.get("zdroj") or "")}
                for z in k.get("planovane_zmeny") or [] if isinstance(z, dict)
            ],
            "stav": str(k.get("stav") or "rozpracovano"),
            "volitelne": je_volitelny(k),
            "varianty": podle_kroku.get(k["id"], []),
            "telo": telo_kroku(k["_soubor"]),
            "soubor": k["_soubor"],
        })
    return {
        "faze": [{"id": f, "nazev": n} for f, n in FAZE.items()],
        "kroky": vystup,
        "kriticka": kriticka,
        "repo": REPO_URL,
        "seznamy": priprav_seznamy() + priprav_varianty(rozhodnuti, kroky) + priprav_slovnicek(pojmy, kroky),
        "pojmy": [{"pojem": p["pojem"], "tvary": p.get("tvary") or [], "vysvetleni": str(p["vysvetleni"]).strip(),
                   "zdroje": [{pole: str(z.get(pole) or "") for pole in ("nazev", "url", "paragraf")} for z in p["zdroje"]]}
                  for p in pojmy],
    }


def priprav_seznamy() -> list[dict]:
    """Přehledy pro stavebníka (kontrolní seznam, registr dokumentů…) jako Markdown pro záložky."""
    texty, _ = generuj_seznamy.vygeneruj_vse(s_id=True)
    return [{"id": sid, "nazev": generuj_seznamy.SEZNAMY[sid],
             "md": text.replace(generuj_seznamy.HLAVICKA, "", 1).strip()}
            for sid, text in texty.items()]


def priprav_varianty(rozhodnuti: list[dict], kroky: list[dict]) -> list[dict]:
    """Záložka „Varianty“ s přehledem rozhodovacích bodů (data/varianty.yaml)."""
    if not rozhodnuti:
        return []
    nazvy = {k["id"]: str(k.get("nazev", k["id"])) for k in kroky}
    return [{"id": "varianty", "nazev": "Varianty", "md": varianty.vygeneruj_md(rozhodnuti, nazvy, web=True)}]


def priprav_slovnicek(pojmy: list[dict], kroky: list[dict]) -> list[dict]:
    """Záložka „Slovníček“ (data/slovnicek.yaml)."""
    if not pojmy:
        return []
    nazvy = {k["id"]: str(k.get("nazev", k["id"])) for k in kroky}
    md = slovnicek.vygeneruj_md(pojmy, nazvy).replace(slovnicek.HLAVICKA, "", 1).strip()
    return [{"id": "slovnicek", "nazev": "Slovníček", "md": md}]


def vygeneruj_html(data: dict) -> str:
    sablona = SABLONA.read_text(encoding="utf-8")
    # "</" uvnitř <script> by ukončilo blok, proto se escapuje.
    js_data = json.dumps(data, ensure_ascii=False, indent=None, sort_keys=False).replace("</", "<\\/")
    return sablona.replace("/*__DATA__*/null", js_data)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("-o", "--vystup", type=Path, default=VYSTUP, help="výstupní soubor")
    args = parser.parse_args()

    kroky = nacti_kroky()
    chyby, _ = zkontroluj(kroky)
    if chyby:
        print("Nalezené chyby (oprav je, nebo spusť generuj_diagram.py --kontrola):",
              *chyby, sep="\n  - ", file=sys.stderr)
        return 1
    chyby_v = varianty.zkontroluj(varianty.nacti(), {k["id"] for k in kroky})
    if chyby_v:
        print("Chyby v data/varianty.yaml (spusť varianty.py --kontrola):", *chyby_v, sep="\n  - ", file=sys.stderr)
        return 1
    chyby_s = slovnicek.zkontroluj(slovnicek.nacti(), {k["id"] for k in kroky})
    if chyby_s:
        print("Chyby v data/slovnicek.yaml (spusť slovnicek.py --kontrola):", *chyby_s, sep="\n  - ", file=sys.stderr)
        return 1
    kriticka = navaznosti.kriticka_cesta(navaznosti.nacti_kroky(navaznosti.nacti_slovnik()))
    html = vygeneruj_html(priprav_data(kroky, kriticka))
    args.vystup.parent.mkdir(parents=True, exist_ok=True)
    args.vystup.write_text(html, encoding="utf-8")
    try:
        cesta = args.vystup.resolve().relative_to(KOREN)
    except ValueError:
        cesta = args.vystup
    print(f"Zapsáno {cesta} ({len(kroky)} kroků).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
