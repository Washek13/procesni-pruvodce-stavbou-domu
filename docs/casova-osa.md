# Časová osa a orientační náklady

<!-- Soubor je generovaný skriptem skripty/casova_osa.py. Needitujte ručně. -->

> **Orientační odhad.** Doby a ceny jsou hrubé odhady z veřejných zdrojů (ceníky, sazebník
> správních poplatků, zákonné lhůty) s cenovou úrovní 2026. Skutečnost se může výrazně lišit
> podle lokality, velikosti domu, vytížení úřadů a dodavatelů. Zdroje jsou u každého kroku
> v polích `doba` a `naklady`.

## Celková doba (od záměru po zápis do katastru)

| Scénář | Dní | Měsíců |
|---|---:|---:|
| optimistický | 448 | 14,7 |
| obvyklý | 1088 | 35,8 |
| pesimistický | 2501 | 82,3 |

Volitelné kroky (např. změna povolení, plynová přípojka, zkušební provoz) nejsou v základním odhadu započteny.
Scénáře počítají s tím, že kroky bez vzájemné závislosti běží souběžně.

## Celkové náklady

| Druh nákladů | Základ min | Základ max | Volitelné min | Volitelné max |
|---|---:|---:|---:|---:|
| Cena pozemku | 700 000 Kč | 10 000 000 Kč | 0 Kč | 0 Kč |
| Stavba (zhotovitel) | 4 575 000 Kč | 7 110 000 Kč | 150 000 Kč | 620 000 Kč |
| Služby (projekce, geodet, právník, revize…) | 299 500 Kč | 1 103 500 Kč | 220 000 Kč | 882 900 Kč |
| Správní a jiné poplatky | 23 850 Kč | 46 940 Kč | 11 500 Kč | 347 500 Kč |
| Ostatní | 0 Kč | 194 500 Kč | 10 000 Kč | 103 000 Kč |
| **Celkem** | **5 598 350 Kč** | **18 454 940 Kč** | **391 500 Kč** | **1 953 400 Kč** |

Vedlejší náklady bez ceny pozemku a stavby (základ): **323 350 Kč až 1 344 940 Kč**.

## Kritická cesta (obvyklý scénář)

Kroky, jejichž zdržení posune dokončení celé stavby.

