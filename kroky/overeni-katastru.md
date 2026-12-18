---
id: overeni-katastru
nazev: Prověření katastru a právních vad pozemku
faze: pozemek
popis: >
  Z listu vlastnictví a katastrální mapy se ověří, kdo je vlastníkem, zda pozemek odpovídá
  inzerátu a jaká práva ho zatěžují: věcná břemena, zástavní práva, předkupní práva,
  exekuce, insolvence, probíhající řízení (plomba). Právní vady je nutné vyřešit nebo
  promítnout do kupní smlouvy.
vstupy:
  - Parcelní číslo a katastrální území
vystupy:
  - Aktuální výpis z listu vlastnictví a snímek katastrální mapy
  - Seznam zatížení a způsob jejich vypořádání (výmaz zástavy z kupní ceny, souhlas oprávněného apod.)
  - Údaj o druhu pozemku a BPEJ (vstup pro odhad odvodu za ZPF)
zavisi_na:
  - vyhledani-pozemku
zdroje:
  - nazev: ČÚZK – Nahlížení do katastru nemovitostí
    url: https://nahlizenidokn.cuzk.gov.cz/
    paragraf: ""
  - nazev: Zákon č. 256/2013 Sb., katastrální zákon
    url: https://e-sbirka.gov.cz/sb/2013/256
    paragraf: ""
  - nazev: Zákon č. 89/2012 Sb., občanský zákoník – právní vady
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1920 a násl."
  - nazev: Insolvenční rejstřík
    url: https://isir.justice.cz/
    paragraf: ""
  - nazev: Centrální evidence exekucí
    url: https://www.ceecr.cz/
    paragraf: ""
stav: rozpracovano
---

## Na co se dívat
- Část B1 listu vlastnictví: věcná břemena ve prospěch pozemku (např. právo cesty).
- Část C: zástavní práva, věcná břemena (vedení sítí, cesta pro souseda), předkupní práva,
  zákazy zcizení, exekuce.
- Poznámky a plomba: probíhající řízení o změně práv. S plombou kupovat jen s právníkem.
- Druh pozemku (orná půda, zahrada, trvalý travní porost = zemědělský půdní fond) a kód
  BPEJ, viz [proverka-rizik-pozemku](proverka-rizik-pozemku.md).
- Shodu hranic v mapě se skutečností. U nepřesné mapy může být třeba vytyčení.
- Přístupová cesta: čí je pozemek, přes který se na parcelu jezdí (viz
  [overeni-siti-a-pristupu](overeni-siti-a-pristupu.md)).
