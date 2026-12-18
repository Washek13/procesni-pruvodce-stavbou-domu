#!/usr/bin/env python3
"""Stáhne aktuální (konsolidované) znění předpisu ze Sbírky zákonů (e-Sbírka) jako prostý text.

Použití:
  python skripty/stahni_predpis.py 283/2021                 # celý text na stdout
  python skripty/stahni_predpis.py 283/2021 -p 160-170      # jen vybrané paragrafy
  python skripty/stahni_predpis.py 131/2024 --datum 2026-12-18 -o /tmp/vyhl.txt

Používá veřejné API e-Sbírky (https://e-sbirka.gov.cz/sbr-cache/...). Weby zakonyprolidi.cz
a epravo.cz bývají pro automatické klienty blokované, e-Sbírka ne.
"""
import argparse
import datetime
import html
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://e-sbirka.gov.cz/sbr-cache/dokumenty-sbirky/{kod}/fragmenty?cisloStranky={stranka}"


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


def text(xhtml: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", xhtml or "")).strip()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("predpis", help="číslo/rok, např. 283/2021")
    ap.add_argument("--datum", default=datetime.date.today().isoformat(), help="ke dni (ISO), výchozí dnes")
    ap.add_argument("-p", "--paragrafy", help="rozsah paragrafů, např. 160-170 nebo 152")
    ap.add_argument("-o", "--vystup", help="soubor pro výstup (jinak stdout)")
    a = ap.parse_args()
    cislo, rok = a.predpis.split("/")
    radky = []
    for f in stahni(cislo, rok, a.datum):
        t = text(f.get("xhtml", ""))
        if t:
            radky.append(t)
    if a.paragrafy:
        od, _, do = a.paragrafy.partition("-")
        od, do = int(od), int(do or od)
        vyber, uvnitr = [], False
        for r in radky:
            m = re.fullmatch(r"§\s*(\d+)[a-z]?", r)
            if m:
                uvnitr = od <= int(m.group(1)) <= do
            if uvnitr:
                vyber.append(r)
        radky = vyber
    out = "\n".join(radky) + "\n"
    if a.vystup:
        open(a.vystup, "w", encoding="utf-8").write(out)
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
