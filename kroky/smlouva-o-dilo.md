---
id: smlouva-o-dilo
nazev: Smlouva o dílo se zhotovitelem stavby
faze: priprava
popis: >
  Se zhotovitelem (generálním dodavatelem, dodavatelem domu na klíč nebo s jednotlivými
  dodavateli při svépomoci) uzavře stavebník smlouvu o dílo podle § 2586 a násl.
  občanského zákoníku se zvláštními pravidly pro stavbu (§ 2623–2630). Smlouva určuje
  předmět díla (odkazem na dokumentaci), cenu a její změny, harmonogram, platební podmínky
  sladěné s čerpáním úvěru, zádržné, zajištění, převzetí stavby a odpovědnost za vady.
vstupy:
  - Vybraný zhotovitel a jeho nabídka (vyber-zhotovitele)
  - Dokumentace pro provádění stavby (je-li) nebo dokumentace pro povolení stavby, rozpočet stavby (oceněný výkaz výměr)
  - Rozhodnutí o povolení záměru (nebo odkládací podmínka jeho vydání)
  - Úvěrová smlouva na stavbu a podmínky čerpání (financovani-stavby)
vystupy:
  - Podepsaná smlouva o dílo s přílohami (dokumentace, rozpočet, harmonogram, platební kalendář)
  - Zajištění (bankovní záruka, zádržné, pojištění zhotovitele)
  - Údaje pro oznámení zahájení stavby (zhotovitel, stavbyvedoucí) stavebnímu úřadu
zavisi_na:
  - financovani-stavby
zdroje:
  - nazev: "Zákon č. 89/2012 Sb., občanský zákoník – smlouva o dílo (základní ustanovení, cena, předání, vady)"
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 2586–2619"
  - nazev: "Zákon č. 89/2012 Sb. – cena pevnou částkou a podle rozpočtu"
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 2620–2622"
  - nazev: "Zákon č. 89/2012 Sb. – stavba jako předmět díla (nebezpečí škody, kontrola, skryté překážky, převzetí, vady)"
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 2623–2630"
  - nazev: "Zákon č. 89/2012 Sb. – platba po částech, zálohy, cena odhadem"
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 2610, § 2611, § 2612"
  - nazev: "Zákon č. 89/2012 Sb. – ochrana spotřebitele (zneužívající ujednání, smlouvy mimo obchodní prostory / na dálku, odstoupení)"
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1810–1813, § 1818, § 1829, § 1837, § 1840 písm. e)"
  - nazev: "Zákon č. 283/2021 Sb. – povinnosti zhotovitele, oznámení zhotovitele stavebnímu úřadu, svépomoc se stavbyvedoucím"
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 159 odst. 1 a 2; § 160 odst. 2 písm. c); § 163"
  - nazev: "Zákon č. 235/2004 Sb., o DPH – sazby daně (21 % a 12 %), snížená sazba 12 % u stavebních prací při výstavbě RD do 350 m2, dokončení stavby"
    url: https://e-sbirka.gov.cz/sb/2004/235
    paragraf: "§ 47 odst. 1; § 48 odst. 3, 6; § 48a odst. 1 písm. b), odst. 6; § 49 odst. 1"
  - nazev: "Vyhláška č. 163/2025 Sb., o způsobu výpočtu podlahové plochy pro účely daně z přidané hodnoty (účinná od 1. 7. 2025)"
    url: https://e-sbirka.gov.cz/sb/2025/163
    paragraf: "§ 1 až 4"
planovane_zmeny:
  - popis: "Od 1. 1. 2027 přibude § 1830a občanského zákoníku: u smlouvy uzavřené distančním způsobem prostřednictvím on-line rozhraní, u níž má spotřebitel právo odstoupit, musí podnikatel nabídnout odstoupení tlačítkem „Odstoupit od smlouvy“ a potvrdit přijetí (§ 1830a odst. 1–5). Pro smlouvu o výstavbě nového domu se nepoužije (§ 1840 písm. e), v textu k 1. 1. 2027 beze změny). Ověřeno v textu k 1. 1. 2027."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2012/89
  - popis: "Znění § 159 odst. 2 zákona 283/2021 k 1. 1. 2027 upravuje výjimky ze svépomoci (např. stavby využívající obnovitelné zdroje energie). Povinnost stavebníka zajistit u svépomocné stavby pro bydlení odborné vedení stavbyvedoucím zůstává (§ 159 odst. 2 věta poslední). Povinnosti zhotovitele (§ 163) i oznamovací povinnost (§ 160 odst. 2 písm. c) se nemění. Ověřeno porovnáním znění dnes a k 1. 1. 2027."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2021/283
doba:
  min: 7
  obvykle: 21
  max: 45
  poznamka: Vyjednávání podmínek, případně právní kontrola smlouvy.
