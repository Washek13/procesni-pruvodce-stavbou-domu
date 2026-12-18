#!/usr/bin/env python3
"""Kontrola návazností kroků: sedí výstupy jednoho kroku na vstupy dalších?

Kroky si předávají dokumenty (povolení, smlouvy, protokoly...). Slovník
`dokumenty.yaml` říká, jak se který dokument v textu vstupů a výstupů jmenuje.
Skript v každém vstupu a výstupu dokumenty rozpozná, spojí výrobce (krok, který
dokument má ve výstupech) se spotřebiteli (kroky, které ho mají ve vstupech)
a porovná to se závislostmi `zavisi_na`.

Použití:
    python skripty/navaznosti.py                # zpráva o souladu
    python skripty/navaznosti.py --podrobne     # i nerozpoznané položky a nevyužité výstupy
    python skripty/navaznosti.py --krok penb    # rozbor jednoho kroku
    python skripty/navaznosti.py --navrh        # navržené zavisi_na pro každý krok
    python skripty/navaznosti.py --opravit      # zapíše navržené zavisi_na do kroků
    python skripty/navaznosti.py --prisne       # skončí chybou při nesouladu (pro CI)

Co se hlásí:
  * CHYBĚJÍCÍ HRANA – povinný vstup vyrábí krok, který není předchůdcem (ani nepřímo).
  * VSTUP VZNIKÁ POZDĚJI – výrobce vstupu je až následníkem kroku (rozpor v pořadí).
  * BEZ VÝROBCE – vstup je dokument ze slovníku, který žádný krok nevyrábí
    (ve slovníku lze označit `externi: true`, pokud vzniká mimo průvodce).
  * NADBYTEČNÁ HRANA – závislost, která už plyne z jiné cesty přes povinné kroky.
  * Volitelný vstup (začíná „Případně“, „Volitelně“, obsahuje „je-li“...) hranu nevyžaduje.

Odkaz na id kroku přímo v textu vstupu, např. „Smlouva s projektantem (vyber-projektanta)“,
se bere jako výslovné určení výrobce.
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import yaml

KOREN = Path(__file__).resolve().parent.parent
ADRESAR_KROKU = KOREN / "kroky"
SLOVNIK = KOREN / "dokumenty.yaml"
CEKAJICI_ODHADY = KOREN / "data" / "odhady-cekajici"

VOLITELNY_ZACATEK = ("pripadne", "volitelne", "pokud", "je-li", "jsou-li", "u studny", "u cov")
VOLITELNY_KDEKOLI = ("(je-li", "(jsou-li", "(pokud", ", pokud", "je-li vyzad", "jsou-li jiz",
                     "pokud uz", "pokud existuji", "(byl-li", "(volitelne", "nebo jeho ocekavany",
                     "nebo predpokladany termin", "nebo odkladaci podminka")


def normalizuj(text: str) -> str:
    """Malá písmena bez diakritiky, jednotné mezery a pomlčky."""
    text = unicodedata.normalize("NFKD", str(text))
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = text.replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", text)


def polozka_text(polozka) -> str:
    """Položka seznamu jako text (chrání před omylem typu „Klíč: hodnota“ v YAML)."""
    if isinstance(polozka, dict):
        return "; ".join(f"{k}: {v}" for k, v in polozka.items())
    return str(polozka)


VOLITELNY_KROK = ("volitelne", "alternativa", "je-li narizen")


def krok_je_volitelny(data: dict) -> bool:
    """Volitelný krok: pole `volitelne: true`, nebo v názvu „volitelné“, „alternativa“..."""
    nazev = normalizuj(data.get("nazev", ""))
    return bool(data.get("volitelne") or data.get("volitelny")) or any(v in nazev for v in VOLITELNY_KROK)


def je_volitelny(text: str) -> bool:
    n = normalizuj(text)
    return n.startswith(VOLITELNY_ZACATEK) or any(v in n for v in VOLITELNY_KDEKOLI)


@dataclass
class Dokument:
    id: str
    nazev: str
    vzory: list[re.Pattern]
    externi: bool = False
    koncovy: bool = False


@dataclass
class Polozka:
    text: str
    dokumenty: list[str]
    odkazy: list[str]          # id kroků výslovně uvedená v textu
    volitelna: bool
    volitelne_dokumenty: set[str] = field(default_factory=set)  # zmíněné až za „případně“


@dataclass
class Krok:
    id: str
    nazev: str
    faze: str
    volitelny: bool
    zavisi_na: list[str]
    doba: dict = field(default_factory=dict)   # odhad doby (z kroku nebo z data/odhady-cekajici)
    vstupy: list[Polozka] = field(default_factory=list)
    vystupy: list[Polozka] = field(default_factory=list)
    soubor: Path | None = None


def nacti_slovnik(cesta: Path = SLOVNIK) -> dict[str, Dokument]:
    data = yaml.safe_load(cesta.read_text(encoding="utf-8")) or {}
    slovnik = {}
    for did, d in (data.get("dokumenty") or {}).items():
        vzory = [d["nazev"]] + list(d.get("vzory") or [])
        slovnik[did] = Dokument(
            id=did,
            nazev=d["nazev"],
            vzory=[re.compile(r"(?<![a-z0-9])" + re.escape(normalizuj(v))) for v in vzory],
            externi=bool(d.get("externi")),
            koncovy=bool(d.get("koncovy")),
        )
    return slovnik


def rozpoznej(text: str, slovnik: dict[str, Dokument], ids_kroku: set[str]) -> Polozka:
    n = normalizuj(text)
    shody = []  # (zacatek, konec, id dokumentu)
    for d in slovnik.values():
        for vzor in d.vzory:
            for m in vzor.finditer(n):
                shody.append((m.start(), m.end(), d.id))
    # Delší shoda vyhraje nad kratší, která se s ní překrývá („ověřená dokumentace pro povolení“
    # vyhraje nad „dokumentace pro povolení“).
    vybrane = []
    for s in shody:
        delka = s[1] - s[0]
        pohlcena = any(o[0] < s[1] and s[0] < o[1] and (o[1] - o[0]) > delka for o in shody)
        if not pohlcena:
            vybrane.append(s)
    dokumenty = list(dict.fromkeys(s[2] for s in sorted(vybrane)))
    # Dokument zmíněný až za „případně“ / „volitelně“ uprostřed položky je volitelný.
    m = re.search(r"(?<=[ ,;(])(pripadne|volitelne|pokud|je-li)\b", n)
    hranice = m.start() if m else len(n)
    prvni = {}
    for z, _, did in sorted(vybrane):
        prvni.setdefault(did, z)
    volitelne_dok = {d for d, z in prvni.items() if z > hranice}
    odkazy = [kid for kid in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)+", str(text)) if kid in ids_kroku]
    return Polozka(text=text, dokumenty=dokumenty, odkazy=list(dict.fromkeys(odkazy)),
                   volitelna=je_volitelny(text), volitelne_dokumenty=volitelne_dok)


def nacti_kroky(slovnik: dict[str, Dokument], adresar: Path = ADRESAR_KROKU) -> dict[str, Krok]:
    surova = {}
    for soubor in sorted(adresar.glob("*.md")):
        text = soubor.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        data = yaml.safe_load(re.split(r"^---[ \t]*$", text, maxsplit=2, flags=re.M)[1]) or {}
        data["_soubor"] = soubor
        surova[data.get("id", soubor.stem)] = data
    ids = set(surova)
    cekajici: dict = {}
    if CEKAJICI_ODHADY.is_dir():
        for soubor in sorted(CEKAJICI_ODHADY.glob("*.yaml")):
            cekajici |= yaml.safe_load(soubor.read_text(encoding="utf-8")) or {}
    kroky = {}
    for kid, d in surova.items():
        nazev = str(d.get("nazev", kid))
        k = Krok(
            id=kid,
            nazev=nazev,
            faze=str(d.get("faze", "")),
            volitelny=krok_je_volitelny(d),
            zavisi_na=list(d.get("zavisi_na") or []),
            doba=d.get("doba") or (cekajici.get(kid) or {}).get("doba") or {},
            soubor=d["_soubor"],
        )
        if k.doba.get("volitelne"):
            k.volitelny = True
        k.vstupy = [rozpoznej(polozka_text(p), slovnik, ids) for p in d.get("vstupy") or []]
        k.vystupy = [rozpoznej(polozka_text(p), slovnik, ids) for p in d.get("vystupy") or []]
        kroky[kid] = k
    return kroky


# ---------------------------------------------------------------- graf

def predchudci(kroky: dict[str, Krok], kid: str, jen_povinne: bool = False,
               hrany: dict[str, list[str]] | None = None) -> set[str]:
    """Všichni (i nepřímí) předchůdci. jen_povinne: neprochází přes volitelné kroky."""
    hrany = hrany or {k: v.zavisi_na for k, v in kroky.items()}
    videno: set[str] = set()
    zasobnik = list(hrany.get(kid, []))
    while zasobnik:
        u = zasobnik.pop()
        if u in videno or u not in kroky:
            continue
        videno.add(u)
        if jen_povinne and kroky[u].volitelny:
            continue
        zasobnik.extend(hrany.get(u, []))
    return videno


def vyrobci(kroky: dict[str, Krok]) -> dict[str, list[str]]:
    mapa: dict[str, list[str]] = {}
    for k in kroky.values():
        for p in k.vystupy:
            for d in p.dokumenty:
                mapa.setdefault(d, [])
                if k.id not in mapa[d]:
                    mapa[d].append(k.id)
    return mapa


@dataclass
class Nalez:
    druh: str
    krok: str
    text: str
    navrh: str | None = None   # id kroku, který přidat do zavisi_na


def analyzuj(kroky: dict[str, Krok], slovnik: dict[str, Dokument]) -> list[Nalez]:
    nalezy: list[Nalez] = []
    mapa = vyrobci(kroky)
    for k in kroky.values():
        pred = predchudci(kroky, k.id)
        for p in k.vstupy:
            # Každý dokument ve vstupu (a každý výslovný odkaz) je samostatný požadavek:
            # aspoň jeden jeho výrobce musí být předchůdcem kroku.
            pozadavky: list[tuple[str, list[str], bool]] = []   # (popis, kandidáti, volitelný)
            for o in p.odkazy:
                pozadavky.append((o, [o], p.volitelna))
            for d in p.dokumenty:
                if k.id in mapa.get(d, []):
                    continue   # krok dokument sám vyrábí (zmínka o vlastním výstupu)
                v = mapa.get(d, [])
                if not v and not slovnik[d].externi and not p.odkazy:
                    nalezy.append(Nalez("bez-vyrobce", k.id,
                                        f"„{slovnik[d].nazev}“ (vstup „{p.text}“) nevyrábí žádný krok"))
                if not v or set(v) & set(p.odkazy):
                    continue   # výrobce určuje výslovný odkaz
                pozadavky.append((slovnik[d].nazev, v, p.volitelna or d in p.volitelne_dokumenty))
            for popis_poz, kandidati, volitelny in pozadavky:
                kandidati = [c for c in kandidati if c != k.id and c in kroky]
                if not kandidati or any(c in pred for c in kandidati):
                    continue
                pozdejsi = [c for c in kandidati if k.id in predchudci(kroky, c)]
                mozne = [c for c in kandidati if c not in pozdejsi]
                if volitelny:
                    continue
                if not mozne:
                    nalezy.append(Nalez("pozdeji", k.id,
                                        f"„{popis_poz}“ (vstup „{p.text}“) vzniká až v následném kroku "
                                        f"{', '.join(pozdejsi)}"))
                    continue
                nalezy.append(Nalez("chybi-hrana", k.id,
                                    f"„{popis_poz}“ (vstup „{p.text}“) vyrábí {' / '.join(mozne)}, "
                                    f"který není předchůdcem",
                                    navrh=mozne[0] if len(mozne) == 1 else None))
        # Nadbytečné hrany: závislost dosažitelná přes jinou závislost (jen přes povinné kroky).
        for dep in k.zavisi_na:
            for jina in k.zavisi_na:
                if jina == dep or jina not in kroky or kroky[jina].volitelny:
                    continue
                if dep in predchudci(kroky, jina, jen_povinne=True):
                    nalezy.append(Nalez("nadbytecna", k.id,
                                        f"závislost {dep} už plyne přes {jina}"))
                    break
    return nalezy


def navrh_zavislosti(kroky: dict[str, Krok], nalezy: list[Nalez]) -> dict[str, list[str]]:
    """Stávající zavisi_na + chybějící hrany z toku dokumentů − nadbytečné hrany."""
    hrany = {k: list(v.zavisi_na) for k, v in kroky.items()}
    for n in nalezy:
        if n.druh == "chybi-hrana" and n.navrh and n.navrh not in hrany[n.krok]:
            hrany[n.krok].append(n.navrh)
    # tranzitivní redukce přes povinné kroky, opakovaně do ustálení
    zmena = True
    while zmena:
        zmena = False
        for kid, deps in hrany.items():
            for dep in list(deps):
                for jina in deps:
                    if jina == dep or jina not in kroky or kroky[jina].volitelny:
                        continue
                    if dep in predchudci(kroky, jina, jen_povinne=True, hrany=hrany):
                        deps.remove(dep)
                        zmena = True
                        break
    return hrany


def prepis_zavislosti(soubor: Path, deps: list[str]) -> bool:
    """Přepíše jen blok zavisi_na v YAML hlavičce, zbytek souboru nechá beze změny."""
    text = soubor.read_text(encoding="utf-8")
    novy_blok = "zavisi_na:" + ("".join(f"\n  - {d}" for d in deps) if deps else " []")
    novy = re.sub(r"^zavisi_na:(?:[ \t]*\[\][ \t]*|(?:\n[ \t]+-[^\n]*)*)", novy_blok, text,
                  count=1, flags=re.M)
    if novy != text:
        soubor.write_text(novy, encoding="utf-8")
        return True
    return False


# ---------------------------------------------------------------- kritická cesta

def obvykla_doba(k: Krok) -> float:
    d = k.doba
    if not d:
        return 0.0
    if "obvykle" in d:
        return float(d["obvykle"])
    return (float(d.get("min", 0)) + float(d.get("max", 0))) / 2


def kriticka_cesta(kroky: dict[str, Krok]) -> list[str]:
    """Páteř průvodce: řetězec povinných kroků s nejdelší obvyklou dobou trvání
    (podle polí doba, resp. čekajících odhadů); při shodě rozhoduje počet kroků."""
    povinne = {k for k, v in kroky.items() if not v.volitelny}
    pamet: dict[str, tuple[tuple[float, int], list[str]]] = {}

    def nejdelsi_do(kid: str) -> tuple[tuple[float, int], list[str]]:
        if kid not in pamet:
            nejlepsi: tuple[tuple[float, int], list[str]] = ((0.0, 0), [])
            for dep in sorted(kroky[kid].zavisi_na):
                if dep in povinne:
                    c = nejdelsi_do(dep)
                    if c[0] > nejlepsi[0]:
                        nejlepsi = c
            (doba, pocet), cesta = nejlepsi
            pamet[kid] = ((doba + obvykla_doba(kroky[kid]), pocet + 1), cesta + [kid])
        return pamet[kid]

    nejlepsi: tuple[tuple[float, int], list[str]] = ((0.0, 0), [])
    for kid in sorted(povinne):
        c = nejdelsi_do(kid)
        if c[0] > nejlepsi[0]:
            nejlepsi = c
    return nejlepsi[1]


def toky_hran(kroky: dict[str, Krok], slovnik: dict[str, Dokument]) -> dict[tuple[str, str], list[str]]:
    """Pro hranu (předchůdce, krok) názvy dokumentů, které po ní tečou."""
    mapa = vyrobci(kroky)
    toky: dict[tuple[str, str], list[str]] = {}
    for k in kroky.values():
        for dep in k.zavisi_na:
            if dep not in kroky:
                continue
            for p in k.vstupy:
                for d in p.dokumenty:
                    if dep in mapa.get(d, []):
                        toky.setdefault((dep, k.id), [])
                        if slovnik[d].nazev not in toky[(dep, k.id)]:
                            toky[(dep, k.id)].append(slovnik[d].nazev)
    return toky


# ---------------------------------------------------------------- výpis

POPIS_DRUHU = {
    "pozdeji": "Vstup vzniká později (rozpor v pořadí)",
    "chybi-hrana": "Chybějící hrany (vstup bez předchůdce, který ho vyrábí)",
    "bez-vyrobce": "Vstupy bez výrobce",
    "nadbytecna": "Nadbytečné hrany (plynou z jiné cesty)",
}


def vypis_krok(k: Krok, slovnik: dict[str, Dokument], mapa: dict[str, list[str]]) -> None:
    print(f"{k.id} – {k.nazev} [{k.faze}{', volitelný' if k.volitelny else ''}]")
    print(f"  zavisi_na: {', '.join(k.zavisi_na) or '—'}")
    for nadpis, polozky in (("vstupy", k.vstupy), ("výstupy", k.vystupy)):
        print(f"  {nadpis}:")
        for p in polozky:
            znacky = []
            for d in p.dokumenty:
                v = [x for x in mapa.get(d, []) if x != k.id]
                znacky.append(f"{d}" + (f" ← {', '.join(v)}" if nadpis == "vstupy" and v else ""))
            znacky += [f"→odkaz {o}" for o in p.odkazy]
            volit = " (volitelný)" if p.volitelna and nadpis == "vstupy" else ""
            print(f"    - {p.text}{volit}\n        [{'; '.join(znacky) or 'nerozpoznáno'}]")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--podrobne", action="store_true", help="vypsat i nerozpoznané položky a nevyužité výstupy")
    parser.add_argument("--krok", help="rozbor jednoho kroku")
    parser.add_argument("--navrh", action="store_true", help="vypsat navržené zavisi_na")
    parser.add_argument("--opravit", action="store_true", help="zapsat navržené zavisi_na do souborů kroků")
    parser.add_argument("--jen", nargs="*", help="při --opravit upravit jen tyto kroky")
    parser.add_argument("--prisne", action="store_true", help="návratový kód 1 při jakémkoli nesouladu")
    args = parser.parse_args()

    slovnik = nacti_slovnik()
    kroky = nacti_kroky(slovnik)
    mapa = vyrobci(kroky)

    if args.krok:
        if args.krok not in kroky:
            print(f"Krok {args.krok} neexistuje.", file=sys.stderr)
            return 1
        vypis_krok(kroky[args.krok], slovnik, mapa)
        return 0

    nalezy = analyzuj(kroky, slovnik)

    if args.navrh or args.opravit:
        navrh = navrh_zavislosti(kroky, nalezy)
        zmeneno = 0
        for kid, deps in sorted(navrh.items()):
            puvodni = kroky[kid].zavisi_na
            if sorted(deps) == sorted(puvodni):
                continue
            pridane = [d for d in deps if d not in puvodni]
            odebrane = [d for d in puvodni if d not in deps]
            print(f"{kid}: +{pridane or '∅'} −{odebrane or '∅'}")
            if args.opravit and (not args.jen or kid in args.jen):
                if prepis_zavislosti(kroky[kid].soubor, deps):
                    zmeneno += 1
        if args.opravit:
            print(f"Upraveno {zmeneno} kroků. Spusť generuj_diagram.py.")
        return 0

    for druh, popis in POPIS_DRUHU.items():
        vyber = [n for n in nalezy if n.druh == druh]
        if vyber:
            print(f"\n## {popis}: {len(vyber)}")
            for n in vyber:
                print(f"  - {n.krok}: {n.text}")

    polozek = [p for k in kroky.values() for p in k.vstupy + k.vystupy]
    rozpoznano = sum(1 for p in polozek if p.dokumenty or p.odkazy)
    if args.podrobne:
        spotrebovane = {d for k in kroky.values() for p in k.vstupy for d in p.dokumenty}
        print("\n## Výstupy, které žádný krok nepoužije (mimo koncové dokumenty)")
        for d, v in sorted(mapa.items()):
            if d not in spotrebovane and not slovnik[d].koncovy:
                print(f"  - {slovnik[d].nazev} ← {', '.join(v)}")
        print("\n## Nerozpoznané položky (nejsou ve slovníku dokumenty.yaml)")
        for k in kroky.values():
            for nadpis, seznam in (("IN ", k.vstupy), ("OUT", k.vystupy)):
                for p in seznam:
                    if not p.dokumenty and not p.odkazy:
                        print(f"  - {k.id} {nadpis} {p.text}")
        nepouzite = set(slovnik) - {d for p in polozek for d in p.dokumenty}
        if nepouzite:
            print("\n## Dokumenty ze slovníku, které se v krocích nevyskytují")
            for d in sorted(nepouzite):
                print(f"  - {d}")

    cesta = kriticka_cesta(kroky)
    print(f"\nKritická cesta ({len(cesta)} kroků): {' → '.join(cesta)}")
    print(f"Rozpoznáno {rozpoznano}/{len(polozek)} položek vstupů a výstupů; "
          f"nálezů: {len([n for n in nalezy if n.druh != 'nadbytecna'])} nesouladů, "
          f"{len([n for n in nalezy if n.druh == 'nadbytecna'])} nadbytečných hran.")
    if args.prisne and nalezy:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
