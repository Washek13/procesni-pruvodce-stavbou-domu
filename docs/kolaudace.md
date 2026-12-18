# Kolaudace rodinného domu a kroky před ní (aktualizace 18. 12. 2026 – ověřeno v e-Sbírce)

Formát: jeden krok = `kroky/<id>.md` s YAML hlavičkou (id, nazev, faze, popis, vstupy, vystupy,
zavisi_na, zdroje, planovane_zmeny, stav). Kroky zaverecna-kontrolni-prohlidka, kolaudacni-rozhodnuti, predcasne-uzivani a zkusebni-provoz jsou ověřené v primárních textech (`stav: overeno`).

Právní stav: zákon č. 283/2021 Sb. ve znění novely č. 215/2026 Sb. (ze dne 9. 9. 2026;
účinnost po etapách 1. 12. 2026, 1. 1. 2027, 1. 1. 2028 – čl. LXXXV).

```mermaid
flowchart TD
  dokonceni-stavby --> revize-a-zkousky
  dokonceni-stavby --> penb
  dokonceni-stavby --> zamereni-a-geometricky-plan
  dokonceni-stavby --> dokumentace-skutecneho-provedeni
  zamereni-a-geometricky-plan --> dokumentace-skutecneho-provedeni
  dokonceni-stavby -.-> zkusebni-provoz
  revize-a-zkousky --> stanoviska-a-souvisejici-povoleni
  revize-a-zkousky -.-> predcasne-uzivani
  revize-a-zkousky --> zadost-o-kolaudaci
  penb --> zadost-o-kolaudaci
  zamereni-a-geometricky-plan --> zadost-o-kolaudaci
  dokumentace-skutecneho-provedeni --> zadost-o-kolaudaci
  stanoviska-a-souvisejici-povoleni --> zadost-o-kolaudaci
  zkusebni-provoz -.-> zadost-o-kolaudaci
  revize-a-zkousky --> voda-a-odpadni-vody
  voda-a-odpadni-vody --> zadost-o-kolaudaci
  zadost-o-kolaudaci --> zaverecna-kontrolni-prohlidka
  zaverecna-kontrolni-prohlidka --> kolaudacni-rozhodnuti
  revize-a-zkousky -.-> kolaudace-autorizovanym-inspektorem
  kolaudace-autorizovanym-inspektorem -.-> kolaudacni-rozhodnuti
  kolaudacni-rozhodnuti --> zapis-do-katastru
```
Plné šipky = běžná cesta, čárkované = volitelné / alternativní.

## Ověřený právní stav (primární texty z e-Sbírky, 18. 12. 2026)

Kolaudační část novely 215/2026 Sb. (čl. I body 495–530) je podle čl. LXXXV písm. a) účinná
**od 1. 12. 2026** (první den měsíce po vyhlášení; ověřeno porovnáním znění SZ k 30. 11. a 1. 12. 2026).
Zbytek novely platí od 1. 1. 2027, vybrané body od 1. 1. 2028 (čl. LXXXV písm. b).

| Téma | Znění od 1. 12. 2026 | Ustanovení |
|---|---|---|
| Kdo kolauduje | stavební úřad nebo autorizovaný inspektor (vydává kolaudační *rozhodnutí*) | § 230 odst. 1, § 276, § 284 SZ |
| Součásti žádosti | nejpozději k závěrečné kontrolní prohlídce | § 232 odst. 2 |
| Závěrečná kontrolní prohlídka | jen je-li nezbytná; do 15 dnů od úplné žádosti (dříve 30), vyrozumění 5 dnů předem (dříve 10), nedohodnou-li se jinak | § 234 odst. 1 (čl. I bod 504) |
| Upuštění od prohlídky | při odborném posudku autorizovaného inspektora | § 234 odst. 2 |
| Kolaudační rozhodnutí | do 15 dnů od prohlídky; bez prohlídky jako první úkon do 15 dnů od žádosti | § 235 odst. 1 a 4 |
| Odvolání | nemá odkladný účinek | § 235 odst. 6 (čl. I bod 510) |
| Předčasné užívání, zkušební provoz | max. 3 roky včetně prodloužení; při včasné žádosti o kolaudaci trvá do vykonatelnosti kolaudačního rozhodnutí; odvolání bez odkladného účinku | § 236 odst. 7, § 237 odst. 6, § 238 |
| Číslo popisné | výzva obci – od 1. 1. 2027 nový § 246 (stavební úřad nebo AI) | čl. I bod 531 |
| Poplatek | pol. 18 bod 5: 1 000 Kč jednoduchá stavba (RD do 2 NP + 1 PP + podkroví), jinak 2 000 Kč; sleva 20 % elektronicky (§ 9); osvobození, nerozhodne-li úřad ve lhůtě – řízení zahájená po 1. 1. 2027 | zák. 634/2004, čl. LVII bod 7, čl. LVIII |
| Formulář | příloha č. 10 vyhl. 149/2024 Sb.; vyhláška zrušena k 1. 1. 2027, ale používá se přechodně, nejdéle do 31. 12. 2027 | čl. LXXXIV bod 11, čl. II bod 53 |
| Příslušný úřad | 2027 obecní stavební úřad (vyhl. 130/2024); od 1. 1. 2028 územní pracoviště úřadu rozvoje území kraje | čl. II body 9, 10, 35, 55; § 34 SZ |
| Dotčené orgány | 2027 závazná stanoviska jako dosud; od 2028 je stavební úřad vykonává sám (§ 1b odst. 2) | čl. II bod 35 |
| Stavby povolené podle zák. 183/2006 | povolení = povolení záměru; kolauduje úřad, na nějž přešla působnost | § 330 odst. 4 a 7 SZ |

## Hlavní nejistoty
1. Obsah přílohy č. 10 vyhl. 149/2024 Sb. (v e-Sbírce jen jako obrázek) a zda už vyšla vyhláška
   Úřadu rozvoje území s novými formuláři (§ 333 odst. 2).
2. Zda „den nabytí účinnosti“ v čl. II (sám účinný od 1. 12. 2026) znamená 1. 12. 2026 nebo 1. 1. 2027.
3. Zda se na kolaudaci od 2027 uplatní obecná lhůta § 196 (odkaz dosavadního § 246 zrušen).
4. Poplatek a integrace dotčených orgánů u kolaudace autorizovaným inspektorem; nadřízený orgán
   inspektora v roce 2027.
5. Kdy je u RD povinná úplná DSPS (vs. jen vyznačení odchylek) podle vyhlášky 131/2024 Sb.
6. Kolaudace vodních děl (studna je jednoduchou stavbou – příloha č. 2 odst. 1 písm. o) SZ, takže
   kolaudační rozhodnutí podle § 230 odst. 2 nepotřebuje; ČOV – krok voda-a-odpadni-vody).
7. Zda stavební úřad sám předává údaje do katastru (pak odpadá návrh na zápis).
8. Stav české transpozice směrnice EPBD IV (PENB).
