---
id: vyhledani-pozemku
nazev: Vyhledání a předvýběr pozemku
faze: pozemek
popis: >
  Stavebník hledá pozemky podle svých požadavků (realitní servery, obce, dražby, přímý
  prodej od vlastníků) a vybere několik kandidátů. U každého si zjistí parcelní číslo
  a katastrální území, aby šlo provést další prověrky.
vstupy:
  - Seznam požadavků na pozemek
  - Rozpočet na pozemek
vystupy:
  - Užší výběr pozemků s parcelními čísly a katastrálními územími
  - Výpis údajů z katastru (vlastník, výměra, druh pozemku, věcná břemena, zástavy, poznámky)
  - Hrubé zařazení pozemku v územním plánu (zastavitelná plocha, nebo ne)
  - Základní údaje od prodávajícího (cena, výměra, co prodávající o pozemku ví, podmínky prodeje)
zavisi_na:
  - zamer-a-pozadavky
zdroje:
  - nazev: ČÚZK – Nahlížení do katastru nemovitostí
    url: https://nahlizenidokn.cuzk.gov.cz/
    paragraf: ""
  - nazev: Národní geoportál územního plánování
    url: https://uzemniplanovani.gov.cz/
    paragraf: ""
  - nazev: Zákon č. 283/2021 Sb., stavební zákon (znění od 1. 1. 2027) – zastavitelné území a zastavitelná plocha; omezení staveb v nezastavitelném území
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 12 písm. h)–k), § 122"
  - nazev: Zákon č. 89/2012 Sb., občanský zákoník – výhrada zpětné koupě, předkupní právo
    url: https://e-sbirka.gov.cz/sb/2012/89
    paragraf: "§ 2135–2140"
planovane_zmeny:
  - popis: "Od 1. 1. 2027 se místo „zastavěného území“ a „nezastavěného území“ používají pojmy zastavitelné území a nezastavitelné území (§ 12 písm. h) a k) SZ). Starší ÚP se čtou podle nových pojmů (čl. II bod 24 zákona 215/2026 Sb.)."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 14
  obvykle: 120
  max: 365
  poznamka: 'Nejvíce proměnný krok: závisí na lokalitě, nabídce a rozpočtu. V atraktivních lokalitách
    i přes rok, v regionech týdny. Odhad z praxe, nelze podložit jedním zdrojem.'
  zdroj: https://nahlizenidokn.cuzk.gov.cz/
naklady: []
stav: overeno
---

## Tipy
- Prohlédněte pozemek osobně, za deště i v suchu: podmáčení, svah, příjezd, hluk, okolí.
- Inzerát „stavební pozemek“ nic nezaručuje. Rozhoduje územní plán: rodinný dům lze
  postavit jen v zastavitelném území (v zastavitelné ploše územního plánu, v obci bez ÚP
  ve vymezeném zastavitelném území, § 12 písm. h) a i), § 139 odst. 2 SZ ve znění od 2027),
  v nezastavitelném území ne (§ 122 SZ). Viz
  [overeni-uzemniho-planu](overeni-uzemniho-planu.md).
- V Nahlížení do katastru zkontrolujte vlastníka, výměru, druh pozemku (orná půda
  znamená budoucí vynětí ze ZPF), věcná břemena, zástavní práva a poznámky
  (např. exekuce, spor).
- Varianty prodeje: přímý prodej, přes realitní kancelář (rezervační smlouva, provize),
  prodej obcí, dražba. Obec často klade podmínky, například lhůtu k zahájení stavby
  zajištěnou výhradou zpětné koupě (§ 2135 OZ; u nemovitosti platí bez ujednání lhůta
  10 let, § 2137) nebo předkupní právo (§ 2140 OZ).
- Kupujete jen část parcely? Počítejte s krokem
  [deleni-sceleni-pozemku](deleni-sceleni-pozemku.md).
