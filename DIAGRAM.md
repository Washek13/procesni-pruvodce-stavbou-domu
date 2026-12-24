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
    navrh_vsakovani["Návrh vsaku a nádrže na dešťovou vodu (volitelné)"]
    provadeci_dokumentace["Dokumentace pro provádění stavby (DPS)"]
    pruzkum_vsakovani["Průzkum vsakování dešťové vody (volitelné)"]
    rozpocet_stavby["Rozpočet stavby"]
    smlouva_o_dilo["Smlouva o dílo se zhotovitelem stavby"]
    smlouvy_o_pripojeni["Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn)"]
    volba_zumpa_nebo_cov["Volba žumpy nebo domovní ČOV (volitelné)"]
    vyber_projektanta["Výběr projektanta a smlouva o projektových službách"]
    vyber_zhotovitele["Výběr zhotovitele a způsobu realizace stavby"]
    vyjadreni_spravcu_siti["Vyjádření vlastníků a správců technické infrastruktury"]
    zamer_a_zadani["Stavební záměr a zadání pro projektanta"]
    zamereni_pozemku["Zaměření pozemku (polohopis, výškopis, hranice)"]
  end
  subgraph faze_povoleni["3. Povolení stavby"]
    povoleni_domovni_cov["Povolení domovní ČOV a vypouštění (volitelné)"]
    povoleni_nakladani_s_vodami["Jaká povolení k vodám potřebujete (volitelné – studna, ČOV, vsak)"]
    povoleni_studny["Povolení studny a odběru podzemní vody (volitelné)"]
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
    fotovoltaika["Fotovoltaická elektrárna a baterie (volitelné)"]
    kontrolni_prohlidky_stavby["Kontrolní prohlídky stavby během výstavby (volitelné)"]
    oznameni_zahajeni_stavby["Oznámení zahájení stavby a štítek na staveništi"]
    pripojka_elektro["Připojení k distribuční soustavě elektřiny"]
    pripojka_plynu["Připojení k plynárenské distribuční soustavě (volitelné)"]
    pripojky_vody_a_kanalizace["Provedení přípojek vody a kanalizace"]
    provedeni_domovni_cov["Provedení domovní ČOV (volitelné)"]
    provedeni_stavby["Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)"]
    provedeni_studny["Provedení studny (volitelné)"]
    provedeni_vsakovani["Provedení vsaku a nádrže na dešťovou vodu (volitelné)"]
    provedeni_zumpy["Provedení žumpy a její vyvážení (volitelné)"]
    stavbyvedouci_a_dozor["Stavbyvedoucí, dozory a BOZP před nástupem na stavbu"]
    stavebni_denik["Založení a vedení stavebního deníku"]
    tepelne_cerpadlo["Tepelné čerpadlo (volitelné)"]
    vedlejsi_stavby_a_oploceni["Garáž, vedlejší stavby, oplocení a zpevněné plochy (volitelné)"]
    vytyceni_stavby["Vytyčení prostorové polohy stavby"]
    zarizeni_staveniste["Předání a zařízení staveniště"]
  end
  subgraph faze_dokonceni["5. Dokončení a kolaudace"]
    dokumentace_skutecneho_provedeni["Dokumentace skutečného provedení / vyznačení odchylek"]
    kolaudace_autorizovanym_inspektorem["Kolaudace u autorizovaného inspektora (alternativa)"]
    kolaudacni_rozhodnuti["Vydání kolaudačního rozhodnutí"]
    penb["Průkaz energetické náročnosti budovy (PENB)"]
    predcasne_uzivani["Povolení předčasného užívání (volitelné)"]
    provoz_domovni_cov["Zprovoznění, revize a provoz domovní ČOV (volitelné)"]
    revize_a_zkousky["Revize, zkoušky a měření technických zařízení"]
    rozbor_vody_ze_studny["Rozbor vody ze studny (volitelné)"]
    stanoviska_a_souvisejici_povoleni["Stanoviska dotčených orgánů a splnění podmínek povolení"]
    uzivani_studny["Dokončení a užívání studny (volitelné)"]
    voda_a_odpadni_vody["Zásobování vodou a odpadní vody – dokončení a doklady"]
    zadost_o_kolaudaci["Podání žádosti o kolaudační rozhodnutí"]
    zamereni_a_geometricky_plan["Zaměření stavby, geometrický plán a údaje do DTM"]
    zapis_do_katastru["Zápis budovy do katastru a navazující povinnosti"]
    zaverecna_kontrolni_prohlidka["Závěrečná kontrolní prohlídka"]
    zkusebni_provoz["Zkušební provoz (jen je-li nařízen nebo potřeba)"]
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
  geologicky_a_radonovy_pruzkum --> dokumentace_pro_povoleni_stavby
  vyjadreni_spravcu_siti --> dokumentace_pro_povoleni_stavby
  energeticke_hodnoceni_v_projektu --> dokumentace_pro_povoleni_stavby
  hydrogeologicky_pruzkum -.-> dokumentace_pro_povoleni_stavby
  volba_zumpa_nebo_cov -.-> dokumentace_pro_povoleni_stavby
  navrh_vsakovani -.-> dokumentace_pro_povoleni_stavby
  zamereni_a_geometricky_plan --> dokumentace_skutecneho_provedeni
  energeticke_hodnoceni_v_projektu -.-> dotace_nzu
  architektonicka_studie --> energeticke_hodnoceni_v_projektu
  zamer_a_pozadavky --> financovani_koupe
  vyber_zhotovitele --> financovani_stavby
  provedeni_stavby -.-> fotovoltaika
  smlouvy_o_pripojeni -.-> fotovoltaika
  koupe_pozemku --> geologicky_a_radonovy_pruzkum
  architektonicka_studie -.-> hydrogeologicky_pruzkum
  volba_zumpa_nebo_cov -.-> hydrogeologicky_pruzkum
  penb -.-> kolaudace_autorizovanym_inspektorem
  stanoviska_a_souvisejici_povoleni -.-> kolaudace_autorizovanym_inspektorem
  voda_a_odpadni_vody -.-> kolaudace_autorizovanym_inspektorem
  zaverecna_kontrolni_prohlidka --> kolaudacni_rozhodnuti
  stavebni_denik -.-> kontrolni_prohlidky_stavby
  kupni_smlouva --> koupe_pozemku
  overeni_siti_a_pristupu --> kupni_smlouva
  proverka_rizik_pozemku --> kupni_smlouva
  financovani_koupe --> kupni_smlouva
  rezervacni_smlouva -.-> kupni_smlouva
  uverova_a_zastavni_smlouva -.-> kupni_smlouva
  pruzkum_vsakovani -.-> navrh_vsakovani
  vyhledani_pozemku --> overeni_katastru
  overeni_katastru --> overeni_siti_a_pristupu
  vyhledani_pozemku --> overeni_uzemniho_planu
  stavbyvedouci_a_dozor --> oznameni_zahajeni_stavby
  dokumentace_skutecneho_provedeni --> penb
  povoleni_nakladani_s_vodami -.-> povoleni_domovni_cov
  volba_zumpa_nebo_cov -.-> povoleni_domovni_cov
  dokumentace_pro_povoleni_stavby -.-> povoleni_nakladani_s_vodami
  povoleni_nakladani_s_vodami -.-> povoleni_studny
  hydrogeologicky_pruzkum -.-> povoleni_studny
  povolovaci_rizeni --> povoleni_zameru
  zadost_o_povoleni_stavby --> povolovaci_rizeni
  revize_a_zkousky -.-> predcasne_uzivani
  smlouvy_o_pripojeni --> pripojka_elektro
  zarizeni_staveniste --> pripojka_elektro
  smlouvy_o_pripojeni -.-> pripojka_plynu
  zarizeni_staveniste -.-> pripojka_plynu
  smlouvy_o_pripojeni --> pripojky_vody_a_kanalizace
  zarizeni_staveniste --> pripojky_vody_a_kanalizace
  dokumentace_pro_povoleni_stavby -.-> provadeci_dokumentace
  zarizeni_staveniste -.-> provedeni_domovni_cov
  vytyceni_stavby --> provedeni_stavby
  povoleni_zameru -.-> provedeni_studny
  zarizeni_staveniste -.-> provedeni_vsakovani
  zarizeni_staveniste -.-> provedeni_zumpy
  overeni_katastru --> proverka_rizik_pozemku
  overeni_uzemniho_planu --> proverka_rizik_pozemku
  provedeni_domovni_cov -.-> provoz_domovni_cov
  architektonicka_studie -.-> pruzkum_vsakovani
  dokonceni_stavby --> revize_a_zkousky
  fotovoltaika -.-> revize_a_zkousky
  tepelne_cerpadlo -.-> revize_a_zkousky
  overeni_katastru -.-> rezervacni_smlouva
  provedeni_studny -.-> rozbor_vody_ze_studny
  dokumentace_pro_povoleni_stavby --> rozpocet_stavby
  provadeci_dokumentace -.-> rozpocet_stavby
  financovani_stavby --> smlouva_o_dilo
  vyjadreni_spravcu_siti --> smlouvy_o_pripojeni
  dokumentace_pro_povoleni_stavby -.-> souhlasy_ucastniku_rizeni
  revize_a_zkousky --> stanoviska_a_souvisejici_povoleni
  smlouva_o_dilo --> stavbyvedouci_a_dozor
  povoleni_zameru --> stavbyvedouci_a_dozor
  oznameni_zahajeni_stavby --> stavebni_denik
  provedeni_stavby -.-> tepelne_cerpadlo
  smlouvy_o_pripojeni -.-> tepelne_cerpadlo
  financovani_koupe -.-> uverova_a_zastavni_smlouva
  overeni_katastru -.-> uverova_a_zastavni_smlouva
  provedeni_studny -.-> uzivani_studny
  rozbor_vody_ze_studny -.-> uzivani_studny
  provedeni_stavby -.-> vedlejsi_stavby_a_oploceni
  revize_a_zkousky --> voda_a_odpadni_vody
  uzivani_studny -.-> voda_a_odpadni_vody
  provedeni_zumpy -.-> voda_a_odpadni_vody
  provoz_domovni_cov -.-> voda_a_odpadni_vody
  provedeni_vsakovani -.-> voda_a_odpadni_vody
  architektonicka_studie -.-> volba_zumpa_nebo_cov
  zamer_a_zadani --> vyber_projektanta
  rozpocet_stavby --> vyber_zhotovitele
  zamer_a_pozadavky --> vyhledani_pozemku
  architektonicka_studie --> vyjadreni_spravcu_siti
  zarizeni_staveniste --> vytyceni_stavby
  penb --> zadost_o_kolaudaci
  stanoviska_a_souvisejici_povoleni --> zadost_o_kolaudaci
  voda_a_odpadni_vody --> zadost_o_kolaudaci
  zkusebni_provoz -.-> zadost_o_kolaudaci
  zavazna_stanoviska_dotcenych_organu --> zadost_o_povoleni_stavby
  souhlasy_ucastniku_rizeni -.-> zadost_o_povoleni_stavby
  povoleni_nakladani_s_vodami -.-> zadost_o_povoleni_stavby
  povoleni_studny -.-> zadost_o_povoleni_stavby
  povoleni_domovni_cov -.-> zadost_o_povoleni_stavby
  koupe_pozemku --> zamer_a_zadani
  dokonceni_stavby --> zamereni_a_geometricky_plan
  koupe_pozemku --> zamereni_pozemku
  kolaudacni_rozhodnuti --> zapis_do_katastru
  stavebni_denik --> zarizeni_staveniste
  dokumentace_pro_povoleni_stavby --> zavazna_stanoviska_dotcenych_organu
  zadost_o_kolaudaci --> zaverecna_kontrolni_prohlidka
  dokonceni_stavby -.-> zkusebni_provoz
  provedeni_domovni_cov -.-> zkusebni_provoz
  povoleni_zameru -.-> zmena_povoleni
  classDef kriticka fill:#fff3cd,stroke:#d39e00,stroke-width:2px
  class zamer_a_pozadavky,vyhledani_pozemku,overeni_katastru,overeni_siti_a_pristupu,kupni_smlouva,koupe_pozemku,zamer_a_zadani,vyber_projektanta,architektonicka_studie,vyjadreni_spravcu_siti,dokumentace_pro_povoleni_stavby,rozpocet_stavby,vyber_zhotovitele,financovani_stavby,smlouva_o_dilo,stavbyvedouci_a_dozor,oznameni_zahajeni_stavby,stavebni_denik,zarizeni_staveniste,vytyceni_stavby,provedeni_stavby,dokonceni_stavby,zamereni_a_geometricky_plan,dokumentace_skutecneho_provedeni,penb,zadost_o_kolaudaci,zaverecna_kontrolni_prohlidka,kolaudacni_rozhodnuti,zapis_do_katastru kriticka
  classDef volitelny fill:#f8f9fa,stroke:#999,stroke-dasharray: 3 3
  class deleni_sceleni_pozemku,dotace_nzu,fotovoltaika,hydrogeologicky_pruzkum,kolaudace_autorizovanym_inspektorem,kontrolni_prohlidky_stavby,navrh_vsakovani,povoleni_domovni_cov,povoleni_nakladani_s_vodami,povoleni_studny,predbezna_informace,predcasne_uzivani,pripojka_plynu,provadeci_dokumentace,provedeni_domovni_cov,provedeni_studny,provedeni_vsakovani,provedeni_zumpy,provoz_domovni_cov,pruzkum_vsakovani,rezervacni_smlouva,rozbor_vody_ze_studny,souhlasy_ucastniku_rizeni,tepelne_cerpadlo,uverova_a_zastavni_smlouva,uzivani_studny,vedlejsi_stavby_a_oploceni,volba_zumpa_nebo_cov,zkusebni_provoz,zmena_povoleni volitelny
  linkStyle 0,4,11,16,20,29,31,32,38,39,41,42,59,72,74,78,80,94,95,96,97,98,99,108,109,111,112,114 stroke:#d39e00,stroke-width:3px
  click architektonicka_studie "kroky/architektonicka-studie.md"
  click deleni_sceleni_pozemku "kroky/deleni-sceleni-pozemku.md"
  click dokonceni_stavby "kroky/dokonceni-stavby.md"
  click dokumentace_pro_povoleni_stavby "kroky/dokumentace-pro-povoleni-stavby.md"
  click dokumentace_skutecneho_provedeni "kroky/dokumentace-skutecneho-provedeni.md"
  click dotace_nzu "kroky/dotace-nzu.md"
  click energeticke_hodnoceni_v_projektu "kroky/energeticke-hodnoceni-v-projektu.md"
  click financovani_koupe "kroky/financovani-koupe.md"
  click financovani_stavby "kroky/financovani-stavby.md"
  click fotovoltaika "kroky/fotovoltaika.md"
  click geologicky_a_radonovy_pruzkum "kroky/geologicky-a-radonovy-pruzkum.md"
  click hydrogeologicky_pruzkum "kroky/hydrogeologicky-pruzkum.md"
  click kolaudace_autorizovanym_inspektorem "kroky/kolaudace-autorizovanym-inspektorem.md"
  click kolaudacni_rozhodnuti "kroky/kolaudacni-rozhodnuti.md"
  click kontrolni_prohlidky_stavby "kroky/kontrolni-prohlidky-stavby.md"
  click koupe_pozemku "kroky/koupe-pozemku.md"
  click kupni_smlouva "kroky/kupni-smlouva.md"
  click navrh_vsakovani "kroky/navrh-vsakovani.md"
  click overeni_katastru "kroky/overeni-katastru.md"
  click overeni_siti_a_pristupu "kroky/overeni-siti-a-pristupu.md"
  click overeni_uzemniho_planu "kroky/overeni-uzemniho-planu.md"
  click oznameni_zahajeni_stavby "kroky/oznameni-zahajeni-stavby.md"
  click penb "kroky/penb.md"
  click povoleni_domovni_cov "kroky/povoleni-domovni-cov.md"
  click povoleni_nakladani_s_vodami "kroky/povoleni-nakladani-s-vodami.md"
  click povoleni_studny "kroky/povoleni-studny.md"
  click povoleni_zameru "kroky/povoleni-zameru.md"
  click povolovaci_rizeni "kroky/povolovaci-rizeni.md"
  click predbezna_informace "kroky/predbezna-informace.md"
  click predcasne_uzivani "kroky/predcasne-uzivani.md"
  click pripojka_elektro "kroky/pripojka-elektro.md"
  click pripojka_plynu "kroky/pripojka-plynu.md"
  click pripojky_vody_a_kanalizace "kroky/pripojky-vody-a-kanalizace.md"
  click provadeci_dokumentace "kroky/provadeci-dokumentace.md"
  click provedeni_domovni_cov "kroky/provedeni-domovni-cov.md"
  click provedeni_stavby "kroky/provedeni-stavby.md"
  click provedeni_studny "kroky/provedeni-studny.md"
  click provedeni_vsakovani "kroky/provedeni-vsakovani.md"
  click provedeni_zumpy "kroky/provedeni-zumpy.md"
  click proverka_rizik_pozemku "kroky/proverka-rizik-pozemku.md"
  click provoz_domovni_cov "kroky/provoz-domovni-cov.md"
  click pruzkum_vsakovani "kroky/pruzkum-vsakovani.md"
  click revize_a_zkousky "kroky/revize-a-zkousky.md"
  click rezervacni_smlouva "kroky/rezervacni-smlouva.md"
  click rozbor_vody_ze_studny "kroky/rozbor-vody-ze-studny.md"
  click rozpocet_stavby "kroky/rozpocet-stavby.md"
  click smlouva_o_dilo "kroky/smlouva-o-dilo.md"
  click smlouvy_o_pripojeni "kroky/smlouvy-o-pripojeni.md"
  click souhlasy_ucastniku_rizeni "kroky/souhlasy-ucastniku-rizeni.md"
  click stanoviska_a_souvisejici_povoleni "kroky/stanoviska-a-souvisejici-povoleni.md"
  click stavbyvedouci_a_dozor "kroky/stavbyvedouci-a-dozor.md"
  click stavebni_denik "kroky/stavebni-denik.md"
  click tepelne_cerpadlo "kroky/tepelne-cerpadlo.md"
  click uverova_a_zastavni_smlouva "kroky/uverova-a-zastavni-smlouva.md"
  click uzivani_studny "kroky/uzivani-studny.md"
  click vedlejsi_stavby_a_oploceni "kroky/vedlejsi-stavby-a-oploceni.md"
  click voda_a_odpadni_vody "kroky/voda-a-odpadni-vody.md"
  click volba_zumpa_nebo_cov "kroky/volba-zumpa-nebo-cov.md"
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

