#!/usr/bin/env python3
"""Spočítá kritickou cestu a orientační odhad doby a nákladů od pozemku po kolaudaci.

Vychází z nepovinných polí `doba` a `naklady` v krocích (viz README, „Doba a náklady“).
Kroky, které pole ještě nemají, vezme z čekajících odhadů v data/odhady-cekajici/*.yaml
(jsou-li tam) a označí je. Krok bez jakéhokoli odhadu se počítá s nulovou dobou.

Tři scénáře doby: optimistický (min), obvyklý (obvykle, jinak průměr min a max)
a pesimistický (max). Volitelné kroky (`doba.volitelne: true` nebo `volitelny: true`) mají v základním
odhadu nulovou dobu; přepínač --s-volitelnymi je započítá.

Použití:
    python skripty/casova_osa.py                    # zapíše docs/casova-osa.md
    python skripty/casova_osa.py --start 2027-03-01 # začátek časové osy v Ganttově diagramu
    python skripty/casova_osa.py --vypis             # jen vypíše souhrn na výstup
"""
from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generuj_diagram import FAZE, KOREN, je_volitelny, nacti_kroky  # noqa: E402

VYSTUP = KOREN / "docs" / "casova-osa.md"
CEKAJICI = KOREN / "data" / "odhady-cekajici"
SCENARE = {"min": "optimistický", "obvykle": "obvyklý", "max": "pesimistický"}
TYPY = {
    "pozemek": "Cena pozemku",
    "stavba": "Stavba (zhotovitel)",
    "sluzba": "Služby (projekce, geodet, právník, revize…)",
    "poplatek": "Správní a jiné poplatky",
    "jine": "Ostatní",
}


def nacti_cekajici() -> dict[str, dict]:
    odhady: dict[str, dict] = {}
    for soubor in sorted(CEKAJICI.glob("*.yaml")):
        odhady |= yaml.safe_load(soubor.read_text(encoding="utf-8")) or {}
    return odhady


def priprav(kroky: list[dict]) -> tuple[dict[str, dict], list[str], list[str]]:
    """Doplní k_doba/k_naklady z kroku nebo z čekajících odhadů.
    Vrátí (kroky podle id, id s čekajícím odhadem, id bez odhadu)."""
    cekajici = nacti_cekajici()
    podle_id, z_cekajicich, bez_odhadu = {}, [], []
    for k in kroky:
        kid = k["id"]
        doba, naklady = k.get("doba"), k.get("naklady")
        if (doba is None or naklady is None) and kid in cekajici:
            doba = doba if doba is not None else cekajici[kid].get("doba")
            naklady = naklady if naklady is not None else cekajici[kid].get("naklady")
            z_cekajicich.append(kid)
        if doba is None:
            bez_odhadu.append(kid)
        k["k_doba"] = doba or {}
        k["k_naklady"] = naklady or []
        podle_id[kid] = k
    return podle_id, z_cekajicich, bez_odhadu


def volitelny(k: dict) -> bool:
    """Krok je volitelný podle odhadu doby (doba.volitelne) nebo podle pole volitelny."""
    return bool(k["k_doba"].get("volitelne")) or je_volitelny(k)


def trvani(k: dict, scenar: str, s_volitelnymi: bool) -> int:
    d = k["k_doba"]
    if not d or (volitelny(k) and not s_volitelnymi):
        return 0
    if scenar == "obvykle":
        return d.get("obvykle", round((d["min"] + d["max"]) / 2))
    return d[scenar]


def topologicky(kroky: dict[str, dict]) -> list[str]:
    poradi, navstiveno = [], set()

    def navstiv(kid: str) -> None:
        if kid in navstiveno:
            return
        navstiveno.add(kid)
        for dep in kroky[kid].get("zavisi_na") or []:
            if dep in kroky:
                navstiv(dep)
        poradi.append(kid)

    for kid in kroky:
        navstiv(kid)
    return poradi


def kriticka_cesta(kroky: dict[str, dict], scenar: str, s_volitelnymi: bool):
    """Vrátí (začátky, konce, kritická cesta jako seznam id, celková doba)."""
    zacatek, konec = {}, {}
    for kid in topologicky(kroky):
        deps = [d for d in kroky[kid].get("zavisi_na") or [] if d in kroky]
        zacatek[kid] = max((konec[d] for d in deps), default=0)
        konec[kid] = zacatek[kid] + trvani(kroky[kid], scenar, s_volitelnymi)
    posledni = max(konec, key=lambda kid: (konec[kid], kid))
    cesta = [posledni]
    while True:
        deps = [d for d in kroky[cesta[-1]].get("zavisi_na") or [] if d in kroky]
        kandidati = [d for d in deps if konec[d] == zacatek[cesta[-1]]]
        if not kandidati:
            break
        # Při shodě dej přednost kroku s nenulovou dobou, pak abecedně (stabilní výstup).
        cesta.append(max(kandidati, key=lambda d: (trvani(kroky[d], scenar, s_volitelnymi) > 0, d)))
    cesta.reverse()
    return zacatek, konec, cesta, konec[posledni]


