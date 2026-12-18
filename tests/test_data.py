"""Kontroly skutečných dat v kroky/ a dokumenty.yaml."""
import generuj_diagram as gd
import navaznosti as nv


def test_kroky_bez_chyb_a_varovani():
    chyby, varovani = gd.zkontroluj(gd.nacti_kroky())
    assert chyby == []
    assert varovani == []


def test_faze_jsou_zname():
    nezname = {k["_soubor"]: k.get("faze") for k in gd.nacti_kroky() if k.get("faze") not in gd.FAZE}
    assert nezname == {}


def test_zdroje_maji_nazev():
    for k in gd.nacti_kroky():
        for z in k.get("zdroje") or []:
            assert isinstance(z, dict) and z.get("nazev"), f"{k['_soubor']}: zdroj bez názvu: {z!r}"


def test_slovnik_se_nacte():
    slovnik = nv.nacti_slovnik()
    assert slovnik, "dokumenty.yaml je prázdný"
    for d in slovnik.values():
        assert d.nazev and d.vzory


def test_kriticka_cesta_vede_od_pozemku_ke_katastru():
    kroky = nv.nacti_kroky(nv.nacti_slovnik())
    cesta = nv.kriticka_cesta(kroky)
    assert len(cesta) >= 2
    assert kroky[cesta[0]].faze == "pozemek"
    assert kroky[cesta[-1]].faze == "dokonceni"
    for pred, po in zip(cesta, cesta[1:]):
        assert pred in kroky[po].zavisi_na
