# Časová osa a orientační náklady

<!-- Soubor je generovaný skriptem skripty/casova_osa.py. Needitujte ručně. -->

> **Orientační odhad.** Doby a ceny jsou hrubé odhady z veřejných zdrojů (ceníky, sazebník
> správních poplatků, zákonné lhůty) s cenovou úrovní 2026. Skutečnost se může výrazně lišit
> podle lokality, velikosti domu, vytížení úřadů a dodavatelů. Zdroje jsou u každého kroku
> v polích `doba` a `naklady`.

## Celková doba (od záměru po zápis do katastru)

| Scénář | Dní | Měsíců |
|---|---:|---:|
| optimistický | 450 | 14,8 |
| obvyklý | 1099 | 36,2 |
| pesimistický | 2530 | 83,2 |

Volitelné kroky (např. změna povolení, plynová přípojka, zkušební provoz) nejsou v základním odhadu započteny.
Scénáře počítají s tím, že kroky bez vzájemné závislosti běží souběžně.

## Celkové náklady

| Druh nákladů | Základ min | Základ max | Volitelné min | Volitelné max |
|---|---:|---:|---:|---:|
| Cena pozemku | 700 000 Kč | 10 000 000 Kč | 0 Kč | 0 Kč |
| Stavba (zhotovitel) | 4 575 000 Kč | 7 110 000 Kč | 1 287 000 Kč | 3 225 000 Kč |
| Služby (projekce, geodet, právník, revize…) | 199 500 Kč | 803 500 Kč | 530 750 Kč | 1 611 200 Kč |
| Správní a jiné poplatky | 28 100 Kč | 43 900 Kč | 12 100 Kč | 346 000 Kč |
| Ostatní | 0 Kč | 194 500 Kč | 39 000 Kč | 168 000 Kč |
| **Celkem** | **5 502 600 Kč** | **18 151 900 Kč** | **1 868 850 Kč** | **5 350 200 Kč** |

Vedlejší náklady bez ceny pozemku a stavby (základ): **227 600 Kč až 1 041 900 Kč**.

## Kritická cesta (obvyklý scénář)

Kroky, jejichž zdržení posune dokončení celé stavby.

