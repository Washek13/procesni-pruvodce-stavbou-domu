---
id: pripojky-vody-a-kanalizace
nazev: Provedení přípojek vody a kanalizace, případně studny, jímky nebo ČOV
faze: realizace
popis: >
  Provedení zvolené varianty zásobování vodou a odkanalizování. Varianty – voda:
  (A) vodovodní přípojka, (B) vlastní studna. Varianty – splašky: (C) kanalizační přípojka,
  (D) bezodtoková jímka, (E/F) domovní ČOV s vypouštěním do povrchových nebo podzemních vod.
  Dešťová voda: vsakování, akumulace, nebo odvod do kanalizace. Přípojky pořizuje na své náklady
  stavebník a je jejich vlastníkem; vodoměr osazuje provozovatel vodovodu.
vstupy:
  - Rozhodnutí o povolení záměru (přípojky a vodní díla jsou jeho součástí), u studny a ČOV povolení k nakládání s vodami (povoleni-nakladani-s-vodami)
  - Vyjádření a technické podmínky vlastníka/provozovatele vodovodu a kanalizace (varianty A, C) (smlouvy-o-pripojeni)
  - Předané staveniště (zarizeni-staveniste), případně povolení zvláštního užívání komunikace pro výkop v silnici
vystupy:
  - "A: vodovodní přípojka po vodoměr, protokol o tlakové zkoušce, osazený vodoměr"
  - "B: vyhloubená studna, čerpací zkouška, rozbor vody"
  - "C: kanalizační přípojka, protokol o zkoušce vodotěsnosti, kontrola provozovatelem před zásypem"
  - "D–F: osazená jímka nebo ČOV, zkouška vodotěsnosti, doklady výrobce"
  - Smlouva o dodávce vody a odvádění odpadních vod (varianty A, C)
  - Geodetické zaměření přípojek před zásypem (podklad pro dokumentaci skutečného provedení)
zavisi_na:
  - smlouvy-o-pripojeni
  - zarizeni-staveniste
zdroje:
  - nazev: Zákon č. 274/2001 Sb., o vodovodech a kanalizacích – přípojky (vymezení, vlastnictví, náklady, údržba)
    url: https://e-sbirka.gov.cz/sb/2001/274
    paragraf: "§ 3 odst. 1, 2, 6 a 7"
  - nazev: Zákon č. 274/2001 Sb. – povinnost umožnit připojení, kdo hradí co, písemná smlouva a její obsah
    url: https://e-sbirka.gov.cz/sb/2001/274
    paragraf: "§ 8 odst. 5, 6, 16 a 17"
  - nazev: Vyhláška č. 428/2001 Sb. – osazení vodoměru provozovatelem
    url: https://e-sbirka.gov.cz/sb/2001/428
    paragraf: "§ 28 odst. 1"
  - nazev: Zákon č. 254/2001 Sb., vodní zákon – povolení k nakládání s vodami (studna, ČOV)
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 8 odst. 1 písm. b) a c), odst. 3 písm. i)"
  - nazev: Zákon č. 283/2021 Sb. – přípojky do 100 m jako drobné stavby, jinak jednoduché; studny a ČOV do 50 EO jako jednoduché stavby
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "příloha č. 1 odst. 1 písm. a) bod 32; příloha č. 2 odst. 1 písm. g), o), p)"
  - nazev: Vyhláška č. 31/1995 Sb. – zaměření podzemních vedení před zakrytím
    url: https://e-sbirka.gov.cz/sb/1995/31
    paragraf: "§ 13 odst. 3"
  - nazev: Nařízení vlády č. 591/2006 Sb. – studnařské práce jako práce se zvýšeným ohrožením (plán BOZP)
    url: https://e-sbirka.gov.cz/sb/2006/591
    paragraf: "příloha č. 5 bod 7"
planovane_zmeny:
  - popis: "Novela 215/2026 Sb.: stavby vodních děl nelze od 1. 1. 2027 provádět svépomocí (nové znění § 159 odst. 2 písm. b). Týká se studny a ČOV (vodní díla podle § 55 odst. 1 písm. c) a j) vodního zákona); vodovodní a kanalizační přípojka ani bezodtoková jímka vodním dílem nejsou (§ 3 odst. 1 a 2 zák. 274/2001 Sb., § 55 odst. 3 vodního zákona). U vsakovacího objektu viz Otevřené otázky."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 14
  obvykle: 30
  max: 90
  poznamka: Samotné provedení přípojek trvá dny až týdny; u studny, jímky či ČOV a při čekání na provozovatele
    (kontrola před zásypem, vodoměr) déle. Závisí na délce, terénu a vytížení firem.
  zdroj: https://e-sbirka.gov.cz/sb/2001/274
