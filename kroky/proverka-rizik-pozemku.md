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
  - nazev: "Zákon č. 334/1992 Sb., o ochraně zemědělského půdního fondu – souhlas s odnětím (RD: odst. 4), výjimky ze souhlasu, zásady plošné ochrany v zastavitelném území"
    url: https://e-sbirka.gov.cz/sb/1992/334
    paragraf: "§ 1 odst. 2 a 4, § 9 odst. 1, 2, 4, 6, 8–10, § 10 odst. 7"
  - nazev: "Zákon č. 334/1992 Sb. – odvody za odnětí půdy (povinná osoba, rozhodnutí, osvobození, splatnost)"
    url: https://e-sbirka.gov.cz/sb/1992/334
    paragraf: "§ 11 odst. 1–4, § 11a odst. 1 a 2, § 11b odst. 1, § 12 odst. 1 a 3"
  - nazev: "Zákon č. 334/1992 Sb. – příloha: sazebník odvodů (část A, B, D body 1–5 a 8)"
    url: https://e-sbirka.gov.cz/sb/1992/334
    paragraf: "příloha, část A, část B, část D bod 2 písm. b), body 3–5, 8"
  - nazev: "Zákon č. 334/1992 Sb. – orgány ochrany ZPF (obecní úřad obce s rozšířenou působností, od 2027 též stavební úřad)"
    url: https://e-sbirka.gov.cz/sb/1992/334
    paragraf: "§ 13 odst. 1, § 15, § 17c, § 18 odst. 1"
  - nazev: "Vyhláška č. 441/2013 Sb., oceňovací vyhláška – základní ceny zemědělských pozemků podle BPEJ"
    url: https://e-sbirka.gov.cz/sb/2013/441
    paragraf: "§ 6 odst. 2 písm. a), příloha č. 4"
  - nazev: "Vyhláška č. 48/2011 Sb., o stanovení tříd ochrany – zařazení BPEJ do tříd ochrany I–V"
    url: https://e-sbirka.gov.cz/sb/2011/48
    paragraf: "§ 1, příloha (tabulky č. 1–5)"
  - nazev: "Zákon č. 215/2026 Sb. (novela stavebního zákona a souvisejících) – změna zákona o ZPF, přechodná ustanovení, účinnost"
    url: https://e-sbirka.gov.cz/sb/2026/215
    paragraf: "čl. II body 9, 10 a 35, čl. XVI body 13–36, čl. XVII body 1, 3 a 6, čl. LXXXIV bod 1, čl. LXXXV (účinnost; písm. a) body účinné od 1. 12. 2026, písm. b) od 1. 1. 2028)"
  - nazev: "Zákon č. 283/2021 Sb., stavební zákon (znění od 1. 1. 2027) – definice stavební proluky"
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 12 písm. q), § 116 odst. 2 písm. d) a odst. 3 písm. b)"
  - nazev: "VÚMOP – eKatalog BPEJ (cena a třída ochrany podle kódu BPEJ; nástroj)"
    url: https://bpej.vumop.cz/
    paragraf: ""
  - nazev: "VÚMOP – mapy BPEJ (nástroj)"
    url: https://mapy.vumop.cz/
    paragraf: ""
  - nazev: "Zákon č. 254/2001 Sb., vodní zákon – záplavová území a aktivní zóna"
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 66 odst. 5, § 67"
  - nazev: "Povodňový informační systém / HEIS VÚV – záplavová území (nástroj)"
    url: https://heis.vuv.cz/
    paragraf: ""
  - nazev: "Zákon č. 458/2000 Sb., energetický zákon – ochranná pásma elektrizační soustavy a plynárenských zařízení, zachování dřívějších pásem"
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: "§ 46 odst. 3, 5, 6, 8–11, § 68 odst. 2 a 4, § 98 odst. 2 a 3"
  - nazev: "Zákon č. 274/2001 Sb., o vodovodech a kanalizacích – ochranná pásma vodovodních řadů a kanalizačních stok"
    url: https://e-sbirka.gov.cz/sb/2001/274
    paragraf: "§ 23 odst. 3–5"
  - nazev: "Zákon č. 127/2005 Sb., o elektronických komunikacích – ochranné pásmo komunikačního vedení"
    url: https://e-sbirka.gov.cz/sb/2005/127
    paragraf: "§ 102 odst. 2, 3, 5"
  - nazev: "Zákon č. 13/1997 Sb., o pozemních komunikacích – silniční ochranné pásmo"
    url: https://e-sbirka.gov.cz/sb/1997/13
    paragraf: "§ 30 odst. 2, § 32"
  - nazev: "Zákon č. 44/1988 Sb., horní zákon – chráněné ložiskové území, stará důlní díla"
    url: https://e-sbirka.gov.cz/sb/1988/44
    paragraf: "§ 16, § 18 odst. 1, § 19, § 35"
  - nazev: "Zákon č. 62/1988 Sb., o geologických pracích – inženýrskogeologický průzkum, rizikové geofaktory"
    url: https://e-sbirka.gov.cz/sb/1988/62
    paragraf: "§ 2 odst. 1 písm. d), § 9a odst. 1 písm. a) bod 2"
  - nazev: "Zákon č. 263/2016 Sb., atomový zákon – radonový index pozemku"
    url: https://e-sbirka.gov.cz/sb/2016/263
    paragraf: "§ 98 odst. 1, 3"
  - nazev: "Česká geologická služba – mapové aplikace (poddolovaná území, svahové nestability, radonový index; nástroj)"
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
  - popis: "Novela 215/2026 Sb. mění zákon o ZPF: nové osvobození od odvodů pro stavby pro bydlení ve stavební proluce (§ 11a odst. 1 písm. s)); souhlas s odnětím u záměru povolovaného podle stavebního zákona vydává stavební úřad v rozhodnutí o povolení záměru (§ 9 odst. 9, § 17c) – u záměrů, k nimž bude příslušný úřad rozvoje území kraje (běžný RD), se to podle čl. XVII bodu 3 uplatní až od vzniku těchto úřadů 1. 1. 2028; do té doby vydává souhlas dosavadní orgán ochrany ZPF (obecní úřad ORP). Část změn (§ 9 odst. 2 a 10, zrušení skupiny faktorů E v příloze, § 11 odst. 3) je účinná už od 1. 12. 2026."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Vznik úřadů rozvoje území krajů (čl. II bod 9 zákona 215/2026 Sb.); od té doby souhlas s odnětím ze ZPF vydává u RD stavební úřad přímo v rozhodnutí o povolení záměru (§ 9 odst. 9, § 17c zákona 334/1992 Sb. ve spojení s čl. XVII bodem 3). Zákon o jednotném environmentálním stanovisku č. 148/2023 Sb. se ruší (čl. LXXXIV bod 1); pro RD měl JES význam jen výjimečně (ZPF nad 1 ha)."
    ucinnost: "2028-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Lesní zákon: v řízení o povolení záměru podle stavebního zákona se závazné stanovisko podle § 14 odst. 2 nevydává (mimo národní parky), stavební úřad posoudí podmínky po vyjádření orgánu státní správy lesů; vodní zákon: nový § 67 odst. 4 umožňuje výjimečně povolit stavbu v aktivní zóně chráněnou protipovodňovými opatřeními; plynovody do 4 bar: ochranné pásmo 1 m se váže na zastavitelné (dříve zastavěné) území (§ 68 odst. 2 písm. a) energetického zákona)."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 2
  obvykle: 7
  max: 21
  poznamka: Kontrola veřejných map (BPEJ, záplavy, ochranná pásma, radon, poddolování, les do 50 m) je
    práce na hodiny až dny; delší při dotazech na úřady (ochrana přírody, archeologie).
  zdroj: https://mapy.geology.cz/
