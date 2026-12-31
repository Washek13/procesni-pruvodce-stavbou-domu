---
id: rezervacni-smlouva
nazev: Rezervační smlouva nebo smlouva o smlouvě budoucí (volitelné)
faze: pozemek
popis: >
  Volitelný krok. Pokud prověrky nebo vyřízení úvěru potrvají, kupující si pozemek zajistí
  rezervační smlouvou (typicky s realitní kanceláří, za rezervační poplatek) nebo smlouvou
  o smlouvě budoucí kupní přímo s vlastníkem. Smlouva by měla obsahovat podmínky, za kterých
  lze odstoupit a dostat zálohu zpět (např. nevhodný územní plán, zamítnutý úvěr).
vstupy:
  - Vybraný pozemek a ověřený vlastník z katastru
  - Případně výsledky dosavadních prověrek (územní plán, sítě, rizika)
vystupy:
  - Podepsaná rezervační smlouva nebo smlouva o smlouvě budoucí kupní
  - Zaplacená rezervační záloha (ideálně do úschovy)
zavisi_na:
  - overeni-katastru
zdroje:
  - nazev: Zákon č. 89/2012 Sb., občanský zákoník – smlouva o smlouvě budoucí
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1785–1788"
  - nazev: Zákon č. 89/2012 Sb. – nepojmenované smlouvy
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1746 odst. 2"
  - nazev: Zákon č. 89/2012 Sb. – záloha, závdavek, odstupné
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 1807–1809"
  - nazev: Zákon č. 89/2012 Sb. – písemná forma převodu nemovité věci
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 560, § 561 odst. 2"
  - nazev: Zákon č. 39/2020 Sb., o realitním zprostředkování – úschova, zákaz zavazovat spotřebitele, zálohy
    url: https://e-sbirka.gov.cz/sb/2020/39
    paragraf: "§ 2 písm. c), § 4, § 14, § 19 odst. 3"
doba:
  min: 1
  obvykle: 5
  max: 14
  volitelne: true
  poznamka: Sepsání a podpis smlouvy; u realitní kanceláře dny, u smlouvy o smlouvě budoucí s vlastníkem
    a právníkem déle. Volitelný krok.
  zdroj: https://e-sbirka.gov.cz/sb/2012/89
naklady:
  - polozka: Rezervační záloha (započítává se do kupní ceny, jde o zálohu, ne o náklad)
    typ: jine
    min: 10000
    max: 100000
    volitelne: true
    poznamka: Výše je dohodou; obvykle jednotky až desítky tisíc Kč nebo cca 1–5 % kupní ceny. Odhad z
      praxe, bez konkrétního ceníku. Při neuzavření koupě může propadnout.
    zdroj: https://e-sbirka.gov.cz/sb/2020/39
  - polozka: Advokátní sepsání smlouvy o smlouvě budoucí kupní
    typ: sluzba
    min: 3000
    max: 10000
    volitelne: true
    poznamka: Odhad podle ceníků advokátů na kupní smlouvy (7 000 Kč + DPH a výše); smlouva o smlouvě
      budoucí bývá jednodušší.
    zdroj: https://www.aksmarda.cz/rady-a-tipy/kolik-stoji-prevod-nemovitosti/
stav: overeno
---

## Co je co
- „Rezervační smlouva“ není v zákoně zvláštní typ; jde o nepojmenovanou smlouvu (§ 1746
  odst. 2 OZ). Zákon o realitním zprostředkování rezervační smlouvu výslovně neupravuje.
- Smlouva o smlouvě budoucí: strana se zavazuje po vyzvání v ujednané lhůtě, jinak do jednoho
  roku, uzavřít budoucí smlouvu, jejíž obsah je ujednán alespoň obecným způsobem (§ 1785 OZ).
  Oprávněná strana musí vyzvat včas, jinak povinnost zaniká (§ 1788 odst. 1). Nesplní-li
  zavázaná strana, obsah určí soud nebo určená osoba (§ 1787). Při podstatné změně okolností
  povinnost zaniká (§ 1788 odst. 2).

## Tipy
- Rezervační smlouva s realitní kanceláří zavazuje hlavně kancelář (nenabízet pozemek
  jiným), ne vlastníka. Silnější je smlouva o smlouvě budoucí s vlastníkem.
- Smlouvu o smlouvě budoucí na nemovitost doporučujeme uzavřít písemně a dostatečně určit obsah
  budoucí kupní smlouvy (cena, pozemek, lhůta). Kupní smlouva na nemovitost musí mít písemnou
  formu s projevy stran na téže listině (§ 2128 odst. 1, § 560, § 561 odst. 2 OZ).
- Co strana zaplatí před uzavřením smlouvy, je podle vyvratitelné domněnky záloha (§ 1807 OZ: „má se za to“). Chcete-li, aby šlo o závdavek
  nebo odstupné, ujednejte to výslovně: kdo závdavek dal a smlouva se nesplní z jeho příčiny,
  přichází o něj; nesplní-li ten, kdo jej přijal, může druhá strana žádat dvojnásobek, nebo splnění
  dluhu či náhradu škody (§ 1808 odst. 2); je-li závdavek odstupným a od smlouvy odstoupí příjemce,
  vrací dvojnásobek (§ 1809).
  Kdy a za jakých podmínek se záloha vrací, sepište.
- Ochrana podle zákona 39/2020 Sb. se týká „zájemce“, tj. toho, kdo s realitní kanceláří uzavřel
  smlouvu o realitním zprostředkování (§ 2 písm. c)); typicky je to prodávající, kupující jen tehdy, pokud si
  kancelář sám najal. Zájemce-spotřebitele nelze ve smlouvě o realitním zprostředkování zavázat
  k uzavření realitní smlouvy ani smlouvy o uzavření budoucí realitní smlouvy (§ 14) a záloha na
  provizi ujednaná se zájemcem-spotřebitelem nesmí činit více než dvě třetiny provize (§ 19 odst. 3).
  Na rezervační smlouvu kupujícího s kanceláří, která zastupuje prodávajícího, se tato ustanovení
  přímo nevztahují. Realitní kancelář smí nabízet úschovu jen přes banku, notáře,
  advokáta, nebo soudního exekutora (§ 4 odst. 1), případně vlastní úschovu na písemnou žádost
  zájemce na samostatné listině a za dalších podmínek § 4 odst. 2 (mj. samostatný účet úschovy).
- Sjednejte odkládací nebo rozvazovací podmínky: zastavitelnost podle ÚP, schválení úvěru,
  výmaz zástavních práv, u části parcely vyhotovení a potvrzení geometrického plánu (dělení pozemku
  se nepovoluje, viz [deleni-sceleni-pozemku](deleni-sceleni-pozemku.md)).

## Otevřená otázka
- Zda smlouva o smlouvě budoucí na převod nemovitosti sama vyžaduje formu podle § 560 OZ,
  z textu § 1785–1788 neplyne; v praxi se uzavírá písemně (doporučeno).
