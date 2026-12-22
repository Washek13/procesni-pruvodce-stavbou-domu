---
id: provedeni-studny
nazev: Provedení studny (volitelné)
faze: realizace
popis: >
  Jen při vlastní studně. Odborná firma studnu vyvrtá nebo vykope, vystrojí, utěsní proti povrchové
  vodě a čerpací zkouškou ověří vydatnost. Od 1. 1. 2027 ji nelze stavět svépomocí (§ 159 odst. 2
  písm. b) stavebního zákona). Hotová studna může sloužit už jako zdroj vody pro stavbu domu.
vstupy:
  - "Rozhodnutí o povolení záměru (pravomocné, zahrnuje studnu)"
  - "Povolení k odběru podzemní vody (povoleni-studny)"
  - "Dokumentace pro povolení stavby s řešením studny a hydrogeologický posudek"
  - "Smlouva s vrtnou nebo studnařskou firmou (cena za metr, postup při nedostatku vody)"
vystupy:
  - "Provedená studna (vystrojená, utěsněná, s čerpadlem)"
  - "Protokol o čerpací zkoušce (vydatnost, hladina vody)"
  - "Technický popis studny od firmy (hloubka, vystrojení, geologický profil) a jednoduchý záznam o stavbě"
zavisi_na:
  - povoleni-zameru
zdroje:
  - nazev: Zákon č. 283/2021 Sb., stavební zákon ve znění od 1. 1. 2027 – stavbu provádí stavební podnikatel, vodní díla nelze svépomocí
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 159 odst. 1 a odst. 2 písm. b)"
  - nazev: Zákon č. 283/2021 Sb. – stavební deník nebo jednoduchý záznam o stavbě
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 166 odst. 1 a 3; příloha č. 2 odst. 1 písm. o)"
  - nazev: Vyhláška č. 146/2024 Sb. – požadavky na konstrukci studny (používá se nejdéle do 31. 12. 2027)
    url: https://e-sbirka.gov.cz/sb/2024/146
    paragraf: "§ 79 odst. 3 a 4; příloha č. 8 část 10"
  - nazev: Zákon č. 61/1988 Sb., o hornické činnosti – vrty nad 30 m jako činnost prováděná hornickým způsobem, oprávnění a ohlášení
    url: https://e-sbirka.gov.cz/sb/1988/61
    paragraf: "§ 3 písm. f) a i); § 5 odst. 2 a 4"
  - nazev: Vyhláška č. 104/1988 Sb. – ohlášení činnosti báňskému úřadu nejméně 8 dní předem
    url: https://e-sbirka.gov.cz/sb/1988/104
    paragraf: "§ 13 odst. 1"
  - nazev: Nařízení vlády č. 591/2006 Sb. – studnařské práce mezi pracemi, pro které se zpracovává plán BOZP
    url: https://e-sbirka.gov.cz/sb/2006/591
    paragraf: "příloha č. 5 body 1, 5 a 7"
  - nazev: Zákon č. 309/2006 Sb. – plán BOZP zajišťuje zadavatel stavby, zpracovává koordinátor
    url: https://e-sbirka.gov.cz/sb/2006/309
    paragraf: "§ 15 odst. 2"
  - nazev: Zákon č. 254/2001 Sb., vodní zákon – povolení k odběru jako podmínka, povinnosti vlastníka vodního díla, oznámení neobvyklého množství vody nebo artéské vody
    url: https://e-sbirka.gov.cz/sb/2001/254
    paragraf: "§ 9 odst. 9; § 29 odst. 3; § 59 odst. 1 písm. a) a b)"
  - nazev: Zákon č. 274/2001 Sb., o vodovodech a kanalizacích – zákaz propojení veřejného vodovodu s jiným zdrojem
    url: https://e-sbirka.gov.cz/sb/2001/274
    paragraf: "§ 11 odst. 2"
  - nazev: ČSN 75 5115 Jímání podzemní vody (účinnost od 1. 7. 2010, změna Z1 12/2012; anotace, text je placený)
    url: https://www.tzb-info.cz/normy/csn-75-5115-2010-06
    paragraf: ""
  - nazev: "SZÚ (F. Kožíšek) – Studna jako zdroj pitné vody, příručka 2003 (technická doporučení; právní část je zastaralá)"
    url: https://szu.gov.cz/wp-content/uploads/2023/02/studna.pdf
    paragraf: "Umístění studní, Druhy studní, Zřizování studní"
planovane_zmeny:
  - popis: "Požadavky na konstrukci studny převezme nařízení vlády podle § 333 odst. 1 stavebního zákona; do jeho vydání, nejdéle do 31. 12. 2027, se používá zrušená vyhláška č. 146/2024 Sb. (čl. II bod 53 zák. 215/2026 Sb.)."
    ucinnost: "2028-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 3
  obvykle: 21
  max: 60
  volitelne: true
  poznamka: Odhad. Samotné vrtání trvá dny, zbytek tvoří čekání na termín firmy, čerpací zkouška a osazení čerpadla.
