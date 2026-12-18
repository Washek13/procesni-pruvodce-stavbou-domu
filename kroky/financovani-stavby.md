---
id: financovani-stavby
nazev: Financování stavby (hypotéka, stavební spoření, vlastní zdroje)
faze: priprava
popis: >
  Zajištění peněz na stavbu: kombinace vlastních zdrojů, hypotéky na výstavbu čerpané podle postupu prací,
  případně úvěru ze stavebního spoření. Banka posuzuje bonitu, zástavu a rozpočet; hypotéku je třeba sjednat
  dříve, než se podepíše smlouva o dílo.
vstupy:
  - Záměr a zadání stavby (velikost, standard, rozpočet)
  - Rozpočet stavby včetně rezervy
  - Doklady o příjmech a závazcích, výpis z katastru (pozemek jako zástava), znalecký odhad
  - Pravomocné stavební povolení nebo jeho očekávaný termín (banka je potřebuje nejpozději k čerpání)
  - Dokumentace, harmonogram prací, smlouva o dílo nebo nabídka zhotovitele
vystupy:
  - Schválená a podepsaná úvěrová smlouva (limit, doba čerpání, zástava)
  - Plán čerpání vlastních a cizích zdrojů v čase
  - Podklady pro výběr zhotovitele (rozpočet financování) a smlouvu o dílo
zavisi_na:
  - zamer-a-zadani
  - rozpocet-stavby
zdroje:
  - nazev: "ČNB – záznam z jednání bankovní rady o finanční stabilitě 4. 6. 2026 (LTV 80 %/90 % ponecháno, DTI a DSTI zůstávají deaktivované)"
    url: https://www.cnb.cz/cs/financni-stabilita/rozhodnuti-bankovni-rady-cnb/Rozhodnuti-bankovni-rady-CNB-v-oblasti-financni-stability-1780578000000/?tab=record
    paragraf: ""
  - nazev: "ČNB – Stanovení horní hranice úvěrových ukazatelů LTV, DSTI a DTI (aktuální nastavení)"
    url: https://www.cnb.cz/cs/financni-stabilita/makroobezretnostni-politika/stanoveni-horni-hranice-uverovych-ukazatelu/
    paragraf: ""
  - nazev: "ČNB – tisková zpráva z 27. 11. 2025, doporučení k investičním hypotékám od 1. 4. 2026 (LTV 70 %, DTI 7); vlastní bydlení beze změny"
    url: https://www.cnb.cz/cs/cnb-news/tiskove-zpravy/CNB-doporucuje-prisnejsi-limity-pro-investicni-hypoteky.-Kapitalove-rezervy-se-nemeni/
    paragraf: ""
  - nazev: "Zákon č. 6/1993 Sb., o České národní bance – závazné horní hranice úvěrových ukazatelů"
    url: https://e-sbirka.gov.cz/sb/1993/6
    paragraf: "§ 45a, § 45b"
  - nazev: "Zákon č. 257/2016 Sb., o spotřebitelském úvěru – úvěr na bydlení (výstavba), ocenění zajištění, doba na rozmyšlenou, předčasné splacení"
    url: https://e-sbirka.gov.cz/sb/2016/257
    paragraf: "§ 2 odst. 2 písm. b); § 83; § 111; § 113 odst. 3; § 117, § 117a"
  - nazev: "Zákon č. 586/1992 Sb., o daních z příjmů – odpočet úroků z úvěru na bytové potřeby (limit 150 000 Kč)"
    url: https://e-sbirka.gov.cz/sb/1992/586
    paragraf: "§ 15 odst. 3 a 4"
  - nazev: "Zákon č. 96/1993 Sb., o stavebním spoření a státní podpoře stavebního spoření – bytové potřeby, státní podpora, výplata"
    url: https://e-sbirka.gov.cz/sb/1993/96
    paragraf: "§ 5, § 6 odst. 1 písm. a), § 10 odst. 2, § 12 odst. 2"
  - nazev: "KB – Hypotéka na stavbu domu (podklady a čerpání) – bankovní praxe, sekundární zdroj"
    url: https://www.kb.cz/cs/clanky/hypoteky/hypoteka-na-stavbu-domu
    paragraf: ""
  - nazev: "Banky.cz – Hypotéka na stavbu domu – bankovní praxe, sekundární zdroj"
    url: https://www.banky.cz/clanky/hypoteka-na-stavbu-domu/
    paragraf: ""
stav: rozpracovano
---

> Navazuje na fázi pozemek: předschválení financování a případný úvěr na koupi pozemku řeší kroky [financovani-koupe](financovani-koupe.md) a [uverova-a-zastavni-smlouva](uverova-a-zastavni-smlouva.md). Úvěr na stavbu se často sjednává jako navýšení nebo druhá tranše téhož úvěru.

