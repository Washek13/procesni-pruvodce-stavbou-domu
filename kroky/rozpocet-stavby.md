---
id: rozpocet-stavby
nazev: Rozpočet stavby
faze: priprava
popis: >
  Sestavení rozpočtu stavby rodinného domu: od orientačního odhadu podle obestavěného prostoru
  (pro první úvahu o financování) po položkový rozpočet z dokumentace pro povolení stavby.
  Rozpočet je podkladem pro banku, výběr zhotovitele a smlouvu o dílo; vždy se do něj zahrnuje rezerva.
vstupy:
  - Dokumentace pro povolení stavby (technická zpráva, standard provedení)
  - Případně položkový výkaz výměr z dokumentace pro provádění stavby (provadeci-dokumentace)
  - Orientační obestavěný prostor a zastavěná/podlahová plocha z architektonické studie
  - Seznam nákladů mimo vlastní dům (přípojky, studna/ČOV, oplocení, terénní a zahradní úpravy, vybavení)
  - Ceníky nebo cenové ukazatele (ÚRS, ČSÚ, nabídky firem)
vystupy:
  - Orientační odhad nákladů (hrubý, pro rozhodnutí o rozsahu a financování)
  - Položkový rozpočet s členěním po objektech a stavebních oborech
  - Rezerva a harmonogram nákladů (průběh čerpání peněz v čase)
zavisi_na:
  - dokumentace-pro-povoleni-stavby
  - provadeci-dokumentace
zdroje:
  - nazev: "Vyhláška č. 131/2024 Sb., o dokumentaci staveb – položkový výkaz výměr je součástí dokumentace pro provádění stavby RD (příloha č. 9, § 7 odst. 2); zrušena novelou 215/2026 Sb. (čl. LXXXIV bod 9), do nového nařízení vlády se podle ní postupuje"
    url: https://e-sbirka.gov.cz/sb/2024/131
    paragraf: "§ 7 odst. 2, příloha č. 9"
  - nazev: "Zákon č. 235/2004 Sb., o dani z přidané hodnoty – sazby daně (21 % / 12 %), stavba pro sociální bydlení (RD do 350 m2), snížená sazba na stavební práce"
    url: https://e-sbirka.gov.cz/sb/2004/235
    paragraf: "§ 47 odst. 1, § 48a odst. 1 písm. b) a odst. 6, § 49 odst. 1"
  - nazev: "Zákon č. 283/2021 Sb., stavební zákon – od 1. 1. 2027 nemusí být pro RD zpracována dokumentace pro provádění stavby"
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 160 odst. 2 písm. a) (znění od 1. 1. 2027)"
  - nazev: "KB – Hypotéka na stavbu domu (banka vyžaduje podrobný rozpočet s rezervou)"
    url: https://www.kb.cz/cs/clanky/hypoteky/hypoteka-na-stavbu-domu
    paragraf: ""
  - nazev: "ČKAIT, Zprávy a informace 2026/01 – cenové ukazatele RTS pro rok 2026 (JKSO 803.6 Domky rodinné jednobytové: 10 475 Kč/m3 obestavěného prostoru bez DPH)"
    url: https://zpravy.ckait.cz/vydani/2026-01/jake-ceny-budou-ve-stavebnictvi-v-roce-2026/
    paragraf: ""
  - nazev: "ČKAIT, Zprávy a informace 2025/01 – jak pracovat s cenovými ukazateli (co ukazatel obsahuje, odchylka i přes 25 %)"
    url: https://zpravy.ckait.cz/vydani/2025-01/jak-pracovat-s-cenovymi-ukazateli/
    paragraf: ""
  - nazev: "ČSÚ – Stavebnictví, březen 2026 (orientační hodnota povolovaných staveb se už nezveřejňuje)"
    url: https://csu.gov.cz/rychle-informace/stavebnictvi-brezen-2026
    paragraf: ""
planovane_zmeny:
  - popis: "Novela č. 215/2026 Sb.: od 1. 1. 2027 stavebník nemusí u rodinného domu zajistit dokumentaci pro provádění stavby (§ 160 odst. 2 písm. a) – RD se z výčtu vypouští); vyhláška 131/2024 Sb. je zrušena, do vydání nařízení vlády (nejdéle do 31. 12. 2027) se podle ní postupuje (čl. II bod 53). Položkový výkaz výměr tak přestává být zákonnou součástí dokumentace RD, pro soutěž nabídek a banku je ale nadále potřebný."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 7
  obvykle: 21
  max: 45
  poznamka: Položkový rozpočet z DPP; delší při poptávkách více dodavatelů.
naklady:
  - polozka: Položkový rozpočet / rozpočtář
    typ: sluzba
    min: 0
    max: 36300
    volitelne: true
    poznamka: Ceník rozpočtáře – novostavba RD, jen stavební část 8 000 až 18 000 Kč, včetně profesí 18 000 až 30 000 Kč
      bez DPH (s DPH 21 % nejvýše 36 300 Kč). 0 Kč, když je rozpočet součástí projektu nebo nabídky zhotovitele.
    zdroj: https://www.kalkulio.cz/sluzby/polozkovy-rozpocet-stavby
stav: overeno
---

