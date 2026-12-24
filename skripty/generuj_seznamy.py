#!/usr/bin/env python3
"""Vygeneruje praktické přehledy pro stavebníka (Markdown v docs/) z dat průvodce.

Výstupy:
    docs/kontrolni-seznam.md   – co udělat po fázích, jaké dokumenty mít a kdo je vydává
    docs/registr-dokumentu.md  – všechny dokumenty: kdo vydává, kde vzniká, kde se použije, platnost
    docs/lhuty-a-poplatky.md   – zákonné lhůty a správní poplatky
    docs/pozor-na.md           – časté chyby a plánované změny předpisů s daty účinnosti

Zdroje dat (jen se čtou):
    kroky/*.md                    – kroky (vstupy, výstupy, závislosti, planovane_zmeny, doba, naklady)
    dokumenty.yaml                – slovník dokumentů (navaznosti.py páruje vstupy a výstupy)
    data/odhady-cekajici/*.yaml   – odhady doby a nákladů, které ještě nejsou v krocích
    data/registr-dokumentu.yaml   – kdo dokument vydává a jak dlouho platí
    data/lhuty.yaml               – zákonné a smluvní lhůty
    data/pozor-na.yaml            – časté chyby a pasti

Nesoulady v datech (neznámé id kroku nebo dokumentu, dokument bez údajů v registru…)
se vypíšou jako varování; s --prisne skončí skript chybou.

Použití:
    python skripty/generuj_seznamy.py            # zapíše čtyři soubory do docs/
    python skripty/generuj_seznamy.py --prisne   # varování = chyba (návratový kód 1)
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

import yaml

import navaznosti
from generuj_diagram import FAZE, KOREN, nacti_kroky

DOCS = KOREN / "docs"
DATA = KOREN / "data"
CEKAJICI = DATA / "odhady-cekajici"

SEZNAMY = {
    "kontrolni-seznam": "Kontrolní seznam",
    "registr-dokumentu": "Registr dokumentů",
    "lhuty-a-poplatky": "Lhůty a poplatky",
    "pozor-na": "Pozor na",
}

HLAVICKA = (
    "<!-- Vygenerováno skriptem skripty/generuj_seznamy.py z kroků a dat v data/. Needitujte ručně. -->\n"
)
UPOZORNENI = (
    "> Orientační přehled sestavený z kroků průvodce (stav předpisů k přelomu 2026/2027 včetně "
    "novely stavebního zákona č. 215/2026 Sb.). Nenahrazuje právní poradenství; podrobnosti a "
    "zdroje najdete v jednotlivých krocích."
)


# ---------------------------------------------------------------- načtení dat

def nacti_yaml(cesta: Path) -> dict:
    if not cesta.exists():
        return {}
    return yaml.safe_load(cesta.read_text(encoding="utf-8")) or {}


class Data:
    def __init__(self) -> None:
        self.varovani: list[str] = []
        self.kroky = {k["id"]: k for k in nacti_kroky()}
        self.slovnik_raw = (nacti_yaml(KOREN / "dokumenty.yaml").get("dokumenty") or {})
        slovnik = navaznosti.nacti_slovnik()
        self.nk = navaznosti.nacti_kroky(slovnik)          # kroky s rozpoznanými dokumenty
        self.registr = nacti_yaml(DATA / "registr-dokumentu.yaml").get("dokumenty") or {}
        self.lhuty = nacti_yaml(DATA / "lhuty.yaml").get("lhuty") or []
        self.pozor = nacti_yaml(DATA / "pozor-na.yaml").get("pozor_na") or []
        cekajici: dict = {}
        if CEKAJICI.is_dir():
            for s in sorted(CEKAJICI.glob("*.yaml")):
                cekajici |= nacti_yaml(s)
        self.odhady = {kid: {"doba": k.get("doba") or (cekajici.get(kid) or {}).get("doba") or {},
                             "naklady": k.get("naklady") or (cekajici.get(kid) or {}).get("naklady") or []}
                       for kid, k in self.kroky.items()}
        self.poradi = self._poradi()
        self.vyrobci: dict[str, list[str]] = {}
        self.spotrebitele: dict[str, list[str]] = {}
        for k in self.nk.values():
            for p in k.vystupy:
                for d in p.dokumenty:
                    if k.id not in self.vyrobci.setdefault(d, []):
                        self.vyrobci[d].append(k.id)
            for p in k.vstupy:
                for d in p.dokumenty:
                    if k.id not in self.spotrebitele.setdefault(d, []):
                        self.spotrebitele[d].append(k.id)
        self._kontrola()

    def _poradi(self) -> list[str]:
        """Kroky podle fází a v nich topologicky (Kahn, při shodě podle id)."""
        poradi_faze = {f: i for i, f in enumerate(FAZE)}
        zbyva = {kid: {d for d in (k.get("zavisi_na") or []) if d in self.kroky} for kid, k in self.kroky.items()}
        hotovo: list[str] = []
        while zbyva:
            pripravene = sorted((kid for kid, deps in zbyva.items() if not deps),
                                key=lambda kid: (poradi_faze.get(self.kroky[kid].get("faze"), 99), kid))
            if not pripravene:  # cyklus – zbytek podle id
                pripravene = sorted(zbyva)
            kid = pripravene[0]
            hotovo.append(kid)
            del zbyva[kid]
            for deps in zbyva.values():
                deps.discard(kid)
        index = {kid: i for i, kid in enumerate(hotovo)}
        return sorted(hotovo, key=lambda kid: (poradi_faze.get(self.kroky[kid].get("faze"), 99), index[kid]))

    def _kontrola(self) -> None:
        v = self.varovani
        for did in self.registr:
            if did not in self.slovnik_raw:
                v.append(f"data/registr-dokumentu.yaml: dokument '{did}' není ve slovníku dokumenty.yaml")
        for did, d in self.slovnik_raw.items():
            if did not in self.registr:
                v.append(f"dokumenty.yaml: dokument '{did}' nemá údaje v data/registr-dokumentu.yaml (kdo vydává, platnost)")
            if not self.vyrobci.get(did) and not d.get("externi"):
                v.append(f"dokumenty.yaml: dokument '{did}' ({d['nazev']}) žádný krok nevyrábí a není označen externi")
            if not self.spotrebitele.get(did) and not d.get("koncovy") and self.vyrobci.get(did):
                v.append(f"dokumenty.yaml: dokument '{did}' ({d['nazev']}) žádný krok nepoužívá a není označen koncovy")
        for soubor, polozky in (("lhuty.yaml", self.lhuty), ("pozor-na.yaml", self.pozor)):
            for i, p in enumerate(polozky, 1):
                if p.get("krok") not in self.kroky:
                    v.append(f"data/{soubor}: položka {i} odkazuje na neznámý krok '{p.get('krok')}'")
        for kid, o in self.odhady.items():
            if not o["doba"]:
                v.append(f"kroky/{kid}.md: chybí odhad doby (pole doba ani data/odhady-cekajici)")
            for z in self.kroky[kid].get("planovane_zmeny") or []:
                if isinstance(z, dict) and not z.get("ucinnost"):
                    v.append(f"kroky/{kid}.md: plánovaná změna bez data účinnosti")

    # pomocné
    def nazev(self, kid: str) -> str:
        return str(self.kroky[kid].get("nazev", kid)) if kid in self.kroky else kid

    def odkaz(self, kid: str) -> str:
        if kid not in self.kroky:
            return f"`{kid}`"
        return f"[{md_bunka(self.nazev(kid))}](../kroky/{kid}.md)"

    def volitelny(self, kid: str) -> bool:
        return self.nk[kid].volitelny if kid in self.nk else False

    def dok_nazev(self, did: str) -> str:
        return str(self.slovnik_raw.get(did, {}).get("nazev", did))


def md_bunka(text) -> str:
    return " ".join(str(text or "").split()).replace("|", "\\|")


def kc(castka) -> str:
    return f"{int(round(float(castka))):,}".replace(",", " ") + " Kč"


def rozpeti_kc(a, b) -> str:
    return kc(a) if float(a) == float(b) else f"{kc(a)} – {kc(b)}"


def datum_cz(iso) -> str:
    try:
        d = dt.date.fromisoformat(str(iso)[:10])
        return f"{d.day}. {d.month}. {d.year}"
    except ValueError:
        return str(iso)


def dny(n) -> str:
    n = float(n)
    if n >= 60:
        return f"{n / 30:.0f} měs."
    n = round(n)
    return f"{n} " + ("den" if n == 1 else "dny" if 2 <= n <= 4 else "dnů")


# ---------------------------------------------------------------- 1. kontrolní seznam

def kontrolni_seznam(d: Data, s_id: bool = False) -> str:
    """S s_id=True (web) končí každá zaškrtávací položka značkou „ {id=…}“.

    Pod tímto id ukládá web zaškrtnutí, proto se skládá jen z id kroku a id dokumentu
    (dokumenty.yaml), nikdy z textu položky:
        k:<krok>                  – krok
        k:<krok>/dok:<dokument>   – získaný dokument
        k:<krok>/vysledek         – výsledek kroku, u kterého není rozpoznaný žádný dokument
    """
    def znacka(ident: str) -> str:
        return f" {{id={ident}}}" if s_id else ""

    r = [HLAVICKA, "# Kontrolní seznam stavebníka", "", UPOZORNENI, "",
         "Kroky jsou seřazené po fázích a v nich v pořadí, v jakém na sebe navazují. U každého kroku je, "
         "co musíte mít připravené (vstupy) a co má z kroku vzejít (výstupy) včetně toho, kdo dokument "
         "vydává. Kroky označené *volitelné* se týkají jen některých staveb (např. studna, domovní ČOV, "
         "úvěr). Podrobný [registr dokumentů](registr-dokumentu.md), [lhůty a poplatky](lhuty-a-poplatky.md) "
         "a [na co si dát pozor](pozor-na.md) jsou v samostatných přehledech.", ""]
    for faze, nazev_faze in FAZE.items():
        ids = [kid for kid in d.poradi if d.kroky[kid].get("faze") == faze]
        if not ids:
            continue
        r += [f"## {nazev_faze}", ""]
        for kid in ids:
            k = d.nk[kid]
            stitky = []
            if k.volitelny:
                stitky.append("*volitelné*")
            doba = d.odhady[kid]["doba"]
            if doba:
                stitky.append(f"obvykle {dny(navaznosti.obvykla_doba(k))}")
            poplatky = [p for p in d.odhady[kid]["naklady"] if p.get("typ") == "poplatek" and not p.get("volitelne")]
            if poplatky:
                stitky.append("poplatky " + rozpeti_kc(sum(p.get("min", 0) for p in poplatky),
                                                     sum(p.get("max", 0) for p in poplatky)))
            r.append(f"- [ ] **{d.odkaz(kid)}**" + (" – " + ", ".join(stitky) if stitky else "")
                     + znacka(f"k:{kid}"))
            vstupy = []
            for p in k.vstupy:
                for did in p.dokumenty:
                    if did not in vstupy:
                        vstupy.append(did)
            vystupy = []
            for p in k.vystupy:
                for did in p.dokumenty:
                    if did not in vystupy:
                        vystupy.append(did)
            if vstupy:
                r.append("  - Mít připraveno: " + "; ".join(md_bunka(d.dok_nazev(x)) for x in vstupy))
            if vystupy:
                for did in vystupy:
                    vydava = (d.registr.get(did) or {}).get("vydava")
                    r.append(f"  - [ ] Získat: **{md_bunka(d.dok_nazev(did))}**" + (f" – {md_bunka(vydava)}" if vydava else "")
                             + znacka(f"k:{kid}/dok:{did}"))
            elif k.vystupy:
                r.append("  - [ ] Výsledek: " + md_bunka(k.vystupy[0].text) + znacka(f"k:{kid}/vysledek"))
        r.append("")
    return "\n".join(r)


# ---------------------------------------------------------------- 2. registr dokumentů

def registr_dokumentu(d: Data) -> str:
    r = [HLAVICKA, "# Registr dokumentů", "", UPOZORNENI, "",
         "Všechny dokumenty a stavy, které si kroky průvodce předávají. *Vzniká v* je krok, jehož výstupem "
         "dokument je, *použije se v* jsou kroky, které ho potřebují jako vstup. Údaje o vydavateli a platnosti "
         "jsou převzaté z textů kroků; „neuvedeno“ znamená, že je průvodce zatím neuvádí.", ""]
    poradi_faze = {f: i for i, f in enumerate(FAZE)}
    poradi_kroku = {kid: i for i, kid in enumerate(d.poradi)}

    def faze_dok(did: str) -> str:
        kandidati = d.vyrobci.get(did) or d.spotrebitele.get(did) or []
        return min((d.kroky[k].get("faze") for k in kandidati), key=lambda f: poradi_faze.get(f, 99), default="")

    skupiny: dict[str, list[str]] = {}
    for did in d.slovnik_raw:
        skupiny.setdefault(faze_dok(did), []).append(did)
    for faze in list(FAZE) + [f for f in skupiny if f not in FAZE]:
        dids = skupiny.get(faze)
        if not dids:
            continue
        dids.sort(key=lambda x: min((poradi_kroku.get(k, 999) for k in d.vyrobci.get(x) or d.spotrebitele.get(x) or []), default=999))
        r += [f"## {FAZE.get(faze, faze or 'Mimo průvodce')}", "",
              "| Dokument | Kdo vydává | Vzniká v | Použije se v | Platnost | Poznámka |",
              "|---|---|---|---|---|---|"]
        for did in dids:
            info = d.registr.get(did) or {}
            raw = d.slovnik_raw[did]
            vznika = ", ".join(d.odkaz(k) for k in d.vyrobci.get(did, [])) or ("mimo průvodce" if raw.get("externi") else "—")
            pouziti = ", ".join(d.odkaz(k) for k in sorted(d.spotrebitele.get(did, []), key=lambda k: poradi_kroku.get(k, 999)))
            pouziti = pouziti or ("konečný výsledek" if raw.get("koncovy") else "—")
            r.append(f"| **{md_bunka(raw['nazev'])}** | {md_bunka(info.get('vydava') or 'neuvedeno')} | {vznika} | {pouziti} "
                     f"| {md_bunka(info.get('platnost') or 'neuvedeno')} | {md_bunka(info.get('poznamka') or '')} |")
        r.append("")
    return "\n".join(r)


# ---------------------------------------------------------------- 3. lhůty a poplatky

def lhuty_a_poplatky(d: Data) -> str:
    r = [HLAVICKA, "# Lhůty a poplatky", "", UPOZORNENI, "",
         "- [Zákonné a smluvní lhůty](#zakonne-a-smluvni-lhuty)",
         "- [Správní poplatky](#spravni-poplatky)", "",
         "## Zákonné a smluvní lhůty", "",
         "*Kdo jedná* je ten, kdo musí ve lhůtě něco udělat (úřad rozhodnout, stavebník podat).", ""]
    poradi_faze = {f: i for i, f in enumerate(FAZE)}
    for faze, nazev_faze in FAZE.items():
        polozky = [p for p in d.lhuty if (d.kroky.get(p.get("krok")) or {}).get("faze") == faze]
        if not polozky:
            continue
        r += [f"### {nazev_faze}", "", "| Co | Lhůta | Kdo jedná | Krok | Předpis | Poznámka |", "|---|---|---|---|---|---|"]
        for p in polozky:
            predpis = md_bunka(p.get("paragraf") or "")
            if p.get("url"):
                predpis = f"[{predpis or 'zdroj'}]({p['url']})"
            r.append(f"| {md_bunka(p.get('co'))} | **{md_bunka(p.get('lhuta'))}** | {md_bunka(p.get('kdo'))} "
                     f"| {d.odkaz(p.get('krok'))} | {predpis} | {md_bunka(p.get('poznamka'))} |")
        r.append("")
    # lhůty z odhadů doby, které v data/lhuty.yaml nejsou
    v_seznamu = {p.get("krok") for p in d.lhuty}
    z_odhadu = [(kid, d.odhady[kid]["doba"]["zakonna_lhuta"]) for kid in d.poradi
                if d.odhady[kid]["doba"].get("zakonna_lhuta") and kid not in v_seznamu]
    if z_odhadu:
        r += ["### Další lhůty uvedené v odhadech doby", "", "| Krok | Lhůta |", "|---|---|"]
        r += [f"| {d.odkaz(kid)} | {md_bunka(l)} |" for kid, l in z_odhadu]
        r.append("")

    r += ["## Správní poplatky", "",
          "Poplatky podle zákona č. 634/2004 Sb. a dalších předpisů, jak je uvádějí odhady nákladů u kroků. "
          "Služby (projektant, geodet, revize…) sem nepatří, jsou v [časové ose a nákladech](casova-osa.md). "
          "Při podání přes elektronický formulář (Portál stavebníka) bývá sleva 20 % – viz poznámky u kroků.", "",
          "| Fáze | Krok | Poplatek | Částka | Poznámka |", "|---|---|---|---|---|"]
    soucet = [0.0, 0.0]
    for kid in d.poradi:
        for p in d.odhady[kid]["naklady"]:
            if p.get("typ") != "poplatek":
                continue
            vol = bool(p.get("volitelne")) or d.volitelny(kid)
            if not vol:
                soucet[0] += float(p.get("min", 0))
                soucet[1] += float(p.get("max", 0))
            castka = rozpeti_kc(p.get("min", 0), p.get("max", 0)) + (" *(volitelné)*" if vol else "")
            r.append(f"| {FAZE.get(d.kroky[kid].get('faze'), '')} | {d.odkaz(kid)} | {md_bunka(p.get('polozka'))} "
                     f"| {castka} | {md_bunka(p.get('poznamka'))} |")
    r += ["", f"**Povinné poplatky celkem (bez volitelných položek): {rozpeti_kc(*soucet)}.**", ""]
    return "\n".join(r)


# ---------------------------------------------------------------- 4. pozor na

def pozor_na(d: Data) -> str:
    r = [HLAVICKA, "# Na co si dát pozor", "", UPOZORNENI, "",
         "- [Časté chyby a pasti](#caste-chyby-a-pasti)",
         "- [Plánované změny předpisů](#planovane-zmeny-predpisu)", "",
         "## Časté chyby a pasti", ""]
    for faze, nazev_faze in FAZE.items():
        polozky = [p for p in d.pozor if (d.kroky.get(p.get("krok")) or {}).get("faze") == faze]
        if not polozky:
            continue
        r += [f"### {nazev_faze}", ""]
        for p in polozky:
            radek = f"- **{md_bunka(p.get('text'))}**"
            if p.get("dusledek"):
                radek += f" Hrozí: {md_bunka(p['dusledek'])}."
            radek += f" Krok: {d.odkaz(p.get('krok'))}"
            if p.get("zdroj"):
                radek += f" ({md_bunka(p['zdroj'])})"
            r.append(radek)
        r.append("")

    zmeny = []
    for kid in d.poradi:
        for z in d.kroky[kid].get("planovane_zmeny") or []:
            if isinstance(z, dict):
                zmeny.append((str(z.get("ucinnost") or "9999"), kid, z))
    zmeny.sort(key=lambda t: (t[0], d.poradi.index(t[1])))
    # Výstup nezávisí na dnešním datu, aby kontrola aktuálnosti v CI nezastarávala sama od sebe.
    r += ["## Plánované změny předpisů", "",
          "Změny, které kroky průvodce uvádějí, seřazené podle data účinnosti. Novela stavebního zákona "
          "č. 215/2026 Sb. nabíhá postupně (1. 12. 2026, 1. 1. 2027, 1. 1. 2028).", ""]
    roky: dict[str, list] = {}
    for t in zmeny:
        roky.setdefault("Účinnost neuvedena" if t[0] == "9999" else t[0][:4], []).append(t)
    for rok, polozky in roky.items():
        r += [f"### {rok}", "", "| Účinnost | Změna | Krok |", "|---|---|---|"]
        for uc, kid, z in polozky:
            popis = md_bunka(z.get("popis"))
            if z.get("zdroj"):
                popis += f" [zdroj]({z['zdroj']})"
            r.append(f"| {'neuvedena' if uc == '9999' else datum_cz(uc)} | {popis} | {d.odkaz(kid)} |")
        r.append("")
    return "\n".join(r)


# ---------------------------------------------------------------- hlavní část

def vygeneruj_vse(s_id: bool = False) -> tuple[dict[str, str], list[str]]:
    """Vrátí ({id seznamu: Markdown}, varování). Používá i generuj_web.py (s id položek)."""
    d = Data()
    texty = {
        "kontrolni-seznam": kontrolni_seznam(d, s_id),
        "registr-dokumentu": registr_dokumentu(d),
        "lhuty-a-poplatky": lhuty_a_poplatky(d),
        "pozor-na": pozor_na(d),
    }
    return texty, d.varovani


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--prisne", action="store_true", help="varování v datech ukončí skript chybou")
    parser.add_argument("--tise", action="store_true", help="nevypisovat varování")
    args = parser.parse_args()
    texty, varovani = vygeneruj_vse()
    DOCS.mkdir(exist_ok=True)
    for sid, text in texty.items():
        (DOCS / f"{sid}.md").write_text(text.rstrip() + "\n", encoding="utf-8")
    print(f"Zapsáno: {', '.join(f'docs/{s}.md' for s in texty)}.")
    if varovani and not args.tise:
        print(f"Varování v datech ({len(varovani)}):", *varovani, sep="\n  - ", file=sys.stderr)
    return 1 if (args.prisne and varovani) else 0


if __name__ == "__main__":
    sys.exit(main())
