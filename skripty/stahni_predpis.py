#!/usr/bin/env python3
"""Stáhne aktuální (konsolidované) znění předpisu ze Sbírky zákonů (e-Sbírka) jako prostý text.

Použití:
  python skripty/stahni_predpis.py 283/2021                 # celý text na stdout
  python skripty/stahni_predpis.py 283/2021 -p 160-170      # jen vybrané paragrafy
  python skripty/stahni_predpis.py 283/2021 -p 7a,10,160-162
  python skripty/stahni_predpis.py 131/2024 --datum 2026-12-18 -o /tmp/vyhl.txt
  python skripty/stahni_predpis.py 298/2026 --pdf /tmp/298.pdf        # právně závazné PDF
  python skripty/stahni_predpis.py 429/2024 --prilohy /tmp/prilohy    # přílohy, které jsou jen v PDF

--pdf se hodí u čerstvě vyhlášených předpisů, jejichž text e-Sbírka ještě digitalizuje.
Obojí pak přečteš přes pdftotext -layout.

Volba -p bere paragraf, rozsah nebo jejich seznam oddělený čárkami. Číslo bez písmene
zahrnuje i všechny paragrafy s písmenem (7 = § 7, 7a, 7b…; 7-9 končí až za posledním § 9x),
číslo s písmenem jen daný paragraf (7a; 7a-9 = od § 7a do konce § 9). Paragrafy se řadí
podle čísla a pak abecedně podle písmen (10 < 10a < 10aa < 10b < 10z < 10za < 11).

Používá veřejné API e-Sbírky (https://e-sbirka.gov.cz/sbr-cache/...). Weby zakonyprolidi.cz
a epravo.cz bývají pro automatické klienty blokované, e-Sbírka ne.
"""
import argparse
import datetime
import html
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://e-sbirka.gov.cz/sbr-cache/dokumenty-sbirky/{kod}/fragmenty?cisloStranky={stranka}"

ZAKLAD = "https://e-sbirka.gov.cz"
PDF_POZADAVEK = ZAKLAD + "/sbr-cache/stahni/pravne-zavazne-zneni-vcetne-uplnych/{id}?stahniOpravnouSadu=false"
PDF_STAV = ZAKLAD + "/souborove-sluzby/verejne-pozadavky-dokumenty/pozadavky/{id}"
PDF_SOUBOR = ZAKLAD + "/souborove-sluzby/soubory/{id}"
PRILOHA = ZAKLAD + "/sbr-cache/souborove-dokumenty/{id}/ORIGINAL/STAHNI/{nazev}"

PARAGRAF = r"([0-9]+)([a-z]{0,2})"
VSECHNA_PISMENA = "{"  # v řazení až za „z“: horní mez bez písmene


def platne_url(cislo: str, rok: str, datum: str) -> str:
    """Vrátí URL znění ke dni; když k danému dni znění není (např. novelizační zákon,
    který existuje jen v jednom znění), použije znění, které nabízí metadata předpisu."""
    url = f"/sb/{rok}/{cislo}/{datum}"
    try:
        urllib.request.urlopen(API.format(kod=urllib.parse.quote(url, safe=""), stranka=0), timeout=60).close()
        return url
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    meta_url = "https://e-sbirka.gov.cz/sbr-cache/dokumenty-sbirky/" + urllib.parse.quote(f"/sb/{rok}/{cislo}", safe="")
    with urllib.request.urlopen(meta_url, timeout=60) as r:
        meta = json.load(r)
    nahradni = meta.get("staleUrl")
    if not nahradni:
        sys.exit(f"Znění {url} neexistuje a metadata nenabízejí jiné.")
    print(f"Pozn.: znění ke dni {datum} neexistuje, použito {nahradni} "
          f"({meta.get('typZneni', '?')}).", file=sys.stderr)
    return nahradni


def stahni(cislo: str, rok: str, datum: str) -> list[dict]:
    kod = urllib.parse.quote(platne_url(cislo, rok, datum), safe="")
    fragmenty, stranka, pocet = [], 0, 1
    while stranka < pocet:
        with urllib.request.urlopen(API.format(kod=kod, stranka=stranka), timeout=60) as r:
            data = json.load(r)
        if "seznam" not in data:
            sys.exit(f"Chyba API: {data}")
        pocet = data.get("pocetStranek", 1)
        fragmenty += data["seznam"]
        stranka += 1
    return fragmenty


def nacti_json(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)


def zavazne_pdf(cislo: str, rok: str, pokusu: int = 20) -> bytes:
    """Vrátí právně závazné PDF vyhlášeného předpisu. E-Sbírka ho připravuje asynchronně:
    nejdřív se založí požadavek, po jeho dokončení se soubor stáhne podle id."""
    meta = nacti_json(f"{ZAKLAD}/sbr-cache/dokumenty-sbirky/" + urllib.parse.quote(f"/sb/{rok}/{cislo}", safe=""))
    if "dokumentBaseId" not in meta:
        sys.exit(f"Předpis {cislo}/{rok} v e-Sbírce není: {meta}")
    pozadavek = nacti_json(PDF_POZADAVEK.format(id=meta["dokumentBaseId"]))
    stav, soubor = pozadavek.get("stavPozadavku"), pozadavek.get("id")
    for _ in range(pokusu):
        if stav != "PROBIHA":
            break
        time.sleep(1)
        odpoved = nacti_json(PDF_STAV.format(id=pozadavek["pozadavekId"]))
        stav, soubor = odpoved.get("stav"), odpoved.get("id")
    if stav != "OK" or not soubor:
        sys.exit(f"E-Sbírka PDF nepřipravila (stav {stav}).")
    with urllib.request.urlopen(PDF_SOUBOR.format(id=soubor), timeout=60) as r:
        return r.read()


