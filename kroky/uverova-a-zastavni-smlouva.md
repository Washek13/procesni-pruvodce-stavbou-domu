---
id: uverova-a-zastavni-smlouva
nazev: Úvěrová a zástavní smlouva (při financování úvěrem)
faze: pozemek
volitelne: true
popis: >
  Pokud se koupě financuje hypotékou, banka nechá pozemek ocenit, schválí úvěr a uzavře
  s kupujícím úvěrovou smlouvu a zástavní smlouvu k pozemku. Podmínkou čerpání bývá
  podepsaná kupní smlouva, podaný návrh na vklad vlastnického a zástavního práva a úhrada
  vlastních zdrojů. Při koupi z vlastních zdrojů krok odpadá.
vstupy:
  - Předběžný příslib úvěru
  - Návrh kupní smlouvy, výpis z listu vlastnictví
  - Odhad (ocenění) pozemku objednaný přes banku
  - Předsmluvní informace banky a návrh smluvních podmínek úvěru
vystupy:
  - Úvěrová smlouva na koupi pozemku
  - Zástavní smlouva k pozemku a návrh na vklad zástavního práva
  - Podmínky čerpání úvěru (kam a kdy banka pošle peníze, např. do úschovy)
zavisi_na:
  - financovani-koupe
  - overeni-katastru
zdroje:
  - nazev: Zákon č. 257/2016 Sb., o spotřebitelském úvěru
    url: https://e-sbirka.gov.cz/sb/2016/257
    paragraf: "§ 2 odst. 2, § 94–100, § 111, § 113, § 117–117a"
  - nazev: Zákon č. 89/2012 Sb. – zástavní právo (zřízení smlouvou, vznik zápisem do katastru)
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1309, § 1312, § 1316, § 1105"
  - nazev: Zákon č. 89/2012 Sb. – budoucí zástavní právo (věc, ke které zástavce vlastnictví teprve nabude)
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1310 odst. 2, § 1341"
  - nazev: Zákon č. 256/2013 Sb., o katastru nemovitostí – vklad zástavního práva
    url: https://e-sbirka.gov.cz/sb/2013/256
    paragraf: "§ 11, § 12, § 18"
  - nazev: Zákon č. 634/2004 Sb., o správních poplatcích – poplatek za návrh na vklad
    url: https://e-sbirka.gov.cz/sb/2004/634
    paragraf: "příloha, položka 120"
planovane_zmeny:
  - popis: >
      Zákon č. 159/2026 Sb. doplňuje do § 94 zákona 257/2016 Sb. odst. 6 (na předsmluvní informace
      se nepoužijí § 1843–1845 občanského zákoníku o finančních službách na dálku). Pro hypotéku
      věcně bez dopadu.
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/159
  - popis: >
      Zákon č. 217/2026 Sb. mění zákon 257/2016 Sb. U úvěru na bydlení mimo jiné: § 111 nově výslovně
      vylučuje odstoupení podle občanského zákoníku u smluv uzavřených na dálku či mimo obchodní
      prostory; nová práva při automatizovaném posouzení úvěruschopnosti (§ 86 odst. 5–6); pokud banka
      nesdělí novou sazbu 3 měsíce před koncem fixace, platí do účinnosti změny repo sazba ČNB
      (§ 102 odst. 3) a lze bez náhrady předčasně splatit (§ 117 odst. 3 písm. d) bod 2). Smlouvy
      uzavřené před 1. 2. 2027 se řídí dosavadním zněním, § 102 odst. 3 se použije i na ně (čl. II).
    ucinnost: "2027-02-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/217
doba:
  min: 14
  obvykle: 30
  max: 60
  volitelne: true
  poznamka: Ocenění pozemku bankou (dny), schválení úvěru a podpis smluv. Závisí na bance a úplnosti dokladů.
    Krok odpadá při koupi z vlastních zdrojů.
  zdroj: https://e-sbirka.gov.cz/sb/2016/257
