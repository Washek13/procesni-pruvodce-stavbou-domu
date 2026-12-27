---
id: zkusebni-provoz
nazev: Zkušební provoz (jen je-li nařízen nebo potřeba)
faze: dokonceni
volitelne: true
popis: >
  Zkušebním provozem se ověřuje funkčnost dokončené stavby (§ 237 odst. 1). Na žádost stavebníka
  ho povolí stavební úřad nebo autorizovaný inspektor, z moci úřední ho nařídí stavební úřad –
  povinně, pokud to bylo podmínkou povolení (§ 237 odst. 2 a 4). U RD je výjimečný (např. domovní
  ČOV, je-li to podmínkou). Vyhodnocení zkušebního provozu je součástí žádosti o kolaudaci
  (§ 232 odst. 2 písm. f).
vstupy:
  - Dokončená stavba / zařízení
  - Podmínka v povolení (pak písemné oznámení dokončení stavby stavebnímu úřadu se stanovisky DO – § 237 odst. 4), nebo žádost stavebníka s identifikačními údaji, odůvodněním a stanovisky DO (§ 237 odst. 3); formulář – příloha č. 12 vyhl. 149/2024 Sb. (přechodně v roce 2027)
vystupy:
  - Rozhodnutí o povolení / nařízení zkušebního provozu s dobou trvání (max. 3 roky) a podmínkami přechodu do běžného užívání (§ 238)
  - Vyhodnocení zkušebního provozu (příloha žádosti o kolaudaci)
zavisi_na:
  - dokonceni-stavby
  - provedeni-domovni-cov        # volitelné, zkušební provoz ČOV
zdroje:
  - nazev: Zákon č. 283/2021 Sb. – zkušební provoz
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 237"
  - nazev: Zákon č. 283/2021 Sb. – náležitosti rozhodnutí, doba trvání, prodloužení, odvolání
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 238"
  - nazev: Vyhláška č. 149/2024 Sb. – formulář žádosti o povolení zkušebního provozu
    url: https://e-sbirka.gov.cz/sb/2024/149
    paragraf: "§ 13, příloha č. 12"
  - nazev: Zákon č. 634/2004 Sb. – sazebník
    url: https://e-sbirka.gov.cz/sb/2004/634
    paragraf: "položka 18 body 8 a 9"
  - nazev: Zákon č. 215/2026 Sb. – novela SZ
    url: https://e-sbirka.gov.cz/sb/2026/215
    paragraf: "čl. I body 515–521; čl. LXXXV"
planovane_zmeny:
  - popis: "Novela 215/2026 Sb., čl. I body 515–521 (účinné od 1. 12. 2026, čl. LXXXV písm. a): povolit může i autorizovaný inspektor (nařídit jen stavební úřad), rozhoduje se prvním úkonem; doba až 3 roky (dříve 1 rok); podá-li se žádost o kolaudaci před ukončením zkušebního provozu, trvá do vykonatelnosti kolaudačního rozhodnutí (§ 237 odst. 6); odvolání nemá odkladný účinek (§ 238 odst. 4). Již účinné."
    ucinnost: "2026-12-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Novela 215/2026 Sb., čl. II body 10 a 53: formulář podle vyhl. 149/2024 Sb. nejdéle do 31. 12. 2027; od 1. 1. 2028 rozhoduje územní pracoviště úřadu rozvoje území kraje (§ 34 SZ)."
    ucinnost: "2028-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 30
  obvykle: 180
  max: 365
  volitelne: true
  poznamka: Délku určuje povolení/podmínka (např. u domovní ČOV); výjimečný krok u RD.
  zdroj: https://e-sbirka.gov.cz/sb/2021/283
naklady:
  - polozka: Správní poplatek za rozhodnutí o zkušebním provozu (položka 18 bod 8)
    typ: poplatek
    min: 1000
    max: 2000
    volitelne: true
    poznamka: Jednoduché stavby 1 000 Kč, ostatní 2 000 Kč, vyhrazené 5 000 Kč. RD v rozsahu přílohy č. 2 odst. 1 písm. a) SZ a ČOV do 50 EO (písm. p)) jsou jednoduché stavby.
    zdroj: https://www.zakonyprolidi.cz/cs/2004-634
stav: overeno
---

## Poznámky
- U rodinného domu jde nejčastěji o domovní ČOV. Její spuštění, revize a měření popisuje krok
  [provoz-domovni-cov](provoz-domovni-cov.md).
- Účastníci: stavebník a vlastník stavby (§ 237 odst. 5).
- Poplatek: položka 18 bod 8 – 1 000 Kč (jednoduchá stavba) / 2 000 Kč; prodloužení bod 9 – 2 000 Kč.
- Prodloužení na žádost (u zkušebního provozu i z moci úřední stavebním úřadem), celkem max. 3 roky
  (§ 238 odst. 3).
- Příslušný úřad: 2027 obecní stavební úřad (čl. II bod 55), u ČOV jako vodního díla úřad obce s rozšířenou působností (§ 34a odst. 2 SZ ve znění do 31. 12. 2026, čl. II bod 35); od 1. 1. 2028 územní pracoviště úřadu
  rozvoje území kraje; povolení na žádost i autorizovaný inspektor.
