---
id: stavbyvedouci-a-dozor
nazev: Stavbyvedoucí, dozory a BOZP před nástupem na stavbu
faze: realizace
popis: >
  U rodinného domu musí provádění stavby odborně vést stavbyvedoucí, a to i při svépomoci
  (§ 159 odst. 2 stavebního zákona). Stavbyvedoucí je autorizovaná osoba ČKAIT nebo ČKA.
  Technický dozor stavebníka (TDS) a dozor projektanta jsou u soukromého RD volitelné, ale
  doporučené, zvlášť při čerpání úvěru nebo stavbě po profesích. Před nástupem na stavbu se
  posoudí povinnosti BOZP (koordinátor, oznámení inspektorátu práce, plán BOZP) a pojištění stavby.
vstupy:
  - Smlouva o dílo se zhotovitelem, nebo rozhodnutí stavět svépomocí (smlouva-o-dilo)
  - Pravomocné povolení záměru, štítek a oznámení o ověření dokumentace pro povolení stavby (povoleni-zameru)
  - Ověřená dokumentace pro povolení stavby
vystupy:
  - Jméno stavbyvedoucího a číslo jeho autorizace; u svépomoci smlouva stavebníka se stavbyvedoucím
  - "Volitelně: smlouva s technickým dozorem stavebníka a/nebo dozorem projektanta"
  - Údaje pro oznámení zahájení stavby stavebnímu úřadu a pro stavební deník
  - "Posouzení BOZP: zda je nutný koordinátor, oznámení o zahájení prací na OIP a plán BOZP (u běžného RD obvykle ne)"
  - "Případně písemné určení koordinátora BOZP a oznámení o zahájení prací doručené OIP nejpozději 8 dnů před předáním staveniště"
  - Pojištění stavby (stavebně-montážní pojištění) a doložená pojistka odpovědnosti zhotovitele
zavisi_na:
  - smlouva-o-dilo
  - povoleni-zameru
zdroje:
  - nazev: Zákon č. 283/2021 Sb., stavební zákon – vybrané činnosti (odborné vedení provádění stavby)
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 155 písm. b)"
  - nazev: Zákon č. 283/2021 Sb. – stavební podnikatel, svépomoc a povinný stavbyvedoucí u staveb pro bydlení
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 159 odst. 1 a 2"
  - nazev: Zákon č. 283/2021 Sb. – stavebník (TDS, dozor projektanta), zhotovitel, stavbyvedoucí, stavební dozor
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 161 odst. 2 a 3, § 163 odst. 1 písm. c), § 164, § 165"
  - nazev: Zákon č. 360/1992 Sb., autorizační zákon – kdo smí vykonávat funkci stavbyvedoucího
    url: https://e-sbirka.gov.cz/sb/1992/360
    paragraf: "§ 17 písm. k), § 18 odst. 1 písm. i), § 19 písm. e)"
  - nazev: Zákon č. 309/2006 Sb., o zajištění dalších podmínek BOZP – koordinátor, výjimky, oznámení o zahájení prací, plán BOZP
    url: https://e-sbirka.gov.cz/sb/2006/309
    paragraf: "§ 14 odst. 1, 2 a 9, § 15 odst. 1 a 2"
  - nazev: Nařízení vlády č. 591/2006 Sb. – práce se zvýšeným ohrožením, kdy se zpracovává plán BOZP
    url: https://e-sbirka.gov.cz/sb/2006/591
    paragraf: "příloha č. 5"
planovane_zmeny:
  - popis: "Novela 215/2026 Sb.: svépomocí nelze od 1. 1. 2027 provádět stavby využívající obnovitelné zdroje energie a stavby vodních děl (nové znění § 159 odst. 2). U stavby pro bydlení zůstává povinný stavbyvedoucí; výjimka pro kulturní památky z věty druhé vypadla."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Stavební dozor vyžaduje od 1. 1. 2027 5 let praxe místo 3 (nové znění § 165 odst. 1). U RD se ale vždy vyžaduje stavbyvedoucí, takže změna se týká jen vedlejších staveb (např. garáž, oplocení) stavěných svépomocí."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 7
  obvykle: 14
  max: 45
  poznamka: Výběr stavbyvedoucího bývá součástí smlouvy o dílo; samostatně zabere týdny hledání a podpis
    smluv (TDS, pojištění stavby). Závisí na tom, zda stavbyvedoucího dodává zhotovitel.
  zdroj: https://e-sbirka.gov.cz/sb/2021/283
