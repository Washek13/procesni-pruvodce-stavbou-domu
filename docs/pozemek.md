# Fáze pozemek: od záměru po nabytí vlastnictví (první verze, 18. 12. 2026)

Fáze začíná ujasněním záměru a rozpočtu a končí krokem `koupe-pozemku` (vklad vlastnického
práva do katastru), na který navazuje fáze přípravy. Všechny kroky mají `stav: rozpracovano`.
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
- **Dělení/scelení:** jen při koupi části parcely nebo spojování parcel (§ 216–217 SZ).
- **Úvěr:** při koupi z vlastních zdrojů úvěrová a zástavní smlouva odpadá.

## Hlavní nejistoty
- Územně plánovací informace a předběžná informace po novele 215/2026 Sb. (ustanovení, příslušný úřad od 2028).
- Dělení pozemků po novele 215/2026 Sb. (vypuštěno z § 4 odst. 1).
- Nástupce vyhlášky 146/2024 Sb. (zrušena k 1. 1. 2027).
- Souhlas s odnětím ze ZPF a jednotné environmentální stanovisko (řeší fáze povolení).
