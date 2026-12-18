# Kolaudace rodinného domu a kroky před ní (první verze, 18. 12. 2026)

Formát: jeden krok = `kroky/<id>.md` s YAML hlavičkou (id, nazev, faze, popis, vstupy, vystupy,
zavisi_na, zdroje, planovane_zmeny, stav). Všechny kroky mají `stav: rozpracovano`.

Právní stav: zákon č. 283/2021 Sb. ve znění novely č. 215/2026 Sb. (vyhlášena 18. 11. 2026,
účinnost po etapách 1. 12. 2026, 1. 1. 2027, 1. 1. 2028).

```mermaid
flowchart TD
  dokonceni-stavby --> revize-a-zkousky
  dokonceni-stavby --> penb
  dokonceni-stavby --> zamereni-a-geometricky-plan
  dokonceni-stavby --> dokumentace-skutecneho-provedeni
  zamereni-a-geometricky-plan --> dokumentace-skutecneho-provedeni
  dokonceni-stavby -.-> zkusebni-provoz
  revize-a-zkousky --> stanoviska-a-souvisejici-povoleni
  revize-a-zkousky -.-> predcasne-uzivani
  revize-a-zkousky --> zadost-o-kolaudaci
  penb --> zadost-o-kolaudaci
  zamereni-a-geometricky-plan --> zadost-o-kolaudaci
  dokumentace-skutecneho-provedeni --> zadost-o-kolaudaci
  stanoviska-a-souvisejici-povoleni --> zadost-o-kolaudaci
  zkusebni-provoz -.-> zadost-o-kolaudaci
  revize-a-zkousky --> voda-a-odpadni-vody
  voda-a-odpadni-vody --> zadost-o-kolaudaci
  zadost-o-kolaudaci --> zaverecna-kontrolni-prohlidka
  zaverecna-kontrolni-prohlidka --> kolaudacni-rozhodnuti
  revize-a-zkousky -.-> kolaudace-autorizovanym-inspektorem
  kolaudace-autorizovanym-inspektorem -.-> kolaudacni-rozhodnuti
  kolaudacni-rozhodnuti --> zapis-do-katastru
```
Plné šipky = běžná cesta, čárkované = volitelné / alternativní.

## Hlavní nejistoty
1. Znění novely 215/2026 Sb. k § 230–245 jsem nepřečetl z primárního zdroje (e-Sbírka a
   zakonyprolidi.cz se nepodařilo načíst). Nové lhůty (prohlídka do 15 dnů, vyrozumění 5 dnů,
   odvolání bez odkladného účinku, předčasné užívání až 3 roky, kolaudace u inspektora)
   jsou ze sekundárních zdrojů.
2. Kdy je u RD povinná úplná DSPS (vs. jen vyznačení odchylek) podle vyhlášky 131/2024 Sb.
3. Kolaudace vodních děl (studna, ČOV): kdo kolauduje a zda vůbec po novele (krok voda-a-odpadni-vody).
4. Zda stavební úřad sám předává údaje do katastru (pak odpadá návrh na zápis).
5. Stav české transpozice směrnice EPBD IV (PENB).
6. Čísla paragrafů pro stavební deník a autorizovaného inspektora po novele.
