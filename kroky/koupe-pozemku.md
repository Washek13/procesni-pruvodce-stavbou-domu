---
id: koupe-pozemku
nazev: Vklad do katastru – nabytí vlastnictví pozemku
faze: pozemek
popis: >
  Závěrečný krok fáze pozemek. Katastrální úřad na návrh zapíše vlastnické právo kupujícího
  (a případně zástavní právo banky). Vlastnictví vzniká zápisem do katastru (vkladem) s účinky ke dni, kdy návrh došel
  katastrálnímu úřadu. Po zápisu se uvolní kupní cena z úschovy, pozemek se převezme a kupující podá
  přiznání k dani z nemovitých věcí. Tím začíná fáze přípravy.
vstupy:
  - Kupní smlouva s ověřenými podpisy
  - Návrh na vklad (formulář ČÚZK nebo elektronicky), případně i pro zástavní právo
  - Správní poplatek 2 000 Kč za návrh na vklad (položka 120 sazebníku zákona 634/2004 Sb.)
vystupy:
  - Pozemek zapsaný na kupujícího na listu vlastnictví
  - Vyrovnaná kupní cena z úschovy, předávací protokol
  - Podané přiznání k dani z nemovitých věcí
zavisi_na:
  - kupni-smlouva
zdroje:
  - nazev: "Zákon č. 256/2013 Sb., katastrální zákon – vkladové řízení (návrh, přílohy, přezkum, lhůta 20 dnů, vyrozumění)"
    url: https://e-sbirka.gov.cz/sb/2013/256
    paragraf: "§ 9–18, § 33 písm. a)"
  - nazev: "Zákon č. 89/2012 Sb. – nabytí vlastnického práva zápisem do veřejného seznamu"
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1105"
  - nazev: "Zákon č. 634/2004 Sb., o správních poplatcích – sazebník, položka 120 (vklad do katastru)"
    url: https://e-sbirka.gov.cz/sb/2004/634
    paragraf: "položka 120 písm. a)"
  - nazev: "Zákon č. 338/1992 Sb., o dani z nemovitých věcí – daňové přiznání po vkladu"
    url: https://e-sbirka.gov.cz/sb/1992/338
    paragraf: "§ 3 odst. 1, § 12c, § 13a odst. 1 a 11"
  - nazev: "Zákon č. 386/2020 Sb. – zrušení zákonného opatření Senátu č. 340/2013 Sb. o dani z nabytí nemovitých věcí"
    url: https://e-sbirka.gov.cz/sb/2020/386
    paragraf: "čl. I bod 1, čl. II"
doba:
  min: 20
  obvykle: 30
  max: 60
  zakonna_lhuta: Katastrální úřad vklad povolí nejdříve po uplynutí 20 dnů od odeslání informace o tom, že
    práva jsou dotčena změnou (§ 18 odst. 1 katastrálního zákona 256/2013 Sb.); pevnou lhůtu pro rozhodnutí
    zákon nestanoví. Právní účinky nastávají k okamžiku, kdy návrh došel katastrálnímu úřadu (§ 10)
  poznamka: Doba vkladového řízení v praxi 20–30 dnů, poté vyrovnání z úschovy, převzetí pozemku a přiznání
    k dani z nemovitých věcí (do 31. 1. následujícího roku).
  zdroj: https://e-sbirka.gov.cz/sb/2013/256
naklady:
  - polozka: Správní poplatek za návrh na vklad vlastnického práva do katastru
    typ: poplatek
    min: 2000
    max: 2000
    poznamka: 2 000 Kč za každý návrh (platí kupující, dohodou i prodávající); zástavní právo banky se
      hradí zvlášť (viz uverova-a-zastavni-smlouva).
    zdroj: https://www.cuzk.gov.cz/Katastr-nemovitosti/Poplatky/Sazby-spravnich-poplatku.aspx
  - polozka: Poplatek za vklad dalších práv (např. věcné břemeno cesty), jen pokud vznikají
    typ: poplatek
    min: 0
    max: 4000
    volitelne: true
    poznamka: Každé právo vkládané samostatným návrhem 2 000 Kč; odhad podle sazby.
    zdroj: https://aikatastr.cz/poradna/spravni-poplatky-katastr-nemovitosti-ceniky
