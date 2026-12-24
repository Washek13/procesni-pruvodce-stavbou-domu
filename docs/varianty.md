<!-- Vygenerováno skriptem skripty/varianty.py z data/varianty.yaml. Needitujte ručně. -->

# Varianty a rozhodovací body

> Průvodce drží všechny možnosti otevřené. U každého rozhodnutí najdete možnosti, jejich výhody a rizika, kroky, které varianta přidává, a jak mění ostatní kroky. Data jsou v [data/varianty.yaml](../data/varianty.yaml). Orientační přehled, nenahrazuje právní radu.

## Přehled

| Rozhodnutí | Možnosti | Kde se rozhoduje |
|---|---|---|
| [Kdo stavbu provede](#zpusob-realizace) | Generální dodavatel (dům na klíč) · Dílčí dodavatelé (stavebník koordinuje) · Svépomoc se stavbyvedoucím | [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md), [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md) |
| [Individuální projekt, nebo typový dům](#projekt-domu) | Individuální projekt · Typový (katalogový) dům | [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md), [Výběr projektanta a smlouva o projektových službách](../kroky/vyber-projektanta.md) |
| [Zděná stavba, nebo montovaná dřevostavba](#konstrukce) | Zděná (mokrý proces) · Montovaná dřevostavba (prefabrikované panely) | [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md), [Architektonická studie domu](../kroky/architektonicka-studie.md) |
| [Kdo vydá kolaudační rozhodnutí](#kolaudace-kdo) | Stavební úřad · Autorizovaný inspektor | [Dokončení stavebních prací a převzetí díla](../kroky/dokonceni-stavby.md) |
| [Vytápění a vlastní výroba energie](#energie) | Tepelné čerpadlo · Fotovoltaika (případně s baterií) · Plynový kotel · Jiné zdroje (biomasa, elektrokotel, solární ohřev) *(lze kombinovat)* | [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md), [Energetické hodnocení a PENB v projektu](../kroky/energeticke-hodnoceni-v-projektu.md) |
| [Zásobování vodou, odpadní a dešťová voda](#voda-a-odpady) | Veřejný vodovod a kanalizace · Vlastní studna · Domovní ČOV · Žumpa (bezodtoková jímka) · Vsak nebo nádrž na dešťovou vodu *(lze kombinovat)* | [Ověření přístupu a dostupnosti sítí](../kroky/overeni-siti-a-pristupu.md), [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md) |
| [Garáž, oplocení a další vedlejší stavby](#vedlejsi-stavby) | Povolit spolu s domem · Postavit později jako drobné stavby | [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md) |

<a id="zpusob-realizace"></a>
## Kdo stavbu provede

Zásadní rozhodnutí o rozdělení odpovědnosti, ceny a rizika. Rodinný dům musí vždy odborně vést stavbyvedoucí (§ 159 odst. 1 a 2 SZ); liší se, kdo nese odpovědnost za celek, kdo koordinuje profese a kolik práce a rizika zůstane na stavebníkovi.

### Generální dodavatel (dům na klíč)

Jedna firma (stavební podnikatel) postaví celý dům podle dokumentace a sama si najme subdodavatele. Varianta „na klíč“ obvykle zahrnuje i projekt, inženýring (povolení) a někdy kolaudaci.

**Vhodné, když:** Stavebník nemá čas ani zkušenosti s řízením stavby a chce jednu odpovědnou osobu a pevnou cenu.

**Výhody:**

- Jedna smlouva o dílo, jedna odpovědnost za vady i za termín, zhotovitel zajistí stavbyvedoucího.
- Banky tuto variantu financují nejsnáz (rozpočet a harmonogram čerpání od zhotovitele).
- Práce zhotovitele pro rodinný dům do 350 m² podlahové plochy jsou se sníženou sazbou DPH 12 %.

**Rizika a na co si dát pozor:**

- Vyšší cena (marže za koordinaci a riziko), méně kontroly nad subdodavateli.
- Pozor na rozsah „na klíč“ – co je v ceně (přípojky, terénní úpravy, PENB, kolaudace) a jak se oceňují vícepráce.
- Insolvence jediného zhotovitele zastaví celou stavbu; žádné vysoké zálohy, platby po etapách.

**Dopady na další kroky:**

- [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md): Poptávka celé stavby nad stejným výkazem výměr; porovnat rozsah dodávky a vyloučené položky.
- [Smlouva o dílo se zhotovitelem stavby](../kroky/smlouva-o-dilo.md): Jedna smlouva o dílo na celou stavbu; pevná cena, harmonogram, platby po etapách se zádržným, smluvní pokuty, převzetí stavby.
- [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](../kroky/stavbyvedouci-a-dozor.md): Stavbyvedoucího zajišťuje zhotovitel; stavebník by měl mít vlastní technický dozor stavebníka (povinný jen u staveb z veřejných prostředků, § 161 odst. 2 SZ).
- [Financování stavby (hypotéka, stavební spoření, vlastní zdroje)](../kroky/financovani-stavby.md): Banka čerpá úvěr podle fakturace zhotovitele a kontrol svého technika.

**Zdroje:**

- [Zákon č. 283/2021 Sb. – stavbu provádí stavební podnikatel se stavbyvedoucím](https://e-sbirka.gov.cz/sb/2021/283), § 159 odst. 1
- [Zákon č. 89/2012 Sb., občanský zákoník – smlouva o dílo, stavba, společná odpovědnost za vady stavby](https://e-sbirka.gov.cz/sb/2012/89), § 2586 a násl., § 2623–2630
- [Zákon č. 235/2004 Sb., o DPH – stavba pro sociální bydlení (RD do 350 m² podlahové plochy), snížená sazba u stavebních a montážních prací](https://e-sbirka.gov.cz/sb/2004/235), § 48, § 48a

### Dílčí dodavatelé (stavebník koordinuje)

Stavebník uzavírá smlouvy s více firmami (hrubá stavba, střecha, okna, elektro, ZTI, vytápění…) a sám, nebo přes najatého stavbyvedoucího, koordinuje návaznosti.

**Vhodné, když:** Stavebník má čas, technické povědomí nebo spolehlivého stavbyvedoucího a chce ušetřit marži.

**Výhody:**

- Nižší cena a větší kontrola nad výběrem firem a materiálů.
- Riziko insolvence je rozložené mezi více firem.

**Rizika a na co si dát pozor:**

- Odpovědnost za návaznosti a rozhraní profesí (kdo za vadu může) zůstává na stavebníkovi.
- Termínové skluzy jedné firmy posouvají ostatní; zábor času stavebníka.
- Banka může chtít podrobnější rozpočet a doklady k čerpání po jednotlivých fakturách.

**Dopady na další kroky:**

- [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md): Rozdělit výkaz výměr do balíků podle profesí a vybrat zvlášť každou firmu; určit, kdo dělá stavbyvedoucího pro celou stavbu.
- [Smlouva o dílo se zhotovitelem stavby](../kroky/smlouva-o-dilo.md): Více smluv o dílo; v každé jasně vymezit rozsah, rozhraní s ostatními profesemi, termíny navázané na předchozí práce a předávání pracoviště.
- [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](../kroky/stavbyvedouci-a-dozor.md): Jeden stavbyvedoucí pro celou stavbu (může být od jedné z firem nebo nezávislý na smlouvu). Koordinátor BOZP u RD obvykle není povinný, protože se nedoručuje oznámení o zahájení prací (§ 14 odst. 9 písm. a) zák. 309/2006 Sb.).
- [Založení a vedení stavebního deníku](../kroky/stavebni-denik.md): Deník vede stavbyvedoucí za celou stavbu; zápisy všech firem do jednoho deníku.
- [Financování stavby (hypotéka, stavební spoření, vlastní zdroje)](../kroky/financovani-stavby.md): Čerpání úvěru podle faktur jednotlivých firem; počítat s pomalejším schvalováním.

**Zdroje:**

- [Zákon č. 309/2006 Sb. – koordinátor BOZP při více zhotovitelích a výjimky](https://e-sbirka.gov.cz/sb/2006/309), § 14 odst. 1 a 9, § 15 odst. 1
- [Zákon č. 89/2012 Sb. – společná a nerozdílná odpovědnost zhotovitele, subdodavatele, projektanta a dozoru za vady stavby](https://e-sbirka.gov.cz/sb/2012/89), § 2630

### Svépomoc se stavbyvedoucím

Stavebník staví sám (s rodinou, známými, najatými řemeslníky bez smlouvy se stavební firmou). Rodinný dům je jednoduchá stavba, kterou lze stavět svépomocí, ale vždy s odborným vedením stavbyvedoucího (§ 159 odst. 2 SZ – platí dnes i po 1. 1. 2027).

**Vhodné, když:** Stavebník má řemeslné dovednosti, hodně času a chce ušetřit na práci; obvykle v kombinaci s dílčími dodavateli.

**Výhody:**

- Nejnižší peněžní náklady na práci.
- Plná kontrola nad postupem a materiály.

**Rizika a na co si dát pozor:**

- Od 1. 1. 2027 nelze svépomocí provádět stavby využívající obnovitelné zdroje energie a vodní díla (§ 159 odst. 2 SZ ve znění novely 215/2026 Sb.): FVE, tepelné čerpadlo, studnu a domovní ČOV musí provést stavební podnikatel.
- Materiál nakupovaný stavebníkem je s DPH 21 % (snížená sazba 12 % se uplatní jen u stavebních a montážních prací dodaných plátcem).
- Bez záruky zhotovitele – za vady si stavebník odpovídá sám; horší pozice při reklamaci materiálů.
- Banky svépomoc financují opatrněji (rozpočet, fotodokumentace, kontrola technikem po etapách, někdy nižší LTV).
- Doba výstavby bývá výrazně delší; pozor na platnost povolení a lhůty dotací.
- Odpovědnost za bezpečnost práce a za škody třetím osobám (pojištění stavby a odpovědnosti).

**Dopady na další kroky:**

- [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](../kroky/stavbyvedouci-a-dozor.md): Stavebník musí smluvně zajistit stavbyvedoucího (autorizovaná osoba) pro celou stavbu, i když staví sám (§ 159 odst. 2 věta druhá).
- [Oznámení zahájení stavby a štítek na staveništi](../kroky/oznameni-zahajeni-stavby.md): Stavebnímu úřadu se místo zhotovitele oznamuje stavbyvedoucí a že se staví svépomocí.
- [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md): Zhotovitel se nevybírá pro celek; vybírají se jen firmy pro práce, které nejdou svépomocí (od 2027 OZE, vodní díla) nebo na které stavebník nestačí, a dodavatelé materiálu.
- [Smlouva o dílo se zhotovitelem stavby](../kroky/smlouva-o-dilo.md): Místo jedné smlouvy o dílo smlouva se stavbyvedoucím, kupní smlouvy na materiál a dílčí smlouvy o dílo s firmami.
- [Financování stavby (hypotéka, stavební spoření, vlastní zdroje)](../kroky/financovani-stavby.md): Ověřit dopředu, zda banka svépomoc financuje a za jakých podmínek (rozpočet, kontroly, čerpání proti fakturám za materiál).
- [Rozpočet stavby](../kroky/rozpocet-stavby.md): Rozpočet rozdělit na materiál (DPH 21 %) a práce firem (DPH 12 %); připočíst rezervu na delší dobu výstavby.
- [Fotovoltaická elektrárna a baterie (volitelné)](../kroky/fotovoltaika.md): Od 1. 1. 2027 ji musí provést stavební podnikatel, ne svépomocí.
- [Tepelné čerpadlo (volitelné)](../kroky/tepelne-cerpadlo.md): Od 1. 1. 2027 jako stavbu využívající OZE ne svépomocí (výklad: týká se i TČ); instalaci okruhu s chladivem vždy jen certifikovaná osoba.
- [Zásobování vodou a odpadní vody – dokončení a doklady](../kroky/voda-a-odpadni-vody.md): Studnu a domovní ČOV (vodní díla) od 1. 1. 2027 ne svépomocí.

**Zdroje:**

- [Zákon č. 283/2021 Sb. – svépomoc a stavbyvedoucí u stavby pro bydlení (znění k 18. 12. 2026 i od 1. 1. 2027)](https://e-sbirka.gov.cz/sb/2021/283), § 159 odst. 2
- [Zákon č. 215/2026 Sb. – novela stavebního zákona (výjimky ze svépomoci od 1. 1. 2027)](https://e-sbirka.gov.cz/sb/2026/215), čl. I (§ 159)
- [Zákon č. 235/2004 Sb., o DPH – snížená sazba u staveb pro sociální bydlení](https://e-sbirka.gov.cz/sb/2004/235), § 48, § 48a
- [Zákon č. 309/2006 Sb. – při svépomoci se koordinátor BOZP neurčuje](https://e-sbirka.gov.cz/sb/2006/309), § 14 odst. 9 písm. b)

<a id="projekt-domu"></a>
## Individuální projekt, nebo typový dům

Projekt na míru od architekta, nebo katalogový (typový) dům, jehož projekt se kupuje a přizpůsobuje pozemku. Stavební zákon typový dům zvlášť neupravuje: vždy je potřeba dokumentace pro povolení stavby pro konkrétní pozemek od autorizovaného projektanta.

### Individuální projekt

Architekt nebo projektant navrhne dům pro konkrétní pozemek a rodinu, od studie po dokumentaci pro povolení.

**Výhody:**

- Dům odpovídá pozemku (orientace, svah, výhledy, regulativy územního plánu) i potřebám rodiny.

**Rizika a na co si dát pozor:**

- Delší a dražší příprava; cena stavby je známá až z rozpočtu nad dokumentací.

**Dopady na další kroky:**

- [Architektonická studie domu](../kroky/architektonicka-studie.md): Plná studie s variantami, obvykle několik kol připomínek.
- [Rozpočet stavby](../kroky/rozpocet-stavby.md): Rozpočet podle výkazu výměr projektanta; ceny se ověřují poptávkou.

### Typový (katalogový) dům

Hotový projekt z katalogu projekční kanceláře nebo stavební firmy. Kupuje se licence k projektu; projektant ho musí upravit pro pozemek (osazení, výškové poměry, základy podle geologie, přípojky, odstupy, regulativy územního plánu) a zpracovat situaci a dokumentaci pro povolení. Často se prodává spolu se stavbou „na klíč“.

**Vhodné, když:** Pozemek je rovinatý a bez složitých regulativů a katalogový dům rodině vyhovuje bez velkých změn.

**Výhody:**

- Rychlejší a levnější projekt, známá cena stavby už při výběru (u firem s pevným ceníkem).
- Ověřené řešení, často už postavené jinde (lze si dům prohlédnout).

**Rizika a na co si dát pozor:**

- Změny dispozice jsou placené a často prodražují projekt i stavbu; „cena od“ obvykle nezahrnuje základy, přípojky, terénní úpravy.
- Typový dům nemusí splnit regulativy územního plánu (sklon střechy, výška, zastavěnost) – ověřit před nákupem projektu.
- Licence obvykle opravňuje jen k jedné stavbě a změny smí dělat jen autor nebo s jeho svolením (autorská práva).

**Dopady na další kroky:**

- [Výběr projektanta a smlouva o projektových službách](../kroky/vyber-projektanta.md): Projekt dodává projekční kancelář nebo stavební firma; ověřit, kdo upraví dokumentaci pro pozemek a kdo je autorizovaný projektant odpovědný za dokumentaci pro povolení.
- [Architektonická studie domu](../kroky/architektonicka-studie.md): Studie se nahrazuje výběrem z katalogu a návrhem osazení na pozemek; ověřit soulad s územním plánem dřív, než se projekt koupí.
- [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md): Dokumentace musí být zpracovaná pro konkrétní pozemek (situace, základy podle průzkumů, přípojky, PENB, požární řešení); jen „katalogový projekt“ k žádosti nestačí.
- [Inženýrskogeologický průzkum a radonový index pozemku](../kroky/geologicky-a-radonovy-pruzkum.md): Průzkum je potřeba i u typového domu – základy se navrhují podle pozemku.
- [Rozpočet stavby](../kroky/rozpocet-stavby.md): Ceník firmy porovnat s položkami, které „cena od“ neobsahuje (základová deska, přípojky, terénní úpravy, PENB, kolaudace).

**Zdroje:**

- [Zákon č. 283/2021 Sb. – projektovou dokumentaci zpracovává projektant (autorizovaná osoba), náležitosti dokumentace](https://e-sbirka.gov.cz/sb/2021/283), § 156 odst. 1, § 157, § 158
- [Zákon č. 121/2000 Sb., autorský zákon – dílo architektury, licence](https://e-sbirka.gov.cz/sb/2000/121), § 2 odst. 1, § 12

<a id="konstrukce"></a>
## Zděná stavba, nebo montovaná dřevostavba

Konstrukční systém ovlivňuje projekt (požární řešení, odstupy), financování (zálohy na výrobu), dobu výstavby a postup prací. Proces povolení i kolaudace je pro oba systémy stejný.

### Zděná (mokrý proces)

Zdivo z keramických tvárnic, pórobetonu nebo vápenopísku, betonové stropy; stavba přímo na místě.

**Výhody:**

- Široká nabídka firem, snadné dílčí dodávky i svépomoc.
- Akumulace tepla, nehořlavá konstrukce (menší požárně nebezpečný prostor u hranic pozemku).

**Rizika a na co si dát pozor:**

- Technologické přestávky (vysychání, zrání betonu) a omezení v zimě – delší doba výstavby (typicky 9–18 měsíců).
- Zabudovaná vlhkost; vyschnutí před finálními povrchy.

**Dopady na další kroky:**

- [Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)](../kroky/provedeni-stavby.md): Postup po etapách (základy, hrubá stavba, střecha, hrubé instalace, omítky, podlahy) s technologickými přestávkami; zimní přerušení.
- [Kontrolní prohlídky stavby během výstavby (volitelné)](../kroky/kontrolni-prohlidky-stavby.md): Kontrolní prohlídky obvykle v etapách hrubé stavby (založení, stropy, krov).

### Montovaná dřevostavba (prefabrikované panely)

Stěny a stropy se vyrábějí v hale a na místě se montují na připravenou základovou desku během několika dnů. Varianta „dřevostavba stavěná na místě“ (sloupková konstrukce) má podobné požární a projektové dopady, ale delší montáž.

**Vhodné, když:** Je důležitá krátká doba výstavby, suchý proces a nízkoenergetický standard; stavebník volí dodavatele „na klíč“.

**Výhody:**

- Krátká montáž (hrubá stavba za dny až týdny), celková doba často 4–8 měsíců od dokončení základové desky.
- Suchý proces, přesnost výroby, snadno dosažitelný nízkoenergetický nebo pasivní standard.

**Rizika a na co si dát pozor:**

- Zálohy na výrobu (často desítky procent ceny před montáží) – zajistit bankovní záruku nebo úschovu a ověřit, zda je banka z úvěru proplatí.
- Hořlavý konstrukční systém – větší odstupové vzdálenosti (požárně nebezpečný prostor) od hranic pozemku a sousedních staveb; řeší požárně bezpečnostní řešení.
- Výrobní kapacity dodavatelů – dlouhé čekací lhůty na výrobní termín.
- Pozdější úpravy dispozice a kotvení těžkých předmětů je nutné plánovat předem.

**Dopady na další kroky:**

- [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md): Dokumentaci (zejména statiku a stěny) často zpracovává nebo dodává výrobce; požárně bezpečnostní řešení musí ověřit odstupy hořlavé konstrukce od hranic pozemku.
- [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md): Výběr výrobce dřevostavby rozhoduje i o projektu; srovnat skladby stěn, certifikace systému, výrobní termín a rozsah dodávky (základová deska bývá mimo).
- [Smlouva o dílo se zhotovitelem stavby](../kroky/smlouva-o-dilo.md): Ošetřit zálohu na výrobu (bankovní záruka, úschova), termín výroby a montáže, převzetí základové desky od jiného zhotovitele (rovinnost, rozměry).
- [Financování stavby (hypotéka, stavební spoření, vlastní zdroje)](../kroky/financovani-stavby.md): Ověřit, zda banka uvolní zálohu na výrobu před montáží a jak hodnotí dřevostavbu (zástava, pojištění).
- [Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)](../kroky/provedeni-stavby.md): Základová deska (často jiný zhotovitel) → montáž panelů → střecha → instalace a dokončení; přesnost desky je kritická.
- [Průkaz energetické náročnosti budovy (PENB)](../kroky/penb.md): Dřevostavby obvykle dosahují lepší energetické třídy; vstupní data dodá výrobce (skladby, vzduchotěsnost – blower door test).

**Zdroje:**

- [Zákon č. 283/2021 Sb. – požadavky na výstavbu včetně požární bezpečnosti a odstupů](https://e-sbirka.gov.cz/sb/2021/283), § 137 (požadavky na výstavbu), § 152 (prováděcí předpis a určené normy)

<a id="kolaudace-kdo"></a>
## Kdo vydá kolaudační rozhodnutí

Kolaudační rozhodnutí vydává stavební úřad, nebo na žádost stavebníka autorizovaný inspektor (od 1. 12. 2026 přímo rozhodnutí, § 230 odst. 1, § 276 odst. 1). Povolení záměru (stavby) autorizovaný inspektor vydat nemůže – § 276 odst. 1 mu svěřuje kolaudaci, předčasné užívání, zkušební provoz, změnu v užívání a odstranění, ne povolení stavby.

### Stavební úřad

Žádost se podá stavebnímu úřadu (2027 obecní stavební úřad, od 2028 územní pracoviště ÚRÚ kraje).

**Výhody:**

- Jen správní poplatek; žádné další náklady.

**Rizika a na co si dát pozor:**

- Lhůty úřadu bývají napjaté, zvlášť při přechodu působnosti v letech 2027–2028.

**Kroky varianty:** [Podání žádosti o kolaudační rozhodnutí](../kroky/zadost-o-kolaudaci.md), [Závěrečná kontrolní prohlídka](../kroky/zaverecna-kontrolni-prohlidka.md), [Vydání kolaudačního rozhodnutí](../kroky/kolaudacni-rozhodnuti.md)

### Autorizovaný inspektor

Inspektor (nezávislý na přípravě i provedení stavby) vede kolaudační řízení místo úřadu za smluvní úplatu; nebo jen vydá odborný posudek pro kolaudaci a úřad pak může upustit od prohlídky (§ 234 odst. 2). U vodních děl (studna, ČOV) posudek vydat nesmí.

**Výhody:**

- Obvykle rychlejší termín a flexibilní prohlídka.
- Inspektor může vydat i rozhodnutí o předčasném užívání nebo zkušebním provozu.

**Rizika a na co si dát pozor:**

- Úplata podle smlouvy (desítky tisíc Kč); nadřízeným orgánem je stavební úřad, který vydal povolení.
- Nesmí se podílet na přípravě ani provádění stavby (ani osoba blízká).

**Kroky varianty:** [Kolaudace u autorizovaného inspektora (alternativa)](../kroky/kolaudace-autorizovanym-inspektorem.md)

**Dopady na další kroky:**

- [Povolení předčasného užívání (volitelné)](../kroky/predcasne-uzivani.md): Rozhodnutí o předčasném užívání může vydat i inspektor (§ 276 odst. 1).
- [Zkušební provoz (jen je-li nařízen nebo potřeba)](../kroky/zkusebni-provoz.md): Zkušební provoz může inspektor jen povolit na žádost; nařídit ho smí jen stavební úřad (§ 237 odst. 2).
- [Dokumentace pro provádění stavby (DPS)](../kroky/provadeci-dokumentace.md): Inspektor může na žádost vydat posudek o souladu dokumentace pro provádění stavby s povolením a požadavky na výstavbu (§ 276 odst. 2, § 284 odst. 4 a 5) – u RD od 2027 nepovinné.

**Zdroje:**

- [Zákon č. 283/2021 Sb. – působnost autorizovaného inspektora](https://e-sbirka.gov.cz/sb/2021/283), § 276 odst. 1 a 2, § 283, § 284
- [Zákon č. 283/2021 Sb. – kolaudační rozhodnutí vydává stavební úřad nebo autorizovaný inspektor](https://e-sbirka.gov.cz/sb/2021/283), § 230 odst. 1, § 234 odst. 2

<a id="energie"></a>
## Vytápění a vlastní výroba energie

Zdroj tepla a případná fotovoltaika ovlivňují projekt, příkon přípojky, PENB, dotace i to, co smí stavebník dělat svépomocí. Možnosti lze kombinovat (typicky TČ + FVE).

*Možnosti lze kombinovat.*

### Tepelné čerpadlo

Vzduch–voda (venkovní jednotka), země–voda (vrty nebo plošný kolektor), nebo voda–voda (studna).

**Kroky varianty:** [Tepelné čerpadlo (volitelné)](../kroky/tepelne-cerpadlo.md)

**Dopady na další kroky:**

- [Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn)](../kroky/smlouvy-o-pripojeni.md): Příkon a hlavní jistič navrhnout s TČ (případně sazba pro TČ).
- [Hydrogeologický průzkum (volitelné)](../kroky/hydrogeologicky-pruzkum.md): U vrtů a voda–voda je potřeba hydrogeologické posouzení; vrty vyžadují souhlas vodoprávního úřadu (§ 17 odst. 1 písm. g) vodního zákona).
- [Dotace Nová zelená úsporám (volitelné)](../kroky/dotace-nzu.md): TČ bývá součástí podporovaného řešení novostavby; podmínky ověřit před podáním.
- [Průkaz energetické náročnosti budovy (PENB)](../kroky/penb.md): Typ a parametry TČ (SCOP) jsou vstupem do výpočtu PENB.
- [Revize, zkoušky a měření technických zařízení](../kroky/revize-a-zkousky.md): Ke kolaudaci doložit výchozí revizi elektrického připojení TČ; mít po ruce protokol o uvedení do provozu.

### Fotovoltaika (případně s baterií)

Střešní FVE do 100 kW je drobná stavba; připojení k distribuční soustavě se řeší s PDS.

**Kroky varianty:** [Fotovoltaická elektrárna a baterie (volitelné)](../kroky/fotovoltaika.md)

**Dopady na další kroky:**

- [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md): Doporučeno zahrnout FVE do dokumentace domu (statika střechy, požární řešení, trasy kabelů).
- [Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn)](../kroky/smlouvy-o-pripojeni.md): Žádost o připojení výrobny (do 10,8 kW zjednodušeně, oznámení PDS); počítat s ní už při smlouvě o připojení odběrného místa.
- [Průkaz energetické náročnosti budovy (PENB)](../kroky/penb.md): Vlastní výroba elektřiny zlepšuje hodnocení primární neobnovitelné energie.
- [Revize, zkoušky a měření technických zařízení](../kroky/revize-a-zkousky.md): FVE i baterie potřebují vlastní výchozí revizi; je-li FVE součástí povolené stavby, dokládá se ke kolaudaci.

### Plynový kotel

Kondenzační kotel na zemní plyn; vyžaduje plynovou přípojku a revize plynu a spalinové cesty.

**Rizika a na co si dát pozor:**

- Plynový kotel jako jediný zdroj tepla u novostavby ztěžuje splnění požadavků na energetickou náročnost a dotace (ověřit v PENB).

**Kroky varianty:** [Připojení k plynárenské distribuční soustavě (volitelné)](../kroky/pripojka-plynu.md)

### Jiné zdroje (biomasa, elektrokotel, solární ohřev)

Kotel na pelety nebo krbová kamna s výměníkem, přímotopy nebo elektrokotel, solární termické kolektory.

**Dopady na další kroky:**

- [Revize, zkoušky a měření technických zařízení](../kroky/revize-a-zkousky.md): U kotle na pevná paliva a krbu revize spalinové cesty.
- [Průkaz energetické náročnosti budovy (PENB)](../kroky/penb.md): Volba zdroje rozhoduje o splnění požadavků na energetickou náročnost.

<a id="voda-a-odpady"></a>
## Zásobování vodou, odpadní a dešťová voda

Přehled variant, které podrobně řeší kroky o vodě. Zdroj vody a likvidace odpadních vod se volí podle dostupnosti sítí na pozemku, způsob hospodaření s dešťovou vodou podle zeminy.

*Možnosti lze kombinovat.*

### Veřejný vodovod a kanalizace

Přípojky na veřejné sítě; nejjednodušší varianta, pokud jsou sítě u pozemku.

**Kroky varianty:** [Provedení přípojek vody a kanalizace](../kroky/pripojky-vody-a-kanalizace.md)

### Vlastní studna

Studna jako vodní dílo; odběr podzemní vody vždy s povolením vodoprávního úřadu.

**Rizika a na co si dát pozor:**

- Od 1. 1. 2027 ne svépomocí (vodní dílo, § 159 odst. 2 SZ).

**Kroky varianty:** [Hydrogeologický průzkum (volitelné)](../kroky/hydrogeologicky-pruzkum.md), [Povolení studny a odběru podzemní vody (volitelné)](../kroky/povoleni-studny.md), [Provedení studny (volitelné)](../kroky/provedeni-studny.md), [Rozbor vody ze studny (volitelné)](../kroky/rozbor-vody-ze-studny.md), [Dokončení a užívání studny (volitelné)](../kroky/uzivani-studny.md)

### Domovní ČOV

Bez kanalizace; čistírna do 50 EO je jednoduchá stavba, vyčištěná voda jde do potoka nebo se vsakuje.

**Výhody:**

- Nižší provozní náklady než žumpa; s výrobkem CE do 50 EO od 1. 1. 2027 bez samostatného povolení k vypouštění (§ 9 odst. 10 VZ).

**Rizika a na co si dát pozor:**

- Od 1. 1. 2027 ne svépomocí (vodní dílo, § 159 odst. 2 SZ).
- Vsakování jen se souhlasným vyjádřením hydrogeologa (§ 38 odst. 8 VZ).

**Kroky varianty:** [Volba žumpy nebo domovní ČOV (volitelné)](../kroky/volba-zumpa-nebo-cov.md), [Povolení domovní ČOV a vypouštění (volitelné)](../kroky/povoleni-domovni-cov.md), [Provedení domovní ČOV (volitelné)](../kroky/provedeni-domovni-cov.md), [Zprovoznění, revize a provoz domovní ČOV (volitelné)](../kroky/provoz-domovni-cov.md)

### Žumpa (bezodtoková jímka)

Až poslední možnost, když není kanalizace a ČOV je technicky neproveditelná (§ 5 odst. 3 VZ).

**Výhody:**

- Není vodní dílo, nepotřebuje povolení k nakládání s vodami.

**Rizika a na co si dát pozor:**

- Vysoké náklady na vývoz; doklady o vývozu za poslední 2 kalendářní roky (§ 38 odst. 7 VZ).

**Kroky varianty:** [Volba žumpy nebo domovní ČOV (volitelné)](../kroky/volba-zumpa-nebo-cov.md), [Provedení žumpy a její vyvážení (volitelné)](../kroky/provedeni-zumpy.md)

### Vsak nebo nádrž na dešťovou vodu

Dešťová voda ze střech se zachytí a využije na zahradě či v domě, zbytek se vsákne na pozemku. Zákon tento způsob upřednostňuje před odvodem do potoka nebo kanalizace.

**Vhodné, když:** Zemina vodu propouští, podzemní voda je hluboko a na pozemku je dost místa.

**Výhody:**

- Povolení k nakládání s vodami není potřeba (§ 8 odst. 3 písm. i) a j) VZ).
- Nádrž šetří pitnou vodu na zalévání a splachování.

**Rizika a na co si dát pozor:**

- Na jílu nebo u vysoké podzemní vody vsak nefunguje, proto je nutná vsakovací zkouška.
- Vsak blízko domu může podmáčet základy, špatný přeliv souseda.

**Kroky varianty:** [Průzkum vsakování dešťové vody (volitelné)](../kroky/pruzkum-vsakovani.md), [Návrh vsaku a nádrže na dešťovou vodu (volitelné)](../kroky/navrh-vsakovani.md), [Provedení vsaku a nádrže na dešťovou vodu (volitelné)](../kroky/provedeni-vsakovani.md)

**Dopady na další kroky:**

- [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md): Návrh vsaku a nádrže s výpočtem patří do celkového vodohospodářského řešení (část B.8).
- [Zásobování vodou a odpadní vody – dokončení a doklady](../kroky/voda-a-odpadni-vody.md): Ke kolaudaci doložit, že je dešťová voda vyřešená (§ 5 odst. 3 VZ).

**Zdroje:**

- [Zákon č. 254/2001 Sb., vodní zákon – srážková voda](https://e-sbirka.gov.cz/sb/2001/254), § 5 odst. 3; § 8 odst. 3 písm. i) a j)

<a id="vedlejsi-stavby"></a>
## Garáž, oplocení a další vedlejší stavby

Vedlejší stavby lze povolit spolu s domem jako soubor staveb, nebo je postavit později jako drobné stavby bez povolení, pokud splní limity přílohy č. 1 SZ.

### Povolit spolu s domem

Garáž, oplocení, sjezd a další stavby jsou součástí dokumentace a povolení domu.

**Výhody:**

- Jedno řízení, jistota souladu s územním plánem; nutné pro stavby nad limity drobných staveb a pro sjezd na komunikaci.

**Kroky varianty:** [Garáž, vedlejší stavby, oplocení a zpevněné plochy (volitelné)](../kroky/vedlejsi-stavby-a-oploceni.md)

**Dopady na další kroky:**

- [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md): Zahrnout vedlejší stavby, oplocení a sjezd do situace a technické zprávy.
- [Stanoviska dotčených orgánů a splnění podmínek povolení](../kroky/stanoviska-a-souvisejici-povoleni.md): Ke sjezdu vyjádření vlastníka komunikace a Policie ČR (§ 10 odst. 5 zák. 13/1997 Sb.).
- [Zaměření stavby, geometrický plán a údaje do DTM](../kroky/zamereni-a-geometricky-plan.md): Hotové vedlejší budovy (garáž) zaměřit spolu s domem.

### Postavit později jako drobné stavby

Stavby do limitů přílohy č. 1 (garáž do 60 m² s odstupem 2 m, oplocení do 2 m mezi pozemky…) bez povolení, kdykoli po dokončení domu.

**Rizika a na co si dát pozor:**

- Stavba blíž než 2 m od hranice nebo větší je jednoduchá stavba a povolení potřebuje.
- Sjezd na komunikaci se povoluje v povolení záměru – nelze ho odložit, pokud je potřeba pro přístup na stavbu.

**Kroky varianty:** [Garáž, vedlejší stavby, oplocení a zpevněné plochy (volitelné)](../kroky/vedlejsi-stavby-a-oploceni.md)

**Zdroje:**

- [Zákon č. 283/2021 Sb. – drobné stavby](https://e-sbirka.gov.cz/sb/2021/283), příloha č. 1, § 171 odst. 1