naklady:
  - polozka: Stavbyvedoucí při dodavatelské stavbě (součást ceny zhotovitele)
    typ: sluzba
    min: 0
    max: 0
    poznamka: Podle § 159 odst. 1 a § 163 ho zajišťuje zhotovitel, obvykle je zahrnut v ceně díla.
    zdroj: https://e-sbirka.gov.cz/sb/2021/283
  - polozka: Stavbyvedoucí při svépomoci (autorizovaná osoba, smlouva)
    typ: sluzba
    min: 80000
    max: 250000
    volitelne: true
    poznamka: Odhad za celou stavbu podle rozsahu návštěv; zdroj uvádí 75–150 tis. Kč za dozor u RD za
      cca 5 mil. Kč, stavbyvedoucí při svépomoci bývá dražší. Vysoká nejistota.
    zdroj: https://dostupnyadvokat.cz/blog/stavebni-dozor
  - polozka: Technický dozor stavebníka (volitelný, doporučený)
    typ: sluzba
    min: 50000
    max: 150000
    volitelne: true
    poznamka: Zdroj uvádí cca 75–150 tis. Kč za novostavbu RD kolem 5 mil. Kč (neověřeno jinde); závisí
      na četnosti kontrol a regionu.
    zdroj: https://dostupnyadvokat.cz/blog/stavebni-dozor
  - polozka: Stavebně-montážní pojištění (CAR) a pojištění odpovědnosti
    typ: sluzba
    min: 5000
    max: 25000
    volitelne: true
    poznamka: Pouze hrubý odhad (cca desetiny procenta hodnoty stavby), bez ověřeného zdroje; závisí na
      hodnotě stavby a pojišťovně.
    zdroj: https://e-sbirka.gov.cz/sb/2021/283
stav: overeno
---

## Role na stavbě
- **Stavbyvedoucí** (§ 164): odborně vede a řídí provádění stavby podle povolení a ověřené dokumentace,
  zajišťuje uspořádání staveniště, BOZP, dodržení požadavků na výstavbu a vytyčení tras technické
  infrastruktury na staveništi (§ 164 odst. 1 písm. f). Neodstraněné závady oznamuje stavebnímu úřadu
  a spolupracuje s TDS, dozorem projektanta a koordinátorem BOZP (§ 164 odst. 2).
  U dodavatelské stavby ho zajišťuje zhotovitel (§ 159 odst. 1, § 163 odst. 1 písm. c), u svépomoci stavebník
  (§ 159 odst. 2 věta poslední).
- **Kdo může být stavbyvedoucím u RD**: autorizovaný inženýr (§ 18 odst. 1 písm. i) nebo autorizovaný technik
  (§ 19 písm. e) autorizačního zákona) v příslušném oboru, typicky pozemní stavby. RD je jednoduchá stavba
  (příloha č. 2 odst. 1 písm. a) stavebního zákona), takže stavbu může vést i autorizovaný architekt
  (§ 17 písm. k). Autorizaci lze ověřit v seznamu ČKAIT nebo ČKA.
- **Stavební dozor** (§ 165): u RD nestačí, protože § 159 odst. 2 u staveb pro bydlení vyžaduje stavbyvedoucího.
- **Technický dozor stavebníka**: povinný jen u staveb z veřejných prostředků (§ 161 odst. 2). U RD je
  volitelný; hlídá kvalitu a soulad s dokumentací za stavebníka, kontroluje fakturaci a zakrývané konstrukce.
  Banky ho často vyžadují jako kontrolu čerpání.
- **Dozor projektanta**: povinný u vyhrazených staveb (§ 161 odst. 3), u RD volitelný.

## BOZP (zák. 309/2006 Sb.)
- **Koordinátor**: zadavatel stavby ho musí písemně určit, pokud na staveništi budou působit zaměstnanci více
  než jednoho zhotovitele (§ 14 odst. 1). Koordinátorem nesmí být zhotovitel ani stavbyvedoucí (§ 14 odst. 2).
  Koordinátor se **neurčuje** (§ 14 odst. 9) u staveb,
  a) u nichž nevzniká povinnost oznámení o zahájení prací podle § 15 odst. 1,
  b) které stavebník provádí sám pro sebe svépomocí,
  c) nevyžadujících povolení záměru, nebo
  d) sítí technické infrastruktury NN, plynu do 4 bar a elektronických komunikací.
- **Oznámení o zahájení prací** oblastnímu inspektorátu práce je povinné, když práce trvají déle než 30 pracovních
  dnů a současně na nich déle než 1 pracovní den pracuje víc než 20 osob, nebo když objem překročí 500 člověkodnů
  (§ 15 odst. 1). Doručuje se nejpozději 8 dnů před předáním staveniště a stejnopis se vyvěšuje u vstupu na staveniště.
- **Plán BOZP** je potřeba i u menších staveb, pokud se budou provádět práce z přílohy č. 5 NV 591/2006 Sb.
  (§ 15 odst. 2). U RD připadají v úvahu hlavně studnařské práce (bod 7), montáž těžkých prefabrikovaných dílů,
  např. stropních panelů nebo montovaného skeletu (bod 11), a výkop hlubší než 5 m (bod 1).

Prakticky: běžný RD (do 500 člověkodnů) oznámení ani koordinátora nepotřebuje, protože ho kryje výjimka
§ 14 odst. 9 písm. a). Pokud by stavba limit překročila a pracovalo by na ní víc firem, koordinátor povinný je.

Všechny tyto osoby mohou zapisovat do stavebního deníku (§ 166 odst. 2).

## Otevřené otázky
- Výklad § 15 odst. 2 zák. 309/2006 Sb. tam, kde se koordinátor neurčuje (§ 14 odst. 9), ale na stavbě se provádějí
  práce z přílohy č. 5 NV 591/2006 Sb.: plán zpracovává koordinátor, kterého ale stavba mít nemusí. Ověřit u SÚIP.
- Pojištění stavby není zákonná povinnost; jde o doporučení a obvyklý požadavek banky.