stav: overeno
---

## Postup
1. Podat návrh na vklad příslušnému katastrálnímu pracovišti (osobně, poštou nebo elektronicky) na
   stanoveném formuláři s označením účastníků, nemovitostí a práv (§ 14 odst. 1 zákona 256/2013 Sb.).
   Přílohou je vkladová listina (kupní smlouva), případně plná moc s úředně ověřeným podpisem, a další
   listiny, které vyžaduje jiný předpis (§ 15). Bez vkladové listiny se k návrhu nepřihlíží (§ 15 odst. 2).
2. Zaplatit správní poplatek 2 000 Kč za návrh na vklad (položka 120 písm. a) sazebníku zákona 634/2004 Sb.).
   Návrh na vklad zástavního práva banky je samostatný návrh se
   samostatným poplatkem.
3. Katastr nejpozději následující pracovní den vyznačí plombu (§ 9 odst. 1) a informuje vlastníka
   a další oprávněné o dotčení právních poměrů (§ 16 odst. 1). Právní účinky vkladu nastanou k okamžiku,
   kdy návrh došel katastrálnímu úřadu (§ 10), vlastnictví vzniká zápisem (§ 1105 OZ).
4. Katastr přezkoumá vkladovou listinu (§ 17) a vklad povolí nejdříve po uplynutí 20 dnů od odeslání
   informace podle § 16 odst. 1 (§ 18 odst. 1) – nejde tedy o 20 dnů od podání, ale od odeslání informace
   o plombě. Povolení vkladu zpravidla nemá písemné vyhotovení a nabývá právní moci záznamem ve spisu
   (§ 18 odst. 2), provedení vkladu se oznámí vyrozuměním (§ 18 odst. 3). Zápis provede úřad bez
   zbytečného odkladu od povolení (§ 33 písm. a)). Proti povolení vkladu není opravný prostředek (§ 18
   odst. 4); proti zamítnutí lze podat žalobu do 30 dnů od doručení (§ 18 odst. 5).
5. Po zápisu úschovatel uvolní kupní cenu prodávajícímu, banka zapíše zástavu a převezme se pozemek
   (předávací protokol).
6. Daň z nemovitých věcí: přiznání se podává do 31. ledna zdaňovacího období (§ 13a odst. 1), tj.
   u vkladu s právními účinky v roce X do 31. 1. roku X+1 (poplatníkem je vlastník, § 3 odst. 1; zdaňovacím
   obdobím je kalendářní rok a změny během roku se nezohledňují, § 12c; novému vlastníkovi tedy daň vzniká
   od následujícího zdaňovacího období). Nebylo-li do 31. 12.
   roku podání návrhu o vkladu rozhodnuto, podává se přiznání nejpozději do konce třetího měsíce po
   měsíci, v němž byl vklad zapsán (§ 13a odst. 11 věta první). Povinnost nevzniká, podal-li přiznání
   společný zástupce.
7. Daň z nabytí nemovitých věcí se neplatí: zákonné opatření Senátu 340/2013 Sb. bylo zrušeno zákonem
   386/2020 Sb. (čl. I bod 1; zákon nabyl účinnosti dnem následujícím po vyhlášení). Daň zanikla i
   u dříve vzniklých povinností, jejichž lhůta pro přiznání uplynula od 31. 3. 2020 (čl. II bod 2).
8. Navazuje fáze přípravy (zaměření, průzkumy, projekt).

## Otevřené otázky
- Zákon 256/2013 Sb. nestanoví pevnou lhůtu pro samotné rozhodnutí o vkladu (§ 33 písm. a) řeší až
  provedení zápisu po povolení); udávaných „cca 30 dnů“ je praxe ČÚZK a lze ji ověřit jen na webu úřadu.
- Zda se poplatek 2 000 Kč platí kolekem, převodem, nebo elektronicky a jak se hradí u elektronického
  podání, je věcí postupu ČÚZK (tady neověřováno).
