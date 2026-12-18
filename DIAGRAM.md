# Procesní diagram

<!-- Soubor je generovaný skriptem skripty/generuj_diagram.py. Needitujte ručně. -->

Žlutě je zvýrazněná **kritická cesta** – nejdelší řetězec povinných kroků, bez kterých se
k zápisu domu do katastru nedostanete. Čárkované uzly a šipky jsou volitelné kroky a větve.
Uzel v diagramu je odkaz na popis kroku.

```mermaid
flowchart TD
  subgraph faze_pozemek["1. Pozemek"]
    deleni_sceleni_pozemku["Dělení nebo scelení pozemků (volitelné)"]
    financovani_koupe["Předschválení financování koupě"]
    koupe_pozemku["Vklad do katastru – nabytí vlastnictví pozemku"]
    kupni_smlouva["Kupní smlouva a úschova kupní ceny"]
    overeni_katastru["Prověření katastru a právních vad pozemku"]
    overeni_siti_a_pristupu["Ověření přístupu a dostupnosti sítí"]
    overeni_uzemniho_planu["Ověření územního plánu a regulací"]
    proverka_rizik_pozemku["Orientační prověrka rizik a omezení pozemku"]
    rezervacni_smlouva["Rezervační smlouva nebo smlouva o smlouvě budoucí (volitelné)"]
    uverova_a_zastavni_smlouva["Úvěrová a zástavní smlouva (při financování úvěrem)"]
    vyhledani_pozemku["Vyhledání a předvýběr pozemku"]
    zamer_a_pozadavky["Ujasnění záměru, požadavků a rozpočtu"]
  end
  subgraph faze_priprava["2. Příprava a projekt"]
    architektonicka_studie["Architektonická studie domu"]
    dokumentace_pro_povoleni_stavby["Dokumentace pro povolení stavby (DPP)"]
    dotace_nzu["Dotace Nová zelená úsporám (volitelné)"]
    energeticke_hodnoceni_v_projektu["Energetické hodnocení a PENB v projektu"]
    financovani_stavby["Financování stavby (hypotéka, stavební spoření, vlastní zdroje)"]
    geologicky_a_radonovy_pruzkum["Inženýrskogeologický průzkum a radonový index pozemku"]
    hydrogeologicky_pruzkum["Hydrogeologický průzkum (volitelné)"]
    provadeci_dokumentace["Dokumentace pro provádění stavby (DPS)"]
    rozpocet_stavby["Rozpočet stavby"]
    smlouva_o_dilo["Smlouva o dílo se zhotovitelem stavby"]
    smlouvy_o_pripojeni["Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn)"]
    vyber_projektanta["Výběr projektanta a smlouva o projektových službách"]
    vyber_zhotovitele["Výběr zhotovitele a způsobu realizace stavby"]
    vyjadreni_spravcu_siti["Vyjádření vlastníků a správců technické infrastruktury"]
    zamer_a_zadani["Stavební záměr a zadání pro projektanta"]
    zamereni_pozemku["Zaměření pozemku (polohopis, výškopis, hranice)"]
  end
  subgraph faze_povoleni["3. Povolení stavby"]
    povoleni_nakladani_s_vodami["Povolení vodního díla a nakládání s vodami (volitelné – studna, ČOV, vsak)"]
    povoleni_zameru["Rozhodnutí o povolení stavby a nabytí právní moci"]
    povolovaci_rizeni["Řízení o povolení stavby (vyrozumění, námitky, posouzení)"]
    predbezna_informace["Předběžná informace stavebního úřadu a dotčených orgánů (volitelné)"]
    souhlasy_ucastniku_rizeni["Souhlasy sousedů a dalších účastníků pro zrychlené řízení (volitelné)"]
    zadost_o_povoleni_stavby["Podání žádosti o povolení stavby"]
    zavazna_stanoviska_dotcenych_organu["Závazná stanoviska a vyjádření dotčených orgánů"]
    zmena_povoleni["Změna povolení (změna stavby před dokončením, volitelné)"]
  end
  subgraph faze_realizace["4. Realizace"]
    dokonceni_stavby["Dokončení stavebních prací a převzetí díla"]
    kontrolni_prohlidky_stavby["Kontrolní prohlídky stavby během výstavby (volitelné)"]
    oznameni_zahajeni_stavby["Oznámení zahájení stavby a štítek na staveništi"]
    pripojka_elektro["Připojení k distribuční soustavě elektřiny"]
    pripojka_plynu["Připojení k plynárenské distribuční soustavě (volitelné)"]
    pripojky_vody_a_kanalizace["Provedení přípojek vody a kanalizace, případně studny, jímky nebo ČOV"]
    provedeni_stavby["Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)"]
    stavbyvedouci_a_dozor["Stavbyvedoucí, dozory a BOZP před nástupem na stavbu"]
    stavebni_denik["Založení a vedení stavebního deníku"]
    vytyceni_stavby["Vytyčení prostorové polohy stavby"]
    zarizeni_staveniste["Předání a zařízení staveniště"]
  end
  subgraph faze_dokonceni["5. Dokončení a kolaudace"]
    dokumentace_skutecneho_provedeni["Dokumentace skutečného provedení / vyznačení odchylek"]
    kolaudace_autorizovanym_inspektorem["Kolaudace u autorizovaného inspektora (alternativa)"]
    kolaudacni_rozhodnuti["Vydání kolaudačního rozhodnutí"]
    penb["Průkaz energetické náročnosti budovy (PENB)"]
    predcasne_uzivani["Povolení předčasného užívání (volitelné)"]
    revize_a_zkousky["Revize, zkoušky a měření technických zařízení"]
    stanoviska_a_souvisejici_povoleni["Stanoviska dotčených orgánů a splnění podmínek povolení"]
    voda_a_odpadni_vody["Zásobování vodou a odpadní vody – dokončení a doklady"]
    zadost_o_kolaudaci["Podání žádosti o kolaudační rozhodnutí"]
    zamereni_a_geometricky_plan["Zaměření stavby, geometrický plán a údaje do DTM"]
    zapis_do_katastru["Zápis budovy do katastru a navazující povinnosti"]
    zaverecna_kontrolni_prohlidka["Závěrečná kontrolní prohlídka"]
    zkusebni_provoz["Zkušební provoz (jen je-li nařízen)"]
  end
  vyber_projektanta --> architektonicka_studie
  zamereni_pozemku --> architektonicka_studie
  overeni_uzemniho_planu -.-> deleni_sceleni_pozemku
  overeni_siti_a_pristupu -.-> deleni_sceleni_pozemku
  provedeni_stavby --> dokonceni_stavby
  kontrolni_prohlidky_stavby -.-> dokonceni_stavby
  pripojka_elektro --> dokonceni_stavby
  pripojky_vody_a_kanalizace --> dokonceni_stavby
  pripojka_plynu -.-> dokonceni_stavby
  zmena_povoleni -.-> dokonceni_stavby
  architektonicka_studie --> dokumentace_pro_povoleni_stavby
  zamereni_pozemku --> dokumentace_pro_povoleni_stavby
  geologicky_a_radonovy_pruzkum --> dokumentace_pro_povoleni_stavby
  vyjadreni_spravcu_siti --> dokumentace_pro_povoleni_stavby
  energeticke_hodnoceni_v_projektu --> dokumentace_pro_povoleni_stavby
  hydrogeologicky_pruzkum -.-> dokumentace_pro_povoleni_stavby
  dokonceni_stavby --> dokumentace_skutecneho_provedeni
  zamereni_a_geometricky_plan --> dokumentace_skutecneho_provedeni
  energeticke_hodnoceni_v_projektu -.-> dotace_nzu
  architektonicka_studie --> energeticke_hodnoceni_v_projektu
  zamer_a_pozadavky --> financovani_koupe
  zamer_a_zadani --> financovani_stavby
  rozpocet_stavby --> financovani_stavby
  koupe_pozemku --> geologicky_a_radonovy_pruzkum
  architektonicka_studie -.-> hydrogeologicky_pruzkum
  revize_a_zkousky -.-> kolaudace_autorizovanym_inspektorem
  penb -.-> kolaudace_autorizovanym_inspektorem
  zamereni_a_geometricky_plan -.-> kolaudace_autorizovanym_inspektorem
  dokumentace_skutecneho_provedeni -.-> kolaudace_autorizovanym_inspektorem
  stanoviska_a_souvisejici_povoleni -.-> kolaudace_autorizovanym_inspektorem
  voda_a_odpadni_vody -.-> kolaudace_autorizovanym_inspektorem
  zaverecna_kontrolni_prohlidka --> kolaudacni_rozhodnuti
  oznameni_zahajeni_stavby -.-> kontrolni_prohlidky_stavby
  kupni_smlouva --> koupe_pozemku
  overeni_uzemniho_planu --> kupni_smlouva
  overeni_katastru --> kupni_smlouva
  overeni_siti_a_pristupu --> kupni_smlouva
  proverka_rizik_pozemku --> kupni_smlouva
  financovani_koupe --> kupni_smlouva
  uverova_a_zastavni_smlouva --> kupni_smlouva
  vyhledani_pozemku --> overeni_katastru
  vyhledani_pozemku --> overeni_siti_a_pristupu
  vyhledani_pozemku --> overeni_uzemniho_planu
  provadeci_dokumentace --> oznameni_zahajeni_stavby
  povoleni_zameru --> oznameni_zahajeni_stavby
  stavbyvedouci_a_dozor --> oznameni_zahajeni_stavby
  dokonceni_stavby --> penb
  dokumentace_pro_povoleni_stavby -.-> povoleni_nakladani_s_vodami
  povolovaci_rizeni --> povoleni_zameru
  zadost_o_povoleni_stavby --> povolovaci_rizeni
  revize_a_zkousky -.-> predcasne_uzivani
  smlouvy_o_pripojeni --> pripojka_elektro
  povoleni_zameru --> pripojka_elektro
  zarizeni_staveniste --> pripojka_elektro
  smlouvy_o_pripojeni -.-> pripojka_plynu
  povoleni_zameru -.-> pripojka_plynu
  zarizeni_staveniste -.-> pripojka_plynu
  smlouvy_o_pripojeni --> pripojky_vody_a_kanalizace
  povoleni_zameru --> pripojky_vody_a_kanalizace
  zarizeni_staveniste --> pripojky_vody_a_kanalizace
  dokumentace_pro_povoleni_stavby --> provadeci_dokumentace
  vytyceni_stavby --> provedeni_stavby
  stavebni_denik --> provedeni_stavby
  vyhledani_pozemku --> proverka_rizik_pozemku
  overeni_katastru --> proverka_rizik_pozemku
  dokonceni_stavby --> revize_a_zkousky
  vyhledani_pozemku -.-> rezervacni_smlouva
  overeni_katastru -.-> rezervacni_smlouva
  dokumentace_pro_povoleni_stavby --> rozpocet_stavby
  vyber_zhotovitele --> smlouva_o_dilo
  financovani_stavby --> smlouva_o_dilo
  vyjadreni_spravcu_siti --> smlouvy_o_pripojeni
  dokumentace_pro_povoleni_stavby -.-> souhlasy_ucastniku_rizeni
  revize_a_zkousky --> stanoviska_a_souvisejici_povoleni
  smlouva_o_dilo --> stavbyvedouci_a_dozor
  povoleni_zameru --> stavbyvedouci_a_dozor
  oznameni_zahajeni_stavby --> stavebni_denik
  financovani_koupe --> uverova_a_zastavni_smlouva
  overeni_katastru --> uverova_a_zastavni_smlouva
  revize_a_zkousky --> voda_a_odpadni_vody
  zamer_a_zadani --> vyber_projektanta
  provadeci_dokumentace --> vyber_zhotovitele
  rozpocet_stavby --> vyber_zhotovitele
  zamer_a_pozadavky --> vyhledani_pozemku
  architektonicka_studie --> vyjadreni_spravcu_siti
  zarizeni_staveniste --> vytyceni_stavby
  revize_a_zkousky --> zadost_o_kolaudaci
  penb --> zadost_o_kolaudaci
  zamereni_a_geometricky_plan --> zadost_o_kolaudaci
  dokumentace_skutecneho_provedeni --> zadost_o_kolaudaci
  stanoviska_a_souvisejici_povoleni --> zadost_o_kolaudaci
  voda_a_odpadni_vody --> zadost_o_kolaudaci
  dokumentace_pro_povoleni_stavby --> zadost_o_povoleni_stavby
  vyjadreni_spravcu_siti --> zadost_o_povoleni_stavby
  zavazna_stanoviska_dotcenych_organu --> zadost_o_povoleni_stavby
  souhlasy_ucastniku_rizeni -.-> zadost_o_povoleni_stavby
  povoleni_nakladani_s_vodami -.-> zadost_o_povoleni_stavby
  koupe_pozemku --> zamer_a_zadani
  dokonceni_stavby --> zamereni_a_geometricky_plan
  koupe_pozemku --> zamereni_pozemku
  kolaudacni_rozhodnuti --> zapis_do_katastru
  stavebni_denik --> zarizeni_staveniste
  dokumentace_pro_povoleni_stavby --> zavazna_stanoviska_dotcenych_organu
  zadost_o_kolaudaci --> zaverecna_kontrolni_prohlidka
  dokonceni_stavby -.-> zkusebni_provoz
  povoleni_zameru -.-> zmena_povoleni
  classDef kriticka fill:#fff3cd,stroke:#d39e00,stroke-width:2px
  class zamer_a_pozadavky,vyhledani_pozemku,overeni_katastru,proverka_rizik_pozemku,kupni_smlouva,koupe_pozemku,zamer_a_zadani,vyber_projektanta,architektonicka_studie,vyjadreni_spravcu_siti,dokumentace_pro_povoleni_stavby,zavazna_stanoviska_dotcenych_organu,zadost_o_povoleni_stavby,povolovaci_rizeni,povoleni_zameru,stavbyvedouci_a_dozor,oznameni_zahajeni_stavby,stavebni_denik,zarizeni_staveniste,vytyceni_stavby,provedeni_stavby,dokonceni_stavby,zamereni_a_geometricky_plan,dokumentace_skutecneho_provedeni,zadost_o_kolaudaci,zaverecna_kontrolni_prohlidka,kolaudacni_rozhodnuti,zapis_do_katastru kriticka
  classDef volitelny fill:#f8f9fa,stroke:#999,stroke-dasharray: 3 3
  class deleni_sceleni_pozemku,dotace_nzu,hydrogeologicky_pruzkum,kolaudace_autorizovanym_inspektorem,kontrolni_prohlidky_stavby,povoleni_nakladani_s_vodami,predbezna_informace,predcasne_uzivani,pripojka_plynu,rezervacni_smlouva,souhlasy_ucastniku_rizeni,zkusebni_provoz,zmena_povoleni volitelny
  linkStyle 0,4,13,17,31,33,37,40,45,48,49,61,64,75,76,80,83,84,85,89,94,97,98,100,101,102,103 stroke:#d39e00,stroke-width:3px
  click architektonicka_studie "kroky/architektonicka-studie.md"
  click deleni_sceleni_pozemku "kroky/deleni-sceleni-pozemku.md"
  click dokonceni_stavby "kroky/dokonceni-stavby.md"
  click dokumentace_pro_povoleni_stavby "kroky/dokumentace-pro-povoleni-stavby.md"
  click dokumentace_skutecneho_provedeni "kroky/dokumentace-skutecneho-provedeni.md"
  click dotace_nzu "kroky/dotace-nzu.md"
  click energeticke_hodnoceni_v_projektu "kroky/energeticke-hodnoceni-v-projektu.md"
  click financovani_koupe "kroky/financovani-koupe.md"
  click financovani_stavby "kroky/financovani-stavby.md"
  click geologicky_a_radonovy_pruzkum "kroky/geologicky-a-radonovy-pruzkum.md"
  click hydrogeologicky_pruzkum "kroky/hydrogeologicky-pruzkum.md"
  click kolaudace_autorizovanym_inspektorem "kroky/kolaudace-autorizovanym-inspektorem.md"
  click kolaudacni_rozhodnuti "kroky/kolaudacni-rozhodnuti.md"
  click kontrolni_prohlidky_stavby "kroky/kontrolni-prohlidky-stavby.md"
  click koupe_pozemku "kroky/koupe-pozemku.md"
  click kupni_smlouva "kroky/kupni-smlouva.md"
  click overeni_katastru "kroky/overeni-katastru.md"
  click overeni_siti_a_pristupu "kroky/overeni-siti-a-pristupu.md"
  click overeni_uzemniho_planu "kroky/overeni-uzemniho-planu.md"
  click oznameni_zahajeni_stavby "kroky/oznameni-zahajeni-stavby.md"
  click penb "kroky/penb.md"
  click povoleni_nakladani_s_vodami "kroky/povoleni-nakladani-s-vodami.md"
  click povoleni_zameru "kroky/povoleni-zameru.md"
  click povolovaci_rizeni "kroky/povolovaci-rizeni.md"
  click predbezna_informace "kroky/predbezna-informace.md"
  click predcasne_uzivani "kroky/predcasne-uzivani.md"
  click pripojka_elektro "kroky/pripojka-elektro.md"
  click pripojka_plynu "kroky/pripojka-plynu.md"
  click pripojky_vody_a_kanalizace "kroky/pripojky-vody-a-kanalizace.md"
  click provadeci_dokumentace "kroky/provadeci-dokumentace.md"
  click provedeni_stavby "kroky/provedeni-stavby.md"
  click proverka_rizik_pozemku "kroky/proverka-rizik-pozemku.md"
  click revize_a_zkousky "kroky/revize-a-zkousky.md"
  click rezervacni_smlouva "kroky/rezervacni-smlouva.md"
  click rozpocet_stavby "kroky/rozpocet-stavby.md"
  click smlouva_o_dilo "kroky/smlouva-o-dilo.md"
  click smlouvy_o_pripojeni "kroky/smlouvy-o-pripojeni.md"
  click souhlasy_ucastniku_rizeni "kroky/souhlasy-ucastniku-rizeni.md"
  click stanoviska_a_souvisejici_povoleni "kroky/stanoviska-a-souvisejici-povoleni.md"
  click stavbyvedouci_a_dozor "kroky/stavbyvedouci-a-dozor.md"
  click stavebni_denik "kroky/stavebni-denik.md"
  click uverova_a_zastavni_smlouva "kroky/uverova-a-zastavni-smlouva.md"
  click voda_a_odpadni_vody "kroky/voda-a-odpadni-vody.md"
  click vyber_projektanta "kroky/vyber-projektanta.md"
  click vyber_zhotovitele "kroky/vyber-zhotovitele.md"
  click vyhledani_pozemku "kroky/vyhledani-pozemku.md"
  click vyjadreni_spravcu_siti "kroky/vyjadreni-spravcu-siti.md"
  click vytyceni_stavby "kroky/vytyceni-stavby.md"
  click zadost_o_kolaudaci "kroky/zadost-o-kolaudaci.md"
  click zadost_o_povoleni_stavby "kroky/zadost-o-povoleni-stavby.md"
  click zamer_a_pozadavky "kroky/zamer-a-pozadavky.md"
  click zamer_a_zadani "kroky/zamer-a-zadani.md"
  click zamereni_a_geometricky_plan "kroky/zamereni-a-geometricky-plan.md"
  click zamereni_pozemku "kroky/zamereni-pozemku.md"
  click zapis_do_katastru "kroky/zapis-do-katastru.md"
  click zarizeni_staveniste "kroky/zarizeni-staveniste.md"
  click zavazna_stanoviska_dotcenych_organu "kroky/zavazna-stanoviska-dotcenych-organu.md"
  click zaverecna_kontrolni_prohlidka "kroky/zaverecna-kontrolni-prohlidka.md"
  click zkusebni_provoz "kroky/zkusebni-provoz.md"
  click zmena_povoleni "kroky/zmena-povoleni.md"
```

