---
id: zamereni-a-geometricky-plan
nazev: Zaměření stavby, geometrický plán a údaje do DTM
faze: dokonceni
popis: >
  Autorizovaný zeměměřický inženýr zaměří dokončenou budovu a vyhotoví geometrický plán pro vyznačení
  budovy (obvodu hlavní stavby) v katastrální mapě; plán potvrdí katastrální úřad (soulad očíslování parcel).
  Číslo GP se uvádí v žádosti o kolaudaci. Zároveň se zajistí zápis do digitální technické mapy kraje
  (identifikátor záznamu) a určí poloha definičního bodu a adresního místa. GP a identifikátor DTM jsou dva různé doklady.
vstupy:
  - Dokončená stavba (alespoň obvodové zdivo a střecha, aby šel určit obvod budovy)
  - Povolení stavby, situace, ověřená dokumentace
  - Zaměření přípojek a technické infrastruktury (před zásypem nebo s dokumentací polohy)
vystupy:
  - Geometrický plán pro vyznačení budovy (číslo GP), potvrzený katastrálním úřadem – § 232 odst. 2 písm. c) SZ
  - Identifikátor záznamu v digitální technické mapě kraje (DTM) – § 232 odst. 2 písm. g) SZ
  - Údaj o poloze definičního bodu stavby a o adresním místě – § 232 odst. 2 písm. b) SZ
  - Dokumentace zaměření prostorové polohy, rozměru a tvaru dokončené stavby (geodetická část dokumentace skutečného provedení)
zavisi_na:
  - dokonceni-stavby
zdroje:
  - nazev: Zákon č. 283/2021 Sb. – přílohy žádosti o kolaudaci
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 232 odst. 2 písm. b), c), g); § 230 odst. 3 písm. a), b)"
  - nazev: Zákon č. 200/1994 Sb., o zeměměřictví – digitální technická mapa kraje
    url: https://e-sbirka.gov.cz/sb/1994/200
    paragraf: "§ 4b odst. 4, 7, 8, 9"
  - nazev: Zákon č. 200/1994 Sb. – ověřování výsledků zeměměřických činností
    url: https://e-sbirka.gov.cz/sb/1994/200
    paragraf: "§ 12 odst. 1, 2; § 16f odst. 1"
  - nazev: Vyhláška č. 393/2020 Sb., o digitální technické mapě kraje
    url: https://e-sbirka.gov.cz/sb/2020/393
    paragraf: "§ 5, příl. 3"
  - nazev: Zákon č. 256/2013 Sb., o katastru nemovitostí
    url: https://e-sbirka.gov.cz/sb/2013/256
    paragraf: "§ 30 odst. 1"
  - nazev: Vyhláška č. 357/2013 Sb., katastrální vyhláška
    url: https://e-sbirka.gov.cz/sb/2013/357
    paragraf: "§ 79 odst. 1 písm. d), § 84, § 85"
  - nazev: Zákon č. 111/2009 Sb., o základních registrech (RÚIAN)
    url: https://e-sbirka.gov.cz/sb/2009/111
    paragraf: "§ 42, § 44"
  - nazev: Zákon č. 128/2000 Sb., o obcích (číslo popisné)
    url: https://e-sbirka.gov.cz/sb/2000/128
    paragraf: "§ 31, § 31a"
  - nazev: ČÚZK – GDSPS a navazující věcná břemena
    url: https://cuzk.gov.cz/getattachment/933fef37-6ae6-45fe-8373-dd1155c1f1c6/GDSPS-a-navazujici-vecna-bremena.aspx
    paragraf: ""
planovane_zmeny:
  - popis: Novela 215/2026 Sb., čl. XXI – § 4b odst. 8 zákona 200/1994 Sb. nově stanoví, že podkladem pro zápis údajů o objektech a zařízeních dopravní a technické infrastruktury do DTM je dokumentace zaměření prostorové polohy, rozměru a tvaru dokončené stavby; platí pro infrastrukturu dokončenou od 1. 1. 2027 (čl. XXII).
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: Novela 215/2026 Sb., čl. I bod 500 (§ 232 odst. 2 úvodní část – přílohy se předkládají i autorizovanému inspektorovi) a body 495–499 (§ 230 odst. 1, 2, 4, 6–8; § 230 odst. 3 s číslem GP a identifikátorem DTM v oznámení dokončení stavby bez kolaudace novela neměnila). U RD (kolaudace povinná) jde o přílohy žádosti. Znění k 18. 12. 2026 je již účinné.
    ucinnost: "2026-12-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: Novela 215/2026 Sb., čl. I bod 531 – nové znění § 246 SZ (stavební úřad nebo autorizovaný inspektor vyzve obec k přidělení čísla stavbě, která musí být označena číslem). Bod 531 není mezi body účinnými od 1. 12. 2026 (čl. LXXXV písm. a), dnešní § 246 je obecné procesní ustanovení ke kolaudaci.
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 14
  obvykle: 30
  max: 60
  poznamka: Zaměření a vyhotovení GP trvá u geodeta dny až týdny; potvrzení GP katastrálním úřadem obvykle
    do několika týdnů. Závisí na vytížení geodetů a lokalitě. Odhad z praxe, bez primárního zdroje.
  zdroj: https://e-sbirka.gov.cz/sb/2013/357
