---
id: navrh-vsakovani
nazev: Návrh vsaku a nádrže na dešťovou vodu (volitelné)
faze: priprava
popis: >
  Projektant podle posudku a plochy střech navrhne nádrž, vsak nebo jejich kombinaci a určí, kam poteče voda,
  která se nevejde. Vsak dešťové vody u domu nepotřebuje povolení k nakládání s vodami. Návrh je součástí
  dokumentace domu a bez vyřešené dešťové vody úřad dům nepovolí.
vstupy:
  - "Posudek vsakovacích poměrů (pruzkum-vsakovani)"
  - "Architektonická studie (plochy střech a zpevněných ploch)"
vystupy:
  - "Návrh hospodaření se srážkovou vodou (typ, objem a poloha nádrže a vsaku, výpočet, bezpečnostní přeliv)"
zavisi_na:
  - pruzkum-vsakovani
zdroje:
  - nazev: Zákon č. 254/2001 Sb., vodní zákon – pořadí řešení srážkové vody, podmínka povolení i užívání stavby
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 5 odst. 3"
  - nazev: Zákon č. 254/2001 Sb. ve znění od 1. 12. 2026 – vsakování a akumulace srážkové vody bez povolení k nakládání s vodami
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 8 odst. 3 písm. i) a j), odst. 5"
  - nazev: Zákon č. 254/2001 Sb. – co je a co není vodní dílo, kdo rozhoduje v pochybnostech
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 55 odst. 1 písm. a) a l), odst. 3 a 4"
  - nazev: Zákon č. 254/2001 Sb. ve znění od 1. 1. 2027 – vyjádření vodoprávního úřadu k záměru
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 104 odst. 4"
  - nazev: Zákon č. 283/2021 Sb., stavební zákon – hospodaření se srážkovými vodami na stavebním pozemku
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 140 odst. 3 písm. c)"
  - nazev: Vyhláška č. 131/2024 Sb. – srážková voda v dokumentaci pro povolení (používá se nejdéle do 31. 12. 2027)
    url: https://e-sbirka.gov.cz/sb/2024/131
    paragraf: "příloha č. 1, B.8 Celkové vodohospodářské řešení"
  - nazev: Zákon č. 215/2026 Sb. – přechodné použití zrušených vyhlášek
    url: https://e-sbirka.gov.cz/sb/2026/215
    paragraf: "čl. II bod 53"
  - nazev: Zákon č. 274/2001 Sb., o vodovodech a kanalizacích – bydlení neplatí za odvádění srážkové vody
    url: https://e-sbirka.gov.cz/sb/2001/274
    paragraf: "§ 20 odst. 6"
  - nazev: Zákon č. 89/2012 Sb., občanský zákoník – voda stékající ze stavby na sousední pozemek
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1019 odst. 1"
  - nazev: TNV 75 9011 Hospodaření se srážkovými vodami (MZe, březen 2013) – volba řešení, přípustnost, návrh
    url: https://mze.gov.cz/public/portal/-q363041---QOCSTmOG/tnv-75-9011-hospodareni-se-srazkovymi
    paragraf: "čl. 5.1, 6.2, 6.3, příloha B"
  - nazev: MMR – Vsakování srážkových vod, metodická pomůcka (srpen 2019)
    url: https://miseklima.msk.cz/wp-content/uploads/2024/01/VSAKOVANI-SRAZKOVYCH-VOD.pdf
    paragraf: "kap. 5.2 (tab. 1) a 6"
  - nazev: destovka-na-klic.cz – orientační velikost a odstupy vsaku (komerční web)
    url: https://destovka-na-klic.cz/blog/vsakovani-destove-vody-krok-za-krokem/
    paragraf: ""
planovane_zmeny:
  - popis: "V pochybnostech, zda je vsak nebo nádrž vodním dílem, rozhoduje do 31. 12. 2026 vodoprávní úřad, od 1. 1. 2027 stavební úřad (§ 55 odst. 4 vodního zákona). Vodoprávní úřad místo závazného stanoviska vydává k záměru vyjádření (§ 104 odst. 4)."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Stavební pozemek musí mít od 1. 1. 2027 vyřešené i základní ekosystémové funkce prostřednictvím ploch nebo prvků zelené infrastruktury (nové písm. d) v § 140 odst. 3 stavebního zákona)."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2021/283
doba:
  min: 7
  obvykle: 14
  max: 30
  volitelne: true
  poznamka: Odhad; návrh vzniká souběžně s dokumentací pro povolení stavby.
naklady:
  - polozka: Návrh vsaku a nádrže s výpočtem
    typ: sluzba
    min: 0
    max: 10000
    volitelne: true
    poznamka: Odhad. Často je v ceně dokumentace domu; samotný návrh nádrže k posudku stojí 3 000 Kč (mariankova.cz, 25. 12. 2026).
    zdroj: https://www.mariankova.cz/hydrogeologicke-posudky/
stav: overeno
---

## V jakém pořadí se rozhoduje
1. **Zachytit a využít** (nádrž na zálivku, splachování), případně **vsáknout** nebo nechat odpařit.
2. **Odvést do potoka** nebo jiné povrchové vody dešťovou kanalizací, když vsak ani využití nejsou možné.
3. **Řízeně vypouštět do jednotné kanalizace**, když nejde ani to.

