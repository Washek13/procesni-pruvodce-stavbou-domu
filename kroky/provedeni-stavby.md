---
id: provedeni-stavby
nazev: Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)
faze: realizace
popis: >
  Vlastní výstavba domu podle povolení a ověřené dokumentace pod vedením stavbyvedoucího.
  Typické etapy: zemní práce a základy, hrubá spodní a vrchní stavba, střecha, výplně otvorů,
  hrubé rozvody TZB, omítky a podlahy, kompletace a dokončovací práce. Průběžně se vede
  stavební deník, přebírají zakrývané konstrukce a provádějí zkoušky. Odchylky od ověřené
  dokumentace se evidují; změny nad rámec nepodstatných odchylek vyžadují změnu povolení ještě před provedením.
vstupy:
  - Ověřená dokumentace pro povolení stavby, dokumentace pro provádění stavby, pokud je (provadeci-dokumentace)
  - Vytyčená stavba (vytyceni-stavby), zařízené staveniště, vedený stavební deník (stavebni-denik)
  - Smlouva o dílo a harmonogram, stavbyvedoucí (stavbyvedouci-a-dozor)
  - Podmínky povolení (zejména fáze pro kontrolní prohlídky)
vystupy:
  - Provedené konstrukce a rozvody podle dokumentace
  - Zápisy v deníku o souhlasu se zakrytím konstrukcí (základová spára, výztuž, hydroizolace a protiradonová izolace, rozvody před zakrytím)
  - Protokoly o průběžných zkouškách (tlakové zkoušky rozvodů před zakrytím, případně test vzduchotěsnosti)
  - Prohlášení o vlastnostech / dodací listy použitých výrobků
  - Dílčí zprávy o výchozí revizi elektroinstalace, pokud se reviduje po částech
  - Evidence nepodstatných odchylek od dokumentace pro povolení stavby
  - Doklady o předání odpadů a zeminy
zavisi_na:
  - vytyceni-stavby
zdroje:
  - nazev: Zákon č. 283/2021 Sb. – povinnosti zhotovitele (soulad s dokumentací, normy, zkoušky a měření, oprávnění, deník)
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 163 odst. 1 písm. d) a f), odst. 2"
  - nazev: Zákon č. 283/2021 Sb. – povinnosti stavbyvedoucího
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 164"
  - nazev: Zákon č. 283/2021 Sb. – výrobky pro stavby
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 153"
  - nazev: Zákon č. 283/2021 Sb. – změna záměru před dokončením, nepodstatné odchylky
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 224"
  - nazev: Zákon č. 283/2021 Sb. – stavba se posuzuje podle požadavků platných ke dni žádosti o povolení
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 233 odst. 3"
  - nazev: Vyhláška č. 146/2024 Sb., o požadavcích na výstavbu (mj. ochrana před radonem a průvzdušnost obálky, § 22)
    url: https://e-sbirka.gov.cz/sb/2024/146
    paragraf: "§ 22"
  - nazev: Vyhláška č. 131/2024 Sb. – záznamy o zakrývání prací, zkouškách a odchylkách ve stavebním deníku
    url: https://e-sbirka.gov.cz/sb/2024/131
    paragraf: "příloha č. 12 část B bod 2 písm. l), m), n)"
  - nazev: Nařízení vlády č. 190/2022 Sb., o vyhrazených elektrických technických zařízeních – výchozí revize, revize po částech
    url: https://e-sbirka.gov.cz/sb/2022/190
    paragraf: "§ 6, § 10 odst. 2"
  - nazev: Zákon č. 22/1997 Sb., o technických požadavcích na výrobky (prohlášení o vlastnostech)
    url: https://e-sbirka.gov.cz/sb/1997/22
    paragraf: ""
planovane_zmeny:
  - popis: "Novela 215/2026 Sb. ruší vyhlášku č. 146/2024 Sb. od 1. 1. 2027 (čl. LXXXIV bod 10). Do účinnosti nového nařízení vlády podle § 333 odst. 1, nejpozději do 31. 12. 2027, se podle ní dál postupuje (čl. II bod 53). Pro posouzení stavby platí požadavky ke dni podání žádosti o povolení (§ 233 odst. 3)."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Novela 215/2026 Sb. mění § 224: nepodstatné odchylky jsou ty, kdy se nemění půdorysný ani výškový rozsah, mechanická odolnost a stabilita (dříve „nezasahuje do nosných konstrukcí“), účel užívání a požární bezpečnost, nově i „jiné nepodstatné změny“. Změnu před dokončením stavební úřad posuzuje jen v rozsahu požadované změny a bez dotčení práv jiných ji povolí prvním úkonem."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 180
  obvykle: 365
  max: 720
  poznamka: Hrubá stavba cca 3–6 měsíců, dokončení dalších 4–10 měsíců podle technologie (zděná vs. dřevostavba)
    a financování. Závisí na zhotoviteli, počasí a dodávkách.
  zdroj: https://www.nejremeslnici.cz/blog/kolik-stoji-stavba-domu-cena-za-jednotlive-casti-stavby/