def naklady_kroku(k: dict) -> list[dict]:
    volitelny_krok = volitelny(k)
    return [dict(n, volitelne=bool(n.get("volitelne")) or volitelny_krok) for n in k["k_naklady"]]


def souhrn_nakladu(kroky: dict[str, dict]) -> dict[str, dict[str, list[int]]]:
    """{typ: {"zaklad": [min, max], "volitelne": [min, max]}}"""
    souhrn = {t: {"zaklad": [0, 0], "volitelne": [0, 0]} for t in TYPY}
    for k in kroky.values():
        for n in naklady_kroku(k):
            cil = souhrn.setdefault(n["typ"], {"zaklad": [0, 0], "volitelne": [0, 0]})
            cil["volitelne" if n["volitelne"] else "zaklad"][0] += n["min"]
            cil["volitelne" if n["volitelne"] else "zaklad"][1] += n["max"]
    return souhrn


def kc(x: int) -> str:
    return f"{x:,}".replace(",", "\u00a0") + "\u00a0Kč"


def mesice(dny: int) -> str:
    return f"{dny / 30.4:.1f}".replace(".", ",")


def gantt_text(s: str) -> str:
    return s.replace(":", " –").replace("#", "").replace(";", ",")


def odkaz(k: dict) -> str:
    return f"[{k['nazev']}](../kroky/{k['_soubor']})"


