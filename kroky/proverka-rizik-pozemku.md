---
id: proverka-rizik-pozemku
nazev: Orientační prověrka rizik a omezení pozemku
faze: pozemek
popis: >
  Před koupí se z veřejných map a podkladů ověří omezení, která mohou stavbu zdražit nebo
  znemožnit: ochrana zemědělského půdního fondu (odvod za vynětí), záplavové území,
  ochranná pásma sítí a komunikací, poddolování a sesuvy, radonový index, ochrana přírody,
  les do 30 m od okraje (§ 14 odst. 2 lesního zákona), archeologie. Podrobné průzkumy (geologie, radon na pozemku, zaměření)
  následují až ve fázi přípravy.
vstupy:
  - Parcelní číslo, druh pozemku a BPEJ z katastru
  - Výsledek ověření územního plánu
vystupy:
  - Seznam omezení a rizik s odhadem dopadu na cenu stavby
  - Odhad odvodu za odnětí půdy ze ZPF (u orné půdy, TTP, zahrady)
  - Doporučení, které průzkumy objednat po koupi
zavisi_na:
  - overeni-katastru
  - overeni-uzemniho-planu
zdroje:
  - nazev: "Zákon č. 334/1992 Sb., o ochraně zemědělského půdního fondu – souhlas s odnětím (RD: odst. 4)"
    url: https://e-sbirka.gov.cz/sb/1992/334
    paragraf: "§ 9 odst. 1, 4, 6, 8–10, § 10 odst. 7"
  - nazev: "Zákon č. 334/1992 Sb. – odvody za odnětí půdy (rozhodnutí, osvobození, splatnost)"
    url: https://e-sbirka.gov.cz/sb/1992/334
    paragraf: "§ 11, § 11a, § 11b odst. 1, § 12 odst. 1, příloha část D bod 2 písm. b) a body 3–4, 8"
  - nazev: "Zákon č. 334/1992 Sb. – orgány ochrany ZPF (obecní úřad obce s rozšířenou působností, od 2027 stavební úřad)"
    url: https://e-sbirka.gov.cz/sb/1992/334
    paragraf: "§ 1 odst. 4, § 13, § 15, § 17c"
  - nazev: "Zákon č. 215/2026 Sb. (novela stavebního zákona a souvisejících) – změna zákona o ZPF a zrušení zákona o JES"
    url: https://e-sbirka.gov.cz/sb/2026/215
    paragraf: "čl. XVI body 13–35 (ZPF), čl. LXXXIV bod 1 a čl. LXXXV (zrušení JES)"
  - nazev: "VÚMOP – mapy BPEJ a eKatalog BPEJ (nástroj)"
    url: https://mapy.vumop.cz/
    paragraf: ""
  - nazev: "Zákon č. 254/2001 Sb., vodní zákon – záplavová území a aktivní zóna"
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 66, § 67"
  - nazev: "Povodňový informační systém / HEIS VÚV – záplavová území (nástroj)"
    url: https://heis.vuv.cz/
    paragraf: ""
  - nazev: "Zákon č. 263/2016 Sb., atomový zákon – radonový index pozemku"
    url: https://e-sbirka.gov.cz/sb/2016/263
    paragraf: "§ 98 odst. 1, 3"
  - nazev: "Česká geologická služba – mapové aplikace (poddolování, sesuvy, radonový index; nástroj)"
    url: https://mapy.geology.cz/
    paragraf: ""
  - nazev: "Geoportál ČÚZK (nástroj)"
    url: https://geoportal.gov.cz/
    paragraf: ""
  - nazev: "Zákon č. 289/1995 Sb., lesní zákon – závazné stanovisko k dotčení pozemků do 30 m od okraje lesa"
    url: https://e-sbirka.gov.cz/sb/1995/289
    paragraf: "§ 14 odst. 2 a 3"
  - nazev: "Zákon č. 149/2023 Sb. – snížení vzdálenosti z 50 m na 30 m (od 1. 1. 2024)"
    url: https://e-sbirka.gov.cz/sb/2023/149
    paragraf: "čl. V (změna § 14 odst. 2 lesního zákona)"
  - nazev: "Zákon č. 20/1987 Sb., o státní památkové péči – oznámení záměru Archeologickému ústavu"
    url: https://e-sbirka.gov.cz/sb/1987/20
    paragraf: "§ 22 odst. 2"