naklady:
  - polozka: Odvod za trvalé odnětí půdy ze ZPF (jen u pozemku zemědělského charakteru; platí se až při
      povolení stavby)
    typ: poplatek
    min: 0
    max: 300000
    volitelne: true
    poznamka: Závisí na třídě ochrany BPEJ, výměře odnímané půdy a druhu pozemku (u zastavěného území
      nebo pozemků mimo ZPF odvod 0). Rozpětí je odhad; přesný výpočet podle přílohy zákona 334/1992 Sb.
      a BPEJ z katastru.
    zdroj: https://www.zakonyprolidi.cz/cs/1992-334
  - polozka: Případná rychlá konzultace s odborníkem (stavební technik, geolog) před koupí
    typ: sluzba
    min: 0
    max: 8000
    volitelne: true
    poznamka: Odhad; podrobný geologický průzkum a zaměření jsou až ve fázi přípravy. Zdroj uvádí jen
      ceny odhadu nemovitosti, výše je tedy hrubá orientace.
    zdroj: https://www.hyponamiru.cz/odhad-nemovitosti-pod-drobnohledem/
stav: overeno
---

## Prověrka po oblastech
- **ZPF (zákon 334/1992 Sb.):** Orná půda, zahrada, vinice, sad a TTP jsou zemědělská půda (§ 1 odst. 2);
  o pochybnostech rozhoduje orgán ochrany ZPF (§ 1 odst. 4). K odnětí pro nezemědělský účel je třeba
  souhlasu orgánu ochrany ZPF a záměr nelze bez něj povolit (§ 9 odst. 1). U RD je předmětem odnětí jen
  plocha stavby a zpevněných ploch, zbytek zůstává zahradou, ale podmínky ochrany ZPF se stanovují na
  veškerou dotčenou plochu (§ 9 odst. 4). Souhlas není třeba jen pro drobné výjimky v zastavitelném území
  (stavba do 25 m², veřejně prospěšná stavba v proluce do 0,5 ha, drobná stavba – § 9 odst. 2 písm. a),
  ve znění od 1. 12. 2026), což u RD nepřichází v úvahu. Od 1. 12. 2026 se v zastavitelném území
  vymezeném v ÚPD se stanoviskem orgánu ochrany ZPF neposuzují zásady plošné ochrany podle § 4 (§ 9
  odst. 10; podle čl. XVII bodu 7 zákona 215/2026 Sb. jen u ÚPD, k jejímuž návrhu bylo stanovisko vydáno
  po účinnosti zákona 41/2015 Sb.) – souhlas se tedy vydává, ale bez přezkumu „zda vůbec stavět na této půdě“.
