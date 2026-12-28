"""Testy stahování předpisů z e-Sbírky (skripty/stahni_predpis.py), bez sítě."""
import io
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

import pytest

import stahni_predpis as sp

RADKY = ["ČÁST PRVNÍ", "§ 6", "šest", "§ 7", "sedm", "§ 7a", "sedm a", "§ 7b", "sedm b",
         "§ 8", "osm", "§ 9", "devět", "§ 9a", "devět a", "§ 10", "deset",
         "§ 10a", "deset a", "§ 10aa", "deset aa", "§ 10b", "deset b"]


@pytest.fixture(autouse=True)
def bez_site(monkeypatch):
    def zakazano(url, timeout=None):
        raise AssertionError(f"test se pokusil o síťové volání: {url}")
    monkeypatch.setattr(urllib.request, "urlopen", zakazano)


def falesne_api(monkeypatch, odpovedi):
    """Nahradí urlopen; odpovedi(url) vrací data pro JSON, nebo HTTP kód chyby."""
    volani = []

    def urlopen(url, timeout=None):
        volani.append(urllib.parse.unquote(url))
        data = odpovedi(volani[-1])
        if isinstance(data, int):
            raise urllib.error.HTTPError(url, data, "chyba", {}, io.BytesIO())
        return io.BytesIO(json.dumps(data).encode("utf-8"))

    monkeypatch.setattr(urllib.request, "urlopen", urlopen)
    return volani


def paragrafy(radky):
    return [r.removeprefix("§ ") for r in radky if r.startswith("§")]


@pytest.mark.parametrize("zapis, ocekavane", [
    ("7", ["7", "7a", "7b"]),
    ("7a", ["7a"]),
    ("10a", ["10a"]),
    ("10aa", ["10aa"]),
    ("7a-7b", ["7a", "7b"]),
    ("7-7a", ["7", "7a"]),
    ("7a-9", ["7a", "7b", "8", "9", "9a"]),
    ("8-9", ["8", "9", "9a"]),
    ("10a-10b", ["10a", "10aa", "10b"]),
    ("7a,10,8-9", ["7a", "8", "9", "9a", "10", "10a", "10aa", "10b"]),
    (" 6 , 7a - 7b ", ["6", "7a", "7b"]),
    ("99", []),
])
def test_vyber_paragrafy(zapis, ocekavane):
    assert paragrafy(sp.vyber_paragrafy(RADKY, zapis)) == ocekavane


def test_vyber_vcetne_textu_paragrafu():
    assert sp.vyber_paragrafy(RADKY, "7a,9a") == ["§ 7a", "sedm a", "§ 9a", "devět a"]


def test_rozsahy():
    assert sp.rozsahy("7a,10") == [((7, "a"), (7, "a")), ((10, ""), (10, sp.VSECHNA_PISMENA))]


@pytest.mark.parametrize("zapis", ["", "abc", "7-", "-7", "7,,8", "7,", "7A", "7aaa", "1-2-3", "§7", "9-7", "7b-7a"])
def test_rozsahy_nesmysl(zapis):
    with pytest.raises(ValueError, match="paragraf"):
        sp.rozsahy(zapis)


def test_cisteni_xhtml():
    assert sp.text('  <p class="x"><var>§ 7a</var></p> ') == "§ 7a"
    assert sp.text("a &amp; b&nbsp;c &lt;d&gt;") == "a & b\xa0c <d>"
    assert sp.text("<br/>") == sp.text("") == sp.text(None) == ""


def test_stahni_strankovani(monkeypatch):
    def odpovedi(url):
        stranka = int(url.rsplit("=", 1)[1])
        return {"pocetStranek": 3, "seznam": [{"xhtml": str(stranka)}]}

    volani = falesne_api(monkeypatch, odpovedi)
    assert sp.stahni("283", "2021", "2026-12-26") == [{"xhtml": "0"}, {"xhtml": "1"}, {"xhtml": "2"}]
    # první volání jen ověřuje, že znění ke dni existuje
    assert [u.rsplit("=", 1)[1] for u in volani] == ["0", "0", "1", "2"]
    assert all("/sb/2021/283/2026-12-26/fragmenty" in u for u in volani)


def test_stahni_chyba_api(monkeypatch):
    falesne_api(monkeypatch, lambda url: {"chyba": "něco"})
    with pytest.raises(SystemExit, match="Chyba API"):
        sp.stahni("283", "2021", "2026-12-26")


def test_404_pouzije_stale_url(monkeypatch, capsys):
    def odpovedi(url):
        if "/2026-12-26/" in url:
            return 404
        if url.endswith("/sb/2021/283"):
            return {"staleUrl": "/sb/2021/283/0000-00-00", "typZneni": "VYHLASENE"}
        return {"seznam": [{"xhtml": "x"}]}

    volani = falesne_api(monkeypatch, odpovedi)
    assert sp.stahni("283", "2021", "2026-12-26") == [{"xhtml": "x"}]
    assert "/sb/2021/283/0000-00-00/fragmenty" in volani[-1]
    err = capsys.readouterr().err
    assert "/sb/2021/283/0000-00-00" in err and "VYHLASENE" in err


