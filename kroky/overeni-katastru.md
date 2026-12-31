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
  - nazev: "ČÚZK – Nahlížení do katastru nemovitostí (nástroj)"
    url: https://nahlizenidokn.cuzk.gov.cz/
    paragraf: ""
  - nazev: "Zákon č. 256/2013 Sb., katastrální zákon – právo nahlížet, plomba, poznámky, poznámka spornosti"
    url: https://e-sbirka.gov.cz/sb/2013/256
    paragraf: "§ 9, § 10, § 22–24, § 33 písm. c), § 49, § 52 odst. 1"
  - nazev: "Vyhláška č. 357/2013 Sb., o katastru nemovitostí – členění listu vlastnictví (části A, B, B1, C, D, E, F)"
    url: https://e-sbirka.gov.cz/sb/2013/357
    paragraf: "§ 23 odst. 2"
  - nazev: "Zákon č. 89/2012 Sb., občanský zákoník – právní vady"
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1920, § 1917, § 1921"
  - nazev: "Zákon č. 89/2012 Sb. – vytýkání vad u koupě"
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 2112, § 2129 odst. 2"
  - nazev: "Zákon č. 634/2004 Sb., o správních poplatcích – výpis z katastru"
    url: https://e-sbirka.gov.cz/sb/2004/634
    paragraf: "příloha, položka 119 písm. a)"
  - nazev: "Insolvenční rejstřík (nástroj)"
    url: https://isir.justice.cz/
    paragraf: ""
  - nazev: "Centrální evidence exekucí (nástroj)"
    url: https://www.ceecr.cz/
    paragraf: ""
doba:
  min: 1
  obvykle: 3
  max: 14
  poznamka: Online nahlédnutí do katastru je okamžité; prověření exekucí a insolvencí a případná konzultace
    s právníkem zabere dny. Při komplikovaných zatíženích (plomba, věcná břemena) déle.
  zdroj: https://nahlizenidokn.cuzk.gov.cz/
naklady:
  - polozka: Výpis z listu vlastnictví přes dálkový přístup (za každý LV)
    typ: poplatek
    min: 0
    max: 300
    poznamka: Nahlížení je zdarma; výpis vydaný katastrálním úřadem stojí 100 Kč za každých i započatých
      20 měrných jednotek (položka 119 písm. a) sazebníku zákona 634/2004 Sb.). Ceny přes dálkový přístup
      a na Czech POINT (cca 100 Kč za první stranu a 50 Kč za další) se ve zdrojích rozcházejí, ověřte je
      v ceníku.
    zdroj: https://www.cuzk.gov.cz/Aplikace-DP-do-KN/Aplikace-DP-do-KN/Uctovani-vystupu-z-KN-poskytovanych-DP-A-WSDP.aspx
  - polozka: Právní prověrka listu vlastnictví advokátem (samostatně mimo balíček kupní smlouvy)
    typ: sluzba
    min: 0
    max: 5000
    volitelne: true
    poznamka: Obvykle je prověrka součástí balíčku s kupní smlouvou (viz kupni-smlouva); samostatná konzultace
      dle hodinové sazby advokáta. Odhad.
    zdroj: https://www.aksmarda.cz/rady-a-tipy/kolik-stoji-prevod-nemovitosti/
stav: overeno
---

## Na co se dívat
- Nahlížet do katastru může každý (§ 52 odst. 1 zákona 256/2013 Sb.); výpis z LV lze získat dálkově.
  Správní poplatek za vydání výpisu z katastru je položka 119 sazebníku (zákon 634/2004 Sb.), viz
  [koupe-pozemku](koupe-pozemku.md) pro poplatek za vklad.