| # | Krok | Fáze | Doba (dní) | Začátek (měsíc) | Konec (měsíc) |
|---:|---|---|---:|---:|---:|
| 1 | [Ujasnění záměru, požadavků a rozpočtu](../kroky/zamer-a-pozadavky.md) | 1. Pozemek | 30 | 0,0 | 1,0 |
| 2 | [Vyhledání a předvýběr pozemku](../kroky/vyhledani-pozemku.md) | 1. Pozemek | 120 | 1,0 | 4,9 |
| 3 | [Ověření přístupu a dostupnosti sítí](../kroky/overeni-siti-a-pristupu.md) | 1. Pozemek | 21 | 4,9 | 5,6 |
| 4 | [Kupní smlouva a úschova kupní ceny](../kroky/kupni-smlouva.md) | 1. Pozemek | 21 | 5,6 | 6,3 |
| 5 | [Vklad do katastru – nabytí vlastnictví pozemku](../kroky/koupe-pozemku.md) | 1. Pozemek | 30 | 6,3 | 7,3 |
| 6 | [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md) | 2. Příprava a projekt | 21 | 7,3 | 8,0 |
| 7 | [Výběr projektanta a smlouva o projektových službách](../kroky/vyber-projektanta.md) | 2. Příprava a projekt | 30 | 8,0 | 9,0 |
| 8 | [Architektonická studie domu](../kroky/architektonicka-studie.md) | 2. Příprava a projekt | 45 | 9,0 | 10,5 |
| 9 | [Vyjádření vlastníků a správců technické infrastruktury](../kroky/vyjadreni-spravcu-siti.md) | 2. Příprava a projekt | 30 | 10,5 | 11,4 |
| 10 | [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md) | 2. Příprava a projekt | 75 | 11,4 | 13,9 |
| 11 | [Dokumentace pro provádění stavby (DPS)](../kroky/provadeci-dokumentace.md) | 2. Příprava a projekt | 60 | 13,9 | 15,9 |
| 12 | [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md) | 2. Příprava a projekt | 60 | 15,9 | 17,9 |
| 13 | [Smlouva o dílo se zhotovitelem stavby](../kroky/smlouva-o-dilo.md) | 2. Příprava a projekt | 21 | 17,9 | 18,6 |
| 14 | [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](../kroky/stavbyvedouci-a-dozor.md) | 4. Realizace | 14 | 18,6 | 19,0 |
| 15 | [Oznámení zahájení stavby a štítek na staveništi](../kroky/oznameni-zahajeni-stavby.md) | 4. Realizace | 3 | 19,0 | 19,1 |
| 16 | [Založení a vedení stavebního deníku](../kroky/stavebni-denik.md) | 4. Realizace | 1 | 19,1 | 19,1 |
| 17 | [Předání a zařízení staveniště](../kroky/zarizeni-staveniste.md) | 4. Realizace | 10 | 19,1 | 19,5 |
| 18 | [Vytyčení prostorové polohy stavby](../kroky/vytyceni-stavby.md) | 4. Realizace | 5 | 19,5 | 19,6 |
| 19 | [Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)](../kroky/provedeni-stavby.md) | 4. Realizace | 365 | 19,6 | 31,6 |
| 20 | [Dokončení stavebních prací a převzetí díla](../kroky/dokonceni-stavby.md) | 4. Realizace | 21 | 31,6 | 32,3 |
| 21 | [Revize, zkoušky a měření technických zařízení](../kroky/revize-a-zkousky.md) | 5. Dokončení a kolaudace | 21 | 32,3 | 33,0 |
| 22 | [Zásobování vodou a odpadní vody – dokončení a doklady](../kroky/voda-a-odpadni-vody.md) | 5. Dokončení a kolaudace | 21 | 33,0 | 33,7 |
| 23 | [Podání žádosti o kolaudační rozhodnutí](../kroky/zadost-o-kolaudaci.md) | 5. Dokončení a kolaudace | 3 | 33,7 | 33,8 |
| 24 | [Závěrečná kontrolní prohlídka](../kroky/zaverecna-kontrolni-prohlidka.md) | 5. Dokončení a kolaudace | 15 | 33,8 | 34,3 |
| 25 | [Vydání kolaudačního rozhodnutí](../kroky/kolaudacni-rozhodnuti.md) | 5. Dokončení a kolaudace | 15 | 34,3 | 34,8 |
| 26 | [Zápis budovy do katastru a navazující povinnosti](../kroky/zapis-do-katastru.md) | 5. Dokončení a kolaudace | 30 | 34,8 | 35,8 |

V optimistickým scénáři vede kritická cesta jinudy: Ujasnění záměru, požadavků a rozpočtu → Vyhledání a předvýběr pozemku → Ověření přístupu a dostupnosti sítí → Kupní smlouva a úschova kupní ceny → Vklad do katastru – nabytí vlastnictví pozemku → Stavební záměr a zadání pro projektanta → Výběr projektanta a smlouva o projektových službách → Architektonická studie domu → Vyjádření vlastníků a správců technické infrastruktury → Dokumentace pro povolení stavby (DPP) → Dokumentace pro provádění stavby (DPS) → Výběr zhotovitele a způsobu realizace stavby → Smlouva o dílo se zhotovitelem stavby → Stavbyvedoucí, dozory a BOZP před nástupem na stavbu → Oznámení zahájení stavby a štítek na staveništi → Založení a vedení stavebního deníku → Předání a zařízení staveniště → Vytyčení prostorové polohy stavby → Provedení stavby (zemní práce, hrubá stavba, dokončovací práce) → Dokončení stavebních prací a převzetí díla → Zaměření stavby, geometrický plán a údaje do DTM → Dokumentace skutečného provedení / vyznačení odchylek → Podání žádosti o kolaudační rozhodnutí → Závěrečná kontrolní prohlídka → Vydání kolaudačního rozhodnutí → Zápis budovy do katastru a navazující povinnosti.