| # | Krok | Fáze | Doba (dní) | Začátek (měsíc) | Konec (měsíc) |
|---:|---|---|---:|---:|---:|
| 1 | [Ujasnění záměru, požadavků a rozpočtu](../kroky/zamer-a-pozadavky.md) | 1. Pozemek | 30 | 0,0 | 1,0 |
| 2 | [Vyhledání a předvýběr pozemku](../kroky/vyhledani-pozemku.md) | 1. Pozemek | 120 | 1,0 | 4,9 |
| 3 | [Prověření katastru a právních vad pozemku](../kroky/overeni-katastru.md) | 1. Pozemek | 3 | 4,9 | 5,0 |
| 4 | [Ověření přístupu a dostupnosti sítí](../kroky/overeni-siti-a-pristupu.md) | 1. Pozemek | 21 | 5,0 | 5,7 |
| 5 | [Kupní smlouva a úschova kupní ceny](../kroky/kupni-smlouva.md) | 1. Pozemek | 21 | 5,7 | 6,4 |
| 6 | [Vklad do katastru – nabytí vlastnictví pozemku](../kroky/koupe-pozemku.md) | 1. Pozemek | 30 | 6,4 | 7,4 |
| 7 | [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md) | 2. Příprava a projekt | 21 | 7,4 | 8,1 |
| 8 | [Výběr projektanta a smlouva o projektových službách](../kroky/vyber-projektanta.md) | 2. Příprava a projekt | 30 | 8,1 | 9,1 |
| 9 | [Architektonická studie domu](../kroky/architektonicka-studie.md) | 2. Příprava a projekt | 45 | 9,1 | 10,6 |
| 10 | [Vyjádření vlastníků a správců technické infrastruktury](../kroky/vyjadreni-spravcu-siti.md) | 2. Příprava a projekt | 30 | 10,6 | 11,5 |
| 11 | [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md) | 2. Příprava a projekt | 75 | 11,5 | 14,0 |
| 12 | [Rozpočet stavby](../kroky/rozpocet-stavby.md) | 2. Příprava a projekt | 21 | 14,0 | 14,7 |
| 13 | [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md) | 2. Příprava a projekt | 60 | 14,7 | 16,7 |
| 14 | [Financování stavby (hypotéka, stavební spoření, vlastní zdroje)](../kroky/financovani-stavby.md) | 2. Příprava a projekt | 45 | 16,7 | 18,2 |
| 15 | [Smlouva o dílo se zhotovitelem stavby](../kroky/smlouva-o-dilo.md) | 2. Příprava a projekt | 21 | 18,2 | 18,8 |
| 16 | [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](../kroky/stavbyvedouci-a-dozor.md) | 4. Realizace | 14 | 18,8 | 19,3 |
| 17 | [Oznámení zahájení stavby a štítek na staveništi](../kroky/oznameni-zahajeni-stavby.md) | 4. Realizace | 3 | 19,3 | 19,4 |
| 18 | [Založení a vedení stavebního deníku](../kroky/stavebni-denik.md) | 4. Realizace | 1 | 19,4 | 19,4 |
| 19 | [Předání a zařízení staveniště](../kroky/zarizeni-staveniste.md) | 4. Realizace | 10 | 19,4 | 19,8 |
| 20 | [Vytyčení prostorové polohy stavby](../kroky/vytyceni-stavby.md) | 4. Realizace | 5 | 19,8 | 19,9 |
| 21 | [Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)](../kroky/provedeni-stavby.md) | 4. Realizace | 365 | 19,9 | 31,9 |
| 22 | [Dokončení stavebních prací a převzetí díla](../kroky/dokonceni-stavby.md) | 4. Realizace | 21 | 31,9 | 32,6 |
| 23 | [Zaměření stavby, geometrický plán a údaje do DTM](../kroky/zamereni-a-geometricky-plan.md) | 5. Dokončení a kolaudace | 30 | 32,6 | 33,6 |
| 24 | [Dokumentace skutečného provedení / vyznačení odchylek](../kroky/dokumentace-skutecneho-provedeni.md) | 5. Dokončení a kolaudace | 7 | 33,6 | 33,8 |
| 25 | [Průkaz energetické náročnosti budovy (PENB)](../kroky/penb.md) | 5. Dokončení a kolaudace | 7 | 33,8 | 34,1 |
| 26 | [Podání žádosti o kolaudační rozhodnutí](../kroky/zadost-o-kolaudaci.md) | 5. Dokončení a kolaudace | 3 | 34,1 | 34,2 |
| 27 | [Závěrečná kontrolní prohlídka](../kroky/zaverecna-kontrolni-prohlidka.md) | 5. Dokončení a kolaudace | 15 | 34,2 | 34,7 |
| 28 | [Vydání kolaudačního rozhodnutí](../kroky/kolaudacni-rozhodnuti.md) | 5. Dokončení a kolaudace | 15 | 34,7 | 35,2 |
| 29 | [Zápis budovy do katastru a navazující povinnosti](../kroky/zapis-do-katastru.md) | 5. Dokončení a kolaudace | 30 | 35,2 | 36,2 |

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
  Prověření katastru a právních vad pozemku :crit, overeni_katastru, 2027-05-31, 3d
  Ověření územního plánu a regulací :overeni_uzemniho_planu, 2027-05-31, 7d
  Ověření přístupu a dostupnosti sítí :crit, overeni_siti_a_pristupu, 2027-06-03, 21d
  Orientační prověrka rizik a omezení pozemku :proverka_rizik_pozemku, 2027-06-07, 7d
  Kupní smlouva a úschova kupní ceny :crit, kupni_smlouva, 2027-06-24, 21d
  Vklad do katastru – nabytí vlastnictví pozemku :crit, koupe_pozemku, 2027-07-15, 30d
  section 2. Příprava a projekt
  Inženýrskogeologický průzkum a radonový index pozemku :geologicky_a_radonovy_pruzkum, 2027-08-14, 21d
  Stavební záměr a zadání pro projektanta :crit, zamer_a_zadani, 2027-08-14, 21d
  Zaměření pozemku (polohopis, výškopis, hranice) :zamereni_pozemku, 2027-08-14, 21d
  Výběr projektanta a smlouva o projektových službách :crit, vyber_projektanta, 2027-09-04, 30d
  Architektonická studie domu :crit, architektonicka_studie, 2027-10-04, 45d
  Energetické hodnocení a PENB v projektu :energeticke_hodnoceni_v_projektu, 2027-11-18, 14d
  Vyjádření vlastníků a správců technické infrastruktury :crit, vyjadreni_spravcu_siti, 2027-11-18, 30d
  Dokumentace pro povolení stavby (DPP) :crit, dokumentace_pro_povoleni_stavby, 2027-12-18, 75d
  Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn) :smlouvy_o_pripojeni, 2027-12-18, 45d
  Rozpočet stavby :crit, rozpocet_stavby, 2028-03-02, 21d
  Výběr zhotovitele a způsobu realizace stavby :crit, vyber_zhotovitele, 2028-03-23, 60d
  Financování stavby (hypotéka, stavební spoření, vlastní zdroje) :crit, financovani_stavby, 2028-05-22, 45d
  Smlouva o dílo se zhotovitelem stavby :crit, smlouva_o_dilo, 2028-07-06, 21d
  section 3. Povolení stavby
  Závazná stanoviska a vyjádření dotčených orgánů :zavazna_stanoviska_dotcenych_organu, 2028-03-02, 45d
  Podání žádosti o povolení stavby :zadost_o_povoleni_stavby, 2028-04-16, 3d
  Řízení o povolení stavby (vyrozumění, námitky, posouzení) :povolovaci_rizeni, 2028-04-19, 30d
  Rozhodnutí o povolení stavby a nabytí právní moci :povoleni_zameru, 2028-05-19, 20d
  section 4. Realizace
  Stavbyvedoucí, dozory a BOZP před nástupem na stavbu :crit, stavbyvedouci_a_dozor, 2028-07-27, 14d
  Oznámení zahájení stavby a štítek na staveništi :crit, oznameni_zahajeni_stavby, 2028-08-10, 3d
  Založení a vedení stavebního deníku :crit, stavebni_denik, 2028-08-13, 1d
  Předání a zařízení staveniště :crit, zarizeni_staveniste, 2028-08-14, 10d
  Připojení k distribuční soustavě elektřiny :pripojka_elektro, 2028-08-24, 120d
  Provedení přípojek vody a kanalizace :pripojky_vody_a_kanalizace, 2028-08-24, 30d
  Vytyčení prostorové polohy stavby :crit, vytyceni_stavby, 2028-08-24, 5d
  Provedení stavby (zemní práce, hrubá stavba, dokončovací práce) :crit, provedeni_stavby, 2028-08-29, 365d
  Dokončení stavebních prací a převzetí díla :crit, dokonceni_stavby, 2029-08-29, 21d
  section 5. Dokončení a kolaudace
  Revize, zkoušky a měření technických zařízení :revize_a_zkousky, 2029-09-19, 21d
  Zaměření stavby, geometrický plán a údaje do DTM :crit, zamereni_a_geometricky_plan, 2029-09-19, 30d
  Zásobování vodou a odpadní vody – dokončení a doklady :voda_a_odpadni_vody, 2029-10-10, 21d
  Dokumentace skutečného provedení / vyznačení odchylek :crit, dokumentace_skutecneho_provedeni, 2029-10-19, 7d
  Průkaz energetické náročnosti budovy (PENB) :crit, penb, 2029-10-26, 7d
  Podání žádosti o kolaudační rozhodnutí :crit, zadost_o_kolaudaci, 2029-11-02, 3d
  Závěrečná kontrolní prohlídka :crit, zaverecna_kontrolni_prohlidka, 2029-11-05, 15d
  Vydání kolaudačního rozhodnutí :crit, kolaudacni_rozhodnuti, 2029-11-20, 15d
  Zápis budovy do katastru a navazující povinnosti :crit, zapis_do_katastru, 2029-12-05, 30d