- **Odvod za odnětí (§ 11, příloha):** platí ho ten, komu svědčí oprávnění k záměru (§ 11 odst. 1), tedy
  stavebník. Výši určí orgán ochrany ZPF rozhodnutím až po zahájení realizace záměru (§ 11 odst. 2) podle
  právního stavu ke dni účinnosti prvního povolovacího aktu (§ 11 odst. 3); stavebník musí doručit kopii
  povolení do 6 měsíců od právní moci a oznámit zahájení realizace nejpozději 15 dnů předem (§ 11 odst. 4).
  Odvod za trvalé odnětí se platí jednorázově (§ 11b odst. 1), splatnost 30. den od právní moci rozhodnutí
  o odvodu (§ 12 odst. 1); do 100 Kč se neplatí (§ 12 odst. 3). Bez povolení realizovaná stavba: odvod × 20
  (příloha, část D bod 8, a § 11a odst. 2). Zákon pro RD jinak odvod neosvobozuje: výčet v § 11a odst. 1
  RD neobsahuje, od 1. 1. 2027 přibude jen „stavby pro bydlení ve stavební proluce“ (písm. s), viz níže).
- **Výpočet odvodu (příloha, části A, B a D):**
  1. Zjistí se BPEJ odnímané části pozemku a její základní cena podle oceňovací vyhlášky (část D bod 1).
     Ceny jsou v příloze č. 4 vyhlášky 441/2013 Sb. (§ 6 odst. 2 písm. a)): 2 995 kódů BPEJ v rozpětí
     1,15–19,79 Kč/m² (medián cca 4,60 Kč/m²; znění k 18. 12. 2026 i k 1. 1. 2027 je stejné). BPEJ parcely
     uvádí katastr (bonitované díly parcel) a mapa BPEJ VÚMOP; cenu i třídu ochrany ke kódu ukáže eKatalog
     BPEJ VÚMOP. Kód je pětimístný (1. číslice klimatický region, 2.–3. hlavní půdní jednotka, viz poznámka
     k příloze č. 4).
  2. Základní cena × ekologická váha podle části B (národní parky, CHKO, ZCHÚ, Natura 2000, ÚSES 5–20;
     ochranná pásma vodních zdrojů II. stupně 10; území mimo plochy určené ÚPD k zástavbě 5; chráněná
     ložisková území 5) = základní sazba (bod 3); při více faktorech platí nejvyšší váha (bod 2). Skupina E
     (pozemky nenavazující na zastavěné území pro obchod a výrobu) byla zrušena od 1. 12. 2026 (čl. XVI
     bod 35 zákona 215/2026 Sb.).
  3. Základní sazba × koeficient třídy ochrany (I. 11, II. 8, III. 5, IV. 4, V. 4; bod 4) × výměra; sčítá se
     za jednotlivé BPEJ. Třídu ochrany BPEJ určuje vyhláška 48/2011 Sb. (tabulky č. 1–5 přílohy).
  **Zvláštní pravidlo pro RD:** ekologická váha se nepoužije u rodinného domu včetně souvisejících staveb na
  jednom stavebním pozemku, je-li stavebníkem fyzická osoba a dům slouží její vlastní bytové potřebě
  (část D bod 2 písm. b)). Odvod se pak počítá jako základní cena × koeficient třídy ochrany × výměra.