naklady:
  - polozka: Vrtaná studna včetně vystrojení (30 až 50 m)
    typ: stavba
    min: 45000
    max: 175000
    volitelne: true
    poznamka: Přepočet z ceníků z prosince 2026 – 1 490 Kč/m (hlubinnevrty.cz), 1 900 až 3 100 Kč/m podle průměru (pozi.cz), 1 800 až
      3 500 Kč/m (megastroj.cz). Úvodní pažení, zhlaví a doprava se často účtují zvlášť; u cen ověřte DPH.
    zdroj: https://www.megastroj.cz/cenik/vrtani-studny
  - polozka: Čerpací zkouška s rozborem vody
    typ: sluzba
    min: 5000
    max: 12000
    volitelne: true
    poznamka: Orientační ceník z prosince 2026.
    zdroj: https://www.megastroj.cz/cenik/vrtani-studny
  - polozka: Čerpadlo, tlaková nádoba a připojení k domu
    typ: stavba
    min: 20000
    max: 50000
    volitelne: true
    poznamka: Orientační ceník z prosince 2026.
    zdroj: https://www.megastroj.cz/cenik/vrtani-studny
stav: overeno
---

## Kdo smí studnu postavit
- Studnu provádí **stavební podnikatel**, který zajistí vedení stavby stavbyvedoucím (§ 159 odst. 1 SZ).
  Svépomoc je od 1. 1. 2027 u vodních děl vyloučena (§ 159 odst. 2 písm. b) SZ).
- **Vrt delší než 30 m** je činnost prováděná hornickým způsobem (§ 3 písm. f) zák. č. 61/1988 Sb.). Smí ho
  provést jen firma s oprávněním báňského úřadu (§ 5 odst. 2) a zahájení ohlásí nejméně 8 dní předem
  (§ 13 odst. 1 vyhl. č. 104/1988 Sb.). Ohlášení je povinností firmy. Vy si nechte oprávnění předložit
  před podpisem smlouvy.
- Studnařské práce patří mezi práce, pro které zadavatel stavby zajišťuje **plán BOZP** (§ 15 odst. 2 zák.
  č. 309/2006 Sb., příloha č. 5 bod 7 NV č. 591/2006 Sb.). Domluvte ho s koordinátorem, viz krok stavbyvedouci-a-dozor.

## Postup
1. **Smlouva.** Sjednejte cenu za metr, co je v ní zahrnuto (vystrojení, obsyp, těsnění, zhlaví, doprava,
   odvoz vývrtku) a co se stane, když se voda nenajde nebo jí bude málo.
2. **Změřte sousední studny.** Před vrtáním zapište hladinu a hloubku dna okolních studní s datem a nechte si
   údaj od majitelů podepsat. Doporučuje to příručka SZÚ a při sporu je to jediný důkaz o původním stavu.
3. **Vrtání a vystrojení** v místě a hloubce podle povolení. Konstrukce musí bránit vnikání srážkové vody
   a nečistot do studny. Pro pitnou vodu se používají materiály vhodné pro styk s ní (§ 79 odst. 3 a 4 vyhl. č. 146/2024 Sb.).
   Změnu místa nebo podstatnou změnu hloubky předem řešte s projektantem a úřadem.
4. **Čerpací zkouška.** Ověří vydatnost. Příručka SZÚ doporučuje nejméně 48 hodin. Pro domácnost 4–5 osob
   uvádí jako minimum přítok 30–50 l za hodinu.
5. **Neobvyklé množství vody nebo voda pod tlakem** (artéská): vlastník pozemku je ohlásí vodoprávnímu úřadu
   (§ 29 odst. 3 VZ).
6. **Převzetí.** Od firmy si vezměte technický popis studny, protokol o čerpací zkoušce, doklady výrobků
   a záznam o stavbě. U studny stačí jednoduchý záznam o stavbě (§ 166 odst. 1 SZ). Staví-li se spolu s domem,
   který potřebuje stavební deník, zapisujte ji do něj.

## Studna a vodovod v jednom domě
Potrubí veřejného vodovodu, přípojka ani vnitřní rozvod na ně napojený nesmí být propojeny s potrubím z jiného zdroje
vody (§ 11 odst. 2 zák. č. 274/2001 Sb.). Dům s oběma zdroji proto musí mít oddělené rozvody.

## Přechodně (stavby do 31. 12. 2026)
Znění stavebního zákona do konce roku 2026 vodní díla ze svépomoci jednoduchých staveb nevylučovalo. Zákaz zavedl zákon
č. 215/2026 Sb. od 1. 1. 2027.

## Otevřené otázky
- Zda studna kopaná do malé hloubky je „hloubením studní“ podle § 3 písm. i) zák. č. 61/1988 Sb., nebo se podmínka
  objemu nad 300 m³ vztahuje i na ni, není z textu jisté. Příručka SZÚ (2003) považovala za báňské dílo
  každou šachtovou studnu. U kopané studny se zeptejte obvodního báňského úřadu.
- Zda plán BOZP odpadá u vrtů nad 30 m, které dozoruje báňská správa (dovětek bodu 7 přílohy č. 5
  NV č. 591/2006 Sb.), závisí na výkladu.