planovane_zmeny:
  - popis: "Novela 215/2026 Sb. mění zákon o ZPF: souhlas s odnětím u záměru povolovaného podle stavebního zákona vydává stavební úřad v rozhodnutí o povolení (§ 9 odst. 9), žádost o povolení obsahuje náležitosti dle § 9 odst. 6; nové osvobození od odvodů pro stavby pro bydlení ve stavební proluce (§ 11a odst. 1 písm. s)); zásady plošné ochrany se neposuzují v zastavitelném území vymezeném v ÚPD (§ 9 odst. 10); zrušena skupina faktorů E v příloze."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Zákon o jednotném environmentálním stanovisku č. 148/2023 Sb. se ruší (čl. LXXXIV bod 1 zákona 215/2026 Sb.); ZPF text se mezi stavy 2027-01-01 a 2028-01-01 už nemění. Pro RD má JES význam jen výjimečně (ZPF nad 1 ha, § 14 odst. 1 písm. a) bod 3 zákona 148/2023)."
    ucinnost: "2028-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Lesní zákon: v řízení o povolení záměru podle stavebního zákona se závazné stanovisko podle § 14 odst. 2 nevydává (mimo národní parky), stavební úřad posoudí podmínky po vyjádření orgánu státní správy lesů; vodní zákon: nový § 67 odst. 4 umožňuje výjimečně povolit stavbu v aktivní zóně chráněnou protipovodňovými opatřeními."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
stav: rozpracovano
---

## Prověrka po oblastech
- **ZPF (zákon 334/1992 Sb.):** Orná půda, zahrada, vinice, sad a TTP jsou zemědělská půda (§ 1 odst. 2);
  o pochybnostech rozhoduje orgán ochrany ZPF (§ 1 odst. 4). K odnětí pro nezemědělský účel je třeba
  souhlasu orgánu ochrany ZPF a záměr nelze bez něj povolit (§ 9 odst. 1). U RD je předmětem odnětí jen
  plocha stavby a zpevněných ploch, zbytek zůstává zahradou, ale podmínky ochrany ZPF se stanovují na
  veškerou dotčenou plochu (§ 9 odst. 4). Souhlas není třeba jen pro drobné výjimky (např. stavba do 25 m²
  v zastavitelném území, § 9 odst. 2 písm. a) bod 1), což u RD nepřichází v úvahu.
- **Odvod za odnětí (§ 11, příloha):** platí ho ten, komu svědčí oprávnění k záměru (§ 11 odst. 1), tedy
  stavebník. Výši určí orgán ochrany ZPF rozhodnutím až po zahájení realizace záměru (§ 11 odst. 2);
  stavebník musí doručit kopii povolení do 6 měsíců od právní moci a oznámit zahájení realizace nejpozději
  15 dnů předem (§ 11 odst. 4). Odvod za trvalé odnětí se platí jednorázově (§ 11b odst. 1), splatnost
  30. den od právní moci rozhodnutí o odvodu (§ 12 odst. 1); do 100 Kč se neplatí (§ 12 odst. 3).
  Výpočet (příloha, část D): základní cena zemědělské půdy podle BPEJ z oceňovací vyhlášky (441/2013 Sb.)
  × ekologická váha (část B: 5–20 podle chráněného území, pozemek mimo plochy určené ÚPD k zástavbě 5)
  × koeficient třídy ochrany (I. 11, II. 8, III. 5, IV. 4, V. 4); odvody se sčítají za jednotlivé BPEJ.
  **Ekologická váha se nepoužije u RD** na jednom stavebním pozemku, je-li stavebníkem fyzická osoba a RD
  slouží její vlastní bytové potřebě (příloha, část D bod 2 písm. b)). Odvod tak vychází z ceny půdy podle
  BPEJ a koeficientu třídy ochrany, krát odnímaná plocha. Bez povolení realizovaná stavba: odvod × 20
  (příloha, část D bod 8, a § 11a odst. 2). Zákon pro RD jinak odvod neosvobozuje: výčet v § 11a odst. 1 RD
  neobsahuje, od 1. 1. 2027 přibude jen „stavby pro bydlení ve stavební proluce“ (písm. s)).
- **Souhlas s odnětím – kdo a kdy:** do 31. 12. 2026 samostatný souhlas orgánu ochrany ZPF (u RD obecní úřad
  obce s rozšířenou působností, § 15, § 18 odst. 1), podává se s žádostí podle § 9 odst. 6 (včetně výpočtu
  odvodu, pedologického průzkumu, zákresu BPEJ). Od 1. 1. 2027 ho u záměru povolovaného podle stavebního
  zákona vydává stavební úřad v rozhodnutí o povolení záměru (§ 9 odst. 9, § 17c) a náležitosti podle
  § 9 odst. 6 se přikládají k žádosti o povolení. Souhlas pozbývá platnosti po 3 letech, nestal-li se
  podkladem řízení (§ 10 odst. 7). Podrobnosti viz [povolovaci-rizeni](povolovaci-rizeni.md).
