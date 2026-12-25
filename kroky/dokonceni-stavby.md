---
id: dokonceni-stavby
nazev: Dokončení stavebních prací a převzetí díla
faze: realizace
popis: >
  Zhotovitel (nebo stavebník při svépomoci) dokončí stavbu podle ověřené dokumentace,
  zapíše dokončení do stavebního deníku a předá dílo stavebníkovi předávacím protokolem
  se soupisem vad a nedodělků; spolu s dílem předá originál stavebního deníku a doklady.
  Drobné změny proti projektu se evidují jako nepodstatné odchylky (posoudí je stavební
  úřad až při kolaudaci); ostatní změny vyžadují změnu povolení ještě před dokončením.
vstupy:
  - Pravomocné povolení stavby (rozhodnutí o povolení záměru)
  - Ověřená dokumentace pro povolení stavby a dokumentace pro provádění stavby (je-li)
  - Stavební deník (u RD nestačí jednoduchý záznam o stavbě, § 166 odst. 1)
  - Protokoly o zkouškách a zprávy o výchozích revizích z průběhu stavby a přípojek
vystupy:
  - Dokončená stavba
  - Předávací protokol (zhotovitel → stavebník) se soupisem vad a nedodělků
  - Seznam nepodstatných odchylek od dokumentace pro povolení
  - Doklady o vlastnostech použitých výrobků (prohlášení o vlastnostech, certifikáty)
  - Originál stavebního deníku předaný stavebníkovi
  - Průvodní dokumentace vyhrazených elektrických zařízení odpovídající skutečnému provedení a zpráva o výchozí revizi
zavisi_na:
  - provedeni-stavby
  - kontrolni-prohlidky-stavby   # jen pokud je povolení stanoví
  - pripojka-elektro
  - pripojky-vody-a-kanalizace
  - pripojka-plynu               # volitelné
  - zmena-povoleni               # volitelné, jen při změně záměru před dokončením
zdroje:
  - nazev: Zákon č. 283/2021 Sb., stavební zákon – povinnosti stavebníka, uchování a předání dokladů
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 160 odst. 2, § 161 odst. 1"
  - nazev: Zákon č. 283/2021 Sb. – stavební deník, předání originálu, uchování vlastníkem
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 166 odst. 1 a 3, § 167 písm. c) a d) (od 1. 1. 2027 § 167 odst. 1)"
  - nazev: Zákon č. 283/2021 Sb. – nepodstatné odchylky (vymezení a posouzení při kolaudaci)
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 224 odst. 3, § 233 odst. 2"
  - nazev: Nařízení vlády č. 190/2022 Sb. – předání průvodní dokumentace a zprávy o výchozí revizi odběrateli
    url: https://e-sbirka.gov.cz/sb/2022/190
    paragraf: "§ 6 odst. 3"
  - nazev: MMR – Kolaudační řízení krok za krokem (příručka ISSŘ)
    url: https://mmr.gov.cz/getmedia/c10337e2-1290-415e-8d71-d47ebfd2d064/Kolaudacni-rizeni-krok-za-krokem_1.pdf.aspx?ext=.pdf
    paragraf: ""
planovane_zmeny:
  - popis: >
      Novela 215/2026 Sb. (čl. I bod 486) mění vymezení nepodstatných odchylek (§ 224 odst. 3): místo zásahu do
      nosných konstrukcí a způsobu užívání rozhoduje mechanická odolnost a stabilita a účel užívání; nově
      zahrnuje i „jiné nepodstatné změny“.
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: >
      U rodinného domu už zákon nevyžaduje dokumentaci pro provádění stavby (§ 160 odst. 2 písm. a), čl. I body
      365 a 366 novely 215/2026 Sb.). Do 31. 12. 2026 je povinná.
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 7
  obvykle: 21
  max: 60
  poznamka: Odstranění vad a nedodělků, finální úklid, předávací protokol a sestavení dokladů; vlastní
    dokončovací práce jsou v kroku provedeni-stavby. Závisí na rozsahu vad a součinnosti zhotovitele.
  zdroj: https://e-sbirka.gov.cz/sb/2021/283
naklady:
  - polozka: Převzetí díla, odstranění drobných vad a nedodělků, závěrečný úklid
    typ: jine
    min: 0
    max: 50000
    poznamka: Odstranění vad je obvykle na náklady zhotovitele; částka je jen odhad za úklid a drobné
      práce navíc. Často se zadržuje část ceny díla jako pojistka.
    zdroj: https://www.nejremeslnici.cz/blog/kolik-stoji-stavba-domu-cena-za-jednotlive-casti-stavby/
stav: overeno
---

## Poznámky
- Stavební deník vede zhotovitel; po dokončení předá originál stavebníkovi, u elektronického deníku ho předá
  strojově čitelně nebo zajistí přístup na 10 let (§ 166 odst. 3). Vlastník ho uchovává 10 let od právní moci
  kolaudačního rozhodnutí (§ 167 písm. c). Viz krok stavebni-denik.
- Stavebník uchovává od zahájení do dokončení všechny povinné doklady a dokumentace a není-li vlastníkem, předá
  je vlastníkovi nejpozději po dokončení nebo kolaudaci (§ 161 odst. 1). Vlastník uchovává ověřenou dokumentaci,
  dokumentaci pro provádění stavby, dokumentaci s vyznačením odchylek, rozhodnutí a další doklady po celou dobu
  trvání stavby (§ 167 písm. d), od 1. 1. 2027 § 167 odst. 1 písm. d)).
- Nepodstatné odchylky vymezuje § 224 odst. 3. Do 31. 12. 2026 nesmí měnit půdorys, výšku ani způsob užívání, zasahovat
  do nosných konstrukcí a ovlivnit požární bezpečnost; od 1. 1. 2027 platí upravené znění (viz krok provedeni-stavby);
  stavební úřad nebo autorizovaný inspektor je posoudí při kolaudaci a uvede v kolaudačním rozhodnutí (§ 233 odst. 2).
- Stavba se posuzuje podle požadavků na výstavbu a norem platných ke dni podání žádosti o povolení záměru (§ 233 odst. 3),
  takže zrušení vyhlášky 146/2024 Sb. od 1. 1. 2027 na již povolené stavby nedopadá.
- Předávací protokol a soupis vad jsou smluvní dokumenty (občanský zákoník, smlouva o dílo), stavební zákon je nepředepisuje.