```

## Přehled kroků

| Krok | Fáze | Doba min–obvykle–max (dní) | Zákonná lhůta | Náklady min–max | Pozn. |
|---|---|---|---|---:|---|
| [Ujasnění záměru, požadavků a rozpočtu](../kroky/zamer-a-pozadavky.md) | 1. Pozemek | 7–30–90 |  | – | kritická cesta |
| [Předschválení financování koupě](../kroky/financovani-koupe.md) | 1. Pozemek | 7–21–45 |  | 0 Kč – 0 Kč | volitelný |
| [Vyhledání a předvýběr pozemku](../kroky/vyhledani-pozemku.md) | 1. Pozemek | 14–120–365 |  | – | kritická cesta |
| [Prověření katastru a právních vad pozemku](../kroky/overeni-katastru.md) | 1. Pozemek | 1–3–14 |  | 0 Kč – 5 300 Kč | kritická cesta |
| [Ověření územního plánu a regulací](../kroky/overeni-uzemniho-planu.md) | 1. Pozemek | 1–7–45 | Předběžná informace stavebního úřadu do 30 dnů od požádání (§ 174 odst. 2 stavebního zákona č. 283/2021 Sb.) | 0 Kč – 1 000 Kč |  |
| [Ověření přístupu a dostupnosti sítí](../kroky/overeni-siti-a-pristupu.md) | 1. Pozemek | 7–21–60 |  | 2 000 Kč – 15 000 Kč | kritická cesta |
| [Rezervační smlouva nebo smlouva o smlouvě budoucí (volitelné)](../kroky/rezervacni-smlouva.md) | 1. Pozemek | 1–5–14 |  | 13 000 Kč – 110 000 Kč | volitelný |
| [Úvěrová a zástavní smlouva (při financování úvěrem)](../kroky/uverova-a-zastavni-smlouva.md) | 1. Pozemek | 14–30–60 |  | 2 000 Kč – 13 900 Kč | volitelný |
| [Orientační prověrka rizik a omezení pozemku](../kroky/proverka-rizik-pozemku.md) | 1. Pozemek | 2–7–21 |  | 0 Kč – 308 000 Kč |  |
| [Dělení nebo scelení pozemků (volitelné)](../kroky/deleni-sceleni-pozemku.md) | 1. Pozemek | 30–75–150 |  | 4 000 Kč – 21 000 Kč | volitelný |
| [Kupní smlouva a úschova kupní ceny](../kroky/kupni-smlouva.md) | 1. Pozemek | 7–21–60 |  | 710 100 Kč – 10 032 000 Kč | kritická cesta |
| [Vklad do katastru – nabytí vlastnictví pozemku](../kroky/koupe-pozemku.md) | 1. Pozemek | 20–30–60 | Katastrální úřad vklad povolí nejdříve po uplynutí 20 dnů od odeslání informace o tom, že práva jsou dotčena změnou (§ 18 odst. 1 katastrálního zákona 256/2013 Sb.); pevnou lhůtu pro rozhodnutí zákon nestanoví. Právní účinky nastávají k okamžiku, kdy návrh došel katastrálnímu úřadu (§ 10) | 2 000 Kč – 6 000 Kč | kritická cesta |
| [Inženýrskogeologický průzkum a radonový index pozemku](../kroky/geologicky-a-radonovy-pruzkum.md) | 2. Příprava a projekt | 7–21–45 |  | 8 000 Kč – 38 000 Kč |  |
| [Stavební záměr a zadání pro projektanta](../kroky/zamer-a-zadani.md) | 2. Příprava a projekt | 7–21–60 |  | – | kritická cesta |
| [Zaměření pozemku (polohopis, výškopis, hranice)](../kroky/zamereni-pozemku.md) | 2. Příprava a projekt | 7–21–45 |  | 9 000 Kč – 45 000 Kč |  |
| [Výběr projektanta a smlouva o projektových službách](../kroky/vyber-projektanta.md) | 2. Příprava a projekt | 14–30–60 |  | – | kritická cesta |
| [Architektonická studie domu](../kroky/architektonicka-studie.md) | 2. Příprava a projekt | 21–45–120 |  | 30 000 Kč – 150 000 Kč | kritická cesta |
| [Energetické hodnocení a PENB v projektu](../kroky/energeticke-hodnoceni-v-projektu.md) | 2. Příprava a projekt | 7–14–30 |  | 5 000 Kč – 20 000 Kč |  |
| [Hydrogeologický průzkum (volitelné)](../kroky/hydrogeologicky-pruzkum.md) | 2. Příprava a projekt | 14–30–60 |  | 3 000 Kč – 30 000 Kč | volitelný |
| [Návrh vsaku a nádrže na dešťovou vodu (volitelné)](../kroky/navrh-vsakovani.md) | 2. Příprava a projekt | 7–14–30 |  | 0 Kč – 10 000 Kč | volitelný |
| [Průzkum vsakování dešťové vody (volitelné)](../kroky/pruzkum-vsakovani.md) | 2. Příprava a projekt | 14–30–60 |  | 5 000 Kč – 15 000 Kč | volitelný |
| [Volba žumpy nebo domovní ČOV (volitelné)](../kroky/volba-zumpa-nebo-cov.md) | 2. Příprava a projekt | 3–14–30 |  | 0 Kč – 5 000 Kč | volitelný |
| [Vyjádření vlastníků a správců technické infrastruktury](../kroky/vyjadreni-spravcu-siti.md) | 2. Příprava a projekt | 14–30–60 | 30 dnů od doručení úplné žádosti, u energetické infrastruktury lze prodloužit o 15 dnů (§ 181 odst. 1 SZ) | 0 Kč – 5 000 Kč | kritická cesta |
| [Dotace Nová zelená úsporám (volitelné)](../kroky/dotace-nzu.md) | 2. Příprava a projekt | 1–3–14 |  | – | volitelný |
| [Dokumentace pro povolení stavby (DPP)](../kroky/dokumentace-pro-povoleni-stavby.md) | 2. Příprava a projekt | 30–75–150 |  | 100 000 Kč – 350 000 Kč | kritická cesta |
| [Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn)](../kroky/smlouvy-o-pripojeni.md) | 2. Příprava a projekt | 14–45–120 |  | 0 Kč – 100 000 Kč |  |
| [Dokumentace pro provádění stavby (DPS)](../kroky/provadeci-dokumentace.md) | 2. Příprava a projekt | 30–60–120 |  | 100 000 Kč – 300 000 Kč | volitelný |
| [Rozpočet stavby](../kroky/rozpocet-stavby.md) | 2. Příprava a projekt | 7–21–45 |  | 0 Kč – 36 300 Kč | kritická cesta |
| [Výběr zhotovitele a způsobu realizace stavby](../kroky/vyber-zhotovitele.md) | 2. Příprava a projekt | 30–60–120 |  | – | kritická cesta |
| [Financování stavby (hypotéka, stavební spoření, vlastní zdroje)](../kroky/financovani-stavby.md) | 2. Příprava a projekt | 21–45–90 |  | 0 Kč – 30 000 Kč | kritická cesta |
| [Smlouva o dílo se zhotovitelem stavby](../kroky/smlouva-o-dilo.md) | 2. Příprava a projekt | 7–21–45 |  | 3 000 Kč – 20 000 Kč | kritická cesta |
| [Předběžná informace stavebního úřadu a dotčených orgánů (volitelné)](../kroky/predbezna-informace.md) | 3. Povolení stavby | 7–20–30 | 30 dnů od požádání (§ 174 odst. 2 až 5 stavebního zákona) | 1 000 Kč – 1 000 Kč | volitelný |
| [Povolení domovní ČOV a vypouštění (volitelné)](../kroky/povoleni-domovni-cov.md) | 3. Povolení stavby | 0–14–90 | Samostatné povolení k vypouštění: v jednoduchých věcech bezodkladně, jinak do 60 dnů, ve zvlášť složitých případech do 3 měsíců (§ 115 odst. 9 VZ, do 31. 12. 2026 odst. 10) | 15 000 Kč – 45 000 Kč | volitelný |
| [Jaká povolení k vodám potřebujete (volitelné – studna, ČOV, vsak)](../kroky/povoleni-nakladani-s-vodami.md) | 3. Povolení stavby | 1–7–30 |  | 0 Kč – 0 Kč | volitelný |
| [Povolení studny a odběru podzemní vody (volitelné)](../kroky/povoleni-studny.md) | 3. Povolení stavby | 14–60–90 | Povolení k odběru: v jednoduchých věcech bezodkladně, jinak do 60 dnů, ve zvlášť složitých případech do 3 měsíců (§ 115 odst. 9 VZ, do 31. 12. 2026 odst. 10) | 9 000 Kč – 30 000 Kč | volitelný |
| [Souhlasy sousedů a dalších účastníků pro zrychlené řízení (volitelné)](../kroky/souhlasy-ucastniku-rizeni.md) | 3. Povolení stavby | 7–21–60 |  | 0 Kč – 3 000 Kč | volitelný |
| [Závazná stanoviska a vyjádření dotčených orgánů](../kroky/zavazna-stanoviska-dotcenych-organu.md) | 3. Povolení stavby | 30–45–90 | 30 dnů pro dotčený orgán; marným uplynutím vzniká fikce souhlasného stanoviska bez podmínek (§ 178 odst. 1 a 3 stavebního zákona), lhůtu nelze prodloužit; JES do 60 dnů, prodloužitelných o 30 dnů (§ 5 zákona 148/2023 Sb.) | 5 000 Kč – 26 000 Kč |  |
| [Podání žádosti o povolení stavby](../kroky/zadost-o-povoleni-stavby.md) | 3. Povolení stavby | 1–3–14 |  | 10 000 Kč – 18 000 Kč |  |
| [Řízení o povolení stavby (vyrozumění, námitky, posouzení)](../kroky/povolovaci-rizeni.md) | 3. Povolení stavby | 15–30–90 | 30 dnů od zahájení řízení u jednoduché stavby (rodinný dům); usnesením lze prodloužit až o 30 dnů ve zvlášť složitých případech nebo při ústním jednání, až o 60 dnů při velkém počtu účastníků, doručování veřejnou vyhláškou nebo do ciziny (§ 196 stavebního zákona); lhůta se staví při vyžádání chybějících stanovisek | – |  |
| [Rozhodnutí o povolení stavby a nabytí právní moci](../kroky/povoleni-zameru.md) | 3. Povolení stavby | 15–20–45 | Odvolání do 15 dnů od oznámení rozhodnutí (§ 83 správního řádu); doba na rozhodnutí je započtena v kroku povolovaci-rizeni | – |  |
| [Změna povolení (změna stavby před dokončením, volitelné)](../kroky/zmena-povoleni.md) | 3. Povolení stavby | 14–30–60 | 30 dnů u jednoduché stavby nebo je-li rozhodnutí prvním úkonem; usnesením lze prodloužit až o 30 dnů ve zvlášť složitých případech nebo při ústním jednání (§ 196 odst. 1 a 2, § 200 odst. 4 stavebního zákona) | 7 000 Kč – 42 500 Kč | volitelný |
| [Provedení studny (volitelné)](../kroky/provedeni-studny.md) | 4. Realizace | 3–21–60 |  | 70 000 Kč – 237 000 Kč | volitelný |
| [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](../kroky/stavbyvedouci-a-dozor.md) | 4. Realizace | 7–14–45 |  | 135 000 Kč – 425 000 Kč | kritická cesta |
| [Oznámení zahájení stavby a štítek na staveništi](../kroky/oznameni-zahajeni-stavby.md) | 4. Realizace | 1–3–14 |  | 0 Kč – 0 Kč | kritická cesta |
| [Založení a vedení stavebního deníku](../kroky/stavebni-denik.md) | 4. Realizace | 1–1–3 |  | 0 Kč – 1 500 Kč | kritická cesta |
| [Kontrolní prohlídky stavby během výstavby (volitelné)](../kroky/kontrolni-prohlidky-stavby.md) | 4. Realizace | 1–3–14 |  | 0 Kč – 0 Kč | volitelný |
| [Předání a zařízení staveniště](../kroky/zarizeni-staveniste.md) | 4. Realizace | 3–10–30 |  | 15 000 Kč – 100 000 Kč | kritická cesta |
| [Připojení k distribuční soustavě elektřiny](../kroky/pripojka-elektro.md) | 4. Realizace | 30–120–540 |  | 38 000 Kč – 93 600 Kč |  |
| [Připojení k plynárenské distribuční soustavě (volitelné)](../kroky/pripojka-plynu.md) | 4. Realizace | 30–60–365 |  | 33 000 Kč – 108 000 Kč | volitelný |
| [Provedení přípojek vody a kanalizace](../kroky/pripojky-vody-a-kanalizace.md) | 4. Realizace | 14–30–90 |  | 63 100 Kč – 230 500 Kč |  |
| [Provedení domovní ČOV (volitelné)](../kroky/provedeni-domovni-cov.md) | 4. Realizace | 2–14–45 |  | 100 000 Kč – 240 000 Kč | volitelný |
| [Provedení vsaku a nádrže na dešťovou vodu (volitelné)](../kroky/provedeni-vsakovani.md) | 4. Realizace | 1–4–14 |  | 90 000 Kč – 240 000 Kč | volitelný |
| [Provedení žumpy a její vyvážení (volitelné)](../kroky/provedeni-zumpy.md) | 4. Realizace | 2–14–30 |  | 80 000 Kč – 180 000 Kč | volitelný |
| [Vytyčení prostorové polohy stavby](../kroky/vytyceni-stavby.md) | 4. Realizace | 1–5–14 |  | 8 000 Kč – 25 000 Kč | kritická cesta |
| [Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)](../kroky/provedeni-stavby.md) | 4. Realizace | 180–365–720 |  | 4 560 000 Kč – 7 050 000 Kč | kritická cesta |
| [Dokončení stavebních prací a převzetí díla](../kroky/dokonceni-stavby.md) | 4. Realizace | 7–21–60 |  | 0 Kč – 50 000 Kč | kritická cesta |
| [Fotovoltaická elektrárna a baterie (volitelné)](../kroky/fotovoltaika.md) | 4. Realizace | 14–45–120 |  | 190 000 Kč – 380 000 Kč | volitelný |
| [Tepelné čerpadlo (volitelné)](../kroky/tepelne-cerpadlo.md) | 4. Realizace | 7–30–150 |  | 844 000 Kč – 1 280 000 Kč | volitelný |
| [Garáž, vedlejší stavby, oplocení a zpevněné plochy (volitelné)](../kroky/vedlejsi-stavby-a-oploceni.md) | 4. Realizace | 0–30–120 |  | 50 000 Kč – 800 000 Kč | volitelný |
| [Rozbor vody ze studny (volitelné)](../kroky/rozbor-vody-ze-studny.md) | 5. Dokončení a kolaudace | 7–14–30 |  | 1 250 Kč – 6 000 Kč | volitelný |
| [Dokončení a užívání studny (volitelné)](../kroky/uzivani-studny.md) | 5. Dokončení a kolaudace | 1–3–14 |  | 0 Kč – 0 Kč | volitelný |
| [Zprovoznění, revize a provoz domovní ČOV (volitelné)](../kroky/provoz-domovni-cov.md) | 5. Dokončení a kolaudace | 1–14–60 | Dokončení oznámit neprodleně (§ 230 odst. 3 SZ); první technická revize do 6 měsíců od zprovoznění (§ 59 odst. 1 písm. l) VZ) | 4 000 Kč – 15 000 Kč | volitelný |
| [Revize, zkoušky a měření technických zařízení](../kroky/revize-a-zkousky.md) | 5. Dokončení a kolaudace | 7–21–45 |  | 7 000 Kč – 26 500 Kč |  |
| [Zaměření stavby, geometrický plán a údaje do DTM](../kroky/zamereni-a-geometricky-plan.md) | 5. Dokončení a kolaudace | 14–30–60 |  | 3 000 Kč – 14 000 Kč | kritická cesta |
| [Zkušební provoz (jen je-li nařízen nebo potřeba)](../kroky/zkusebni-provoz.md) | 5. Dokončení a kolaudace | 30–180–365 |  | 1 000 Kč – 2 000 Kč | volitelný |
| [Povolení předčasného užívání (volitelné)](../kroky/predcasne-uzivani.md) | 5. Dokončení a kolaudace | 15–30–45 |  | 1 000 Kč – 2 000 Kč | volitelný |
| [Stanoviska dotčených orgánů a splnění podmínek povolení](../kroky/stanoviska-a-souvisejici-povoleni.md) | 5. Dokončení a kolaudace | 0–7–30 |  | 0 Kč – 5 000 Kč | volitelný |
| [Zásobování vodou a odpadní vody – dokončení a doklady](../kroky/voda-a-odpadni-vody.md) | 5. Dokončení a kolaudace | 7–21–60 |  | 0 Kč – 5 000 Kč |  |
| [Dokumentace skutečného provedení / vyznačení odchylek](../kroky/dokumentace-skutecneho-provedeni.md) | 5. Dokončení a kolaudace | 3–7–30 |  | 15 000 Kč – 75 000 Kč | kritická cesta |
| [Průkaz energetické náročnosti budovy (PENB)](../kroky/penb.md) | 5. Dokončení a kolaudace | 3–7–21 |  | 4 000 Kč – 15 000 Kč | kritická cesta |
| [Kolaudace u autorizovaného inspektora (alternativa)](../kroky/kolaudace-autorizovanym-inspektorem.md) | 5. Dokončení a kolaudace | 15–30–60 |  | 15 000 Kč – 60 000 Kč | volitelný |
| [Podání žádosti o kolaudační rozhodnutí](../kroky/zadost-o-kolaudaci.md) | 5. Dokončení a kolaudace | 1–3–14 |  | 1 000 Kč – 2 000 Kč | kritická cesta |
| [Závěrečná kontrolní prohlídka](../kroky/zaverecna-kontrolni-prohlidka.md) | 5. Dokončení a kolaudace | 7–15–30 | prohlídka do 15 dnů od úplné žádosti, vyrozumění 5 dnů předem (§ 234 SZ po novele 215/2026 Sb. - dle sekundárních zdrojů) | – | kritická cesta |
| [Vydání kolaudačního rozhodnutí](../kroky/kolaudacni-rozhodnuti.md) | 5. Dokončení a kolaudace | 5–15–30 | do 15 dnů od závěrečné kontrolní prohlídky, resp. od žádosti, pokud se prohlídka nekonala (§ 235 SZ) | – | kritická cesta |
| [Zápis budovy do katastru a navazující povinnosti](../kroky/zapis-do-katastru.md) | 5. Dokončení a kolaudace | 10–30–60 |  | 0 Kč – 2 000 Kč | kritická cesta |
