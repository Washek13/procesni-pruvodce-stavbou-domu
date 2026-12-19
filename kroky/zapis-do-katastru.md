---
id: zapis-do-katastru
nazev: Zápis budovy do katastru a navazující povinnosti
faze: dokonceni
popis: >
  Po kolaudaci vlastník ohlásí katastrálnímu úřadu novou budovu (zápis „jiných údajů“ podle § 28–32 katastrálního
  zákona, nikoli vklad ani záznam). K ohlášení přiloží doklad o způsobu užívání budovy (kolaudační rozhodnutí)
  a potvrzený geometrický plán (§ 30 odst. 1). Zápis se ohlašuje do 30 dnů od vzniku změny a katastr ho provede
  do 30 dnů od doručení. Správní poplatek se za tento zápis podle sazebníku neplatí (vklad 2 000 Kč se netýká).
  Dále následuje přiznání k dani z nemovitých věcí do 31. 1. a ohlášení pobytu.
vstupy:
  - Kolaudační rozhodnutí (vykonatelné) – doklad o způsobu užívání budovy
  - Geometrický plán potvrzený katastrálním úřadem (číslo GP)
  - Číslo popisné / evidenční přidělené obcí
  - Prohlášení vlastníka o dokončení stavby (formulář ČÚZK), pokud ho katastr požaduje
vystupy:
  - Budova zapsána v katastru nemovitostí (údaje o budově na parcele; obvod v katastrální mapě)
  - Podané daňové přiznání k dani z nemovitých věcí
  - Přehlášený trvalý pobyt (je-li záměr)
zavisi_na:
  - kolaudacni-rozhodnuti
zdroje:
  - nazev: Zákon č. 256/2013 Sb., katastrální zákon – způsoby zápisu
    url: https://e-sbirka.gov.cz/sb/2013/256
    paragraf: "§ 6, § 11, § 19 (záznam)"
  - nazev: Zákon č. 256/2013 Sb. – zápis údajů o nové budově, jiných údajů a lhůty
    url: https://e-sbirka.gov.cz/sb/2013/256
    paragraf: "§ 3 odst. 1, § 30, § 31, § 33 písm. d), § 37 odst. 1 písm. d), e), § 39"
  - nazev: Vyhláška č. 357/2013 Sb., katastrální vyhláška
    url: https://e-sbirka.gov.cz/sb/2013/357
    paragraf: "§ 10 odst. 1 písm. h), § 11, § 30 odst. 2–4, § 79 odst. 1 písm. d), § 85"
  - nazev: Zákon č. 634/2004 Sb., o správních poplatcích – sazebník, položky 119 a 120
    url: https://e-sbirka.gov.cz/sb/2004/634
    paragraf: "příloha, položka 2 písm. c), položka 119 písm. d), položka 120 písm. a)"
  - nazev: Zákon č. 338/1992 Sb., o dani z nemovitých věcí
    url: https://e-sbirka.gov.cz/sb/1992/338
    paragraf: "§ 7 odst. 1, § 10 odst. 1, § 12c, § 13a odst. 1, 10, § 13b odst. 1"
  - nazev: ČÚZK – formuláře, Zápis (změna) jiných údajů, změna údajů u budovy
    url: https://cuzk.gov.cz/Je-dobre-vedet/Formulare-v-resortu-zememerictvi-a-KN/Zapis-(zmena)-jinych-udaju/Zmena-udaju-u-budovy.aspx
    paragraf: "Prohlášení vlastníka, že nová stavba byla dokončena (č. 6.146-2021)"
  - nazev: "Zákon č. 133/2000 Sb., o evidenci obyvatel – místo trvalého pobytu, ohlášení změny"
    url: https://e-sbirka.gov.cz/sb/2000/133
    paragraf: "§ 10 odst. 1, 5 a 6"
  - nazev: "Zákon č. 500/2004 Sb., správní řád – forma podání"
    url: https://e-sbirka.gov.cz/sb/2004/500
    paragraf: "§ 37 odst. 4"
