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

from generuj_diagram import FAZE, KOREN, nacti_kroky, zkontroluj

VYSTUP = KOREN / "docs" / "index.html"
SABLONA = Path(__file__).resolve().parent / "web_sablona.html"
REPO_URL = "https://github.com/Washek13/procesni-pruvodce-stavbou-domu"

# Krok je volitelná větev, pokud to říká pole `volitelne`, nebo má v názvu „volitelné“.
VOLITELNE_V_NAZVU = re.compile(r"\bvoliteln", re.IGNORECASE)
# Závorka s „volitelné“ se z názvu v uzlu odstraní, protože ji nahradí štítek.
ZAVORKA_VOLITELNE = re.compile(r"\s*\((?:[^()]*,\s*)?volitelné(?:\s*[–-]\s*([^()]*))?\)", re.IGNORECASE)


def kratky_nazev(nazev: str) -> str:
    def nahrad(m: re.Match) -> str:
        return f" ({m.group(1).strip()})" if m.group(1) else ""

    return ZAVORKA_VOLITELNE.sub(nahrad, nazev).strip()


def telo_kroku(soubor: str) -> str:
    text = (KOREN / "kroky" / soubor).read_text(encoding="utf-8")
    return text.split("---", 2)[2].strip()


def priprav_data(kroky: list[dict]) -> dict:
    vystup = []
    for k in kroky:
        nazev = str(k.get("nazev", k["id"]))
        volitelne = k.get("volitelne")
        if volitelne is None:
            volitelne = bool(VOLITELNE_V_NAZVU.search(nazev))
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
            "volitelne": bool(volitelne),
            "telo": telo_kroku(k["_soubor"]),
            "soubor": k["_soubor"],
        })
    return {
        "faze": [{"id": f, "nazev": n} for f, n in FAZE.items()],
        "kroky": vystup,
        "repo": REPO_URL,
    }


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
    html = vygeneruj_html(priprav_data(kroky))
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