naklady:
  - polozka: Právní kontrola smlouvy o dílo
    typ: sluzba
    min: 3000
    max: 20000
    volitelne: true
    poznamka: Odhad bez ceníku; závisí na advokátovi a složitosti smlouvy.
    zdroj: https://www.estav.cz/cz/1731.kolik-penez-stoji-postavit-rodinny-dum
stav: overeno
---

## Postup
1. **Předmět díla:** přesně odkazem na DPS (číslo a datum), výkaz výměr a povolení stavby; výslovně
   uvést, co *není* předmětem (přípojky, terénní úpravy, oplocení, kuchyně…). Doklady, které má
   zhotovitel předat (revize, prohlášení o vlastnostech, dokumentace skutečného provedení, podklady
   pro PENB a kolaudaci).
2. **Cena:**
   - *Pevná cena* (§ 2620 odst. 1) – žádná strana nemůže žádat změnu kvůli jiným nákladům; změna jen
     soudem při zcela mimořádné nepředvídatelné okolnosti (odst. 2); neplatí, převzala-li některá strana nebezpečí změny okolností nebo
     prohlásila-li předem, že okolnost nenastane. Pozor, aby smlouva nepřenesla toto nebezpečí na vás.
   - *Cena podle rozpočtu* – zaručená úplnost rozpočtu (§ 2621 odst. 2) chrání před vícepracemi;
     u rozpočtu "bez záruky úplnosti / nezávazného" (§ 2622) může zhotovitel žádat navýšení, objednatel
     může při navýšení o více než 10 % odstoupit.
   - *Cena odhadem* (§ 2612) – pro stavebníka nejrizikovější.
   - Ujednat inflační doložku (pokud vůbec), postup u změn a víceprací (jen písemný dodatek před
     provedením) a DPH (12 % u RD do 350 m2 podlahové plochy – viz sekce DPH).
3. **Harmonogram a platby:** termíny etap (hrubá stavba, střecha, okna, TZB, dokončení) s vazbou na
   fakturaci po skutečně provedených částech (právo na zaplacení vzniká provedením díla, při přejímání po částech za každou část – § 2610) a na čerpání
   úvěru. Neujednají-li strany zálohy, může zhotovitel při provádění díla po částech nebo se značnými náklady žádat přiměřenou část odměny podle
   vynaložených nákladů (§ 2611); proto zálohy výslovně omezte a velké zálohy dopředu nesjednávejte.
4. **Zádržné a zajištění:** zádržné z každé faktury uvolňované po převzetí bez vad a nedodělků
   a část po uplynutí záruky (výše dle dohody); případně bankovní záruka za provedení / za záruční
   vady; pojištění odpovědnosti a stavebně-montážní pojištění zhotovitele; smluvní pokuty za
   prodlení s termíny a s odstraněním vad.
5. **Kontrolní dny a TDS:** právo objednatele kontrolovat stavbu na ujednaných stupních (§ 2626) –
   zakrývané konstrukce (základy, izolace, hydroizolace, rozvody). Postup při skrytých překážkách
   (§ 2627).
6. **Převzetí a vady:** převzetí stavby nelze odmítnout pro ojedinělé drobné vady (§ 2628); proto
   protokol s výhradami a lhůtami. Skrytou vadu lze vytknout nejpozději do 5 let od převzetí
   (§ 2629 odst. 1); u spotřebitele se vada projevená do 2 let od převzetí presumuje (§ 2629 odst. 3).
   Smluvní záruka (např. 60 měsíců) běží od předání (§ 2619). Nebezpečí škody nese zhotovitel do
   předání (§ 2624). Za vady ručí společně se zhotovitelem i poddodavatel, projektant a dozor (§ 2630).
7. **Veřejnoprávní povinnosti:** kdo vede stavební deník, kdo je stavbyvedoucí, kdo zajišťuje
   koordinátora BOZP (je-li třeba), zařízení staveniště, odpady. Zhotovitel je ze zákona povinen zajistit stavbyvedoucího nebo stavební dozor (§ 163 odst. 1 písm. c) a vést stavební deník nebo jednoduchý záznam o stavbě (§ 163 odst. 2 písm. d); stavebník oznámí stavebnímu úřadu zhotovitele, resp. při svépomoci stavbyvedoucího (§ 160 odst. 2 písm. c)), proto je smlouva má zhotoviteli výslovně uložit. Uzavřít smlouvu s odkládací
   podmínkou nabytí právní moci povolení a schválení úvěru.

## Varianty
- **Generální dodavatel:** jedna smlouva o dílo na celou stavbu.
- **Dům na klíč / typový dům:** smlouva často zahrnuje i projekt (část díla s nehmotným výsledkem,
  § 2631 a násl.) – rozdělit cenu a termíny na projekt a stavbu, ošetřit odstoupení po projektové fázi
  a práva k dokumentaci; pozor na vysoké zálohy na výrobu prefabrikátů (zajistit bankovní zárukou).