V pesimistickým scénáři vede kritická cesta jinudy: Ujasnění záměru, požadavků a rozpočtu → Vyhledání a předvýběr pozemku → Ověření územního plánu a regulací → Orientační prověrka rizik a omezení pozemku → Kupní smlouva a úschova kupní ceny → Vklad do katastru – nabytí vlastnictví pozemku → Stavební záměr a zadání pro projektanta → Výběr projektanta a smlouva o projektových službách → Architektonická studie domu → Vyjádření vlastníků a správců technické infrastruktury → Dokumentace pro povolení stavby (DPP) → Dokumentace pro provádění stavby (DPS) → Výběr zhotovitele a způsobu realizace stavby → Smlouva o dílo se zhotovitelem stavby → Stavbyvedoucí, dozory a BOZP před nástupem na stavbu → Oznámení zahájení stavby a štítek na staveništi → Založení a vedení stavebního deníku → Předání a zařízení staveniště → Vytyčení prostorové polohy stavby → Provedení stavby (zemní práce, hrubá stavba, dokončovací práce) → Dokončení stavebních prací a převzetí díla → Revize, zkoušky a měření technických zařízení → Zásobování vodou a odpadní vody – dokončení a doklady → Podání žádosti o kolaudační rozhodnutí → Závěrečná kontrolní prohlídka → Vydání kolaudačního rozhodnutí → Zápis budovy do katastru a navazující povinnosti.

## Ganttův diagram (obvyklý scénář)

Ilustrativní začátek 2027-01-01. Červeně kroky na kritické cestě; volitelné kroky a kroky s nulovou dobou nejsou zobrazeny.