planovane_zmeny:
  - popis: Novela 215/2026 Sb. nemění katastrální zákon ani katastrální vyhlášku (v textu novely není žádná změna zákona 256/2013 Sb.). Mění daň z nemovitých věcí – nový § 19c zákona 338/1992 Sb. (čl. XVIII) o zastavěné ploše podle stavebního zákona; pro stavby dokončené po účinnosti novely se zastavěná plocha posuzuje podle nového SZ.
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: Od 1. 1. 2028 zanikají obecní a krajské stavební úřady, působnost přebírají úřady rozvoje území krajů a jejich územní pracoviště (čl. II body 9, 10 přechodných ustanovení) – mění se vydavatel kolaudačního rozhodnutí, ne postup u katastru.
    ucinnost: "2028-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 10
  obvykle: 30
  max: 60
  poznamka: Katastrální úřad provádí zápis/záznam obvykle do 30 dnů; v textu zákona jsem lhůtu neověřil.
  zdroj: https://e-sbirka.gov.cz/sb/2013/256
naklady:
  - polozka: Poplatek za zápis budovy do katastru (záznam)
    typ: poplatek
    min: 0
    max: 2000
    poznamka: Zápis budovy podle kolaudace je záznam, vklad (2 000 Kč) se týká převodů práv; přesný poplatek
      jsem neověřil.
    zdroj: https://www.zakonyprolidi.cz/cs/2004-634
stav: overeno
---

## Jaký druh zápisu to je (ověřeno v textu zákona 256/2013 Sb.)
- Katastrální zákon rozlišuje **vklad** (věcná práva, nájem – § 6, § 11), **záznam** (práva odvozená od vlastnického práva a organizace státu – § 19 vypočítává jen správu majetku státu a samosprávy, budovy v něm nejsou) a **poznámku**. **Zápis nové budovy je zápis „jiných údajů“** (§ 28–32): „K zápisu údajů o nové budově musí být předložen doklad o způsobu užívání budovy a geometrický plán“ (§ 30 odst. 1).
- Stavba na vlastním pozemku je zpravidla součástí pozemku (občanský zákoník); katastr ji pak eviduje jako údaj o budově při parcele (vyhl. 357/2013 § 10 odst. 1 písm. h)) s typem stavby, způsobem využití, popisným číslem a souřadnicemi definičního bodu (§ 11 odst. 1 písm. d)–g), m)); obvod se vyznačí v katastrální mapě podle GP (§ 79 odst. 1 písm. d)). **Vlastnické právo k domu se nezapisuje zvlášť – nepodává se návrh na vklad.** Není-li nová budova součástí pozemku ani práva stavby, zapíše se jako vlastník ten, kdo prokáže právo zřídit na pozemku budovu (§ 30 odst. 2) – případ stavby na cizím pozemku řešit s katastrálním úřadem.

## Kdo, jak, do kdy
- **Ohlášení vlastníka** s přílohou rozhodnutí vydaného orgánem veřejné moci (§ 31 písm. a)). Vlastník je povinen ohlásit změnu údajů katastru týkající se jeho nemovitostí **do 30 dnů ode dne vzniku změny** a doložit listinou (§ 37 odst. 1 písm. d)) – změna fyzického stavu se zapisuje až po jejím uskutečnění (vyhl. § 30 odst. 4). Dokončení lze doložit kolaudačním rozhodnutím, jinak čestným prohlášením s úředně ověřeným podpisem (vyhl. § 30 odst. 4).
- **Stavební úřad katastru nic automaticky neposílá**: orgán veřejné moci zasílá katastru rozhodnutí do 30 dnů jen tam, kde to jiný předpis stanoví (§ 31 písm. b), § 39 písm. a)); v textu stavebního zákona taková povinnost pro kolaudační rozhodnutí není (jediná vazba na katastr je § 230 odst. 8 SZ – věcné břemeno na základě osvědčení). Návrh na zápis budovy tedy podává vlastník. (Jiné údaje, např. číslo popisné, může katastr přebírat z jiných registrů veřejné správy, typicky z RÚIAN, kam ho zapisuje obec – § 32 odst. 1 zákona 256/2013. Ohlášení vlastníka to ale nenahrazuje.)
- **Lhůta katastru:** zápis jiného údaje do 30 dnů od doručení listiny způsobilé k zápisu (§ 33 písm. d)). Při vadách vyzve vlastníka k doplnění (§ 37 odst. 1 písm. c), f), min. 30 dnů).
- **Příloha o potvrzení příslušného orgánu:** je-li zápis bez rozhodnutí orgánu, katastr může žádat potvrzení správního orgánu, že údaje odpovídají skutečnosti (§ 37 odst. 1 písm. e), § 39 písm. c)).
- **Formulář:** ČÚZK nabízí pro novou stavbu „Prohlášení vlastníka, že nová stavba byla dokončena“ (č. 6.146-2021 s přílohami, pokyny k vyplnění) na stránce Zápis (změna) jiných údajů → změna údajů u budovy. Ověřeno na webu ČÚZK 18. 12. 2026: formulář „Prohlášení vlastníka, že nová stavba / změna stavby byla dokončena“, č. 6.146-2021, aktualizace 12. 7. 2024 (PDF i DOCX, s rozšířením pro seznam vlastníků a budov a pokyny k vyplnění). Zákon formulář nepředepisuje. Ohlášení se podává katastrálnímu úřadu (pracovišti) podle katastrálního území jako podání podle správního řádu: v listinné podobě, datovou schránkou nebo elektronicky s uznávaným podpisem (§ 37 odst. 4 správního řádu). Čestné prohlášení bez kolaudačního rozhodnutí potřebuje úředně ověřený podpis (vyhl. § 30 odst. 4).

