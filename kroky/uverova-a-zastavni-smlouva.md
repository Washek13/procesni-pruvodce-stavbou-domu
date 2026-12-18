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
      Znění zákona č. 257/2016 Sb. k 1. 1. 2027 v e-Sbírce se liší od současného; dotčený
      předpis a dopad na úvěry na bydlení se nepodařilo ověřit (viz Otevřená otázka).
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2016/257
stav: rozpracovano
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

## Otevřená otázka
- Interní podmínky čerpání (např. kdy banka uvolní peníze do úschovy) jsou věcí smlouvy
  s konkrétní bankou, nejsou z předpisu ověřitelné.
- Co mění znění zákona 257/2016 Sb. k 1. 1. 2027 (např. § 5, § 95 odst. 1 písm. i)).