## Postup
1. **Orientační odhad (už ve fázi studie).** Obestavěný prostor (m³) nebo podlahová plocha (m²) × jednotková cena.
   Hodí se pro první rozhodnutí o velikosti domu a výši hypotéky, ne pro smlouvu.
   - **Cenový ukazatel pro rok 2026:** rodinný dům s jedním bytem (JKSO 803.6) stojí průměrně **10 475 Kč za m³ obestavěného
     prostoru bez DPH**, o 6,5 % víc než v roce 2025 (9 840 Kč). Ukazatel vydává RTS a zveřejnila ho
     [ČKAIT](https://zpravy.ckait.cz/vydani/2026-01/jake-ceny-budou-ve-stavebnictvi-v-roce-2026/). S DPH 12 % je to asi 11 730 Kč/m³.
   - **Příklad:** dům s obestavěným prostorem 600 m³ vyjde na 600 × 10 475 = 6,3 mil. Kč bez DPH, s DPH 12 % asi 7,0 mil. Kč.
   - **Co v ukazateli není:** DPH, vedlejší rozpočtové náklady a cokoli mimo samotný dům, tedy například přípojky nebo oplocení.
     Skutečná cena se od prvního odhadu může lišit [o víc než 25 %](https://zpravy.ckait.cz/vydani/2025-01/jak-pracovat-s-cenovymi-ukazateli/).
   - Obestavěný prostor si nechte spočítat od projektanta ze studie (norma ČSN 73 4055). Ceny za m² podlahové plochy, které
     uvádějí firmy, se liší tím, co do plochy a ceny počítají. Porovnávejte je jen se stejným rozsahem.
   - Náklady nerostou lineárně s velikostí: technologie (kotel/tepelné čerpadlo, rozvody, koupelny, kuchyň) jsou ve velkém i malém domě podobné,
     malý dům je proto na m² dražší.
2. **Položkový rozpočet.** Podle vyhlášky 131/2024 Sb. je **položkový výkaz výměr** součástí dokumentace pro provádění stavby RD (příloha č. 9,
   použití podle § 7 odst. 2), nikoli dokumentace pro povolení stavby. Od 1. 1. 2027 stavební zákon u RD dokumentaci pro provádění stavby po stavebníkovi
   nevyžaduje (§ 160 odst. 2 písm. a) ve znění novely 215/2026 Sb.), takže výkaz výměr si pro soutěž zhotovitelů nechte zpracovat projektantem
   nebo rozpočtářem smluvně. Rozpočet se člení na objekty (dům, přípojky, studna/ČOV, zpevněné plochy, oplocení) a obory (HSV, PSV, technologie).
   Je přesnější, je základem pro soutěž nabídek a pro banku. Po vypracování prováděcí dokumentace jej upřesněte.
3. **DPH.** Zákon o DPH má od 2024 dvě sazby: základní 21 % a snížená 12 % (§ 47 odst. 1 zákona 235/2004 Sb.). Snížená sazba se uplatní na stavební
   a montážní práce spojené s výstavbou **stavby pro sociální bydlení** (§ 49 odst. 1); tou je i **rodinný dům, jehož podlahová plocha nepřesahuje
   350 m²** (§ 48a odst. 1 písm. b); metoda výpočtu plochy je dána vyhláškou MF podle § 48a odst. 6). Větší dům se stejnou stavbou 21 %. Pozor: sníženou
   sazbu mají jen **stavební a montážní práce**; materiál, který stavebník nakoupí sám, nebo služby mimo stavební práce (projekt, kuchyň, zahrada)
   mohou mít 21 % – rozdělte položky v rozpočtu a ověřte u zhotovitele/daňového poradce. V platném znění k 18. 12. 2026 i k 1. 1. 2027 se text § 48a a 49 neliší.
4. **Co do rozpočtu nezapomenout:** DPH, projekt a autorský dozor, technický dozor investora, geodet, poplatky a přípojky, hrubé terénní úpravy,
   kuchyň a vestavěný nábytek, stavební elektřina a voda, pojištění stavby, úroky z úvěru v době stavby, stěhování.
5. **Rezerva.** Počítejte s rezervou na neočekávané výdaje a změny během stavby. Banky chtějí rozpočet „s rezervou“ (KB), konkrétní
   procento závazný zdroj neurčuje. Běžná praxe je cca 10–15 % (**odborný odhad, ne ze zdroje**). Rezerva je vhodná z vlastních
   zdrojů mimo hypotéku, protože banka čerpá jen podle schváleného rozpočtu.
6. **Harmonogram čerpání.** K rozpočtu připojte časový plán plateb (zálohy, platby po dílčích etapách); je potřeba pro financování
   i pro smlouvu o dílo.

## Varianty
- **Orientační odhad podle obestavěného prostoru:** rychlý, nepřesný, vhodný jen na začátku.
- **Položkový rozpočet:** přesný, pracnější (výkaz výměr, ocenění), podklad pro banku a smlouvu.
- **Cena od zhotovitele (na klíč / typový dům):** pevná cena je jen tak jistá, jak je přesně popsán standard; hlídejte, co v ceně chybí
  (přípojky, základová deska, terén, vnitřní vybavení).

## Nejistoty
- **Cena za m³ je průměr, ne nabídka.** Ukazatel nerozlišuje standard, technologii ani kraj. Statistický údaj, se kterým by se dal
  porovnat, chybí: ČSÚ v roce 2026 přestal zveřejňovat orientační hodnotu povolovaných staveb. Co s tím: odhad co nejdřív
  nahraďte položkovým rozpočtem nebo nabídkami firem.
- Procento rezervy (10–15 %) je odhad autora, nikoli předpis.
- Zda a jak po zrušení vyhlášky 131/2024 Sb. (novela 215/2026 Sb.) bude nové nařízení vlády upravovat výkaz výměr, není známo: v dostupných zdrojích
  jsem návrh nového nařízení nenašel; do jeho vydání (nejdéle do 31. 12. 2027) se podle vyhlášky postupuje (čl. II bod 53 novely 215/2026 Sb.).
- Rozdělení stavebních prací a dodávek materiálu pro účely sazby DPH v konkrétním případě posuďte s daňovým poradcem.
