"""Testy výběru dalšího kroku a zámků včeliček (skripty/dalsi_krok.py)."""
import json
import sys
import time
from datetime import datetime, timedelta, timezone

import pytest
import yaml

import dalsi_krok as dk

PRIMARNI = {"nazev": "zákon", "url": "https://e-sbirka.gov.cz/sb/2021/283"}
SEKUNDARNI = {"nazev": "web", "url": "https://example.cz/clanek"}


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """Prázdný průvodce v dočasném adresáři. Vrací slovník id -> stáří změny v hodinách."""
    (tmp_path / "kroky").mkdir()
    stari = {}
    monkeypatch.setattr(dk, "KOREN", tmp_path)
    monkeypatch.setattr(dk, "ADRESAR_KROKU", tmp_path / "kroky")
    monkeypatch.setattr(dk, "ADRESAR_ZAMKU", tmp_path / ".vcelky" / "zamky")
    monkeypatch.setattr(dk, "posledni_zmena",
                        lambda s: time.time() - stari[s.stem] * 3600 if s.stem in stari else None)
    return stari


def krok(kid, telo="x" * 400, **navic):
    """Zapíše krok, který má bez dalších úprav prioritu 40."""
    data = {"id": kid, "faze": "pozemek", "stav": "rozpracovano", "zavisi_na": [],
            "zdroje": [PRIMARNI, SEKUNDARNI]}
    data.update(navic)
    hlavicka = yaml.safe_dump(data, allow_unicode=True, sort_keys=False)
    (dk.ADRESAR_KROKU / f"{kid}.md").write_text(f"---\n{hlavicka}---\n\n{telo}\n", encoding="utf-8")


def kandidati(klid=2, platnost=3, **navic):
    return dk.kandidati(klid, platnost, **navic)


def ids(seznam):
    return [k["id"] for k in seznam]


def zamek(kid, pred_hodinami=0.0):
    dk.ADRESAR_ZAMKU.mkdir(parents=True, exist_ok=True)
    zalozen = datetime.now(timezone.utc) - timedelta(hours=pred_hodinami)
    (dk.ADRESAR_ZAMKU / f"{kid}.json").write_text(
        json.dumps({"id": kid, "beh": "t", "zalozen": zalozen.isoformat()}), encoding="utf-8")


# --- čtení kroků -------------------------------------------------------------

def test_nacti_kroky(repo):
    url = "https://example.cz/a---b"
    krok("a", telo="Text\n\ns --- uvnitř a odkaz a---b", zdroje=[{"url": url}])
    (dk.ADRESAR_KROKU / "poznamka.md").write_text("bez hlavičky\n", encoding="utf-8")
    (dk.ADRESAR_KROKU / "bez-id.md").write_text("---\nfaze: x\n---\ntělo\n---\ndalší\n", encoding="utf-8")
    kroky = dk.nacti_kroky()
    assert sorted(kroky) == ["a", "bez-id"]
    assert kroky["a"]["zdroje"] == [{"url": url}]
    assert kroky["a"]["_telo"] == "Text\n\ns --- uvnitř a odkaz a---b"
    assert kroky["a"]["_soubor"] == dk.ADRESAR_KROKU / "a.md"
    assert kroky["bez-id"]["_telo"] == "tělo\n---\ndalší"


# --- nové kroky --------------------------------------------------------------

def test_chybejici_krok(repo):
    krok("b", zavisi_na=["novy"])
    krok("a", zavisi_na=["novy", "jiny"], stav="overeno")
    seznam = kandidati()
    assert [(k["id"], k["priorita"], k["akce"]) for k in seznam] == [
        ("novy", 120, "vytvorit"), ("jiny", 110, "vytvorit"), ("b", 40, "doplnit")]
    assert seznam[0]["soubor"] == "kroky/novy.md"
    assert seznam[0]["duvody"] == ["krok chybí, odkazuje na něj: a, b"]
    assert seznam[2]["soubor"] == "kroky/b.md"


def test_bez_novych_a_zamceny_novy_krok(repo):
    krok("a", zavisi_na=["novy"])
    assert ids(kandidati(bez_novych=True)) == ["a"]
    zamek("novy")
    assert ids(kandidati()) == ["a"]


def test_klid_faze(repo):
    krok("a", zavisi_na=["novy"], faze="stavba")
    krok("b", faze="stavba")
    krok("c", zavisi_na=["jiny"], faze="pozemek")
    repo["b"] = 5
    # změna ve fázi „stavba“ blokuje nový krok jen v ní
    assert ids(kandidati(klid_faze_h=12)) == ["jiny", "a", "b", "c"]
    assert ids(kandidati(klid_faze_h=4)) == ["jiny", "novy", "a", "b", "c"]


