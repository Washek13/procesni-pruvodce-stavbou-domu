---
id: kolaudace
nazev: Kolaudace stavby rodinného domu
faze: dokonceni
popis: >
  Stavební úřad (nebo autorizovaný inspektor) ověří, že dokončená stavba
  odpovídá povolení, a vydá kolaudační rozhodnutí, které povoluje užívání
  stavby. Dům se smí začít užívat až na jeho základě.
vstupy:
  - Žádost o vydání kolaudačního rozhodnutí podaná stavebníkem (přes Portál stavebníka)
  - Dokumentace pro povolení stavby s vyznačením nepodstatných odchylek
  - Geometrický plán a určení definičního a adresního bodu stavby
  - Závazná stanoviska dotčených orgánů, pokud je zákon vyžaduje
  - Doklady o zkouškách a měřeních (revize elektro, plynu, tlakové zkoušky, komíny apod.)
  - Průkaz energetické náročnosti budovy (PENB)
  - Zaplacený správní poplatek
vystupy:
  - Pravomocné kolaudační rozhodnutí (povolení užívání stavby)
  - Přidělené číslo popisné
  - Podklad pro zápis budovy do katastru nemovitostí
zavisi_na: []          # předchozí kroky doplníme, až budou založené (např. dokonceni-stavby, geometricky-plan, penb)
zdroje:
  - nazev: Zákon č. 283/2021 Sb., stavební zákon
    url: https://www.zakonyprolidi.cz/cs/2021-283
    paragraf: "§ 230–235"
  - nazev: MMR – Kolaudační řízení krok za krokem (metodika)
    url: https://mmr.gov.cz/getmedia/c10337e2-1290-415e-8d71-d47ebfd2d064/Kolaudacni-rizeni-krok-za-krokem_1.pdf.aspx?ext=.pdf
    paragraf: "§ 232 (náležitosti žádosti), § 233 (prohlídka), § 235 (rozhodnutí)"
  - nazev: Zákon č. 634/2004 Sb., o správních poplatcích
    url: https://www.zakonyprolidi.cz/cs/2004-634
    paragraf: "Sazebník, položka 18 bod 5"
planovane_zmeny:
  - popis: >
      Novela stavebního zákona č. 215/2026 Sb. mění řadu postupů. Mění také
      organizaci úřadů: od 1. 1. 2027 vzniká Úřad rozvoje území ČR a od
      1. 1. 2028 přebírají povolování krajské úřady rozvoje území.
      Dopad na kolaudaci je potřeba ověřit.
    ucinnost: "2027-01-01"
    zdroj: https://www.epravo.cz/_dataPublic/sbirky/2026/Sb_2026_215_PZZ.pdf
stav: rozpracovano      # rozpracovano | overeno
---

## Podrobnosti

1. **Žádost.** Stavebník podá žádost o kolaudační rozhodnutí s přílohami podle § 232.
   Úřad případné vady vytkne do 10 dnů. U úplné žádosti oznámí zahájení řízení
   do 30 dnů.
2. **Závěrečná kontrolní prohlídka.** Účastníci se o ní dozvědí nejméně 10 dní předem.
   Úřad porovná skutečné provedení s povolením (§ 233). Když žádost obsahuje posudek
   autorizovaného inspektora, může prohlídku vynechat.
3. **Rozhodnutí.** Úřad rozhoduje do 15 dnů od prohlídky (§ 235). Proti rozhodnutí
   se lze odvolat do 15 dnů od doručení. Po nabytí právní moci lze dům užívat.

## Poznámky a otevřené otázky

- ⚠️ *Předpoklad:* Rodinný dům potřebuje kolaudační rozhodnutí. Dřívější výjimka
  (oznámení užívání podle zákona č. 183/2006 Sb.) už neplatí. Ověřit znění § 230.
- Po kolaudaci následuje zápis do katastru. Bude to samostatný krok?
