# Fáze pozemek: od záměru po nabytí vlastnictví (první verze, 18. 12. 2026)

Fáze začíná ujasněním záměru a rozpočtu a končí krokem `koupe-pozemku` (vklad vlastnického
práva do katastru), na který navazuje fáze přípravy. Stav k 18. 12. 2026: 7 kroků ověřeno v e-Sbírce (vyhledání, územní plán, katastr, sítě a přístup, dělení/scelení, rezervace, koupě/vklad), 5 rozpracováno (záměr, financování, úvěr, kupní smlouva, prověrka rizik).
Čárkované šipky jsou volitelné větve.

```mermaid
flowchart TD
  zamer-a-pozadavky --> financovani-koupe
  zamer-a-pozadavky --> vyhledani-pozemku
  vyhledani-pozemku --> overeni-uzemniho-planu
  vyhledani-pozemku --> overeni-katastru
  vyhledani-pozemku --> overeni-siti-a-pristupu
  overeni-katastru --> proverka-rizik-pozemku
  overeni-katastru -.-> rezervacni-smlouva
  overeni-uzemniho-planu -.-> deleni-sceleni-pozemku
  overeni-siti-a-pristupu -.-> deleni-sceleni-pozemku
  financovani-koupe -.-> uverova-a-zastavni-smlouva
  overeni-uzemniho-planu --> kupni-smlouva
  overeni-katastru --> kupni-smlouva
  overeni-siti-a-pristupu --> kupni-smlouva
  proverka-rizik-pozemku --> kupni-smlouva
  uverova-a-zastavni-smlouva -.-> kupni-smlouva
  deleni-sceleni-pozemku -.-> kupni-smlouva
  rezervacni-smlouva -.-> kupni-smlouva
  kupni-smlouva --> koupe-pozemku
```

## Volitelné větve
- **Rezervace:** rezervační smlouva (realitní kancelář) nebo smlouva o smlouvě budoucí kupní.
- **Dělení/scelení:** jen při koupi části parcely nebo spojování parcel. Od 1. 1. 2027 novela 215/2026 Sb. ruší § 216–217 SZ; stačí geometrický plán, listina a vklad.
- **Úvěr:** při koupi z vlastních zdrojů úvěrová a zástavní smlouva odpadá.

## Hlavní nejistoty
- Postup katastru při dělení od 2027 (§ 12 odst. 3 zák. 139/2002 Sb. dál zmiňuje povolení dělení) a rozběhnutá řízení (čl. II bod 46 novely).
- Nařízení vlády nahrazující vyhlášku 146/2024 Sb. zatím nevyšlo; do 31. 12. 2027 platí zrušená vyhláška (čl. II bod 53).
- Číslo platného opatření obecné povahy ČNB k limitům LTV (80 %, do 36 let 90 %; DTI a DSTI deaktivované).
- Ceny půdy podle BPEJ pro výpočet odvodu za odnětí ze ZPF (vyhláška 441/2013 Sb.).