## Kritická cesta (28 kroků)

1. [Ujasnění záměru, požadavků a rozpočtu](kroky/zamer-a-pozadavky.md)
2. [Vyhledání a předvýběr pozemku](kroky/vyhledani-pozemku.md)
3. [Prověření katastru a právních vad pozemku](kroky/overeni-katastru.md)
4. [Orientační prověrka rizik a omezení pozemku](kroky/proverka-rizik-pozemku.md)
5. [Kupní smlouva a úschova kupní ceny](kroky/kupni-smlouva.md)
6. [Vklad do katastru – nabytí vlastnictví pozemku](kroky/koupe-pozemku.md)
7. [Stavební záměr a zadání pro projektanta](kroky/zamer-a-zadani.md)
8. [Výběr projektanta a smlouva o projektových službách](kroky/vyber-projektanta.md)
9. [Architektonická studie domu](kroky/architektonicka-studie.md)
10. [Vyjádření vlastníků a správců technické infrastruktury](kroky/vyjadreni-spravcu-siti.md)
11. [Dokumentace pro povolení stavby (DPP)](kroky/dokumentace-pro-povoleni-stavby.md)
12. [Závazná stanoviska a vyjádření dotčených orgánů](kroky/zavazna-stanoviska-dotcenych-organu.md)
13. [Podání žádosti o povolení stavby](kroky/zadost-o-povoleni-stavby.md)
14. [Řízení o povolení stavby (vyrozumění, námitky, posouzení)](kroky/povolovaci-rizeni.md)
15. [Rozhodnutí o povolení stavby a nabytí právní moci](kroky/povoleni-zameru.md)
16. [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](kroky/stavbyvedouci-a-dozor.md)
17. [Oznámení zahájení stavby a štítek na staveništi](kroky/oznameni-zahajeni-stavby.md)
18. [Založení a vedení stavebního deníku](kroky/stavebni-denik.md)
19. [Předání a zařízení staveniště](kroky/zarizeni-staveniste.md)
20. [Vytyčení prostorové polohy stavby](kroky/vytyceni-stavby.md)
21. [Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)](kroky/provedeni-stavby.md)
22. [Dokončení stavebních prací a převzetí díla](kroky/dokonceni-stavby.md)
23. [Zaměření stavby, geometrický plán a údaje do DTM](kroky/zamereni-a-geometricky-plan.md)
24. [Dokumentace skutečného provedení / vyznačení odchylek](kroky/dokumentace-skutecneho-provedeni.md)
25. [Podání žádosti o kolaudační rozhodnutí](kroky/zadost-o-kolaudaci.md)
26. [Závěrečná kontrolní prohlídka](kroky/zaverecna-kontrolni-prohlidka.md)
27. [Vydání kolaudačního rozhodnutí](kroky/kolaudacni-rozhodnuti.md)
28. [Zápis budovy do katastru a navazující povinnosti](kroky/zapis-do-katastru.md)
