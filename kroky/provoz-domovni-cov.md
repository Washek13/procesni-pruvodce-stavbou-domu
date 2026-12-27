---
id: provoz-domovni-cov
nazev: Zprovoznění, revize a provoz domovní ČOV (volitelné)
faze: dokonceni
popis: >
  Jen při domovní čistírně. ČOV do 50 EO se nekolauduje, dokončení se jen neprodleně oznámí stavebnímu
  úřadu. Čistírna s výrobkem CE musí mít do 6 měsíců od zprovoznění první technickou revizi a pak
  každé 2 roky další (povinnost platí od 1. 1. 2027). Ostatní čistírny se místo toho měří podle povolení k vypouštění.
vstupy:
  - "Provedená domovní ČOV, protokol o zkoušce vodotěsnosti a doklady výrobce"
  - "Případně povolení k vypouštění odpadních vod (povoleni-domovni-cov)"
  - "Případně podmínka zkušebního provozu nebo provozního řádu z povolení"
vystupy:
  - "Oznámení o dokončení ČOV (stavebnímu úřadu)"
  - "ČOV v provozu a sada dokladů pro kolaudaci domu"
  - "Zpráva o technické revizi ČOV (do 6 měsíců od zprovoznění, tedy často až po kolaudaci domu)"
zavisi_na:
  - provedeni-domovni-cov
zdroje:
  - nazev: Zákon č. 283/2021 Sb., stavební zákon – jednoduché stavby bez kolaudace, oznámení dokončení, zkušební provoz
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 230 odst. 2 a 3; § 237 odst. 2 a 4; příloha č. 2 odst. 1 písm. p)"
  - nazev: Zákon č. 254/2001 Sb., vodní zákon ve znění od 1. 1. 2027 – technická revize, pověřené osoby, odstranění závad
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 59 odst. 1 písm. a), b), l), odst. 8"
  - nazev: Zákon č. 254/2001 Sb. – měření vypouštěných vod, výjimka pro ČOV do 50 EO s CE, vyšší hodnoty při uvádění do provozu
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 38 odst. 6, 13 a 15"
  - nazev: Zákon č. 254/2001 Sb. – přechod povolení na nového vlastníka, prodloužení, pokuty (písm. j) od 1. 1. 2027)
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 11 odst. 1; § 12 odst. 4; § 119 odst. 1 písm. a), odst. 4 písm. j), odst. 7"
  - nazev: Nařízení vlády č. 57/2016 Sb. – četnost odběru vzorků při vypouštění do podzemních vod
    url: https://e-sbirka.gov.cz/sb/2016/57
    paragraf: "§ 2 odst. 2 až 4"
  - nazev: Nařízení vlády č. 401/2015 Sb. – četnost odběru vzorků při vypouštění do povrchových vod
    url: https://e-sbirka.gov.cz/sb/2015/401
    paragraf: "příloha č. 4, poznámka 4"
  - nazev: Zákon č. 215/2026 Sb. – změna vodního zákona a úřady od 2028
    url: https://e-sbirka.gov.cz/sb/2026/215
    paragraf: "čl. II body 9, 10 a 35; čl. XLVII body 15, 29, 30, 54 a 55"
planovane_zmeny:
  - popis: "Od 1. 1. 2028 se dokončení oznamuje územnímu pracovišti úřadu rozvoje území kraje (čl. II body 9, 10 a 35 zák. 215/2026 Sb.)."
    ucinnost: "2028-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 1
  obvykle: 14
  max: 60
  volitelne: true
  zakonna_lhuta: "Dokončení oznámit neprodleně (§ 230 odst. 3 SZ); první technická revize do 6 měsíců od zprovoznění (§ 59 odst. 1 písm. l) VZ)"
  poznamka: Odhad doby spuštění a sepsání oznámení. Revize a nařízený zkušební provoz běží souběžně a dál.
  zdroj: https://e-sbirka.gov.cz/sb/2001/254