naklady:
  - polozka: Vodovodní přípojka (do 10–15 m, vč. vodoměrné šachty)
    typ: stavba
    min: 30000
    max: 100000
    volitelne: true
    poznamka: Hrubý odhad podle délky a typu povrchu; přesný ceník 2026 jsem nenašel. Odbočení na řadu
      hradí vlastník vodovodu (§ 8 odst. 5 zák. 274/2001 Sb.).
    zdroj: https://www.nejremeslnici.cz/blog/kolik-stoji-stavba-domu-cena-za-jednotlive-casti-stavby/
  - polozka: Kanalizační přípojka (do 10–15 m, vč. revizní šachty)
    typ: stavba
    min: 30000
    max: 120000
    volitelne: true
    poznamka: Hrubý odhad; závisí na hloubce, délce a povrchu.
    zdroj: https://www.nejremeslnici.cz/blog/kolik-stoji-stavba-domu-cena-za-jednotlive-casti-stavby/
  - polozka: Studna, bezodtoková jímka nebo domovní ČOV (alternativa k síti)
    typ: stavba
    min: 60000
    max: 300000
    volitelne: true
    poznamka: Velmi hrubé rozpětí bez ověřeného ceníku; závisí na hloubce vrtu, typu ČOV a geologii.
    zdroj: https://www.nejremeslnici.cz/blog/kolik-stoji-stavba-domu-cena-za-jednotlive-casti-stavby/
  - polozka: Geodetické zaměření přípojek před zásypem
    typ: sluzba
    min: 3000
    max: 10000
    poznamka: Odhad, často společně se zaměřením stavby.
    zdroj: https://www.nejremeslnici.cz/t/137-geodet/usti-nad-labem/bilina
stav: overeno
---

## Postup (varianty A a C)
1. Ověřit u vlastníka/provozovatele sítě kapacitu a technické podmínky. Vlastník nebo provozovatel
   musí připojení umožnit, pokud to kapacitní a technické možnosti dovolují, a nesmí ho podmiňovat
   finančním ani jiným plněním (§ 8 odst. 5 zák. 274/2001 Sb.).
2. Přípojky pořizuje na své náklady odběratel (není-li dohodnuto jinak) a je jejich vlastníkem (§ 3 odst. 6).
   Vodovodní přípojka vede od odbočení z řadu k vodoměru (§ 3 odst. 1), kanalizační od vyústění vnitřní kanalizace
   k zaústění do stoky (§ 3 odst. 2); přípojky nejsou vodní díla. Odbočení s uzávěrem je součástí vodovodu;
   materiál na odbočení a uzávěr vodovodní přípojky hradí vlastník vodovodu nebo kanalizace (§ 3 odst. 1, § 8 odst. 5).
   Opravy a údržbu přípojek ve veřejném prostranství zajišťuje provozovatel (§ 3 odst. 7).
3. Provést přípojky, zkoušky (tlaková u vody, vodotěsnost u kanalizace), kontrolu provozovatelem
   a geodetické zaměření před zásypem (§ 13 odst. 3 vyhl. 31/1995 Sb.).
4. Provozovatel osadí vodoměr (§ 28 odst. 1 vyhl. 428/2001 Sb.); s vlastníkem nebo provozovatelem se uzavírá
   písemná smlouva o dodávce vody, resp. o odvádění odpadních vod (§ 8 odst. 6, náležitosti odst. 16 a 17).

## Varianty B, D, E, F
Studna (odběr podzemních vod) a ČOV (vypouštění odpadních vod do vod povrchových nebo podzemních) vyžadují kromě
povolení stavby i povolení k nakládání s vodami (§ 8 odst. 1 písm. b) bod 1 a písm. c) vodního zákona). K vsakování
srážkové vody ani k její akumulaci a využití povolení k nakládání s vodami třeba není (§ 8 odst. 3 písm. i) a j)).
Studna do 6 000 m³/rok (nebo 500 m³ v každém měsíci) a ČOV do 50 EO jsou jednoduché stavby (příloha č. 2 odst. 1
písm. o) a p) stavebního zákona). Vrtání studny je práce, pro kterou se zpracovává plán BOZP (příloha č. 5 bod 7
NV 591/2006 Sb.). Doklady ke kolaudaci řeší krok voda-a-odpadni-vody.

## Otevřené otázky
- Zkoušky přípojek nestanoví zákon č. 274/2001 Sb.; řídí se normami (ČSN EN 805, ČSN EN 1610, ČSN 75 6909)
  a podmínkami provozovatele. Aktuální vydání norem neověřeno.
- Zda je vsakovací objekt pro srážkovou vodu vodním dílem (a tedy od 1. 1. 2027 nejde stavět svépomocí), z textu
  jednoznačně neplyne: vsakování srážkové vody nevyžaduje povolení k nakládání s vodami (§ 8 odst. 3 písm. i) vodního
  zákona), takže nespadá pod § 55 odst. 1 písm. l); může jít o „jednoduché zařízení … k zachycení vody“ (§ 55 odst. 3).
  V pochybnostech rozhoduje vodoprávní úřad (§ 55 odst. 4).
- Zda je jedna smlouva pro vodu i odvádění odpadních vod, nebo dvě, záleží na provozovateli (zákon počítá s oběma, § 8 odst. 16 a 17).