```mermaid
gantt
  title Stavba RD – orientační časová osa (obvyklý scénář)
  dateFormat YYYY-MM-DD
  axisFormat %m/%Y
  section 1. Pozemek
  Ujasnění záměru, požadavků a rozpočtu :crit, zamer_a_pozadavky, 2027-01-01, 30d
  Vyhledání a předvýběr pozemku :crit, vyhledani_pozemku, 2027-01-31, 120d
  Prověření katastru a právních vad pozemku :overeni_katastru, 2027-05-31, 3d
  Ověření přístupu a dostupnosti sítí :crit, overeni_siti_a_pristupu, 2027-05-31, 21d
  Ověření územního plánu a regulací :overeni_uzemniho_planu, 2027-05-31, 7d
  Orientační prověrka rizik a omezení pozemku :proverka_rizik_pozemku, 2027-06-07, 7d
  Kupní smlouva a úschova kupní ceny :crit, kupni_smlouva, 2027-06-21, 21d
  Vklad do katastru – nabytí vlastnictví pozemku :crit, koupe_pozemku, 2027-07-12, 30d
  section 2. Příprava a projekt
  Inženýrskogeologický průzkum a radonový index pozemku :geologicky_a_radonovy_pruzkum, 2027-08-11, 21d
  Stavební záměr a zadání pro projektanta :crit, zamer_a_zadani, 2027-08-11, 21d
  Zaměření pozemku (polohopis, výškopis, hranice) :zamereni_pozemku, 2027-08-11, 21d
  Výběr projektanta a smlouva o projektových službách :crit, vyber_projektanta, 2027-09-01, 30d
  Architektonická studie domu :crit, architektonicka_studie, 2027-10-01, 45d
  Energetické hodnocení a PENB v projektu :energeticke_hodnoceni_v_projektu, 2027-11-15, 14d
  Vyjádření vlastníků a správců technické infrastruktury :crit, vyjadreni_spravcu_siti, 2027-11-15, 30d
  Dokumentace pro povolení stavby (DPP) :crit, dokumentace_pro_povoleni_stavby, 2027-12-15, 75d
  Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn) :smlouvy_o_pripojeni, 2027-12-15, 45d
  Dokumentace pro provádění stavby (DPS) :crit, provadeci_dokumentace, 2028-02-28, 60d
  Rozpočet stavby :rozpocet_stavby, 2028-02-28, 21d
  Financování stavby (hypotéka, stavební spoření, vlastní zdroje) :financovani_stavby, 2028-03-20, 45d
  Výběr zhotovitele a způsobu realizace stavby :crit, vyber_zhotovitele, 2028-04-28, 60d
  Smlouva o dílo se zhotovitelem stavby :crit, smlouva_o_dilo, 2028-06-27, 21d
  section 3. Povolení stavby
  Závazná stanoviska a vyjádření dotčených orgánů :zavazna_stanoviska_dotcenych_organu, 2028-02-28, 45d
  Podání žádosti o povolení stavby :zadost_o_povoleni_stavby, 2028-04-13, 3d
  Řízení o povolení stavby (vyrozumění, námitky, posouzení) :povolovaci_rizeni, 2028-04-16, 30d
  Rozhodnutí o povolení stavby a nabytí právní moci :povoleni_zameru, 2028-05-16, 20d
  section 4. Realizace
  Stavbyvedoucí, dozory a BOZP před nástupem na stavbu :crit, stavbyvedouci_a_dozor, 2028-07-18, 14d
  Oznámení zahájení stavby a štítek na staveništi :crit, oznameni_zahajeni_stavby, 2028-08-01, 3d
  Založení a vedení stavebního deníku :crit, stavebni_denik, 2028-08-04, 1d
  Předání a zařízení staveniště :crit, zarizeni_staveniste, 2028-08-05, 10d
  Připojení k distribuční soustavě elektřiny :pripojka_elektro, 2028-08-15, 120d
  Provedení přípojek vody a kanalizace, případně studny, jímky nebo ČOV :pripojky_vody_a_kanalizace, 2028-08-15, 30d
  Vytyčení prostorové polohy stavby :crit, vytyceni_stavby, 2028-08-15, 5d
  Provedení stavby (zemní práce, hrubá stavba, dokončovací práce) :crit, provedeni_stavby, 2028-08-20, 365d
  Dokončení stavebních prací a převzetí díla :crit, dokonceni_stavby, 2029-08-20, 21d
  section 5. Dokončení a kolaudace
  Průkaz energetické náročnosti budovy (PENB) :penb, 2029-09-10, 7d
  Revize, zkoušky a měření technických zařízení :crit, revize_a_zkousky, 2029-09-10, 21d
  Zaměření stavby, geometrický plán a údaje do DTM :zamereni_a_geometricky_plan, 2029-09-10, 30d
  Zásobování vodou a odpadní vody – dokončení a doklady :crit, voda_a_odpadni_vody, 2029-10-01, 21d
  Dokumentace skutečného provedení / vyznačení odchylek :dokumentace_skutecneho_provedeni, 2029-10-10, 7d
  Podání žádosti o kolaudační rozhodnutí :crit, zadost_o_kolaudaci, 2029-10-22, 3d
  Závěrečná kontrolní prohlídka :crit, zaverecna_kontrolni_prohlidka, 2029-10-25, 15d
  Vydání kolaudačního rozhodnutí :crit, kolaudacni_rozhodnuti, 2029-11-09, 15d
  Zápis budovy do katastru a navazující povinnosti :crit, zapis_do_katastru, 2029-11-24, 30d
```

## Přehled kroků