naklady:
  - polozka: Hrubá stavba + dokončení RD cca 120–150 m² (vč. DPH, bez pozemku, přípojek a zařízení)
    typ: stavba
    min: 4560000
    max: 7050000
    poznamka: Dům na klíč podle zdroje (aktualizace 1/2026) 38 000–47 000 Kč/m², tedy 120 m² × 38 000
      až 150 m² × 47 000. Samotná hrubá stavba 10 000–25 000 Kč/m² (cca 1,2–3,75 mil. Kč). Závisí na standardu,
      technologii, regionu a rozsahu dodávky.
    zdroj: https://www.nejremeslnici.cz/blog/kolik-stoji-stavba-domu-cena-za-jednotlive-casti-stavby/
stav: overeno
---

## Typické etapy a kontrolní body
| Etapa | Na co dát pozor |
|---|---|
| Zemní práce, základy | výkop podle vytyčení, převzetí základové spáry (statik, geolog), zemnič v základech, prostupy pro přípojky |
| Spodní stavba | hydroizolace a protiradonová izolace podle radonového indexu pozemku, souhlas se zakrytím v deníku |
| Hrubá vrchní stavba | nosné konstrukce podle statiky, překlady, věnce, stropy |
| Střecha | krov, pojistná hydroizolace, klempířské prvky, hromosvod (je-li navržen) |
| Výplně otvorů | osazení oken, napojení parotěsné a difuzní vrstvy |
| Hrubé rozvody TZB | elektro, voda, kanalizace, vytápění, VZT, plyn; tlakové zkoušky a zaměření před zakrytím |
| Omítky, podlahy | test vzduchotěsnosti (blower door) před zakrytím, je-li sjednán nebo požadován dotací |
| Kompletace | zařizovací předměty, zdroj tepla, spalinová cesta, výchozí revize, venkovní úpravy |

Tabulka shrnuje praxi, nikoli výčet ze zákona. Zákonem dané jsou: soulad s ověřenou dokumentací
(§ 163 odst. 2 písm. a), dodržení požadavků na výstavbu a technických norem (§ 163 odst. 1 písm. d),
provedení a vyhodnocení zkoušek a měření stanovených jinými předpisy (§ 163 odst. 1 písm. f) a práce vyžadující
zvláštní oprávnění jen oprávněnými osobami (§ 163 odst. 2 písm. c), např. elektro a plyn podle zák. 250/2021 Sb.

Přípojky na sítě probíhají souběžně (kroky pripojka-elektro, pripojky-vody-a-kanalizace, pripojka-plynu).
Pokud povolení stanoví kontrolní prohlídky, stavebník ohlašuje příslušné fáze (krok kontrolni-prohlidky-stavby).
Zkoušky a revize hotové stavby shrnuje krok revize-a-zkousky.

## Radon a vzduchotěsnost
- Ochranu před radonem ukládá § 22 odst. 2 vyhl. 146/2024 Sb.; podkladem je radonový index pozemku, který musí
  stavebník zajistit už k žádosti o povolení (§ 98 atomového zákona č. 263/2016 Sb.). Měření radonu v hotovém RD
  zákon nevyžaduje.
- Test vzduchotěsnosti (ČSN EN ISO 9972) není u RD právní povinností; vyhl. 146/2024 Sb. stanoví jen obecný
  požadavek na průvzdušnost obálky (§ 22 odst. 1 písm. c). Bývá požadavkem smlouvy nebo dotace.

## Odchylky od dokumentace
- **Nepodstatné odchylky** se nepovažují za změnu stavby a projednají se až v kolaudačním řízení (§ 224 odst. 3);
  stavební úřad je uvede v kolaudačním rozhodnutí (§ 233 odst. 2). Znění do 31. 12. 2026: nemění se půdorys
  a výška, nezasahuje se do nosných konstrukcí, nemění se způsob užívání a požární bezpečnost. Od 1. 1. 2027 viz
  plánované změny. Je dobré je průběžně zapisovat do deníku a zakreslovat (podklad pro kroky dokonceni-stavby
  a dokumentace-skutecneho-provedeni).
- **Ostatní změny** lze provést jen na základě změny povolení (§ 224 odst. 2), viz volitelný krok zmena-povoleni.

## Otevřené otázky
- Normy pro jednotlivé zkoušky (ČSN 73 0601 radon, ČSN 73 0540-2 tepelná ochrana, ČSN EN 805 a ČSN EN 1610
  zkoušky potrubí, ČSN 33 2000-6 revize elektro) jsou uvedeny podle obecné praxe; jejich aktuální vydání
  na ÚNMZ neověřeno.
