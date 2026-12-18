# Procesní diagram

<!-- Soubor je generovaný skriptem skripty/generuj_diagram.py. Needitujte ručně. -->

```mermaid
flowchart TD
  subgraph faze_pozemek["1. Pozemek"]
    financovani_koupe["Předschválení financování koupě"]
    overeni_katastru["Prověření katastru a právních vad pozemku"]
    overeni_siti_a_pristupu["Ověření přístupu a dostupnosti sítí"]
    overeni_uzemniho_planu["Ověření územního plánu a regulací"]
    proverka_rizik_pozemku["Orientační prověrka rizik a omezení pozemku"]
    vyhledani_pozemku["Vyhledání a předvýběr pozemku"]
    zamer_a_pozadavky["Ujasnění záměru, požadavků a rozpočtu"]
  end
  subgraph faze_realizace["4. Realizace"]
    dokonceni_stavby["Dokončení stavebních prací a převzetí díla"]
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
  provedeni_stavby["provedeni-stavby (zatím chybí)"]:::chybi
  classDef chybi stroke-dasharray: 5 5,fill:#f5f5f5,color:#888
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
  vyhledani_pozemku --> overeni_katastru
  vyhledani_pozemku --> overeni_siti_a_pristupu
  vyhledani_pozemku --> overeni_uzemniho_planu
  dokonceni_stavby --> penb
  revize_a_zkousky --> predcasne_uzivani
  vyhledani_pozemku --> proverka_rizik_pozemku
  overeni_katastru --> proverka_rizik_pozemku
  dokonceni_stavby --> revize_a_zkousky
  revize_a_zkousky --> stanoviska_a_souvisejici_povoleni
  revize_a_zkousky --> voda_a_odpadni_vody
  zamer_a_pozadavky --> vyhledani_pozemku
  revize_a_zkousky --> zadost_o_kolaudaci
  penb --> zadost_o_kolaudaci
  zamereni_a_geometricky_plan --> zadost_o_kolaudaci
  dokumentace_skutecneho_provedeni --> zadost_o_kolaudaci
  stanoviska_a_souvisejici_povoleni --> zadost_o_kolaudaci
  voda_a_odpadni_vody --> zadost_o_kolaudaci
  dokonceni_stavby --> zamereni_a_geometricky_plan
  kolaudacni_rozhodnuti --> zapis_do_katastru
  zadost_o_kolaudaci --> zaverecna_kontrolni_prohlidka
  dokonceni_stavby --> zkusebni_provoz
  click dokonceni_stavby "kroky/dokonceni-stavby.md"
  click dokumentace_skutecneho_provedeni "kroky/dokumentace-skutecneho-provedeni.md"
  click financovani_koupe "kroky/financovani-koupe.md"
  click kolaudace_autorizovanym_inspektorem "kroky/kolaudace-autorizovanym-inspektorem.md"
  click kolaudacni_rozhodnuti "kroky/kolaudacni-rozhodnuti.md"
  click overeni_katastru "kroky/overeni-katastru.md"
  click overeni_siti_a_pristupu "kroky/overeni-siti-a-pristupu.md"
  click overeni_uzemniho_planu "kroky/overeni-uzemniho-planu.md"
  click penb "kroky/penb.md"
  click predcasne_uzivani "kroky/predcasne-uzivani.md"
  click proverka_rizik_pozemku "kroky/proverka-rizik-pozemku.md"
  click revize_a_zkousky "kroky/revize-a-zkousky.md"
  click stanoviska_a_souvisejici_povoleni "kroky/stanoviska-a-souvisejici-povoleni.md"
  click voda_a_odpadni_vody "kroky/voda-a-odpadni-vody.md"
  click vyhledani_pozemku "kroky/vyhledani-pozemku.md"
  click zadost_o_kolaudaci "kroky/zadost-o-kolaudaci.md"
  click zamer_a_pozadavky "kroky/zamer-a-pozadavky.md"
  click zamereni_a_geometricky_plan "kroky/zamereni-a-geometricky-plan.md"
  click zapis_do_katastru "kroky/zapis-do-katastru.md"
  click zaverecna_kontrolni_prohlidka "kroky/zaverecna-kontrolni-prohlidka.md"
  click zkusebni_provoz "kroky/zkusebni-provoz.md"
```