- **Svépomoc:** samostatné smlouvy o dílo s dílčími dodavateli + smlouva se stavbyvedoucím;
  přesně definovat rozhraní prací a odpovědnost za navazující konstrukce.

## Spotřebitelská práva stavebníka
- Je-li stavebník fyzická osoba mimo podnikání a zhotovitel podnikatel, jde o spotřebitelskou smlouvu (§ 1810). Ujednání zakládající významnou
  nerovnováhu v neprospěch spotřebitele jsou zneužívající (§ 1813).
- **Právo odstoupit do 14 dnů podle § 1829 se na smlouvu o dílo na výstavbu nového domu nevztahuje.** Pododdíl o smlouvách uzavíraných distančním způsobem
  a mimo obchodní prostory (§ 1820–1840, v něm i § 1829 a § 1837) se podle **§ 1840 písm. e)** nepoužije na smlouvu, jejímž předmětem je výstavba nové budovy
  a podstatná přestavba budovy. Platí to i když smlouvu podepíšete doma nebo na stavbě.).
- Ustanovení § 1829, § 1837 písm. a), d) (služby poskytnuté v plném rozsahu; zboží vyrobené podle požadavků spotřebitele) a § 1818 se tedy uplatní jen na
  **menší zakázky**, které nejsou výstavbou nové budovy ani podstatnou přestavbou (např. dílčí stavební práce na hotovém domě, samostatná dodávka oken nebo kuchyně
  s montáží) uzavřené mimo obchodní prostory nebo na dálku. U nich lze odstoupit do 14 dnů (§ 1829 odst. 1) bez uvedení důvodu a postihu (§ 1818); právo zaniká u služeb
  v plném rozsahu poskytnutých (§ 1837 písm. a), u plnění za úplatu jen při předchozím výslovném souhlasu a poučení) a u zboží vyrobeného podle vašich požadavků (§ 1837 písm. d)).
  Od 1. 1. 2027 přibude u smluv uzavřených on-line povinnost tlačítka pro odstoupení (§ 1830a, v textu k 1. 1. 2027).
- Ustanovení § 1858 (zvláštní podpis ujednání o odstoupení a zákazu záloh) patří k úpravě dočasného užívání ubytovacího zařízení a rekreačních služeb (§ 1852 a násl.),
  ne ke smlouvě o dílo, proto se neuvádí.
- Při jednání v kanceláři zhotovitele ani u výstavby nového domu toto zákonné právo nevzniká; odstoupení pak jen dle smlouvy nebo zákona (např. § 2612, § 2622 odst. 3, § 2627).

## DPH
- Sazby daně jsou 21 % (základní) a 12 % (snížená) (§ 47 odst. 1); stejné znění platí i od 1. 1. 2027 (porovnáno s verzí k tomuto dni).
- Snížená sazba 12 % se uplatní na stavební a montážní práce spojené s výstavbou stavby pro sociální bydlení (§ 49 odst. 1), kterou je rodinný dům s podlahovou plochou
  nejvýše 350 m2 (§ 48a odst. 1 písm. b)); rodinným domem je stavba zapsaná v registru územní identifikace se způsobem využití rodinný dům, nebo u nezapsané stavby
  taková, u níž lze důvodně předpokládat takový zápis (§ 48 odst. 3).
- Podlahová plocha se počítá podle vyhlášky č. 163/2025 Sb. (§ 48a odst. 6): součet ploch místností a prostorů uvnitř obvodové konstrukce, bez půdy, lodžií, schodišť a výtahových
  šachet (§ 2), místnost měřená po vnitřním líci stěn, u šikmých stropů ve výšce 1,2 m nad podlahou (§ 3 odst. 1), galerie od světlé výšky 2,3 m se počítá (§ 3 odst. 2).
  Plochu proto nechte vypočítat projektantem před podpisem smlouvy a doložte ji v ní.

## Nejistoty
- Obvyklá výše zádržného, záruky a smluvních pokut je jen smluvní praxe, bez zákonného základu; konkrétní čísla neuvádíme.
- Kde přesně končí „výstavba nové budovy a podstatná přestavba budovy“ (§ 1840 písm. e)) u hraničních zakázek (přístavba, rozsáhlá rekonstrukce, dodávka montované konstrukce bez stavby) je
  právní výklad; judikaturu jsem neověřoval, v případě pochybností doporučujeme právníka.
- Zda zhotovitel u konkrétní stavby správně uplatní 12 % (hranice 350 m2 podle vyhlášky 163/2025 Sb.) je věcí smlouvy a posouzení plochy; ujednejte, kdo nese riziko doměření daně.