## Postup
1. **Spočítat vlastní zdroje a splácení.** Z rozpočtu (včetně rezervy) odečtěte vlastní peníze, zbytek je potřeba úvěr.
   Odhad ověřte u více bank a nezávislého poradce; porovnávejte RPSN a poplatky za čerpání a nečerpání. Úvěr na výstavbu domu zajištěný
   nemovitostí je spotřebitelský úvěr na bydlení (§ 2 odst. 2 písm. a), b) bod 2 zákona 257/2016 Sb.).
2. **Limity ČNB (stav k 12/2026).** LTV, DTI a DSTI jsou makroobezřetnostní nástroje ČNB: horní hranice stanovené ČNB opatřením obecné povahy podle § 45b jsou pro poskytovatele závazné (§ 45a odst. 1 zákona č. 6/1993 Sb., nesmí úvěr s jejich překročením poskytnout; výjimka do 5 % objemu úvěrů za čtvrtletí), vedle toho ČNB vydává nezávazná doporučení (např. pro investiční hypotéky).
   - **LTV pro vlastní bydlení:** max. 80 %, žadatelé do 36 let max. 90 %, s 5% objemovou výjimkou (stránka ČNB k úvěrovým ukazatelům).
     Bankovní rada to na jednání 4. 6. 2026 ponechala beze změny.
   - **DTI a DSTI:** zůstávají deaktivované (záznam z jednání 4. 6. 2026: „Zákonné horní hranice DTI a DSTI zůstávají nadále deaktivované“;
     tisková zpráva z 27. 11. 2025 totéž). Banky mají vlastní interní limity, ve výpočtu bonity proto počítejte s konzervativním DSTI.
   - **Investiční nemovitost** (třetí a další nemovitost, nemovitost k pronájmu): doporučení LTV max. 70 %, DTI max. 7 od 1. 4. 2026
     (tisková zpráva 27. 11. 2025). RD pro vlastní bydlení se netýká. Zástava se hodnotí cenou obvyklou nebo tržní hodnotou (§ 113 odst. 3
     zákona 257/2016 Sb.); u rozestavěné stavby podle stavu.
   - Zasedání ČNB 10. 9. a 25. 11. 2026: výsledek jsem v primárním zdroji nenašel (viz Nejistoty).
3. **Hypotéka na výstavbu (čerpání podle postupu stavby).**
   - Banka vyžaduje kromě běžných dokladů (ID, příjmy, účel) **podrobný položkový rozpočet** (obvykle s rezervou), **harmonogram prací,
     projektovou dokumentaci a stavební povolení** (KB, Banky.cz – sekundární zdroje, praxe bank se liší). Smlouvu o dílo banka často chce
     při čerpání a platby jdou přímo zhotoviteli.
   - Peníze se uvolňují postupně: na faktury / dílčí protokoly zhotovitele nebo u svépomoci podle protokolů o stavu stavby, které vypracuje
     technik či odhadce banky (poplatek orientačně jednotky tisíc Kč, dle sekundárních zdrojů cca 1 500 Kč; ověřte v bance).
   - Úrok se obvykle platí jen z načerpané části; po konci čerpání začíná plné splácení. Doba čerpání bývá až cca 24 měsíců s možností
     prodloužení (sekundární zdroj). Při nedočerpání mohou být sankce, při změně rozpočtu informujte banku.
   - Pozemek obvykle slouží jako zástava; pokud už je zaplacen z vlastních zdrojů, je to výhodné pro LTV.
   - **Práva spotřebitele při sjednání:** před podpisem musí banka poskytnout předsmluvní informace (§ 94–100), návrh smluvních podmínek úvěru na bydlení
     nesmí během 14 dní změnit ani odvolat (doba na rozmyšlenou, § 111). Platí-li banka za ocenění nemovitosti, musíte dostat jeho výsledek
     a odůvodnění (§ 83 odst. 2); před podpisem smlouvy nemá banka nárok na odměnu kromě nákladů na ocenění a poplatků (§ 83 odst. 1).
     Zákonné 14denní odstoupení po uzavření smlouvy (§ 118) se na úvěr na bydlení nevztahuje (§ 118 je jen pro úvěr jiný než na bydlení).
   - **Předčasné splacení (§ 117):** spotřebitel může úvěr zcela nebo zčásti splatit kdykoli (odst. 1). Banka nesmí požadovat náhradu nákladů mimo jiné,
     pokud se splácí v období bez fixace, do 3 měsíců po oznámení nové sazby, při úmrtí, dlouhodobé nemoci či invaliditě, při prodeji nemovitosti
     či vypořádání SJM po 24 měsících od uzavření smlouvy, nebo do 25 % jistiny během 1 měsíce před výročím smlouvy (odst. 3). Jinak je náhrada
     u úvěru na bydlení omezena na účelně vynaložené náklady (správní náklad max. 1 000 Kč plus úrokový rozdíl, § 117a) a nejvýše 0,25 % z předčasně
     splacené částky za každý započatý rok do konce fixace, max. 1 % (odst. 4–5). Banka musí na žádost vyčíslit dlužnou částku a náhradu (odst. 6).