def vygeneruj(kroky, z_cekajicich, bez_odhadu, start: date, s_volitelnymi: bool) -> str:
    vysledky = {s: kriticka_cesta(kroky, s, s_volitelnymi) for s in SCENARE}
    zac, kon, cesta, celkem = vysledky["obvykle"]
    souhrn = souhrn_nakladu(kroky)
    r = [
        "# Časová osa a orientační náklady",
        "",
        "<!-- Soubor je generovaný skriptem skripty/casova_osa.py. Needitujte ručně. -->",
        "",
        "> **Orientační odhad.** Doby a ceny jsou hrubé odhady z veřejných zdrojů (ceníky, sazebník",
        "> správních poplatků, zákonné lhůty) s cenovou úrovní 2026. Skutečnost se může výrazně lišit",
        "> podle lokality, velikosti domu, vytížení úřadů a dodavatelů. Zdroje jsou u každého kroku",
        "> v polích `doba` a `naklady`.",
        "",
        "## Celková doba (od záměru po zápis do katastru)",
        "",
        "| Scénář | Dní | Měsíců |",
        "|---|---:|---:|",
    ]
    for s, nazev in SCENARE.items():
        r.append(f"| {nazev} | {vysledky[s][3]} | {mesice(vysledky[s][3])} |")
    r += [
        "",
        "Volitelné kroky (např. změna povolení, plynová přípojka, zkušební provoz) "
        + ("jsou započteny." if s_volitelnymi else "nejsou v základním odhadu započteny."),
        "Scénáře počítají s tím, že kroky bez vzájemné závislosti běží souběžně.",
        "",
        "## Celkové náklady",
        "",
        "| Druh nákladů | Základ min | Základ max | Volitelné min | Volitelné max |",
        "|---|---:|---:|---:|---:|",
    ]
    sumy = [0, 0, 0, 0]
    for t, hodnoty in souhrn.items():
        z, v = hodnoty["zaklad"], hodnoty["volitelne"]
        if not any(z + v):
            continue
        r.append(f"| {TYPY.get(t, t)} | {kc(z[0])} | {kc(z[1])} | {kc(v[0])} | {kc(v[1])} |")
        sumy = [a + b for a, b in zip(sumy, z + v)]
    r.append(f"| **Celkem** | **{kc(sumy[0])}** | **{kc(sumy[1])}** | **{kc(sumy[2])}** | **{kc(sumy[3])}** |")
    vedlejsi = [sum(souhrn[t]["zaklad"][i] for t in souhrn if t not in ("pozemek", "stavba")) for i in (0, 1)]
    r += [
        "",
        f"Vedlejší náklady bez ceny pozemku a stavby (základ): **{kc(vedlejsi[0])} až {kc(vedlejsi[1])}**.",
        "",
        "## Kritická cesta (obvyklý scénář)",
        "",
        "Kroky, jejichž zdržení posune dokončení celé stavby.",
        "",
        "| # | Krok | Fáze | Doba (dní) | Začátek (měsíc) | Konec (měsíc) |",
        "|---:|---|---|---:|---:|---:|",
    ]
    for i, kid in enumerate(cesta, 1):
        k = kroky[kid]
        r.append(
            f"| {i} | {odkaz(k)} | {FAZE.get(k['faze'], k['faze'])} | {kon[kid] - zac[kid]} "
            f"| {mesice(zac[kid])} | {mesice(kon[kid])} |"
        )
    for s in ("min", "max"):
        jina = vysledky[s][2]
        if jina != cesta:
            r += ["", f"V {SCENARE[s]}m scénáři vede kritická cesta jinudy: "
                  + " → ".join(kroky[k]["nazev"] for k in jina) + "."]
    r += [
        "",
        "## Ganttův diagram (obvyklý scénář)",
        "",
        f"Ilustrativní začátek {start.isoformat()}. Červeně kroky na kritické cestě; volitelné "
        "kroky a kroky s nulovou dobou nejsou zobrazeny.",
        "",
        "```mermaid",
        "gantt",
        "  title Stavba RD – orientační časová osa (obvyklý scénář)",
        "  dateFormat YYYY-MM-DD",
        "  axisFormat %m/%Y",
    ]
    na_ceste = set(cesta)
    for faze, popis in FAZE.items():
        polozky = [k for k in kroky.values() if k["faze"] == faze and kon[k["id"]] > zac[k["id"]]]
        if not polozky:
            continue
        r.append(f"  section {gantt_text(popis)}")
        for k in sorted(polozky, key=lambda k: (zac[k["id"]], k["id"])):
            kid = k["id"]
            znacka = "crit, " if kid in na_ceste else ""
            od = start + timedelta(days=zac[kid])
            r.append(f"  {gantt_text(k['nazev'])} :{znacka}{kid.replace('-', '_')}, {od.isoformat()}, {kon[kid] - zac[kid]}d")
    r += [
        "```",
        "",
        "## Přehled kroků",
        "",
        "| Krok | Fáze | Doba min–obvykle–max (dní) | Zákonná lhůta | Náklady min–max | Pozn. |",
        "|---|---|---|---|---:|---|",
    ]
    for faze in FAZE:
        for k in sorted((k for k in kroky.values() if k["faze"] == faze), key=lambda k: zac[k["id"]]):
            d = k["k_doba"]
            doba = f"{d['min']}–{d.get('obvykle', round((d['min'] + d['max']) / 2))}–{d['max']}" if d else "?"
            n = naklady_kroku(k)
            cena = f"{kc(sum(x['min'] for x in n))} – {kc(sum(x['max'] for x in n))}" if n else "–"
            pozn = []
            if volitelny(k):
                pozn.append("volitelný")
            if k["id"] in na_ceste:
                pozn.append("kritická cesta")
            if k["id"] in z_cekajicich:
                pozn.append("odhad čeká na vložení")
            if k["id"] in bez_odhadu:
                pozn.append("bez odhadu")
            lhuta = str(d.get("zakonna_lhuta", "")).replace("|", "/")
            r.append(f"| {odkaz(k)} | {FAZE[faze]} | {doba} | {lhuta} | {cena} | {', '.join(pozn)} |")
    if z_cekajicich or bez_odhadu:
        r += [
            "",
            f"Odhad čeká na vložení do kroku: {len(z_cekajicich)} kroků (data/odhady-cekajici). "
            f"Bez odhadu: {len(bez_odhadu)} kroků" + (f" ({', '.join(bez_odhadu)})" if bez_odhadu else "") + ".",
        ]
    return "\n".join(r) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--start", type=date.fromisoformat, default=date(2027, 1, 1),
                        help="začátek časové osy (YYYY-MM-DD)")
    parser.add_argument("--s-volitelnymi", action="store_true", help="započítat i volitelné kroky")
    parser.add_argument("--vypis", action="store_true", help="jen vypsat souhrn")
    args = parser.parse_args()

    kroky, z_cekajicich, bez_odhadu = priprav(nacti_kroky())
    if args.vypis:
        for s, nazev in SCENARE.items():
            _, _, cesta, celkem = kriticka_cesta(kroky, s, args.s_volitelnymi)
            print(f"{nazev}: {celkem} dní ({mesice(celkem)} měs.) – {' → '.join(cesta)}")
        print(f"Z čekajících odhadů: {len(z_cekajicich)}, bez odhadu: {len(bez_odhadu)} {bez_odhadu}")
        return 0
    VYSTUP.parent.mkdir(exist_ok=True)
    VYSTUP.write_text(vygeneruj(kroky, z_cekajicich, bez_odhadu, args.start, args.s_volitelnymi), encoding="utf-8")
    print(f"Zapsáno {VYSTUP.relative_to(KOREN)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