- **Záplavové území, aktivní zóna:** v aktivní zóně se nesmí povolovat ani provádět stavby kromě zákonem
  vyjmenovaných (vodní díla, nezbytná infrastruktura) a platí zákaz oplocení a skladování (§ 67 odst. 1, 2
  vodního zákona 254/2001 Sb.); RD tam tedy povolit nelze. Mimo aktivní zónu stanoví omezující podmínky
  vodoprávní úřad opatřením obecné povahy (§ 67 odst. 3). Nejsou-li záplavová území určena, vycházejí úřady
  z podkladů správců povodí (§ 66 odst. 5). Od 1. 1. 2027 nový § 67 odst. 4: výjimečně lze v aktivní zóně
  povolit stavbu na pozemku chráněném povolenými protipovodňovými opatřeními.
- **Ochranná pásma:** vedení VN/VVN, plynovody, silnice, dráhy, vodní zdroje – omezují umístění domu.
  Rozsahy pásem jsou v příslušných zákonech; viz [overeni-siti-a-pristupu](overeni-siti-a-pristupu.md).
- **Geologie a radon:** poddolovaná území a sesuvy z mapy ČGS (orientačně). Kdo žádá o povolení nové stavby
  s obytnými místnostmi, musí zajistit stanovení radonového indexu pozemku (§ 98 odst. 1 zákona
  263/2016 Sb.); není nutné, je-li stavba oddělena od podloží provětrávanou vzduchovou vrstvou nebo je
  projektováno odvětrání radonu z podloží (§ 98 odst. 3). Mapa ČGS je jen orientační, podkladem je stanovení
  na pozemku, viz [geologicky-a-radonovy-pruzkum](geologicky-a-radonovy-pruzkum.md).
- **Les do 30 m:** řízení, kterého se dotýká zájem chráněný lesním zákonem, lze rozhodnout jen se závazným
  stanoviskem orgánu státní správy lesů; je třeba i při dotčení pozemků do 30 m od okraje lesa (§ 14 odst. 2
  zákona 289/1995 Sb.). Pozor: dřívější vzdálenost 50 m platila do 31. 12. 2023, od 1. 1. 2024 je 30 m
  (zákon 149/2023 Sb.; ověřeno srovnáním znění e-Sbírky). Zákaz rozdělávat oheň do 50 m od lesa (§ 20
  odst. 2) s tím nesouvisí. Od 1. 1. 2027 se v řízení o povolení záměru podle stavebního zákona závazné
  stanovisko nevydává a stavební úřad posoudí podmínky po vyjádření orgánu státní správy lesů (§ 14 odst. 3).
- **Ochrana přírody a památek:** CHKO, Natura 2000, památková zóna. Na území s archeologickými nálezy je
  stavebník povinen oznámit záměr Archeologickému ústavu již od přípravy záměru a umožnit záchranný výzkum
  (§ 22 odst. 2 zákona 20/1987 Sb.). V CHKO a ve zvláště chráněných územích zvyšuje ekologická váha odvod
  u jiných než RD záměrů; u RD fyzické osoby se nepoužije (viz výše).

## Otevřené otázky
- Konkrétní základní ceny půdy podle BPEJ (příloha vyhlášky 441/2013 Sb.) nebyly v tomto běhu ověřeny;
  odhad odvodu si vyžádejte u orgánu ochrany ZPF nebo spočítejte z eKatalogu BPEJ.
- Přesný výklad „vlastní bytové potřeby“ a „jednoho stavebního pozemku“ (příloha, část D bod 2 písm. b))
  u domů s více byty nebo se zázemím je věcí orgánu ochrany ZPF.
- Definice stavební proluky pro § 11a odst. 1 písm. s) (od 2027) je ve stavebním zákoně ve znění novely
  215/2026 Sb.; vztah k pozemku z louky („zelená louka“ proluku zpravidla netvoří) neověřen.
- Rozsahy ochranných pásem sítí a podmínky poddolování/sesuvů nejsou v tomto kroku podloženy primárním
  textem; krok proto zůstává ve stavu rozpracováno.
- Orgán příslušný pro souhlas po 1. 1. 2027 (stavební úřad obce, nebo od vzniku úřadů rozvoje území
  státní stavební správa) – viz přechodná ustanovení čl. XVII zákona 215/2026 Sb. a krok o povolení.