4. **Odpočet úroků z daně z příjmů (§ 15 odst. 3, 4 zákona 586/1992 Sb.).** Zaplacené úroky z hypotéky nebo z úvěru ze stavebního spoření,
   použité na bytové potřeby, lze odečíst od základu daně; limit je 150 000 Kč ročně za všechny úvěry poplatníků v téže společně hospodařící
   domácnosti, při placení jen část roku nejvýše 1/12 za měsíc (odst. 4). U výstavby lze odpočet uplatnit za roky, kdy poplatník dům (po splnění
   povinností podle stavebního zákona) užívá k vlastnímu trvalému bydlení (nebo k bydlení manžela, potomků, rodičů, prarodičů obou manželů);
   výstavba musí být zahájena do 4 let od nabytí pozemku, jinak nárok zaniká a dosud uplatněné odpočty se doplatí (odst. 4). Úroky se snižují o státní
   příspěvek; nelze při použití pro činnost zakládající příjem ze samostatné činnosti nebo pro nájem (odst. 3). V platném znění k 18. 12. 2026
   i k 1. 1. 2027 je limit stále 150 000 Kč. Pro účely daňového přiznání si vyžádejte od banky potvrzení o zaplacených úrocích.
5. **Stavební spoření.** Státní podpora činí 5 % z uspořené částky za rok, max. z 20 000 Kč, tedy max. 1 000 Kč ročně (§ 10 odst. 2 zákona
   96/1993 Sb.); zálohy se vyplatí, pokud účastník 6 let nenakládal s uspořenou částkou, nebo do 6 let uzavřel smlouvu o úvěru ze stavebního spoření
   a použil uspořené peníze, úvěr i zálohy na bytové potřeby (§ 12 odst. 2). Výstavba rodinného domu je bytová potřeba (§ 6 odst. 1 písm. a)).
   Čekací doba na úvěr min. 24 měsíců od počátku spoření (§ 5 odst. 4), nebo úvěr do cílové částky bez nároku (§ 5 odst. 5, tzv. překlenovací).
   Smysl má hlavně jako doplněk, nikoli hlavní zdroj. Případná změna podpory pro 2027 mi v primárních zdrojích nevyšla.
6. **Dotace.** Pro novostavbu RD na zelené louce NZÚ nelze počítat (viz krok dotace-nzu); s dotací do rozpočtu nepočítejte.
7. **Načasování.** Hypotéku řešte před podpisem smlouvy o dílo (smlouva o dílo na financování navazuje) a tak, aby čerpání odpovídalo
   platebnímu kalendáři zhotovitele. Platnost schválení úvěru bývá omezená, hlídejte ji vůči termínu stavebního povolení.

## Varianty
- **Vlastní zdroje:** žádné úroky, ale kapitál vázán; ponechte rezervu mimo stavbu. Odpočet úroků odpadá.
- **Hypotéka na výstavbu:** nejčastější; čerpání podle postupu prací, zajištění pozemkem a rozestavěnou stavbou.
- **Stavební spoření / úvěr ze SS:** doplněk; dlouhé spoření, nižší objemy.
- **Kombinace:** typicky vlastní zdroje + hypotéka + ze SS část.

## Nejistoty
- Výsledek zasedání bankovní rady ČNB 10. 9. a 25. 11. 2026 jsem v primárním zdroji nenašel (stránka s rozhodnutími ve výpisu prázdná); poslední
  ověřený stav je 4. 6. 2026. Před žádostí ověřte na cnb.cz.
- Informace o dokumentech, čerpání, délce čerpání a poplatku za protokol vycházejí z bankovních a zprostředkovatelských webů; banky se liší.
- Sazby úroků a nabídky stavebních spořitelen k 12/2026 jsem neověřoval.
- Případná změna státní podpory stavebního spoření nebo odpočtu úroků od roku 2027: v e-Sbírce k 1. 1. 2027 beze změny, další návrhy jsem nenašel.
- Podmínky daňového odpočtu u konkrétní situace (spoluvlastnictví, společná domácnost) konzultujte s poradcem; výše je výklad textu zákona.
