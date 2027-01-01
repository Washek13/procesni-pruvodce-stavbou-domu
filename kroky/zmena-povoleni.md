---
id: zmena-povoleni
nazev: Změna povolení (změna stavby před dokončením, volitelné)
faze: povoleni
popis: >
  Volitelný krok. Pokud se stavba má provést jinak, než bylo povoleno nebo než je v ověřené
  dokumentaci, a nejde jen o nepodstatnou odchylku (ty se projednají až při kolaudaci), musí
  stavebník změnu realizovat až na základě změny povolení. O změně rozhoduje úřad, který
  stavbu povolil, a posuzuje ji jen v rozsahu požadované změny. Nedotýká-li se změna práv
  účastníků ani veřejných zájmů, vydá úřad povolení změny jako první úkon.
vstupy:
  - Pravomocné povolení stavby a ověřená dokumentace pro povolení stavby
  - Popis změn a, je-li to nezbytné, dokumentace pro povolení stavby s vyznačením zamýšlených změn (§ 224 odst. 4)
  - Vyjádření, závazná stanoviska a rozhodnutí dotčených orgánů v rozsahu, v jakém se změna dotýká jimi chráněných zájmů
  - Případně souhlasy dotčených účastníků řízení s rozsahem změny
vystupy:
  - "Rozhodnutí o povolení změny záměru před dokončením (poplatek u jednoduché stavby 2 500 Kč – položka 18 bod 4 písm. a)), nebo rozhodnutí o změně povolení (2 000 Kč – položka 18 bod 3); +5 000 Kč, je-li součástí výjimka z požadavků na výstavbu"
  - Ověřená dokumentace změny (v EED)
zavisi_na:
  - povoleni-zameru
zdroje:
  - nazev: Zákon č. 283/2021 Sb. – změna a zrušení povolení
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 200"
  - nazev: Zákon č. 283/2021 Sb. – změna záměru před dokončením, nepodstatné odchylky
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 224"
  - nazev: Zákon č. 283/2021 Sb. – forma podání, předběžná informace, lhůta, rozhodnutí jako první úkon
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 172 odst. 1, § 174 odst. 2 písm. f), § 196, § 311 odst. 4 a 5"
  - nazev: Vyhláška č. 149/2024 Sb. – formuláře žádosti o změnu povolení a o změnu záměru před dokončením
    url: https://e-sbirka.gov.cz/sb/2024/149
    paragraf: "§ 5 a příloha č. 4; § 9 a příloha č. 8"
  - nazev: Zákon č. 634/2004 Sb., o správních poplatcích
    url: https://e-sbirka.gov.cz/sb/2004/634
    paragraf: "§ 9; příloha, položka 18 bod 3, bod 4 písm. a), poznámka 2"
  - nazev: Zákon č. 215/2026 Sb. – přechodná ustanovení
    url: https://e-sbirka.gov.cz/sb/2026/215
    paragraf: "čl. II body 10, 32, 35, 47, 53, 54; čl. LVII body 3 a 4; čl. LVIII"
  - nazev: "MMR – metodické sdělení k účinnosti a přechodným ustanovením novely 215/2026 Sb. (30. 11. 2026)"
    url: https://novystavebnizakon.gov.cz/media/bikddige/metodicke-sdeleni-k-ucinnosti-a-prechodnym-ustanovenim.pdf
    paragraf: "čl. II bod 32 (změna stavby před dokončením → změna povolení)"
  - nazev: "MMR – školení stavebních úřadů k novele SZ, podzim 2026 (15. 10. 2026)"
    url: https://novystavebnizakon.gov.cz/media/y3keegzx/%C5%A1kolen%C3%AD-s%C3%BA_podzim-2026_15102026.pdf
    paragraf: "snímky k § 200 a § 224"
planovane_zmeny:
  - popis: >
      Od 1. 1. 2028 o změně rozhoduje územní pracoviště úřadu rozvoje území kraje. Je nástupcem
      obecního stavebního úřadu, který stavbu povolil (čl. II body 10 a 35).
    ucinnost: "2028-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 14
  obvykle: 30
  max: 60
  zakonna_lhuta: 30 dnů u jednoduché stavby nebo je-li rozhodnutí prvním úkonem; usnesením lze prodloužit
    až o 30 dnů ve zvlášť složitých případech nebo při ústním jednání (§ 196 odst. 1 a 2, § 200 odst. 4 stavebního zákona)
  volitelne: true
  poznamka: Projedná se jen rozsah změny; doba závisí na rozsahu změny, nutnosti nových stanovisek a souhlasů
    účastníků.
  zdroj: https://www.zakonyprolidi.cz/cs/2021-283
naklady:
  - polozka: Správní poplatek za změnu povolení (jednoduchá stavba)
    typ: poplatek
    min: 2000
    max: 2500
    volitelne: true
    poznamka: Změna záměru před dokončením 2 500 Kč (položka 18 bod 4 písm. a) sazebníku), při výjimce
      z požadavků na výstavbu +5 000 Kč (poznámka 2); rozhodnutí o změně povolení 2 000 Kč (bod 3).
    zdroj: https://e-sbirka.gov.cz/sb/2004/634
  - polozka: Projektant - dokumentace změny stavby
    typ: sluzba
    min: 5000
    max: 40000
    volitelne: true
    poznamka: Silně závisí na rozsahu změny; odhad bez ceníku, raději široké rozpětí.
    zdroj: https://www.ceskestavby.cz/jak-se-stavi-dum/stavebni-rizeni-serial-5088.html