| Krok | Fáze | Doba min–obvykle–max (dní) | Zákonná lhůta | Náklady min–max | Pozn. |
|---|---|---|---|---:|---|
| [Ujasnění záměru, požadavků a rozpočtu](../kroky/zamer-a-pozadavky.md) | 1. Pozemek | 7–30–90 |  | – | kritická cesta, odhad čeká na vložení |
| [Předschválení financování koupě](../kroky/financovani-koupe.md) | 1. Pozemek | 7–21–45 |  | 0 Kč – 0 Kč | volitelný, odhad čeká na vložení |
| [Vyhledání a předvýběr pozemku](../kroky/vyhledani-pozemku.md) | 1. Pozemek | 14–120–365 |  | – | kritická cesta, odhad čeká na vložení |
| [Prověření katastru a právních vad pozemku](../kroky/overeni-katastru.md) | 1. Pozemek | 1–3–14 |  | 0 Kč – 5 300 Kč | odhad čeká na vložení |
| [Ověření přístupu a dostupnosti sítí](../kroky/overeni-siti-a-pristupu.md) | 1. Pozemek | 7–21–60 |  | 2 000 Kč – 15 000 Kč | kritická cesta, odhad čeká na vložení |
| [Ověření územního plánu a regulací](../kroky/overeni-uzemniho-planu.md) | 1. Pozemek | 1–7–45 | Předběžná informace stavebního úřadu do 30 dnů (§ 174 stavebního zákona č. 283/2021 Sb.); od 2028 ji bude vydávat státní stavební správa (novela 215/2026 Sb.) | 0 Kč – 2 000 Kč | odhad čeká na vložení |
| [Rezervační smlouva nebo smlouva o smlouvě budoucí (volitelné)](../kroky/rezervacni-smlouva.md) | 1. Pozemek | 1–5–14 |  | 13 000 Kč – 110 000 Kč | volitelný, odhad čeká na vložení |
| [Úvěrová a zástavní smlouva (při financování úvěrem)](../kroky/uverova-a-zastavni-smlouva.md) | 1. Pozemek | 14–30–60 |  | 2 000 Kč – 13 900 Kč | volitelný, odhad čeká na vložení |
| [Orientační prověrka rizik a omezení pozemku](../kroky/proverka-rizik-pozemku.md) | 1. Pozemek | 2–7–21 |  | 0 Kč – 308 000 Kč | odhad čeká na vložení |
| [Dělení nebo scelení pozemků (volitelné)](../kroky/deleni-sceleni-pozemku.md) | 1. Pozemek | 30–75–150 |  | 4 000 Kč – 22 000 Kč | volitelný, odhad čeká na vložení |
| [Kupní smlouva a úschova kupní ceny](../kroky/kupni-smlouva.md) | 1. Pozemek | 7–21–60 |  | 710 100 Kč – 10 032 000 Kč | kritická cesta, odhad čeká na vložení |
| [Vklad do katastru – nabytí vlastnictví pozemku](../kroky/koupe-pozemku.md) | 1. Pozemek | 20–30–60 | Katastrální úřad rozhoduje o vkladu do 20 dnů od podání návrhu (§ 17 katastrálního zákona 256/2013 Sb.; v praxi se lhůty u složitějších případů prodlužují); vlastnictví vzniká s účinky ke dni podání návrhu | 2 000 Kč – 6 000 Kč | kritická cesta, odhad čeká na vložení |
| [Inženýrskogeologický průzkum a radonový index pozemku](../kroky/geologicky-a-radonovy-pruzkum.md) | 2. Příprava a projekt | 7–21–45 |  | 8 000 Kč – 38 000 Kč | odhad čeká na vložení |
| [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md) | 2. Příprava a projekt | 7–21–60 |  | – | kritická cesta, odhad čeká na vložení |
| [Zaměření pozemku (polohopis, výškopis, hranice)](../kroky/zamereni-pozemku.md) | 2. Příprava a projekt | 7–21–45 |  | 9 000 Kč – 45 000 Kč | odhad čeká na vložení |
| [Výběr projektanta a smlouva o projektových službách](../kroky/vyber-projektanta.md) | 2. Příprava a projekt | 14–30–60 |  | – | kritická cesta, odhad čeká na vložení |
| [Architektonická studie domu](../kroky/architektonicka-studie.md) | 2. Příprava a projekt | 21–45–120 |  | 30 000 Kč – 150 000 Kč | kritická cesta, odhad čeká na vložení |
| [Energetické hodnocení a PENB v projektu](../kroky/energeticke-hodnoceni-v-projektu.md) | 2. Příprava a projekt | 7–14–30 |  | 5 000 Kč – 20 000 Kč | odhad čeká na vložení |
| [Hydrogeologický průzkum (volitelné)](../kroky/hydrogeologicky-pruzkum.md) | 2. Příprava a projekt | 14–30–60 |  | 4 500 Kč – 35 000 Kč | volitelný, odhad čeká na vložení |
| [Vyjádření vlastníků a správců technické infrastruktury](../kroky/vyjadreni-spravcu-siti.md) | 2. Příprava a projekt | 14–30–60 |  | 0 Kč – 5 000 Kč | kritická cesta, odhad čeká na vložení |
| [Dotace Nová zelená úsporám (volitelné)](../kroky/dotace-nzu.md) | 2. Příprava a projekt | 1–3–14 |  | – | volitelný, odhad čeká na vložení |
| [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md) | 2. Příprava a projekt | 30–75–150 |  | 100 000 Kč – 350 000 Kč | kritická cesta, odhad čeká na vložení |
| [Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn)](../kroky/smlouvy-o-pripojeni.md) | 2. Příprava a projekt | 14–45–120 |  | 0 Kč – 100 000 Kč | odhad čeká na vložení |
| [Dokumentace pro provádění stavby (DPS)](../kroky/provadeci-dokumentace.md) | 2. Příprava a projekt | 30–60–120 |  | 100 000 Kč – 300 000 Kč | kritická cesta, odhad čeká na vložení |
| [Rozpočet stavby](../kroky/rozpocet-stavby.md) | 2. Příprava a projekt | 7–21–45 |  | 0 Kč – 50 000 Kč | odhad čeká na vložení |
| [Financování stavby (hypotéka, stavební spoření, vlastní zdroje)](../kroky/financovani-stavby.md) | 2. Příprava a projekt | 21–45–90 |  | 0 Kč – 30 000 Kč | odhad čeká na vložení |
| [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md) | 2. Příprava a projekt | 30–60–120 |  | – | kritická cesta, odhad čeká na vložení |
| [Smlouva o dílo se zhotovitelem stavby](../kroky/smlouva-o-dilo.md) | 2. Příprava a projekt | 7–21–45 |  | 3 000 Kč – 20 000 Kč | kritická cesta, odhad čeká na vložení |
| [Předběžná informace stavebního úřadu a dotčených orgánů (volitelné)](../kroky/predbezna-informace.md) | 3. Povolení stavby | 7–20–30 | 30 dnů (§ 174 stavebního zákona; ověřit přesné znění po novele 215/2026 Sb.) | 0 Kč – 1 000 Kč | volitelný |
| [Povolení vodního díla a nakládání s vodami (volitelné – studna, ČOV, vsak)](../kroky/povoleni-nakladani-s-vodami.md) | 3. Povolení stavby | 30–60–120 | Dle správního řádu 30 dnů, ve složitých případech 60 dnů (§ 71 zákona 500/2004 Sb.); ověřit ve vodním zákoně po novele 215/2026 Sb. | 18 000 Kč – 55 000 Kč | volitelný, odhad čeká na vložení |
| [Souhlasy sousedů a dalších účastníků pro zrychlené řízení (volitelné)](../kroky/souhlasy-ucastniku-rizeni.md) | 3. Povolení stavby | 7–21–60 |  | 0 Kč – 3 000 Kč | volitelný |
| [Závazná stanoviska a vyjádření dotčených orgánů](../kroky/zavazna-stanoviska-dotcenych-organu.md) | 3. Povolení stavby | 30–45–90 | 30 dnů pro dotčený orgán; marným uplynutím vzniká fikce souhlasného stanoviska bez podmínek (§ 175-179a stavebního zákona; po novele 215/2026 Sb. nelze lhůtu prodloužit) | 5 000 Kč – 30 000 Kč | odhad čeká na vložení |
| [Podání žádosti o povolení stavby](../kroky/zadost-o-povoleni-stavby.md) | 3. Povolení stavby | 1–3–14 |  | 10 000 Kč – 18 000 Kč | odhad čeká na vložení |
| [Řízení o povolení stavby (vyrozumění, námitky, posouzení)](../kroky/povolovaci-rizeni.md) | 3. Povolení stavby | 15–30–90 | 30 dnů od zahájení řízení u jednoduché stavby (rodinný dům), ve složitějších případech nebo při ústním jednání lze prodloužit až o 30 dnů (§ 196 stavebního zákona); lhůta neběží při vyžádání chybějících stanovisek; od 1. 1. 2027 nelze u jednoduchých staveb prodloužit (ověřit znění § 196) | – | odhad čeká na vložení |
| [Rozhodnutí o povolení stavby a nabytí právní moci](../kroky/povoleni-zameru.md) | 3. Povolení stavby | 15–20–45 | Odvolání do 15 dnů od doručení rozhodnutí (§ 83 správního řádu); doba na rozhodnutí je započtena v kroku povolovaci-rizeni | – | odhad čeká na vložení |
| [Změna povolení (změna stavby před dokončením, volitelné)](../kroky/zmena-povoleni.md) | 3. Povolení stavby | 14–30–60 | 30 dnů u jednoduché stavby, ve složitějších případech až 60 dnů (§ 196 stavebního zákona; ověřit znění po novele 215/2026 Sb.) | 7 500 Kč – 42 500 Kč | volitelný, odhad čeká na vložení |
| [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](../kroky/stavbyvedouci-a-dozor.md) | 4. Realizace | 7–14–45 |  | 135 000 Kč – 425 000 Kč | kritická cesta, odhad čeká na vložení |
| [Oznámení zahájení stavby a štítek na staveništi](../kroky/oznameni-zahajeni-stavby.md) | 4. Realizace | 1–3–14 |  | 0 Kč – 0 Kč | kritická cesta, odhad čeká na vložení |
| [Kontrolní prohlídky stavby během výstavby (volitelné)](../kroky/kontrolni-prohlidky-stavby.md) | 4. Realizace | 1–3–14 |  | 0 Kč – 0 Kč | volitelný, odhad čeká na vložení |
| [Založení a vedení stavebního deníku](../kroky/stavebni-denik.md) | 4. Realizace | 1–1–3 |  | 0 Kč – 1 500 Kč | kritická cesta, odhad čeká na vložení |
| [Předání a zařízení staveniště](../kroky/zarizeni-staveniste.md) | 4. Realizace | 3–10–30 |  | 15 000 Kč – 100 000 Kč | kritická cesta, odhad čeká na vložení |
| [Připojení k distribuční soustavě elektřiny](../kroky/pripojka-elektro.md) | 4. Realizace | 30–120–540 |  | 33 750 Kč – 92 640 Kč | odhad čeká na vložení |
| [Připojení k plynárenské distribuční soustavě (volitelné)](../kroky/pripojka-plynu.md) | 4. Realizace | 30–60–180 |  | 33 000 Kč – 108 000 Kč | volitelný, odhad čeká na vložení |
| [Provedení přípojek vody a kanalizace, případně studny, jímky nebo ČOV](../kroky/pripojky-vody-a-kanalizace.md) | 4. Realizace | 14–30–90 |  | 123 000 Kč – 530 000 Kč | odhad čeká na vložení |
| [Vytyčení prostorové polohy stavby](../kroky/vytyceni-stavby.md) | 4. Realizace | 1–5–14 |  | 8 000 Kč – 25 000 Kč | kritická cesta, odhad čeká na vložení |
| [Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)](../kroky/provedeni-stavby.md) | 4. Realizace | 180–365–720 |  | 4 560 000 Kč – 7 050 000 Kč | kritická cesta, odhad čeká na vložení |
| [Dokončení stavebních prací a převzetí díla](../kroky/dokonceni-stavby.md) | 4. Realizace | 7–21–60 |  | 0 Kč – 50 000 Kč | kritická cesta, odhad čeká na vložení |
| [Průkaz energetické náročnosti budovy (PENB)](../kroky/penb.md) | 5. Dokončení a kolaudace | 3–7–21 |  | 4 000 Kč – 15 000 Kč | odhad čeká na vložení |
| [Revize, zkoušky a měření technických zařízení](../kroky/revize-a-zkousky.md) | 5. Dokončení a kolaudace | 7–21–45 |  | 7 000 Kč – 26 500 Kč | kritická cesta, odhad čeká na vložení |
| [Zaměření stavby, geometrický plán a údaje do DTM](../kroky/zamereni-a-geometricky-plan.md) | 5. Dokončení a kolaudace | 14–30–60 |  | 3 000 Kč – 14 000 Kč | odhad čeká na vložení |
| [Zkušební provoz (jen je-li nařízen)](../kroky/zkusebni-provoz.md) | 5. Dokončení a kolaudace | 30–180–365 |  | 1 000 Kč – 2 000 Kč | volitelný, odhad čeká na vložení |
| [Povolení předčasného užívání (volitelné)](../kroky/predcasne-uzivani.md) | 5. Dokončení a kolaudace | 15–30–45 |  | 1 000 Kč – 2 000 Kč | volitelný, odhad čeká na vložení |
| [Stanoviska dotčených orgánů a splnění podmínek povolení](../kroky/stanoviska-a-souvisejici-povoleni.md) | 5. Dokončení a kolaudace | 0–7–30 |  | 0 Kč – 5 000 Kč | volitelný, odhad čeká na vložení |
| [Zásobování vodou a odpadní vody – dokončení a doklady](../kroky/voda-a-odpadni-vody.md) | 5. Dokončení a kolaudace | 7–21–60 |  | 2 000 Kč – 16 000 Kč | kritická cesta, odhad čeká na vložení |
| [Dokumentace skutečného provedení / vyznačení odchylek](../kroky/dokumentace-skutecneho-provedeni.md) | 5. Dokončení a kolaudace | 3–7–30 |  | 15 000 Kč – 75 000 Kč | odhad čeká na vložení |
| [Kolaudace u autorizovaného inspektora (alternativa)](../kroky/kolaudace-autorizovanym-inspektorem.md) | 5. Dokončení a kolaudace | 15–30–60 |  | 15 000 Kč – 60 000 Kč | volitelný, odhad čeká na vložení |
| [Podání žádosti o kolaudační rozhodnutí](../kroky/zadost-o-kolaudaci.md) | 5. Dokončení a kolaudace | 1–3–14 |  | 1 000 Kč – 2 000 Kč | kritická cesta, odhad čeká na vložení |
| [Závěrečná kontrolní prohlídka](../kroky/zaverecna-kontrolni-prohlidka.md) | 5. Dokončení a kolaudace | 7–15–30 | prohlídka do 15 dnů od úplné žádosti, vyrozumění 5 dnů předem (§ 234 SZ po novele 215/2026 Sb. - dle sekundárních zdrojů) | – | kritická cesta, odhad čeká na vložení |
| [Vydání kolaudačního rozhodnutí](../kroky/kolaudacni-rozhodnuti.md) | 5. Dokončení a kolaudace | 5–15–30 | do 15 dnů od závěrečné kontrolní prohlídky, resp. od žádosti, pokud se prohlídka nekonala (§ 235 SZ) | – | kritická cesta, odhad čeká na vložení |
| [Zápis budovy do katastru a navazující povinnosti](../kroky/zapis-do-katastru.md) | 5. Dokončení a kolaudace | 10–30–60 |  | 0 Kč – 2 000 Kč | kritická cesta, odhad čeká na vložení |

Odhad čeká na vložení do kroku: 58 kroků (data/odhady-cekajici). Bez odhadu: 0 kroků.
