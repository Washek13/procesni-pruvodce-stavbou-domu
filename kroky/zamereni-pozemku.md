---
id: zamereni-pozemku
nazev: Zaměření pozemku (polohopis, výškopis, hranice)
faze: priprava
popis: >
  Geodet zaměří pozemek a jeho okolí (polohopis i výškopis) a vyhotoví podklad pro architektonickou
  studii a dokumentaci pro povolení stavby. Podle potřeby se nechá vytyčit i hranice pozemku.
  Zaměření dělá geodetická firma s oprávněním (úředně oprávněný zeměměřický inženýr, ÚOZI,
  tam, kde se výsledek ověřuje); mapa je v systému S-JTSK a výšky v Balt po vyrovnání (Bpv).
vstupy:
  - Kupní smlouva / výpis z katastru nemovitostí (LV) a katastrální mapa s parcelním číslem
  - Případně geometrický plán nebo přehled stávajících mezníků
  - Zadání pro geodeta - rozsah zaměření (jen pozemek, nebo i sousední pozemky, komunikace, přípojné body sítí)
  - Přístup na pozemek (a souhlas vlastníků sousedních pozemků při vytyčení hranic)
vystupy:
  - Polohopisné a výškopisné zaměření (mapa, DWG/DXF a PDF) v S-JTSK a Bpv
  - Případně protokol o vytyčení hranic pozemku s trvale stabilizovanými body
  - Souřadnice a výšky pro osazení stavby (podklad pro vytyčení stavby později)
zavisi_na:
  - koupe-pozemku
zdroje:
  - nazev: Zákon č. 200/1994 Sb., o zeměměřictví (ÚOZI, zeměměřické činnosti)
    url: https://www.zakonyprolidi.cz/cs/1994-200
    paragraf: ""
  - nazev: Zákon č. 283/2021 Sb., stavební zákon (náležitosti dokumentace, DTM)
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: ""
  - nazev: Vyhláška č. 131/2024 Sb., o dokumentaci staveb (situační výkresy, podklady)
    url: https://e-sbirka.gov.cz/sb/2024/131
    paragraf: ""
  - nazev: ČÚZK - Zeměměřický úřad, S-JTSK a výškový systém Bpv
    url: https://zuzk.cuzk.gov.cz/
    paragraf: ""
stav: rozpracovano
---

## Postup
1. Zvolte geodeta (firmu s oprávněním). Nechte si nabídku s rozsahem a termínem; zaměření obvykle trvá dny až
   několik týdnů podle vytížení (ověřit u konkrétní firmy).
2. Rozsah zaměření dohodněte s projektantem nebo alespoň tak, aby pokryl: hranice pozemku, stávající
   terén (výškopis ve vrstevnicích nebo bodech), stromy, oplocení, komunikace, sloupy a šachty sítí
   v okolí, nejbližší přípojné body a sousední stavby.
3. Souřadnice a výšky nechte vždy v systému **S-JTSK** a výškovém **Bpv** (Balt po vyrovnání) - tak to
   očekává i digitální technická mapa a podklady pro povolení.
4. Pokud nejsou na místě mezníky nebo si nejste jisti hranicemi, objednejte **vytyčení hranic pozemku**.
   Vytyčení znamená přenesení hranice z katastru do terénu; není to to samé jako zaměření.
   Pokud se hranice v katastru liší od skutečnosti, řeší se to jiným postupem (obnova/revize
   katastrálního operátu, geometrický plán) a to může trvat měsíce.
5. Výsledky předejte projektantovi (architektonická studie) a později je využije dokumentace pro povolení stavby.

## Varianty
- Pouze zaměření stávajícího stavu pro studii (levnější, bez vytyčení hranic).
- Zaměření + vytyčení hranic (doporučeno, pokud jsou hranice sporné nebo hodláte stavět blízko hranice).

## Poznámky
- Geodet bude potřeba znovu: vytyčení stavby před zahájením (krok jiné fáze) a po dokončení geometrický
  plán pro zápis do katastru (viz krok zamereni-a-geometricky-plan).
- Ceny se silně liší podle velikosti pozemku a regionu; orientační cenu si vyžádejte nabídkou, zdroj s datem tu nemáme.

## Nejistoty
- Přesné paragrafy zákona č. 200/1994 Sb. pro vytyčení hranic a pro ověřování výsledků ÚOZI nejsou ověřeny (pole `paragraf` je proto prázdné).
- Nebylo ověřeno, zda a v jakém rozsahu 131/2024 Sb. po novele 215/2026 Sb. požaduje zaměření v konkrétním formátu; zeptejte se projektanta.
- Cena a doba zpracování jsou jen odhad bez zdroje.
