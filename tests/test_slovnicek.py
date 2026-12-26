"""Slovníček pojmů (data/slovnicek.yaml) a jeho kontrola."""
import generuj_diagram as gd
import slovnicek as sl


def _pojem(**zmeny):
    p = {"pojem": "Dotčený orgán", "okruh": "urady", "tvary": ["dotčen* orgán*"], "vysvetleni": "Úřad.",
         "zdroje": [{"nazev": "Správní řád", "url": "https://e-sbirka.gov.cz/sb/2004/500", "paragraf": "§ 136"}],
         "kroky": ["a"]}
    p.update(zmeny)
    return p


def test_skutecna_data_bez_chyb():
    pojmy = sl.nacti()
    assert len(pojmy) >= 40
    assert sl.zkontroluj(pojmy, {k["id"] for k in gd.nacti_kroky()}) == []


def test_chybejici_a_neznama_pole():
    chyby = sl.zkontroluj([_pojem(vysvetleni="", okruh="jiny", navic=1, kroky=["neni"])], {"a"})
    for cast in ("chybí pole vysvetleni", "neznámý okruh", "neznámé pole navic", "neznámý krok „neni“"):
        assert any(cast in c for c in chyby)


def test_zdroj_a_seznamy():
    assert any("zdroj musí mít" in c for c in sl.zkontroluj([_pojem(zdroje=[{"nazev": "x"}])], {"a"}))
    assert any("tvary má být seznam" in c for c in sl.zkontroluj([_pojem(tvary="EO")], {"a"}))


def test_duplicity_a_tvary():
    chyby = sl.zkontroluj([_pojem(), _pojem()], {"a"})
    assert any("duplicitní pojem" in c for c in chyby)
    assert any("už má pojem" in c for c in chyby)
    for tvar in ("*", "a*", "x(y", ""):
        assert any("smí mít jen slova" in c for c in sl.zkontroluj([_pojem(tvary=[tvar])], {"a"}))


def test_markdown_razeni_a_odkazy():
    pojmy = [_pojem(pojem="Žumpa", okruh="site", zkratka="Ž"), _pojem(pojem="Účastník"), _pojem(pojem="Stavebník")]
    md = sl.vygeneruj_md(pojmy, {"a": "Krok A"})
    assert md.index("Stavebník") < md.index("Účastník") < md.index("## Sítě") < md.index("**Žumpa** (Ž)")
    assert "[Krok A](../kroky/a.md)" in md and "§ 136" in md
