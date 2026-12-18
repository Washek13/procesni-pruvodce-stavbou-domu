---
id: provedeni-stavby
nazev: Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)
faze: realizace
popis: >
  Vlastní výstavba domu podle povolení a ověřené dokumentace pod vedením stavbyvedoucího.
  Typické etapy: zemní práce a základy, hrubá spodní a vrchní stavba, střecha, výplně otvorů,
  hrubé rozvody TZB, omítky a podlahy, kompletace a dokončovací práce. Průběžně se vede
  stavební deník, přebírají zakrývané konstrukce a provádějí zkoušky. Odchylky od ověřené
  dokumentace se evidují; podstatné změny vyžadují změnu povolení ještě před provedením.
vstupy:
  - Ověřená dokumentace pro povolení stavby, dokumentace pro provádění stavby (pokud je)
  - Vytyčená stavba, zařízené staveniště, vedený stavební deník
  - Smlouva o dílo a harmonogram, stavbyvedoucí
  - Podmínky povolení (zejména fáze pro kontrolní prohlídky)
vystupy:
  - Provedené konstrukce a rozvody podle dokumentace
  - Zápisy v deníku o převzetí zakrývaných konstrukcí (základy, hydroizolace, radonová izolace, rozvody před zakrytím)
  - Protokoly o průběžných zkouškách (např. tlaková zkouška rozvodů před zakrytím, test vzduchotěsnosti)
  - Prohlášení o vlastnostech / dodací listy použitých výrobků
  - Evidence nepodstatných odchylek od dokumentace pro povolení stavby
  - Doklady o předání odpadů a zeminy
zavisi_na:
  - vytyceni-stavby
  - stavebni-denik
zdroje:
  - nazev: Zákon č. 283/2021 Sb. – povinnosti zhotovitele při provádění stavby
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 163"
  - nazev: Zákon č. 283/2021 Sb. – povinnosti stavbyvedoucího
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 164"
  - nazev: Zákon č. 283/2021 Sb. – výrobky pro stavby
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 153"
  - nazev: Zákon č. 283/2021 Sb. – změna záměru před dokončením, nepodstatné odchylky
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 224"
  - nazev: Vyhláška č. 146/2024 Sb., o požadavcích na výstavbu
    url: https://e-sbirka.gov.cz/sb/2024/146
    paragraf: ""
  - nazev: Zákon č. 22/1997 Sb., o technických požadavcích na výrobky (prohlášení o vlastnostech)
    url: https://e-sbirka.gov.cz/sb/1997/22
    paragraf: ""
planovane_zmeny:
  - popis: "Novela 215/2026 Sb. ruší vyhlášku č. 146/2024 Sb. od 1. 1. 2027 (čl. LXXXIV); do vydání nového nařízení vlády, nejdéle do 31. 12. 2027, se podle ní dál postupuje (čl. II bod 53). Po vydání nařízení vlády odkaz aktualizovat."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Novela 215/2026 Sb. upravuje § 224: nepodstatné odchylky jsou ty, kdy se nemění půdorysný ani výškový rozsah, mechanická odolnost a stabilita, účel užívání a požární bezpečnost (nově i „jiné nepodstatné změny“); stavební úřad posuzuje změnu jen v rozsahu požadované změny."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2021/283
stav: rozpracovano
---

## Typické etapy a kontrolní body
| Etapa | Na co dát pozor |
|---|---|
| Zemní práce, základy | výkop podle vytyčení, základová spára (převzetí statikem/geologem), uzemnění v základech, prostupy pro přípojky |
| Spodní stavba | hydroizolace a protiradonová izolace podle radonového průzkumu, převzetí před zakrytím |
| Hrubá vrchní stavba | nosné konstrukce podle statiky, překlady, věnce, stropy |
| Střecha | krov, pojistná hydroizolace, klempířské prvky, hromosvod (je-li) |
| Výplně otvorů | osazení oken, napojení parotěsné a difuzní vrstvy |
| Hrubé rozvody TZB | elektro, voda, kanalizace, vytápění, VZT, plyn; tlakové zkoušky před zakrytím |
| Omítky, podlahy | test vzduchotěsnosti (blower door) před zakrytím, je-li požadován pro PENB |
| Kompletace | zařizovací předměty, zdroj tepla, spalinová cesta, venkovní úpravy |

Přípojky na sítě probíhají souběžně (kroky pripojka-elektro, pripojky-vody-a-kanalizace, pripojka-plynu).
Pokud povolení stanoví kontrolní prohlídky, stavebník ohlašuje příslušné fáze (krok kontrolni-prohlidky-stavby).

## Odchylky od dokumentace
- **Nepodstatné odchylky** (beze změny půdorysu a výšky, nosných konstrukcí, způsobu užívání a požární
  bezpečnosti) se nepovažují za změnu stavby a projednají se až v kolaudačním řízení (§ 224 odst. 3).
  Je dobré je průběžně zapisovat do deníku a zakreslovat (podklad pro kroky dokonceni-stavby
  a dokumentace-skutecneho-provedeni).
- **Podstatné změny** lze provést jen na základě změny povolení (§ 224 odst. 2), viz volitelný krok zmena-povoleni.

## Otevřené otázky
- Tabulka etap a kontrolních bodů je praxe (ČKAIT, odborné weby), nikoli výčet ze zákona. Doplnit odkazy na normy (ČSN 73 0601 radon, ČSN 73 0540 tepelná ochrana).
