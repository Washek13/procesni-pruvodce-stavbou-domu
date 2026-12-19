"""Jednotkové testy funkcí ve skriptech (na umělých datech)."""
import casova_osa as co
import generuj_diagram as gd
import generuj_web as gw
import navaznosti as nv


def krok(kid, deps=(), **navic):
    k = {"id": kid, "nazev": kid, "faze": "pozemek", "popis": "", "vstupy": [], "vystupy": [],
         "zavisi_na": list(deps), "zdroje": [], "_soubor": f"{kid}.md"}
    k.update(navic)
    return k


# --- generuj_diagram.zkontroluj ---------------------------------------------

def test_zkontroluj_ok():
    assert gd.zkontroluj([krok("a"), krok("b", ["a"])]) == ([], [])


def test_zkontroluj_chybejici_pole_a_nazev_souboru():
    k = krok("a")
    del k["popis"]
    k["_soubor"] = "jiny.md"
    chyby, _ = gd.zkontroluj([k])
    assert any("chybí pole 'popis'" in c for c in chyby)
    assert any("název souboru" in c for c in chyby)


def test_zkontroluj_duplicitni_id():
    b = krok("a")
    b["_soubor"] = "a2.md"
    chyby, _ = gd.zkontroluj([krok("a"), b])
    assert any("duplicitní id" in c for c in chyby)


def test_zkontroluj_neexistujici_zavislost_je_varovani():
    chyby, varovani = gd.zkontroluj([krok("a", ["neni"])])
    assert chyby == [] and len(varovani) == 1


def test_zkontroluj_cyklus():
    chyby, _ = gd.zkontroluj([krok("a", ["b"]), krok("b", ["a"])])
    assert any("cyklus" in c for c in chyby)


def test_odhady_validni_a_nevalidni():
    ok = krok("a", doba={"min": 1, "obvykle": 2, "max": 3},
              naklady=[{"polozka": "x", "typ": "poplatek", "min": 0, "max": 10, "zdroj": "y"}])
    assert gd.zkontroluj_odhady(ok) == []
    spatne = krok("b", doba={"min": 5, "max": 3, "neznamy": 1},
                  naklady=[{"polozka": "x", "typ": "nesmysl", "min": 10, "max": 1}])
    chyby = gd.zkontroluj_odhady(spatne)
    assert any("neznámý klíč 'doba.neznamy'" in c for c in chyby)
    assert any("min <= doba.obvykle" in c for c in chyby)
    assert any("'typ'" in c for c in chyby)
    assert any("chybí 'zdroj'" in c for c in chyby)
    assert any("větší než" in c for c in chyby)


def test_vygeneruj_mermaid():
    kroky = [krok("a"), krok("b", ["a"], faze="priprava")]
    text = gd.vygeneruj(kroky, ["a", "b"])
    assert text.startswith("flowchart")
    assert gd.uzel_id("a") in text and gd.uzel_id("b") in text


# --- navaznosti --------------------------------------------------------------

def test_normalizuj():
    assert nv.normalizuj("Žádost  o  Povolení – stavby") == "zadost o povoleni - stavby"


def test_je_volitelny_text():
    assert nv.je_volitelny("Případně souhlas souseda")
    assert nv.je_volitelny("Stanovisko (je-li vyžadováno)")
    assert not nv.je_volitelny("Kupní smlouva")


def test_krok_je_volitelny():
    assert nv.krok_je_volitelny({"nazev": "Studna (volitelné)"})
    assert nv.krok_je_volitelny({"nazev": "X", "volitelne": True})
    assert not nv.krok_je_volitelny({"nazev": "Kupní smlouva"})