naklady:
  - polozka: Odhad (ocenění) pozemku pro banku
    typ: sluzba
    min: 0
    max: 6900
    poznamka: Odhad pro hypotéku zhruba 3 500–6 900 Kč, u některých bank zdarma nebo ve slevě (podle zdrojů
      ve vyhledávání 2026). Pro stavební pozemek spíše dolní polovina.
    zdroj: https://www.hyponamiru.cz/odhad-nemovitosti-pod-drobnohledem/
  - polozka: Poplatek za zpracování úvěru
    typ: sluzba
    min: 0
    max: 5000
    poznamka: U většiny velkých bank zdarma, někde do 0,5 % z úvěru (u úvěru 3 mil. Kč až 15 000 Kč).
      Závisí na bance.
    zdroj: https://hypoteky.com/blog/poplatky-za-hypoteku/
  - polozka: Správní poplatek za vklad zástavního práva do katastru
    typ: poplatek
    min: 2000
    max: 2000
    poznamka: Sazba 2 000 Kč za návrh na vklad (zadání); platí kupující, případně banka v rámci poplatků.
    zdroj: https://www.cuzk.gov.cz/Katastr-nemovitosti/Poplatky/Sazby-spravnich-poplatku.aspx
stav: overeno
---

## Postup a lhůty
- Poskytovatel předá předsmluvní informace s dostatečným předstihem před uzavřením smlouvy
  a po posouzení úvěruschopnosti (§ 94, § 100 odst. 1 zák. 257/2016 Sb.).
- Doba na rozmyšlenou: navržené smluvní podmínky úvěru na bydlení nesmí banka 14 dní změnit
  ani odvolat; do 14 dnů je může spotřebitel přijmout (§ 111). Lhůta není 7 dnů.
- Právo odstoupit do 14 dnů bez udání důvodu (§ 118) se týká jen úvěrů jiných než na bydlení;
  u hypotéky se nepoužije. Smlouvu lze předčasně splatit (§ 117), viz krok
  [financovani-koupe](financovani-koupe.md).
- Zástavní právo se zřizuje zástavní smlouvou (§ 1312 OZ), u nemovitosti zapsané v katastru
  vzniká až zápisem do katastru (§ 1316 OZ). Vklad provádí katastrální úřad po podání návrhu
  na vklad (§ 11 odst. 1 písm. d) zák. 256/2013 Sb.). Poplatek za návrh na vklad je
  2 000 Kč (položka 120 písm. a) sazebníku zák. 634/2004 Sb.).
- Katastrální úřad vklad povolí nejdříve po uplynutí 20 dnů od odeslání informace o zahájení
  řízení (§ 18 odst. 1 zák. 256/2013 Sb.). Počítejte s tím při plánování čerpání úvěru.
- Při koupi pozemku, který kupující teprve nabývá, lze zřídit budoucí zástavní právo,
  které vznikne nabytím vlastnictví (§ 1341 OZ); banky tak často řeší zástavu zapsanou
  současně s vlastnickým právem kupujícího. Konkrétní postup určuje banka.
- Zajištění úvěru nemovitostí může mít jen formu zástavního práva (§ 113 odst. 2 zák. 257/2016 Sb.).
- Pokud má být úvěr i na stavbu, řešte rovnou jednu smlouvu s čerpáním na pozemek a pak
  na stavbu podle rozpočtu a povolení.
- Lhůty bank na čerpání bývají navázané na podání návrhu na vklad. Sladit s kupní smlouvou
  a úschovou (krok [kupni-smlouva](kupni-smlouva.md)).

## Změny od roku 2027
- Od 1. 1. 2027 jen technická změna § 94 (zákon č. 159/2026 Sb.).
- Od 1. 2. 2027 novela zákonem č. 217/2026 Sb. (viz plánované změny). Doba na rozmyšlenou 14 dní
  (§ 111), forma zajištění jen zástavním právem (§ 113 odst. 2) a nemožnost odstoupit podle § 118
  u úvěru na bydlení zůstávají beze změny. Smlouva uzavřená do 31. 1. 2027 se řídí dosavadním
  zněním (čl. II bod 1 zák. 217/2026 Sb.).

## Otevřená otázka
- Interní podmínky čerpání (např. kdy banka uvolní peníze do úschovy) jsou věcí smlouvy
  s konkrétní bankou, nejsou z předpisu ověřitelné.