naklady:
  - polozka: Geodet - zaměření dokončené budovy a geometrický plán pro vyznačení budovy v katastru
    typ: sluzba
    min: 3000
    max: 10000
    poznamka: Rozpětí ze zákaznických referencí a ceníků geodetů (zhruba 2 500-9 000 Kč, GP přístavby
      4 000-5 000 Kč); jen orientační, závisí na lokalitě a složitosti, dolní hranice bez DTM.
    zdroj: https://www.nejremeslnici.cz/reference/94250-geometricky-plan
  - polozka: Ověření geometrického plánu katastrálním úřadem (poplatek)
    typ: poplatek
    min: 0
    max: 1000
    volitelne: true
    poznamka: Výši poplatku za potvrzení GP jsem v sazebníku neověřil; hradí se obvykle přes geodeta,
      často je již v jeho ceně.
    zdroj: https://www.zakonyprolidi.cz/cs/2004-634
  - polozka: Údaje do digitální technické mapy kraje a definiční bod / adresní místo
    typ: sluzba
    min: 0
    max: 3000
    volitelne: true
    poznamka: Cena nezjištěna; často zahrnuta v ceně geodeta, rozsah povinnosti u RD je nejistý.
    zdroj: https://e-sbirka.gov.cz/sb/1994/200
stav: overeno
---

## Co SZ požaduje ke kolaudaci (§ 232 odst. 2 – znění k 18. 12. 2026, shodné k 1. 1. 2027 a 1. 1. 2028)
- **písm. b)** údaj o poloze definičního bodu stavby a u budovy údaj o adresním místě (zákon 111/2009 Sb.);
- **písm. c)** **číslo geometrického plánu**, je-li stavba předmětem evidence v katastru (nebo při dělení/scelení pozemku) – RD jako hlavní stavba na pozemku ano;
- **písm. g)** identifikátor záznamu v DTM kraje (nebo podklady způsobilé pro zápis), jsou-li údaje o stavbě obsahem DTM.
Předkládá se nejpozději k závěrečné kontrolní prohlídce (§ 232 odst. 2 úvodní věta).

## Geometrický plán (katastrální zákon 256/2013, vyhláška 357/2013)
- **K čemu:** GP se vyhotovuje pro „vyznačení nebo změnu obvodu budovy, která je hlavní stavbou na pozemku“ (vyhl. 357/2013 § 79 odst. 1 písm. d)). K zápisu údajů o nové budově do katastru musí být předložen doklad o způsobu užívání budovy a geometrický plán (zákon 256/2013 § 30 odst. 1) – viz krok `zapis-do-katastru`. Obvod budovy = průnik vnějšího obvodu s terénem (§ 2 vyhl.).
- **Kdo:** zeměměřickou činnost (zaměření, vyhotovení GP) provede odborně způsobilá osoba; výsledky pro správu katastru musí **ověřit autorizovaný zeměměřický inženýr** (zákon 200/1994 § 12 odst. 1, § 16f odst. 1 písm. a)). Vyhláška 357/2013 ještě používá starší označení „úředně oprávněný zeměměřický inženýr (ověřovatel)“ – jde o téhož odborníka.
- **Obsah (§ 84 vyhl.):** popisové pole, grafické znázornění, výkaz dosavadního a nového stavu údajů katastru, seznam souřadnic (obvod budovy), výkaz BPEJ; elektronická podoba, stejnopis listinný podle potřeby.
- **Potvrzení katastrálním úřadem (§ 85 vyhl.):** ověřovatel požádá katastrální úřad o potvrzení GP (souhlas s očíslováním parcel) elektronicky na formuláři ČÚZK nebo webovou službou; úřad potvrdí, pokud nebyla zjištěna vada při přezkoumání a plán odpovídá záznamu podrobného měření změn. Poplatek: **položka 119 písm. d) sazebníku zákona 634/2004 Sb. – 100 Kč za každých i započatých 20 parcel v novém stavu** (platí se při žádosti o potvrzení; obvykle součástí ceny GP). Lhůtu na potvrzení vyhláška nestanoví (otevřená otázka – v praxi dny až týdny).
- **Kdy:** GP lze vyhotovit po dokončení obvodových konstrukcí; k žádosti o kolaudaci musí být už potvrzen (číslo GP). Platnost potvrzení GP v právních předpisech časově omezena není (ověřeno čtením § 85–86 vyhl.). Praxe: zeměměřiče objednat s předstihem před závěrečnou kontrolní prohlídkou.
- U nového RD na vlastním pozemku jde o „vyznačení obvodu“ budovy, která je hlavní stavbou (§ 79 odst. 1 písm. d) vyhl.); samostatný GP na dělení pozemku řeší krok `deleni-sceleni-pozemku`.

