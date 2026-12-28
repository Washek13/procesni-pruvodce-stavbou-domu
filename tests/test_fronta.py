"""Testy fronty práce pro včeličky (skripty/fronta.py)."""
from datetime import datetime, timedelta, timezone

import fronta as fr

NYNI = datetime(2026, 12, 20, 12, 0, tzinfo=timezone.utc)


def ukol(uid, priorita=50, stav="ceka", **navic):
    u = {"id": uid, "typ": "oprava", "nazev": uid, "popis": "", "priorita": priorita,
         "stav": stav, "zalozeno": "2026-12-20T10:00Z"}
    u.update(navic)
    return u


def test_poradi_podle_priority_a_schvaleni():
    data = {"ukoly": [ukol("a", 10), ukol("b", 90, schvaleni="potreba"), ukol("c", 60),
                      ukol("d", 99, stav="hotovo")]}
    assert [u["id"] for u in fr.k_dispozici(data, 6, NYNI)] == ["c", "a"]


def test_propadle_prevzeti():
    cerstve = ukol("a", stav="probiha", beh="x", prevzato=fr.iso(NYNI - timedelta(hours=1)))
    stare = ukol("b", stav="probiha", beh="x", prevzato=fr.iso(NYNI - timedelta(hours=7)))
    assert [u["id"] for u in fr.k_dispozici({"ukoly": [cerstve, stare]}, 6, NYNI)] == ["b"]


def test_kontrola():
    assert fr.zkontroluj({"ukoly": [ukol("a")]}) == []
    chyby = fr.zkontroluj({"ukoly": [ukol("a", typ="x"), ukol("a", stav="probiha"), {"id": "z"}]})
    assert any("neznámý typ" in c for c in chyby)
    assert any("duplicitní id" in c for c in chyby)
    assert any("probiha bez pole beh" in c for c in chyby)
    assert any("chybí pole 'typ'" in c for c in chyby)


def test_cyklus_pridat_vzit_hotovo(tmp_path):
    s = tmp_path / "fronta.yaml"
    assert fr.main(["--soubor", str(s), "--pridat", "--typ", "overeni", "--nazev", "N",
                    "--popis", "P", "--kroky", "a, b"]) == 0
    uid = fr.nacti(s)["ukoly"][0]["id"]
    assert fr.nacti(s)["ukoly"][0]["kroky"] == ["a", "b"]
    assert fr.main(["--soubor", str(s), "--vzit", uid, "--beh", "t"]) == 0
    assert fr.main(["--soubor", str(s), "--vzit", uid, "--beh", "t2"]) == 1
    assert fr.main(["--soubor", str(s), "--hotovo", uid, "--poznamka", "ok"]) == 0
    u = fr.nacti(s)["ukoly"][0]
    assert u["stav"] == "hotovo" and u["vysledek"] == "ok"
    assert fr.main(["--soubor", str(s), "--kontrola"]) == 0


def test_od_data_a_po_ukolech():
    data = {"ukoly": [ukol("a", od="2027-01-01"), ukol("b"), ukol("c", po=["b"]),
                      ukol("d", po=["smazany"])]}
    assert [u["id"] for u in fr.k_dispozici(data, 6, NYNI)] == ["b", "d"]
    pozdeji = datetime(2027, 1, 1, 0, 5, tzinfo=timezone.utc)
    data["ukoly"][1]["stav"] = "hotovo"
    assert [u["id"] for u in fr.k_dispozici(data, 6, pozdeji)] == ["a", "c", "d"]
    assert fr.zkontroluj(data) == []
    assert any("pole od" in c for c in fr.zkontroluj({"ukoly": [ukol("x", od="zítra")]}))


def test_od_plati_podle_ceskeho_data():
    data = {"ukoly": [ukol("a", od="2027-01-01")]}
    pulnoc = datetime(2026, 12, 31, 23, 5, tzinfo=timezone.utc)  # 1. 1. 2027 0:05 v Praze
    assert len(fr.k_dispozici(data, 6, pulnoc)) == 1
    assert fr.k_dispozici(data, 6, pulnoc - timedelta(minutes=10)) == []


def test_vratit_s_odlozenim(tmp_path):
    s = tmp_path / "fronta.yaml"
    fr.main(["--soubor", str(s), "--pridat", "--typ", "hlidani", "--nazev", "N", "--popis", "P"])
    uid = fr.nacti(s)["ukoly"][0]["id"]
    fr.main(["--soubor", str(s), "--vzit", uid, "--beh", "t"])
    assert fr.main(["--soubor", str(s), "--vratit", uid, "--poznamka", "nevyšlo", "--od", "2026-12-29"]) == 0
    data = fr.nacti(s)
    assert data["ukoly"][0]["od"] == "2026-12-29"
    assert fr.k_dispozici(data, 6, NYNI) == []
    assert len(fr.k_dispozici(data, 6, NYNI + timedelta(days=10))) == 1