- **Orientační příklad** (RD fyzické osoby pro vlastní bydlení, odnímá se 250 m² pod domem, terasou
  a příjezdem; ceny a třídy podle příloh vyhlášek 441/2013 Sb. a 48/2011 Sb.):
  - BPEJ 4.13.00 (9,99 Kč/m², III. třída): 9,99 × 5 × 250 = **12 487,50 Kč**;
  - BPEJ 3.10.00 (17,92 Kč/m², I. třída): 17,92 × 11 × 250 = **49 280 Kč**;
  - stejný záměr na BPEJ 4.13.00, ale stavebníkem není fyzická osoba pro vlastní bydlení a pozemek leží
    v CHKO II. zóny (váha 10): 9,99 × 10 × 5 × 250 = 124 875 Kč.
  Výsledek stanoví orgán ochrany ZPF rozhodnutím; v příkladu nejsou zahrnuty přirážky ani jiné BPEJ.
- **Stavební proluka a osvobození (od 1. 1. 2027):** zákon o ZPF pojem nedefinuje; stavební zákon ve znění
  od 1. 1. 2027 definuje stavební proluku jako „nezastavěný prostor ve stávající souvislé zástavbě, včetně
  nezastavěného nároží, který je určen k zastavění“ (§ 12 písm. q), dosud § 12 písm. o)). Stejný zákon
  při vymezení zastavitelného území odlišuje „zemědělské pozemky přiléhající k hranici zastavěné části obce
  netvořící stavební proluku“ (§ 116 odst. 2 písm. d)). Pozemek na okraji obce, který na souvislou zástavbu
  jen navazuje, proto proluku zpravidla netvoří a odvod se z něj platí; osvobození se týká jen proluky
  uvnitř souvislé zástavby, kterou územní plán určuje k zastavění.
