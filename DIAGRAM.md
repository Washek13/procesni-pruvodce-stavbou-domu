# Procesní diagram

<!-- Soubor je generovaný skriptem skripty/generuj_diagram.py. Needitujte ručně. -->

```mermaid
flowchart TD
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
  revize_a_zkousky --> kolaudace_autorizovanym_inspektorem
  penb --> kolaudace_autorizovanym_inspektorem
  zamereni_a_geometricky_plan --> kolaudace_autorizovanym_inspektorem
  dokumentace_skutecneho_provedeni --> kolaudace_autorizovanym_inspektorem
  stanoviska_a_souvisejici_povoleni --> kolaudace_autorizovanym_inspektorem
  voda_a_odpadni_vody --> kolaudace_autorizovanym_inspektorem
  zaverecna_kontrolni_prohlidka --> kolaudacni_rozhodnuti
  dokonceni_stavby --> penb
  revize_a_zkousky --> predcasne_uzivani
  dokonceni_stavby --> revize_a_zkousky
  revize_a_zkousky --> stanoviska_a_souvisejici_povoleni
  revize_a_zkousky --> voda_a_odpadni_vody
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
  click kolaudace_autorizovanym_inspektorem "kroky/kolaudace-autorizovanym-inspektorem.md"
  click kolaudacni_rozhodnuti "kroky/kolaudacni-rozhodnuti.md"
  click penb "kroky/penb.md"
  click predcasne_uzivani "kroky/predcasne-uzivani.md"
  click revize_a_zkousky "kroky/revize-a-zkousky.md"
  click stanoviska_a_souvisejici_povoleni "kroky/stanoviska-a-souvisejici-povoleni.md"
  click voda_a_odpadni_vody "kroky/voda-a-odpadni-vody.md"
  click zadost_o_kolaudaci "kroky/zadost-o-kolaudaci.md"
  click zamereni_a_geometricky_plan "kroky/zamereni-a-geometricky-plan.md"
  click zapis_do_katastru "kroky/zapis-do-katastru.md"
  click zaverecna_kontrolni_prohlidka "kroky/zaverecna-kontrolni-prohlidka.md"
  click zkusebni_provoz "kroky/zkusebni-provoz.md"
```