stav: overeno
---

## Kdy je změna potřeba
- **Změna záměru před dokončením** (§ 224 odst. 1) je jakákoli změna oproti povolení nebo
  ověřené dokumentaci pro povolení stavby. Provést ji lze jen „na základě změny povolení“
  (§ 224 odst. 2).
- O změnu povolení lze žádat kdykoli, i po zahájení stavby (§ 200 odst. 1). Lze také změnit
  povolení části nebo etapy záměru společně s povolením jiné části (§ 200 odst. 3).
- **Nepodstatné odchylky** se za změnu stavby nepovažují a projednají se v kolaudačním řízení
  (§ 224 odst. 3). Jde o odchylky, při kterých se:
  - nemění půdorysný ani výškový rozsah stavby,
  - nemění mechanická odolnost a stabilita,
  - nemění účel užívání,
  - neovlivní požární bezpečnost.

  Patří sem i „jiné nepodstatné změny“. Jejich hranici zákon nevymezuje, lze se na ni předem
  zeptat formou předběžné informace stavebního úřadu, kterou úřad poskytne do 30 dnů (§ 174
  odst. 2 písm. f)). Viz také kroky dokonceni-stavby a zadost-o-kolaudaci.

## Postup
1. Podat žádost u úřadu, který stavbu povolil (§ 224 odst. 2). Použije se formulář
   podle přílohy č. 8 vyhlášky č. 149/2024 Sb. (změna záměru před dokončením), případně
   přílohy č. 4 (změna povolení). Vyhláška je zrušena, ale postupuje se podle ní do nového
   předpisu, nejdéle do 31. 12. 2027 (čl. II body 53 a 54 zák. 215/2026 Sb.). Žádost
   s dokumentací lze podat jen elektronicky (§ 172 odst. 1).
2. Přiložit popis změn, je-li to nezbytné dokumentaci s vyznačením změn a stanoviska dotčených
   orgánů v rozsahu změny (§ 224 odst. 4).
3. Úřad projedná jen rozsah změny (§ 200 odst. 4, § 224 odst. 2). Na řízení se přiměřeně
   použijí ustanovení o povolení záměru, včetně lhůty 30 dnů u jednoduché stavby, kterou lze
   prodloužit (§ 196).
4. Nedotýká-li se změna práv účastníků řízení (kromě stavebníka) ani chráněných veřejných zájmů
   a nepodléhá-li EIA, úřad vydá povolení změny jako první úkon, bez možnosti odvolání (§ 224
   odst. 5, § 311 odst. 4).
5. Pro změnu se použijí požadavky na výstavbu a územní plán podle stavu ke dni podání
   původní žádosti. Na žádost stavebníka podle stavu ke dni žádosti o změnu nebo ke dni
   rozhodnutí (§ 224 odst. 6).

Povolení změny samo neprodlužuje platnost původního povolení. O prodloužení je třeba požádat zvlášť
(§ 198 odst. 4, školení MMR k § 200; krok povoleni-zameru).

## Jedno řízení, dvě položky sazebníku (nejistota v praxi)
- MMR ve školení stavebních úřadů (podzim 2026) i v metodickém sdělení z 30. 11. 2026 uvádí, že
  změna stavby před dokončením se projednává jako **řízení o změně povolení podle § 200**.
- Sazebník ale zná obě položky: bod 3 „rozhodnutí o změně povolení“ (2 000 Kč) a bod 4 písm. a)
  „povolení změny záměru před dokončením“ u jednoduché stavby (2 500 Kč). Jen k bodu 4 se váže
  navýšení o 5 000 Kč při výjimce z požadavků na výstavbu (poznámka 2).
- **Otevřená otázka:** kterou položku úřad u RD použije, metodika MMR výslovně neříká.
- **Doporučení:** u fyzické změny rozestavěného domu počítat s 2 500 Kč (bod 4 písm. a)).
  2 000 Kč (bod 3) očekávat u změny povolení bez stavební změny (např. podmínek nebo etapizace).
  Ke slevě 20 % při podání na elektronickém formuláři (§ 9 zák. 634/2004 Sb.) viz krok
  zadost-o-povoleni-stavby.
- Osvobození od poplatku při nedodržení lhůty sazebník uvádí u „vydání povolení záměru“
  a kolaudačního rozhodnutí. Zda dopadá i na změnu povolení, z textu jednoznačně neplyne.

## Přechodně (řízení zahájená do 31. 12. 2026)
- Řízení o změně stavby před dokončením podle dřívějšího § 224 doběhne jako řízení o změně povolení
  (čl. II bod 32, metodické sdělení MMR).
- Pravidlo o rozhodném stavu (§ 224 odst. 6) platí i pro dříve podané žádosti (čl. II bod 47).
- Poplatek se řídí dřívějším sazebníkem (čl. LVIII): změna záměru před dokončením 2 500 Kč bez
  navýšení za výjimku; bod 3 se tehdy týkal jen prodloužení platnosti povolení.