## Zaměření stavby a DTM (zákon 200/1994, vyhláška 393/2020)
- **Zaměření prostorové polohy, rozměru a tvaru dokončené stavby** je zeměměřická činnost ve výstavbě a její výsledek musí ověřit autorizovaný zeměměřický inženýr (§ 12 odst. 2).
- **DTM kraje:** stavebník po dokončení stavby, kterou vzniká objekt/zařízení podle § 4b odst. 4 písm. b) (budovy a vybrané stavební objekty), předá správci DTM údaje **prostřednictvím jednotného rozhraní** (portál digitální mapy veřejné správy) a odpovídá za jejich správnost (§ 4b odst. 9). Údaje o změně polohy se předávají dokumentací zaměření dokončené stavby se změnovými daty ve výměnném formátu nebo geodetickým podkladem pro vedení DTM (vyhl. 393/2020 § 5 odst. 2, struktura příl. 3 – kategorie „Budovy“: hranice budovy, definiční bod).
- Přípojky a sítě technické infrastruktury (trasa přípojky, odběrné zařízení) zapisuje do DTM jejich **editor** (vlastník / provozovatel sítě; § 4b odst. 7, 8) – u přípojky je to její vlastník, kterým podle smlouvy o připojení může být stavebník nebo správce sítě – ověřit ve smlouvě. Identifikátor záznamu (zápisu změny) se uvede v žádosti o kolaudaci.
- Novela 215/2026 Sb. (čl. XXI–XXII) zavádí od 1. 1. 2027 jako povinný podklad pro zápis infrastruktury dokumentaci zaměření dokončené stavby.

## Definiční bod, adresní místo, číslo popisné
- Na písemnou výzvu stavebního úřadu přidělí obecní úřad popisné/evidenční číslo (zákon 128/2000 § 31a odst. 1 písm. a)); od 1. 1. 2027 výzvu výslovně upravuje i § 246 SZ (stavební úřad nebo autorizovaný inspektor, bod 531 novely 215/2026 Sb.), v dnešním znění SZ ji výslovně upravuje jen § 230 odst. 5 pro stavby bez kolaudace; RD má popisné číslo, stavba pro rodinnou rekreaci evidenční (§ 31 odst. 1, 2 písm. a)). Obec sdělí údaje stavebnímu úřadu a zapíše je do RÚIAN (§ 31a odst. 2, 7).
- Údaje o stavebním objektu (definiční bod, typ, využití) zapisuje do RÚIAN stavební úřad jako editor (zákon 111/2009 § 42 odst. 1, 2); souřadnice definičního bodu v S-JTSK eviduje i katastr (vyhl. 357/2013 § 11 odst. 1 písm. m)). Adresní místo zapisuje obec (§ 44).
- Vlastník je povinen označit budovu přidělenými čísly na svůj náklad (zákon 128/2000 § 32 odst. 1).

## Otevřené otázky
- Přesná lhůta potvrzení GP katastrálním úřadem a praktické ceny nejsou v předpisech; GDSPS (ČÚZK) se týká věcných břemen k přípojkám – souvisí s krokem `smlouvy-o-pripojeni`.
- Zda je u RD (budova) nutné samostatné předání do DTM kraje, nebo stačí GP – znění § 4b odst. 9 to pro budovy ukládá stavebníkovi; praxe krajů (Praha, Brno aj.) neověřena.