Pořadí vychází z § 5 odst. 3 vodního zákona a § 140 odst. 3 písm. c) stavebního zákona. Způsoby se dají kombinovat, typicky
nádrž s přepadem do vsaku.

## Porovnání

| | Povrchový vsak (průleh v trávníku) | Podzemní vsak (bloky, šachta) | Nádrž na využití vody |
|---|---|---|---|
| Kdy se hodí | dost místa, rovný terén | málo místa na povrchu, čistá voda ze střechy | chcete vodu na zahradu nebo splachování |
| Výhoda | půda vodu čistí, snadná údržba | nezabírá zahradu | šetří pitnou vodu |
| Pozor na | svah nad 5 % | zanášení, nutný filtr | plná nádrž další déšť nezadrží, potřebuje přepad |

Norma TNV 75 9011 dává přednost povrchovému vsaku (čl. 6.3.1.1). Podzemní vsak bez zatravněné vrstvy má být výjimka, jen pro nejméně
znečištěnou vodu, s předčištěním a raději jako rýha nebo bloky než šachta (čl. 5.1.3.4).

## Co musí návrh obsahovat
- **Výpočet objemu** z plochy střech, návrhového deště a koeficientu vsaku. Dělá ho projektant podle ČSN 75 9010.
  Pro první představu: jedna stavební firma počítá 1 m³ vsaku na 30–50 m² střechy podle podloží.
- **Prázdnění do 72 hodin** (pomůcka MMR), aby se vsak stihl uvolnit pro další déšť.
- **Dno nejméně 1 m nad nejvyšší hladinou podzemní vody** (TNV 75 9011, čl. 5.1.1.2).
- **Bezpečnostní přeliv:** kam voda poteče, když se vsak naplní. Nesmí zaplavit souseda.
- **Odstup od domu, sousedních staveb a studní.** Obecné číslo předpisy ani volně dostupné metodiky neuvádějí, plyne z posudku a hloubky
  základů. Jedna stavební firma uvádí obvykle nejméně 2 m od nepodsklepeného domu, od podsklepeného víc.
- **Čištění před vsakem:** u běžné střechy (do 200 m² přepočtené plochy) a příjezdu k rodinnému domu stačí zachytit listí, písek
  a kal. Větší střechy, parkoviště a silnice potřebují předčištění, například trávník s humusem (pomůcka MMR, tab. 1).

## Potřebujete k tomu povolení?
- **Povolení k nakládání s vodami ne.** Od 1. 12. 2026 to zákon říká výslovně pro vsakování i pro nádrž (§ 8 odst. 3 písm. i) a j)
  vodního zákona).
- **Povolení stavby:** vsak a nádrž zahrňte do dokumentace domu, povolí se s ním. V dokumentaci patří do části B.8 (celkové vodohospodářské
  řešení).
- **Vodní dílo:** běžný vsak u domu jím podle našeho výkladu není. Neslouží k nakládání, které se povoluje (§ 55 odst. 1 písm. l)),
  a jednoduchá zařízení k zachycení vody zákon z vodních děl vyjímá (§ 55 odst. 3). Je to důležité, protože vodní dílo nesmíte od
  1. 1. 2027 stavět svépomocí. V pochybnostech rozhodne od 1. 1. 2027 stavební úřad (§ 55 odst. 4).
- **Vsak za čistírnou odpadních vod je něco jiného.** Povolení potřebuje, viz [povoleni-domovni-cov](povoleni-domovni-cov.md).
  Dešťovou a vyčištěnou odpadní vodu nesvádějte do jednoho vsaku.

## Na co si dát pozor
- **Soused** může žádat, abyste stavbu upravili tak, aby z ní na jeho pozemek nestékala voda (§ 1019 odst. 1 občanského zákoníku).
- **Územní plán** může předepsat podíl pozemku, který musí zůstat schopný vsakovat. Ověřte ho v kroku
  [overeni-uzemniho-planu](overeni-uzemniho-planu.md).
- **Poplatek za dešťovou vodu v kanalizaci** domácnosti neplatí (§ 20 odst. 6 zák. č. 274/2001 Sb.). Vsak tedy na stočném neušetří.

## Kam pokračovat
[dokumentace-pro-povoleni-stavby](dokumentace-pro-povoleni-stavby.md) a po povolení [provedeni-vsakovani](provedeni-vsakovani.md).

## Otevřené otázky
- Výklad ministerstva, zda je vsak nebo větší podzemní nádrž u domu vodním dílem, jsme nenašli. Zákon mezi vodní díla řadí
  i „vodní nádrže“ (§ 55 odst. 1 písm. a)). Velikost, od které už nejde o „jednoduché zařízení“, neuvádí. U velké nádrže se zeptejte
  předem.
- Text ČSN 75 9010 je placený. Údaj o 1 m přebíráme z TNV 75 9011 a pomůcky MMR, 72 hodin jen
  z pomůcky MMR (odkazuje na normy).