- Členění listu vlastnictví (§ 23 odst. 2 vyhlášky 357/2013 Sb., části A, B, B1, C, D, E a F): část A vlastník, část B nemovitosti
  (a plomby vyznačené „P“ před označením nemovitosti), část B1 práva ve prospěch nemovitosti (např. právo
  cesty), část C věcná práva k věci cizí, která nemovitost zatěžují (zástavní právo, věcné břemeno,
  předkupní právo) včetně poznámek a upozornění, které se k nim přímo vážou, část D omezení převodu,
  ostatní poznámky (např. o exekučním příkazu k prodeji nemovitosti, o zákazu nakládání), plomby
  a upozornění, část E listiny, na jejichž základě vlastník nabyl, část F údaje pro daňové účely
  k pozemkům. Exekuce a návrhy na výkon rozhodnutí proto hledejte zejména v části D (poznámky podle
  § 23 zákona 256/2013 Sb.).
- Plomba: dojde-li katastru návrh na zápis práva, vyznačí u dotčených nemovitostí nejpozději následující
  pracovní den, že práva jsou dotčena změnou (§ 9 odst. 1). Každý má právo nahlédnout do přehledu
  doručených návrhů. Pořadí zápisů se řídí okamžikem doručení návrhu a právní účinky zápisu nastávají
  k tomuto okamžiku (§ 9 odst. 2, § 10). S plombou kupovat jen s právníkem: dřívější návrh může
  změnit vlastníka nebo zatížit pozemek.
- Poznámka spornosti zápisu (§ 24): zapíše se, když někdo u soudu tvrdí, že zápis v katastru neodpovídá
  skutečnému právnímu stavu. Je to vážné varování před koupí.
- Právní vada: pozemek má právní vadu, pokud k němu uplatňuje právo třetí osoba (§ 1920 odst. 1 OZ).
  Vada zjistitelná z veřejného seznamu jde k tíži nabyvatele (§ 1917 OZ), proto je důležité LV skutečně
  číst a zatížení vypořádat ve smlouvě (výmaz zástavy z kupní ceny, souhlas oprávněného). Práva z vadného
  plnění je třeba vytknout bez zbytečného odkladu, nejpozději do 6 měsíců od převzetí (§ 1921 odst. 1 OZ).
- Druh pozemku (orná půda, zahrada, trvalý travní porost = zemědělský půdní fond) a kód BPEJ, viz
  [proverka-rizik-pozemku](proverka-rizik-pozemku.md).
- Insolvenční rejstřík a Centrální evidence exekucí: ověřte prodávajícího mimo katastr (nezapsaná
  exekuce nebo insolvence se v LV nemusí objevit okamžitě). Jde o pomocné nástroje, ne o zdroj práva.
- Shodu hranic v mapě se skutečností. U nepřesné mapy může být třeba vytyčení hranic pozemků
  (zeměměřická činnost, § 49 zákona 256/2013 Sb.).
- Přístupová cesta: čí je pozemek, přes který se na parcelu jezdí (viz
  [overeni-siti-a-pristupu](overeni-siti-a-pristupu.md)).

## Otevřené otázky
- Lhůty pro zápis exekučních poznámek a insolvenčních vyznačení v praxi (zpoždění mezi rozhodnutím
  a zápisem) nejsou v zákoně ověřeny; proto před podpisem i před vkladem zkontrolujte LV znovu.
  (Zákon jen ukládá katastrálnímu úřadu zapsat poznámku do 30 dnů od doručení listiny, § 33 písm. c)
  zákona 256/2013 Sb.)
- Lhůta 6 měsíců pro vytknutí vady (§ 1921 odst. 1 OZ) je obecné pravidlo; u kupní smlouvy platí
  zvláštní úprava vytýkání vad (§ 2112 OZ: bez zbytečného odkladu, u skryté vady nejpozději do dvou let
  po odevzdání; u stavby § 2129 odst. 2 pět let). Která lhůta se uplatní na právní vadu koupeného
  pozemku, z textu zákona jednoznačně neplyne; ověřit u advokáta, ve smlouvě raději sjednat výslovně.
