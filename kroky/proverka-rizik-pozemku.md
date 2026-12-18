---
id: proverka-rizik-pozemku
nazev: Orientační prověrka rizik a omezení pozemku
faze: pozemek
popis: >
  Před koupí se z veřejných map a podkladů ověří omezení, která mohou stavbu zdražit nebo
  znemožnit: ochrana zemědělského půdního fondu (odvod za vynětí), záplavové území,
  ochranná pásma sítí a komunikací, poddolování a sesuvy, radonový index, ochrana přírody,
  les do 50 m, archeologie. Podrobné průzkumy (geologie, radon na pozemku, zaměření)
  následují až ve fázi přípravy.
vstupy:
  - Parcelní číslo, druh pozemku a BPEJ z katastru
  - Výsledek ověření územního plánu
vystupy:
  - Seznam omezení a rizik s odhadem dopadu na cenu stavby
  - Odhad odvodu za odnětí půdy ze ZPF (u orné půdy, TTP, zahrady)
  - Doporučení, které průzkumy objednat po koupi
zavisi_na:
  - vyhledani-pozemku
  - overeni-katastru
zdroje:
  - nazev: Zákon č. 334/1992 Sb., o ochraně zemědělského půdního fondu – souhlas s odnětím
    url: https://www.zakonyprolidi.cz/cs/1992-334
    paragraf: "§ 9"
  - nazev: Zákon č. 334/1992 Sb. – odvody za odnětí půdy
    url: https://www.zakonyprolidi.cz/cs/1992-334
    paragraf: "§ 11, § 11a, příloha"
  - nazev: VÚMOP – mapy BPEJ a eKatalog BPEJ
    url: https://mapy.vumop.cz/
    paragraf: ""
  - nazev: Povodňový informační systém / HEIS VÚV – záplavová území
    url: https://heis.vuv.cz/
    paragraf: ""
  - nazev: Česká geologická služba – mapové aplikace (poddolování, sesuvy, radonový index)
    url: https://mapy.geology.cz/
    paragraf: ""
  - nazev: Geoportál ČÚZK
    url: https://geoportal.gov.cz/
    paragraf: ""
  - nazev: Zákon č. 289/1995 Sb., lesní zákon – stavby do 50 m od okraje lesa
    url: https://e-sbirka.gov.cz/sb/1995/289
    paragraf: "§ 14 odst. 2"
stav: rozpracovano
---

## Prověrka po oblastech
- **ZPF:** Je-li pozemek orná půda, zahrada nebo TTP, je součástí ZPF a stavba vyžaduje
  souhlas s odnětím (§ 9 zákona 334/1992 Sb.). U RD se odnímá jen plocha stavby a
  zpevněných ploch, zbytek zůstává zahradou (§ 9 odst. 4). Odvod se počítá podle přílohy
  zákona z BPEJ a třídy ochrany a předepíše se až po zahájení stavby (§ 11). Odhad
  vám předběžně spočítá orgán ochrany ZPF na obci s rozšířenou působností. Samotný souhlas
  se vyřizuje ve fázi povolení, často v rámci jednotného environmentálního stanoviska.
- **Záplavové území, aktivní zóna:** stavba v aktivní zóně je prakticky vyloučena,
  mimo ni bývají podmínky vodoprávního úřadu.
- **Ochranná pásma:** vedení VN/VVN, plynovody, silnice, dráhy, vodní zdroje – omezují
  umístění domu.
- **Geologie:** poddolovaná území, sesuvy, radonový index z mapy (jen orientačně, měření
  na pozemku je povinné podkladem projektu).
- **Les do 50 m:** potřeba souhlasu orgánu státní správy lesů.
- **Ochrana přírody a památek:** CHKO, Natura 2000, památková zóna, území s archeologickými
  nálezy (stavebník pak oznamuje záměr archeologickému ústavu).

## Nejistoty
- Přesná podoba souhlasu s odnětím ze ZPF po novele 215/2026 Sb. a vztah k JES
  (zákon č. 148/2023 Sb.) – řeší fáze povolení.
- Sazby odvodů z přílohy zákona 334/1992 Sb. neuvedeny, ověřit.