## Kritická cesta (29 kroků)

1. [Ujasnění záměru, požadavků a rozpočtu](kroky/zamer-a-pozadavky.md)
2. [Vyhledání a předvýběr pozemku](kroky/vyhledani-pozemku.md)
3. [Prověření katastru a právních vad pozemku](kroky/overeni-katastru.md)
4. [Ověření přístupu a dostupnosti sítí](kroky/overeni-siti-a-pristupu.md)
5. [Kupní smlouva a úschova kupní ceny](kroky/kupni-smlouva.md)
6. [Vklad do katastru – nabytí vlastnictví pozemku](kroky/koupe-pozemku.md)
7. [Stavební záměr a zadání pro projektanta](kroky/zamer-a-zadani.md)
8. [Výběr projektanta a smlouva o projektových službách](kroky/vyber-projektanta.md)
9. [Architektonická studie domu](kroky/architektonicka-studie.md)
10. [Vyjádření vlastníků a správců technické infrastruktury](kroky/vyjadreni-spravcu-siti.md)
11. [Dokumentace pro povolení stavby (DPP)](kroky/dokumentace-pro-povoleni-stavby.md)
12. [Rozpočet stavby](kroky/rozpocet-stavby.md)
13. [Výběr zhotovitele a způsobu realizace stavby](kroky/vyber-zhotovitele.md)
14. [Financování stavby (hypotéka, stavební spoření, vlastní zdroje)](kroky/financovani-stavby.md)
15. [Smlouva o dílo se zhotovitelem stavby](kroky/smlouva-o-dilo.md)
16. [Stavbyvedoucí, dozory a BOZP před nástupem na stavbu](kroky/stavbyvedouci-a-dozor.md)
17. [Oznámení zahájení stavby a štítek na staveništi](kroky/oznameni-zahajeni-stavby.md)
18. [Založení a vedení stavebního deníku](kroky/stavebni-denik.md)
19. [Předání a zařízení staveniště](kroky/zarizeni-staveniste.md)
20. [Vytyčení prostorové polohy stavby](kroky/vytyceni-stavby.md)
21. [Provedení stavby (zemní práce, hrubá stavba, dokončovací práce)](kroky/provedeni-stavby.md)
22. [Dokončení stavebních prací a převzetí díla](kroky/dokonceni-stavby.md)
23. [Zaměření stavby, geometrický plán a údaje do DTM](kroky/zamereni-a-geometricky-plan.md)
24. [Dokumentace skutečného provedení / vyznačení odchylek](kroky/dokumentace-skutecneho-provedeni.md)
25. [Průkaz energetické náročnosti budovy (PENB)](kroky/penb.md)
26. [Podání žádosti o kolaudační rozhodnutí](kroky/zadost-o-kolaudaci.md)
27. [Závěrečná kontrolní prohlídka](kroky/zaverecna-kontrolni-prohlidka.md)
28. [Vydání kolaudačního rozhodnutí](kroky/kolaudacni-rozhodnuti.md)
29. [Zápis budovy do katastru a navazující povinnosti](kroky/zapis-do-katastru.md)