# --- rozpracované kroky ------------------------------------------------------

def test_klid(repo):
    krok("a")
    krok("b")
    krok("necommitovany")
    repo.update(a=1, b=3)
    assert ids(kandidati(klid=2)) == ["b", "necommitovany"]
    assert ids(kandidati(klid=0)) == ["a", "b", "necommitovany"]


def test_overeno_se_nenabizi(repo):
    krok("a", stav="overeno", zdroje=[], telo="")
    assert kandidati() == []


@pytest.mark.parametrize("navic, priorita", [
    ({}, 40),
    ({"zdroje": [SEKUNDARNI, SEKUNDARNI]}, 60),
    ({"zdroje": [PRIMARNI]}, 45),
    ({"zdroje": []}, 65),
    ({"telo": "x" * 399}, 50),
    ({"planovane_zmeny": [{"popis": "p", "zdroj": PRIMARNI["url"]}]}, 40),
    ({"planovane_zmeny": [{"popis": "p", "zdroj": SEKUNDARNI["url"]}, {"popis": "q"}]}, 60),
    ({"zdroje": [], "telo": "", "planovane_zmeny": [{"popis": "p"}]}, 85),
])
def test_priplatky_priority(repo, navic, priorita):
    krok("a", **navic)
    assert kandidati()[0]["priorita"] == priorita


@pytest.mark.parametrize("url", [f"https://{p}/x" for p in dk.PRIMARNI_ZDROJE])
def test_primarni_zdroje(url):
    assert dk.je_primarni(url)


@pytest.mark.parametrize("url", [None, "", SEKUNDARNI["url"], "https://vlada.gov.cz/cz/"])
def test_neprimarni_zdroje(url):
    assert not dk.je_primarni(url)


def test_razeni(repo):
    krok("c")
    krok("a")
    krok("b", zdroje=[])
    assert ids(kandidati()) == ["b", "a", "c"]


# --- zámky -------------------------------------------------------------------

def test_zamknout_a_odemknout(repo, capsys):
    krok("a")
    assert dk.zamknout("a", "beh-1") == 0
    assert dk.platne_zamky(3)["a"]["beh"] == "beh-1"
    assert kandidati() == []
    assert dk.odemknout("a") == 0
    assert dk.platne_zamky(3) == {}
    assert ids(kandidati()) == ["a"]
    assert dk.odemknout("a") == 0
    assert "neexistuje" in capsys.readouterr().out


def test_platnost_zamku(repo):
    krok("a")
    zamek("a", pred_hodinami=4)
    assert dk.platne_zamky(3) == {}
    assert ids(kandidati(platnost=3)) == ["a"]
    assert list(dk.platne_zamky(5)) == ["a"]
    assert kandidati(platnost=5) == []


@pytest.mark.parametrize("obsah", ['[]', 'null', '{"zalozen": 5}', "{", "{}", '{"zalozen": "včera"}', ""])
def test_poskozeny_zamek_se_ignoruje(repo, obsah):
    krok("a")
    zamek("b")
    (dk.ADRESAR_ZAMKU / "a.json").write_text(obsah, encoding="utf-8")
    assert list(dk.platne_zamky(3)) == ["b"]
    assert ids(kandidati()) == ["a"]


# --- příkazová řádka ---------------------------------------------------------

def spust(monkeypatch, *argumenty):
    monkeypatch.setattr(sys, "argv", ["dalsi_krok.py", *argumenty])
    return dk.main()


def test_main_kandidati(repo, monkeypatch, capsys):
    assert spust(monkeypatch) == 0
    assert "Žádný kandidát" in capsys.readouterr().out
    krok("a", zavisi_na=["novy"])
    assert spust(monkeypatch, "--json", "--pocet", "1") == 0
    assert ids(json.loads(capsys.readouterr().out)) == ["novy"]
    assert spust(monkeypatch, "--bez-novych") == 0
    assert "1. [40] doplnit a (kroky/a.md)" in capsys.readouterr().out


def test_main_zamky(repo, monkeypatch, capsys):
    assert spust(monkeypatch, "--zamky") == 0
    assert "Žádné platné zámky" in capsys.readouterr().out
    assert spust(monkeypatch, "--zamknout", "a", "--beh", "b1") == 0
    capsys.readouterr()
    assert spust(monkeypatch, "--zamky", "--json") == 0
    assert json.loads(capsys.readouterr().out)["a"]["beh"] == "b1"
    assert spust(monkeypatch, "--odemknout", "a") == 0
    assert dk.platne_zamky(3) == {}