def stahni_prilohy(fragmenty: list[dict], adresar: str) -> list[pathlib.Path]:
    """Uloží souborové přílohy předpisu (formuláře, mapy…) jako <název>.pdf."""
    cil = pathlib.Path(adresar)
    cil.mkdir(parents=True, exist_ok=True)
    ulozene = []
    for f in fragmenty:
        for s in f.get("souboroveDokumenty") or []:
            nazev = re.sub(r"[^A-Za-z0-9_.-]", "_", s["nazev"])
            url = PRILOHA.format(id=s["souborovyDokumentId"], nazev=urllib.parse.quote(s["nazev"], safe=""))
            with urllib.request.urlopen(url, timeout=120) as r:
                data = r.read()
            soubor = cil / (nazev + (".pdf" if data.startswith(b"%PDF") else ".bin"))
            soubor.write_bytes(data)
            ulozene.append(soubor)
            print(f"{f.get('zkracenaCitace', '?')}: {soubor}")
    return ulozene


def text(xhtml: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", xhtml or "")).strip()


def rozsahy(text: str) -> list[tuple[tuple[int, str], tuple[int, str]]]:
    """Převede zápis „7a,10,160-162“ na seznam mezí ((číslo, písmena) od, do), obě včetně."""
    vysledek = []
    for cast in text.split(","):
        m = re.fullmatch(rf"\s*{PARAGRAF}(?:\s*-\s*{PARAGRAF})?\s*", cast)
        if not m:
            raise ValueError(f"nesrozumitelný zápis paragrafů „{text}“ "
                             "(očekávám např. 7, 7a, 160-170 nebo 7a,10,160-162)")
        cislo_od, pismena_od, cislo_do, pismena_do = m.groups()
        if cislo_do is None:
            cislo_do, pismena_do = cislo_od, pismena_od
        od = (int(cislo_od), pismena_od)
        do = (int(cislo_do), pismena_do or VSECHNA_PISMENA)
        if od > do:
            raise ValueError(f"rozsah paragrafů „{cast.strip()}“ má začátek za koncem")
        vysledek.append((od, do))
    return vysledek


def vyber_paragrafy(radky: list[str], text: str) -> list[str]:
    """Vybere z řádků předpisu paragrafy podle zápisu (viz rozsahy), v pořadí předpisu."""
    meze = rozsahy(text)
    vyber, uvnitr = [], False
    for r in radky:
        m = re.fullmatch(rf"§\s*{PARAGRAF}", r)
        if m:
            klic = (int(m.group(1)), m.group(2))
            uvnitr = any(od <= klic <= do for od, do in meze)
        if uvnitr:
            vyber.append(r)
    return vyber


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("predpis", help="číslo/rok, např. 283/2021")
    ap.add_argument("--datum", default=datetime.date.today().isoformat(), help="ke dni (ISO), výchozí dnes")
    ap.add_argument("-p", "--paragrafy", help="paragrafy, rozsahy a jejich seznam, např. 152, 7a, 160-170 nebo 7a,10,160-162")
    ap.add_argument("-o", "--vystup", help="soubor pro výstup (jinak stdout)")
    ap.add_argument("--pdf", metavar="SOUBOR", help="uložit právně závazné PDF vyhlášeného předpisu (text se nevypisuje)")
    ap.add_argument("--prilohy", metavar="ADRESAR", help="uložit přílohy, které jsou jen jako soubor (text se nevypisuje)")
    a = ap.parse_args()
    m = re.fullmatch(r"\s*([0-9]+)/([0-9]{4})\s*", a.predpis)
    if not m:
        ap.error(f"předpis „{a.predpis}“ není ve tvaru číslo/rok, např. 283/2021")
    cislo, rok = m.groups()
    if a.paragrafy is not None:
        try:
            rozsahy(a.paragrafy)  # chybu ohlásit dřív, než se začne stahovat
        except ValueError as e:
            ap.error(str(e))
    if a.pdf:
        pathlib.Path(a.pdf).write_bytes(zavazne_pdf(cislo, rok))
        print(f"Uloženo: {a.pdf}")
    if a.prilohy and not stahni_prilohy(stahni(cislo, rok, a.datum), a.prilohy):
        print("Předpis nemá žádné souborové přílohy.")
    if a.pdf or a.prilohy:
        return
    radky = []
    for f in stahni(cislo, rok, a.datum):
        t = text(f.get("xhtml", ""))
        if t:
            radky.append(t)
    if a.paragrafy is not None:
        radky = vyber_paragrafy(radky, a.paragrafy)
    out = "\n".join(radky) + "\n"
    if a.vystup:
        open(a.vystup, "w", encoding="utf-8").write(out)
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