def test_kriticka_cesta_nejdelsi_povinna():
    K = nv.Krok
    kroky = {
        "a": K("a", "a", "pozemek", False, [], doba={"obvykle": 10}),
        "b": K("b", "b", "pozemek", False, ["a"], doba={"min": 1, "max": 3}),
        "c": K("c", "c", "pozemek", False, ["a"], doba={"obvykle": 50}),
        "v": K("v", "v", "pozemek", True, ["a"], doba={"obvykle": 999}),
        "d": K("d", "d", "pozemek", False, ["b", "c", "v"], doba={"obvykle": 1}),
    }
    assert nv.kriticka_cesta(kroky) == ["a", "c", "d"]


# --- casova_osa ----------------------------------------------------------------

def test_casova_osa_kriticka_cesta():
    kroky = {kid: dict(k, k_doba=d, k_naklady=[]) for kid, k, d in [
        ("a", krok("a"), {"min": 1, "max": 3}),
        ("b", krok("b", ["a"]), {"min": 10, "obvykle": 10, "max": 10}),
        ("c", krok("c", ["a"]), {"min": 1, "obvykle": 1, "max": 1}),
        ("d", krok("d", ["b", "c"]), {"min": 5, "obvykle": 5, "max": 5}),
    ]}
    poradi = co.topologicky(kroky)
    assert poradi.index("a") < poradi.index("b") < poradi.index("d")
    _, konec, cesta, celkem = co.kriticka_cesta(kroky, "obvykle", False)
    assert cesta == ["a", "b", "d"]
    assert celkem == 2 + 10 + 5 == konec["d"]
    assert co.kriticka_cesta(kroky, "max", False)[3] == 3 + 10 + 5


def test_volitelny_krok_se_nezapocita():
    k = dict(krok("a"), k_doba={"min": 5, "max": 5, "volitelne": True}, k_naklady=[])
    assert co.trvani(k, "max", False) == 0
    assert co.trvani(k, "max", True) == 5


# --- generuj_web -------------------------------------------------------------

def test_web_obsahuje_vsechny_kroky():
    kroky = gd.nacti_kroky()
    kriticka = nv.kriticka_cesta(nv.nacti_kroky(nv.nacti_slovnik()))
    html = gw.vygeneruj_html(gw.priprav_data(kroky, kriticka))
    assert html.lstrip().lower().startswith("<!doctype html")
    for k in kroky:
        assert k["id"] in html


# --- generuj_seznamy -----------------------------------------------------------

def test_seznamy_pro_stavebnika():
    import generuj_seznamy as gs
    texty, _ = gs.vygeneruj_vse()
    assert set(texty) == set(gs.SEZNAMY)
    kroky = gd.nacti_kroky()
    for k in kroky:  # každý krok je v kontrolním seznamu
        assert f"(../kroky/{k['id']}.md)" in texty["kontrolni-seznam"]
    assert "| Dokument | Kdo vydává |" in texty["registr-dokumentu"]
    assert "Kč" in texty["lhuty-a-poplatky"]


def test_seznamy_odkazy_na_kroky_existuji():
    import re
    import generuj_seznamy as gs
    texty, _ = gs.vygeneruj_vse()
    ids = {k["id"] for k in gd.nacti_kroky()}
    for text in texty.values():
        for kid in re.findall(r"\(\.\./kroky/([\w-]+)\.md\)", text):
            assert kid in ids


def test_web_obsahuje_seznamy():
    kroky = gd.nacti_kroky()
    data = gw.priprav_data(kroky, [])
    assert [s["id"] for s in data["seznamy"]] == ["kontrolni-seznam", "registr-dokumentu", "lhuty-a-poplatky", "pozor-na", "varianty"]


def test_odkazy_do_vlastniho_repozitare_se_neoveruji():
    import kontrola_odkazu as ko
    assert ko.je_vyjimka("https://github.com/Washek13/procesni-pruvodce-stavbou-domu/actions/workflows/kontrola.yml/badge.svg?branch=main")
    assert ko.je_vyjimka("https://washek13.github.io/procesni-pruvodce-stavbou-domu/")
    assert not ko.je_vyjimka("https://github.com/jiny/repozitar")