## Poplatek
- **2 000 Kč za návrh na vklad (položka 120 písm. a) sazebníku zákona 634/2004 Sb.) se na zápis nové budovy nevztahuje** – nejde o vklad. V příloze zákona 634/2004 Sb. (text k 1. 1. 2027) jsou v části o katastru jen položky 119 (výpisy, kopie map, potvrzení GP – **100 Kč** za každých 20 parcel, písm. d)) a 120 (vklad 2 000 Kč; prohlášení vlastníka domu 1 000 Kč); položka pro ohlášení / zápis jiného údaje v sazebníku není. Vlastní výpis z KN po zápisu stojí podle položky 119 písm. a) 100 Kč za 20 měrných jednotek. Pokud by zároveň šlo o vklad (např. rozdělení pozemku, zástavní právo pro banku), platí se samostatný poplatek za každý vklad.

## Navazující povinnosti
- **Daň z nemovitých věcí:** zdanitelná stavba = dokončená nebo užívaná budova (§ 7 odst. 1 zákona 338/1992). Daň se stanoví podle **stavu k 1. 1.** zdaňovacího období (kalendářní rok, § 12c, § 13b odst. 1); základem je zastavěná plocha (§ 10). Přiznání se podává **do 31. ledna zdaňovacího období** (§ 13a odst. 1) – tj. stavba dokončená/užívaná v roce 2027 → přiznání do 31. 1. 2028. Pozemek se přiznává ve změněném druhu/ využití (stavební pozemek → zastavěná plocha). Změnu ostatních údajů v přiznání oznámit do 30 dnů (§ 13a odst. 10). Daň platí i bez zápisu do katastru – povinnost vzniká dokončením/užíváním.
- **Číslo popisné** musí být přiděleno před zápisem (viz `zamereni-a-geometricky-plan`).
- **Trvalý pobyt:** změnu místa trvalého pobytu ohlásí občan ohlašovně (obecní úřad) v místě nového pobytu (§ 10 odst. 5 zák. 133/2000 Sb.). Trvalý pobyt lze mít jen v objektu označeném číslem popisným (evidenčním) a určeném k bydlení (§ 10 odst. 1), tedy po přidělení čísla a kolaudaci. Při ohlášení se prokáže totožnost a doloží vlastnictví domu (§ 10 odst. 6). Poplatek 50 Kč za osoby na jednom přihlašovacím lístku (položka 2 písm. c) sazebníku zák. 634/2004 Sb.).
- **Banka:** po zápisu dokládá úvěrující bance (viz `uverova-a-zastavni-smlouva`).

## Dořešeno (18. 12. 2026)
- Od 2028 se mění jen vydavatel kolaudačního rozhodnutí (územní pracoviště ÚRÚ kraje). Lhůty
  katastru (§ 33, § 37 katastrálního zákona) novela 215/2026 Sb. nemění.
- Formulář ČÚZK a trvalý pobyt: viz výše.
