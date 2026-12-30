"""Testy kontroly odkazů (skripty/kontrola_odkazu.py), bez sítě."""
import contextlib
import io
import sys
import types
import urllib.error
import urllib.request

import pytest

import kontrola_odkazu as ko

URL = "https://example.cz/stranka"


@pytest.fixture(autouse=True)
def bez_site_a_cekani(monkeypatch):
    def zakazano(*args, **kwargs):
        raise AssertionError("test se pokusil o síťové volání")
    monkeypatch.setattr(urllib.request, "urlopen", zakazano)
    monkeypatch.setattr(ko.time, "sleep", lambda s: None)


def falesny_web(monkeypatch, *kody):
    """Nahradí urlopen; na každý další požadavek odpoví dalším HTTP kódem. Vrací použité metody."""
    zbyva = list(kody)
    volani = []

    def urlopen(req, timeout=None, context=None):
        volani.append(req.get_method())
        kod = zbyva.pop(0)
        if kod >= 400:
            raise urllib.error.HTTPError(req.full_url, kod, "chyba", {}, io.BytesIO())
        return contextlib.nullcontext(types.SimpleNamespace(status=kod))

    monkeypatch.setattr(urllib.request, "urlopen", urlopen)
    return volani


@pytest.mark.parametrize("kod", [408, 423, 425])
def test_docasna_chyba_ciziho_webu_je_neovereno(monkeypatch, kod):
    falesny_web(monkeypatch, kod, kod)
    assert ko.over_url(URL) == ("NEOVERENO", f"HTTP {kod}")


@pytest.mark.parametrize("kod", [404, 410])
def test_opakovane_nenalezeno_je_chyba(monkeypatch, kod):
    pauzy = []
    monkeypatch.setattr(ko.time, "sleep", pauzy.append)
    volani = falesny_web(monkeypatch, kod, kod, kod)
    assert ko.over_url(URL) == ("CHYBA", f"HTTP {kod}")
    assert volani == ["HEAD", "GET", "GET"]
    assert pauzy == [ko.PAUZA_PRED_OPAKOVANIM]


def test_nenalezeno_napoprve_a_potom_ok(monkeypatch):
    volani = falesny_web(monkeypatch, 404, 404, 200)
    assert ko.over_url(URL) == ("OK", "200")
    assert volani == ["HEAD", "GET", "GET"]


def test_vypis_chyby_uvadi_vsechny_kroky(monkeypatch, tmp_path, capsys):
    (tmp_path / "kroky").mkdir()
    for nazev in ("prvni", "druhy", "treti"):
        (tmp_path / "kroky" / f"{nazev}.md").write_text(f"Viz {URL}.\n", encoding="utf-8")
    monkeypatch.setattr(ko, "KOREN", tmp_path)
    monkeypatch.setattr(ko, "CACHE", tmp_path / "cache.json")
    monkeypatch.setattr(sys, "argv", ["kontrola_odkazu.py"])
    falesny_web(monkeypatch, 404, 404, 404)
    assert ko.main() == 1
    vypis = capsys.readouterr().out
    assert f"[CHYBA] {URL} – HTTP 404  (kroky/druhy.md, kroky/prvni.md, kroky/treti.md)" in vypis