- **Souhlas s odnětím – kdo a kdy:** do 31. 12. 2026 samostatný souhlas (závazné stanovisko) orgánu ochrany
  ZPF – u RD obecní úřad obce s rozšířenou působností (§ 13 odst. 1 písm. a), § 15, § 18 odst. 1); žádost
  obsahuje náležitosti podle § 9 odst. 6 (výpočet odvodu, pedologický průzkum, zákres BPEJ). Novela
  215/2026 Sb. svěřuje od 1. 1. 2027 vydání souhlasu stavebnímu úřadu v rozhodnutí o povolení záměru
  (§ 9 odst. 9, § 17c, § 13 odst. 1 písm. f)). Pro záměry, k nimž bude příslušný úřad rozvoje území kraje
  (běžný RD), však podle čl. XVII bodu 3 zákona 215/2026 Sb. do vzniku těchto úřadů (1. 1. 2028, čl. II
  bod 9) pokračují dosavadní orgány, a to bez použití § 9 odst. 9 a § 17c; stavební úřady obcí zanikají
  31. 12. 2027 (čl. II bod 10). V roce 2027 tedy u RD souhlas s odnětím dál vydává obecní úřad ORP a od
  1. 1. 2028 ho vydá úřad rozvoje území kraje v povolení. Souhlas pozbývá platnosti po 3 letech, nestal-li
  se podkladem řízení (§ 10 odst. 7). Podrobnosti viz [povolovaci-rizeni](povolovaci-rizeni.md).
- **Záplavové území, aktivní zóna:** v aktivní zóně se nesmí povolovat ani provádět stavby kromě zákonem
  vyjmenovaných (vodní díla, nezbytná infrastruktura) a platí zákaz oplocení a skladování (§ 67 odst. 1, 2
  vodního zákona 254/2001 Sb.); RD tam tedy povolit nelze. Mimo aktivní zónu stanoví omezující podmínky
  vodoprávní úřad opatřením obecné povahy (§ 67 odst. 3). Nejsou-li záplavová území určena, vycházejí úřady
  z podkladů správců povodí (§ 66 odst. 5). Od 1. 1. 2027 nový § 67 odst. 4: výjimečně lze v aktivní zóně
  povolit stavbu na pozemku chráněném povolenými protipovodňovými opatřeními.
- **Ochranná pásma sítí a komunikací** (vzdálenost na každou stranu; stavět v nich lze jen se souhlasem
  vlastníka/provozovatele zařízení, který stanoví podmínky):
  - *Elektřina* (§ 46 zákona 458/2000 Sb.): nadzemní vedení 1–35 kV 7 m od krajního vodiče (izolované vodiče
    2 m, závěsný kabel 1 m), 35–110 kV 12 m (izolované 5 m), 110–220 kV 15 m, 220–400 kV 20 m, nad 400 kV
    30 m (odst. 3); podzemní kabel do 110 kV 1 m, nad 110 kV 3 m (odst. 5); stožárová trafostanice 7 m,
    kompaktní/zděná 2 m (odst. 6). Pro vedení nízkého napětí (do 1 kV) zákon ochranné pásmo nestanoví.
    Bez souhlasu vlastníka zařízení nelze v pásmu stavět ani provádět zemní práce (odst. 8, 11). Pásma
    stanovená podle dřívějších předpisů se nemění (§ 98 odst. 2) – u starších vedení může být šířka jiná.
  - *Plyn* (§ 68 odst. 2 zákona 458/2000 Sb.): plynovody a přípojky do 4 bar 1 m v zastavitelném území
    (do 31. 12. 2026 „zastavěném“), jinak 2 m; 4–40 bar 2 m; nad 40 bar 4 m; regulační stanice do 4 bar
    a technologické objekty nad 4 bar 4 m (znění od 1. 1. 2027). Stavby a zemní práce jen s písemným
    souhlasem provozovatele (§ 68 odst. 4 písm. b)). Starší bezpečnostní pásma plynových zařízení zůstávají
    (§ 98 odst. 3) – u VTL plynovodů bývají desítky metrů, rozsah sdělí provozovatel.
  - *Vodovod a kanalizace* (§ 23 odst. 3 zákona 274/2001 Sb.): do DN 500 1,5 m, nad DN 500 2,5 m, u potrubí
    nad DN 200 uloženého hlouběji než 2,5 m o 1 m více; od 1. 1. 2027 „pokud nebylo stanoveno jinak postupem
    podle stavebního zákona“. Stavby a terénní úpravy jen s písemným souhlasem vlastníka (provozovatele),
    jinak rozhoduje stavební úřad (odst. 4, 5).
  - *Elektronické komunikace* (§ 102 zákona 127/2005 Sb.): podzemní vedení 0,5 m (odst. 2); u nadzemního
    vedení stanoví pásmo stavební úřad v povolení (odst. 5).
  - *Silnice* (§ 30 odst. 2 zákona 13/1997 Sb.): mimo zastavitelné území 50 m od osy dálnice a silnice
    I. třídy, 15 m od osy silnice II. a III. třídy; vlastník komunikace je účastníkem řízení o stavbě
    v pásmu (§ 32).
  Polohu sítí ověřte vyjádřeními správců, viz [overeni-siti-a-pristupu](overeni-siti-a-pristupu.md).