naklady:
  - polozka: Roční provoz ČOV (elektřina, vývoz kalu, prohlídka a rozbory)
    typ: jine
    min: 4000
    max: 15000
    volitelne: true
    poznamka: Ceník 2026 bez DPH, za rok – 4 000 až 8 000 Kč bez prohlídky, 8 000 až 15 000 Kč s prohlídkou a rozbory. Cenu samotné technické
      revize se nepodařilo zjistit.
    zdroj: https://dcompany.cz/sluzby/zakladani-a-spodni-stavba/domaci-cov-a-jimky/
stav: overeno
---

## Do kolaudace domu
1. Spusťte čistírnu podle návodu výrobce. Plné účinnosti dosáhne až po zapracování.
2. **Neprodleně oznamte dokončení** stavebnímu úřadu, v roce 2027 obci s rozšířenou působností (§ 230 odst. 3 a § 34a odst. 2 SZ
   ve znění do 31. 12. 2026). Je-li stavba v katastru nebo v digitální technické mapě kraje, uveďte v oznámení číslo
   geometrického plánu a identifikátor záznamu v mapě. ČOV do 50 EO kolaudační rozhodnutí nepotřebuje.
3. Pokud to stanovilo povolení, proběhne **zkušební provoz** (§ 237 odst. 4 SZ), viz krok [zkusebni-provoz](zkusebni-provoz.md).
   U ČOV s vlastním povolením k vypouštění může vodoprávní úřad na žádost na nezbytnou dobu povolit vyšší hodnoty znečištění
   (§ 38 odst. 13 VZ).
4. Ke kolaudaci domu si připravte povolení, doklady výrobku, protokol o vodotěsnosti, oznámení dokončení a případně provozní řád.

## ČOV do 50 EO s výrobkem CE: technické revize
Pravidla platí od 1. 1. 2027 (§ 59 odst. 1 písm. l) a § 38 odst. 15 VZ).

- **První revize do 6 měsíců** od zprovoznění, pak jednou za 2 roky (§ 59 odst. 1 písm. l) VZ).
- Provádí ji jen odborně způsobilá osoba **pověřená Ministerstvem životního prostředí**.
- Výsledek předáte vodoprávnímu úřadu do 30 pracovních dnů a zjištěné závady odstraníte do 60 dnů od revize.
- Za neprovedenou revizi, nepředaný výsledek nebo neodstraněné závady hrozí pokuta do 20 000 Kč (§ 119 odst. 4 písm. j)
  a odst. 7 písm. a) VZ).
- Rozbory vypouštěné vody zákon nevyžaduje (§ 38 odst. 15 VZ).

## Ostatní ČOV: měření podle povolení
- Měříte objem a znečištění podle povolení a výsledky předáváte vodoprávnímu úřadu, správci povodí a pověřenému odbornému subjektu
  (§ 38 odst. 6 VZ). Vzorky odebírá a rozbírá oprávněná laboratoř. Při vypouštění do podzemních vod nejméně 2× ročně
  (§ 2 odst. 2 NV č. 57/2016 Sb.), do povrchových vod 4× ročně, do 50 EO může úřad stanovit méně odběrů (příloha č. 4
  NV č. 401/2015 Sb.).
- O prodloužení povolení (nejvýše 10 let) požádejte před koncem jeho platnosti. Pak nezanikne, dokud úřad o žádosti
  nerozhodne (§ 12 odst. 4 VZ).

## Trvale
- Udržujte čistírnu v řádném stavu (§ 59 odst. 1 písm. b) VZ), za zanedbání hrozí pokuta až 1 000 000 Kč (§ 119 odst. 1 písm. a)
  a odst. 7 písm. d) VZ). Kal nechte vyvážet a doklady si schovejte.
- Po prodeji domu oznámí nový vlastník převod povolení vodoprávnímu úřadu do 2 měsíců (§ 11 odst. 1 VZ).

## Otevřené otázky
- Aktuální seznam osob pověřených k revizím vyhledejte na webu MŽP. Dostupný [seznam ke dni 25. 1. 2024](https://www.mzp.gov.cz/system/files/2024-11/OOV_Seznam_OZO_20240202.pdf) obsahuje i pověření, která mezitím
  skončila, a týká se revizí ČOV ohlášených podle dřívějšího § 15a VZ. Zda tato pověření platí i pro revize podle § 59 odst. 1
  písm. l) VZ, přechodná ustanovení neříkají.
- Cena technické revize není veřejně dohledaná.
