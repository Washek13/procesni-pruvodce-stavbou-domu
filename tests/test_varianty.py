"""Testy datového modelu variant (data/varianty.yaml, skripty/varianty.py)."""
import generuj_diagram as gd
import varianty as va

KROKY = {"a", "b", "c"}


def _rozhodnuti(**zmeny):
    r = {
        "id": "zpusob", "nazev": "Způsob", "popis": "…", "rozhoduje_se_v": ["a"],
        "moznosti": [
            {"id": "x", "nazev": "X", "popis": "…", "kroky": ["b"],
             "dopady": [{"krok": "c", "text": "jinak"}],
             "zdroje": [{"nazev": "SZ", "url": "https://e-sbirka.gov.cz/sb/2021/283"}]},
            {"id": "y", "nazev": "Y", "popis": "…"},
        ],
    }
    r.update(zmeny)
    return r


def test_skutecna_data_bez_chyb():
    ids = {k["id"] for k in gd.nacti_kroky()}
    assert va.zkontroluj(va.nacti(), ids) == []


def test_validni_rozhodnuti():
    assert va.zkontroluj([_rozhodnuti()], KROKY) == []


def test_neznamy_krok_a_pole():
    r = _rozhodnuti(rozhoduje_se_v=["neni"], navic=1)
    chyby = va.zkontroluj([r], KROKY)
    assert any("neznámý krok „neni“" in c for c in chyby)
    assert any("neznámé pole navic" in c for c in chyby)


def test_jedna_moznost_a_duplicity():
    r = _rozhodnuti(moznosti=[{"id": "x", "nazev": "X", "popis": "…"}])
    assert any("aspoň dvě" in c for c in va.zkontroluj([r, _rozhodnuti()], KROKY))
    assert any("duplicitní id" in c for c in va.zkontroluj([_rozhodnuti(), _rozhodnuti()], KROKY))


def test_zdroj_bez_url():
    r = _rozhodnuti()
    r["moznosti"][0]["zdroje"] = [{"nazev": "bez url"}]
    assert any("zdroj musí mít" in c for c in va.zkontroluj([r], KROKY))


def test_varianty_kroku():
    v = va.varianty_kroku([_rozhodnuti()])
    assert [x["druh"] for x in v["a"]] == ["rozhodnuti"]
    assert v["b"][0]["druh"] == "krok" and v["b"][0]["moznost"] == "x"
    assert v["c"][0]["text"] == "jinak"


def test_markdown_web_bez_kotev():
    md = va.vygeneruj_md([_rozhodnuti()], {"a": "Krok A"}, web=True)
    assert "<a id=" not in md and "[Krok A](../kroky/a.md)" in md
    assert '<a id="zpusob">' in va.vygeneruj_md([_rozhodnuti()], {})
