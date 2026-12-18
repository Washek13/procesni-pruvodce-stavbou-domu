# Procesní diagram

<!-- Soubor je generovaný skriptem skripty/generuj_diagram.py. Needitujte ručně. -->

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
    oznameni_zahajeni_stavby["Oznámení zahájení stavby a štítek na staveništi"]
    stavbyvedouci_a_dozor["Stavbyvedoucí, stavební dozor a technický dozor stavebníka"]
    stavebni_denik["Založení a vedení stavebního deníku"]
    vytyceni_stavby["Vytyčení prostorové polohy stavby"]
    zajisteni_zhotovitele["Zajištění zhotovitele a smlouva o dílo"]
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
  dokumentace_pro_povoleni_stavby["dokumentace-pro-povoleni-stavby (zatím chybí)"]:::chybi
  provedeni_stavby["provedeni-stavby (zatím chybí)"]:::chybi
  vyjadreni_spravcu_siti["vyjadreni-spravcu-siti (zatím chybí)"]:::chybi
  classDef chybi stroke-dasharray: 5 5,fill:#f5f5f5,color:#888
  overeni_uzemniho_planu --> deleni_sceleni_pozemku
  overeni_siti_a_pristupu --> deleni_sceleni_pozemku
  provedeni_stavby --> dokonceni_stavby
  dokonceni_stavby --> dokumentace_skutecneho_provedeni
  zamereni_a_geometricky_plan --> dokumentace_skutecneho_provedeni
  zamer_a_pozadavky --> financovani_koupe
  revize_a_zkousky --> kolaudace_autorizovanym_inspektorem
  penb --> kolaudace_autorizovanym_inspektorem
  zamereni_a_geometricky_plan --> kolaudace_autorizovanym_inspektorem
  dokumentace_skutecneho_provedeni --> kolaudace_autorizovanym_inspektorem
  stanoviska_a_souvisejici_povoleni --> kolaudace_autorizovanym_inspektorem
  voda_a_odpadni_vody --> kolaudace_autorizovanym_inspektorem
  zaverecna_kontrolni_prohlidka --> kolaudacni_rozhodnuti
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
  povoleni_zameru --> oznameni_zahajeni_stavby
  stavbyvedouci_a_dozor --> oznameni_zahajeni_stavby
  dokonceni_stavby --> penb
  dokumentace_pro_povoleni_stavby --> povoleni_nakladani_s_vodami
  povolovaci_rizeni --> povoleni_zameru
  zadost_o_povoleni_stavby --> povolovaci_rizeni
  revize_a_zkousky --> predcasne_uzivani
  vyhledani_pozemku --> proverka_rizik_pozemku
  overeni_katastru --> proverka_rizik_pozemku
  dokonceni_stavby --> revize_a_zkousky
  vyhledani_pozemku --> rezervacni_smlouva
  overeni_katastru --> rezervacni_smlouva
  dokumentace_pro_povoleni_stavby --> souhlasy_ucastniku_rizeni
  revize_a_zkousky --> stanoviska_a_souvisejici_povoleni
  zajisteni_zhotovitele --> stavbyvedouci_a_dozor
  oznameni_zahajeni_stavby --> stavebni_denik
  financovani_koupe --> uverova_a_zastavni_smlouva
  overeni_katastru --> uverova_a_zastavni_smlouva
  revize_a_zkousky --> voda_a_odpadni_vody
  zamer_a_pozadavky --> vyhledani_pozemku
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
  souhlasy_ucastniku_rizeni --> zadost_o_povoleni_stavby
  povoleni_nakladani_s_vodami --> zadost_o_povoleni_stavby
  povoleni_zameru --> zajisteni_zhotovitele
  dokonceni_stavby --> zamereni_a_geometricky_plan
  kolaudacni_rozhodnuti --> zapis_do_katastru
  stavebni_denik --> zarizeni_staveniste
  dokumentace_pro_povoleni_stavby --> zavazna_stanoviska_dotcenych_organu
  zadost_o_kolaudaci --> zaverecna_kontrolni_prohlidka
  dokonceni_stavby --> zkusebni_provoz
  povoleni_zameru --> zmena_povoleni
  click deleni_sceleni_pozemku "kroky/deleni-sceleni-pozemku.md"
  click dokonceni_stavby "kroky/dokonceni-stavby.md"
  click dokumentace_skutecneho_provedeni "kroky/dokumentace-skutecneho-provedeni.md"
  click financovani_koupe "kroky/financovani-koupe.md"
  click kolaudace_autorizovanym_inspektorem "kroky/kolaudace-autorizovanym-inspektorem.md"
  click kolaudacni_rozhodnuti "kroky/kolaudacni-rozhodnuti.md"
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
  click proverka_rizik_pozemku "kroky/proverka-rizik-pozemku.md"
  click revize_a_zkousky "kroky/revize-a-zkousky.md"
  click rezervacni_smlouva "kroky/rezervacni-smlouva.md"
  click souhlasy_ucastniku_rizeni "kroky/souhlasy-ucastniku-rizeni.md"
  click stanoviska_a_souvisejici_povoleni "kroky/stanoviska-a-souvisejici-povoleni.md"
  click stavbyvedouci_a_dozor "kroky/stavbyvedouci-a-dozor.md"
  click stavebni_denik "kroky/stavebni-denik.md"
  click uverova_a_zastavni_smlouva "kroky/uverova-a-zastavni-smlouva.md"
  click voda_a_odpadni_vody "kroky/voda-a-odpadni-vody.md"
  click vyhledani_pozemku "kroky/vyhledani-pozemku.md"
  click vytyceni_stavby "kroky/vytyceni-stavby.md"
  click zadost_o_kolaudaci "kroky/zadost-o-kolaudaci.md"
  click zadost_o_povoleni_stavby "kroky/zadost-o-povoleni-stavby.md"
  click zajisteni_zhotovitele "kroky/zajisteni-zhotovitele.md"
  click zamer_a_pozadavky "kroky/zamer-a-pozadavky.md"
  click zamereni_a_geometricky_plan "kroky/zamereni-a-geometricky-plan.md"
  click zapis_do_katastru "kroky/zapis-do-katastru.md"
  click zarizeni_staveniste "kroky/zarizeni-staveniste.md"
  click zavazna_stanoviska_dotcenych_organu "kroky/zavazna-stanoviska-dotcenych-organu.md"
  click zaverecna_kontrolni_prohlidka "kroky/zaverecna-kontrolni-prohlidka.md"
  click zkusebni_provoz "kroky/zkusebni-provoz.md"
  click zmena_povoleni "kroky/zmena-povoleni.md"
```