def test_404_bez_stale_url(monkeypatch):
    falesne_api(monkeypatch, lambda url: 404 if "fragmenty" in url else {})
    with pytest.raises(SystemExit, match="neexistuje"):
        sp.platne_url("283", "2021", "2026-12-26")


def test_jina_http_chyba_propadne(monkeypatch):
    volani = falesne_api(monkeypatch, lambda url: 500)
    with pytest.raises(urllib.error.HTTPError) as e:
        sp.platne_url("283", "2021", "2026-12-26")
    assert e.value.code == 500 and len(volani) == 1


def spust(monkeypatch, *argumenty):
    monkeypatch.setattr(sys, "argv", ["stahni_predpis.py", *argumenty])
    sp.main()


def api_s_textem(monkeypatch):
    seznam = [{"xhtml": f"<p>{r}</p>"} for r in RADKY] + [{"xhtml": "<br/>"}, {}]
    return falesne_api(monkeypatch, lambda url: {"seznam": seznam})


def test_main_cely_text_na_stdout(monkeypatch, capsys):
    api_s_textem(monkeypatch)
    spust(monkeypatch, "283/2021", "--datum", "2026-12-26")
    assert capsys.readouterr().out == "\n".join(RADKY) + "\n"


def test_main_vyber_do_souboru(monkeypatch, capsys, tmp_path):
    api_s_textem(monkeypatch)
    vystup = tmp_path / "vyhl.txt"
    spust(monkeypatch, "283/2021", "--datum", "2026-12-26", "-p", "7a,10aa", "-o", str(vystup))
    assert vystup.read_text(encoding="utf-8") == "§ 7a\nsedm a\n§ 10aa\ndeset aa\n"
    assert capsys.readouterr().out == ""


@pytest.mark.parametrize("argumenty, hlaska", [
    (["283"], "číslo/rok"),
    (["283/21"], "číslo/rok"),
    (["283/2021/1"], "číslo/rok"),
    (["a/2021"], "číslo/rok"),
    (["283/2021", "-p", "abc"], "nesrozumitelný zápis"),
    (["283/2021", "-p", ""], "nesrozumitelný zápis"),
    (["283/2021", "-p", "9-7"], "začátek za koncem"),
])
def test_main_spatny_vstup(monkeypatch, capsys, argumenty, hlaska):
    # autouse fixture bez_site zároveň hlídá, že se před chybou nic nestahuje
    with pytest.raises(SystemExit) as e:
        spust(monkeypatch, *argumenty)
    assert e.value.code == 2
    assert hlaska in capsys.readouterr().err


def api_pdf(monkeypatch, stavy):
    """Falešná e-Sbírka: požadavek na PDF postupně hlásí stavy, soubor je dostupný podle id."""
    stavy = list(stavy)
    monkeypatch.setattr(sp.time, "sleep", lambda s: None)
    volani = []

    def urlopen(url, timeout=None):
        volani.append(urllib.parse.unquote(url))
        if "/souborove-sluzby/soubory/" in url:
            return io.BytesIO(b"%PDF-1.7 " + url.rsplit("/", 1)[1].encode())
        if "/pravne-zavazne-zneni-vcetne-uplnych/" in url:
            data = {"pozadavekId": "poz", "id": "soubor", "stavPozadavku": stavy.pop(0)}
        elif "/pozadavky/" in url:
            data = {"stav": stavy.pop(0), "id": "soubor"}
        else:
            data = {"dokumentBaseId": 42}
        return io.BytesIO(json.dumps(data).encode("utf-8"))

    monkeypatch.setattr(urllib.request, "urlopen", urlopen)
    return volani


@pytest.mark.parametrize("stavy", [["OK"], ["PROBIHA", "PROBIHA", "OK"]])
def test_main_pdf(monkeypatch, capsys, tmp_path, stavy):
    volani = api_pdf(monkeypatch, stavy)
    cil = tmp_path / "a.pdf"
    spust(monkeypatch, "298/2026", "--pdf", str(cil))
    assert cil.read_bytes() == b"%PDF-1.7 soubor"
    assert volani[0].endswith("/sb/2026/298") and "/42?" in volani[1]
    assert not any("fragmenty" in u for u in volani)


@pytest.mark.parametrize("stavy", [["CHYBA"], ["PROBIHA"] * 4])
def test_pdf_se_nepripravi(monkeypatch, stavy):
    api_pdf(monkeypatch, stavy)
    with pytest.raises(SystemExit, match="nepřipravila"):
        sp.zavazne_pdf("298", "2026", pokusu=3)


def test_prilohy(monkeypatch, tmp_path):
    volani = []
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda url, timeout=None: volani.append(url) or io.BytesIO(b"%PDF-1.4"))
    fragmenty = [{"souboroveDokumenty": []}, {},
                 {"zkracenaCitace": "Příloha 7", "souboroveDokumenty": [{"souborovyDokumentId": 7, "nazev": "../u007"}]}]
    ulozene = sp.stahni_prilohy(fragmenty, str(tmp_path / "p"))
    assert [u.parent for u in ulozene] == [tmp_path / "p"] and ulozene[0].read_bytes() == b"%PDF-1.4"
    assert volani == ["https://e-sbirka.gov.cz/sbr-cache/souborove-dokumenty/7/ORIGINAL/STAHNI/..%2Fu007"]