- **Poddolování, ložiska, sesuvy:** v chráněném ložiskovém území (§ 16 horního zákona 44/1988 Sb.) lze stavbu
  nesouvisející s dobýváním umístit jen na základě vyjádření obvodního báňského úřadu, který navrhne
  podmínky (§ 18 odst. 1, § 19). Stará důlní díla eviduje v registru Ministerstvo životního prostředí
  (§ 35 odst. 4); kdo zjistí staré důlní dílo nebo jeho účinky na povrch, oznámí to ministerstvu (odst. 5).
  Svahové nestability jsou rizikové geofaktory, které zhotovitelé geologických prací hlásí ministerstvu
  (§ 9a odst. 1 písm. a) bod 2 zákona 62/1988 Sb.); orientačně je ukazují mapy ČGS (poddolovaná území,
  svahové nestability). Na pozemku se riziko ověřuje inženýrskogeologickým průzkumem (§ 2 odst. 1 písm. d)
  zákona 62/1988 Sb.), viz [geologicky-a-radonovy-pruzkum](geologicky-a-radonovy-pruzkum.md).
- **Radon:** kdo žádá o povolení nové stavby s obytnými místnostmi, musí zajistit stanovení radonového
  indexu pozemku (§ 98 odst. 1 zákona 263/2016 Sb.); není nutné, je-li stavba oddělena od podloží
  provětrávanou vzduchovou vrstvou nebo je projektováno odvětrání radonu z podloží (§ 98 odst. 3). Mapa ČGS
  je jen orientační.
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
- **Dělení pozemku:** kupuje-li se jen část parcely, od 1. 1. 2027 se dělení stavebním úřadem nepovoluje;
  katastrální předpisy (zákon 256/2013 Sb., vyhláška 357/2013 Sb.) se k tomuto dni nemění. Viz
  [deleni-sceleni-pozemku](deleni-sceleni-pozemku.md). U odnětí ze ZPF se vychází z BPEJ nově vzniklé parcely.

## Otevřené otázky
- Přesný výklad „vlastní bytové potřeby“ a „jednoho stavebního pozemku“ (příloha, část D bod 2 písm. b))
  u domů s více byty, s provozovnou nebo při stavbě na prodej posoudí orgán ochrany ZPF v konkrétním případě.
- Zda konkrétní pozemek tvoří stavební proluku pro osvobození podle § 11a odst. 1 písm. s) zákona o ZPF,
  posoudí orgán ochrany ZPF (stavební úřad) v konkrétním případě podle definice v § 12 písm. q) SZ;
  ustálená praxe k novému písmenu s) zatím není, proto si pohled úřadu vyžádejte před koupí.
- Šířku ochranných pásem starších vedení a plynovodů (zachovaných podle § 98 odst. 2 a 3 energetického
  zákona) je třeba zjistit u provozovatele ve vyjádření k existenci sítí.
- Oceňovací vyhláška se obvykle novelizuje ke konci roku; před výpočtem ověřte, že příloha č. 4 vyhlášky
  441/2013 Sb. ke dni prvního povolovacího aktu (§ 11 odst. 3 zákona o ZPF) nebyla změněna.
