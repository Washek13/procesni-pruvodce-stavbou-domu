---
id: smlouvy-o-pripojeni
nazev: Žádosti a smlouvy o připojení k sítím (elektřina, voda, kanalizace, plyn)
faze: priprava
popis: >
  Na základě vyjádření správců sítí stavebník požádá o připojení odběrného místa k distribuční
  soustavě elektřiny (příp. plynu) a o připojení na vodovod a kanalizaci a uzavře smlouvy
  o připojení. Smlouvy o připojení nejsou povinnou přílohou dokumentace pro povolení stavby,
  ale určují příkon, jistič, podíl na nákladech a harmonogram, a proto se řeší před zahájením stavby.
vstupy:
  - Vyjádření vlastníků a správců sítí k možnosti a způsobu napojení
  - Situace s navrženými přípojkami a umístěním elektroměrového rozvaděče / vodoměrné šachty
  - Návrh příkonu a hlavního jističe (od projektanta elektro; ohřev vody, tepelné čerpadlo, nabíjení EV, FVE)
  - Doklad o právu k pozemku (výpis z katastru), případně plná moc
  - Rozhodnutí nebo souhlas k připojení v případě sítí v cizích pozemcích (věcná břemena)
vystupy:
  - Smlouva o připojení k distribuční soustavě elektřiny (příp. plynu) a zaplacený podíl na nákladech
  - Smlouva / souhlas provozovatele vodovodu a kanalizace s připojením
  - Rozhodnutí o variantě likvidace odpadních vod a zásobování vodou (kanalizace vs. ČOV/žumpa; vodovod vs. studna)
zavisi_na:
  - vyjadreni-spravcu-siti
zdroje:
  - nazev: Vyhláška č. 16/2016 Sb., o podmínkách připojení k elektrizační soustavě (podíl žadatele, rezervace příkonu)
    url: https://www.zakonyprolidi.cz/cs/2016-16
    paragraf: "§ 9, § 12, příloha č. 2"
  - nazev: Zákon č. 458/2000 Sb., energetický zákon – právo na připojení
    url: https://www.zakonyprolidi.cz/cs/2000-458
    paragraf: ""
  - nazev: Zákon č. 274/2001 Sb., o vodovodech a kanalizacích – přípojky a smlouvy
    url: https://www.zakonyprolidi.cz/cs/2001-274
    paragraf: "§ 3 odst. 6, § 8 odst. 5, § 36"
  - nazev: Vyhláška č. 131/2024 Sb. – dokladová část dokumentace pro povolení stavby
    url: https://www.zakonyprolidi.cz/cs/2024-131
    paragraf: "příloha č. 1, dokladová část"
stav: rozpracovano
---

## Postup
### Elektřina (povinné)
1. Podat u distributora (ČEZ Distribuce, EG.D, PREdistribuce – dle lokality) **žádost o připojení odběrného
   místa** (typicky přes webový formulář/portál distributora) s údaji o příkonu a jističi.
2. Distributor posoudí žádost a zašle **návrh smlouvy o připojení**. Podle vyhlášky 16/2016 Sb. zaniká
   rezervace, pokud žadatel návrh nepřijme do 30 dnů (NN) / 60 dnů (VN a výše) (§ 9 odst. 3; dle znění ke 4/2026).
3. **Podíl na nákladech:** pro nízké napětí je paušál = jednotková sazba z přílohy č. 2 × rezervovaný příkon
   (§ 12). Podle znění vyhlášky ke 4/2026 je sazba pro NN 800 Kč/A (třífázově), 320 Kč/A (jednofázově);
   např. jistič 3×25 A = 25 × 800 = 20 000 Kč. Záloha 50 % je splatná do 15 dnů od podpisu (§ 12 odst. 6).
   Sazby se mění – před kalkulací ověřit aktuální znění.
4. **Příkon/jistič** dimenzovat s rezervou (tepelné čerpadlo, indukce, EV nabíjení, FVE); pozdější navýšení
   je zpoplatněno jen přírůstkem (§ 12 odst. 4), ale může vyžadovat posílení sítě.
5. Realizace přípojky a osazení elektroměrového rozvaděče proběhne ve fázi výstavby; na to navazuje
   uzavření smlouvy o dodávce / distribuci s obchodníkem.

### Plyn (volitelné)
Žádost o připojení u GasNet (nebo jiného provozovatele distribuční soustavy) a smlouva o připojení; tam, kde
není plynofikace, se řeší jiný zdroj tepla. Podmínky a ceny nebyly v tomto kroku ověřovány (viz Nejistoty).

### Voda a kanalizace
1. Provozovatel vodovodu/kanalizace musí připojení umožnit, pokud to dovolí kapacita a technické možnosti,
   a nesmí je podmiňovat finančními či jinými plněními (§ 8 odst. 5 zákona 274/2001 Sb.).
   Při splnění podmínek vzniká odběrateli nárok na uzavření smlouvy (§ 36).
2. Přípojku pořizuje na své náklady odběratel, pokud se nedohodne jinak; vlastníkem je ten, kdo ji pořídil
   (§ 3 odst. 6). Materiál odbočky a uzávěr hradí vlastník vodovodu (§ 8 odst. 5).
3. Vyžádat si **souhlas/vyjádření provozovatele s připojením** a technické podmínky; následně **smlouva
   o dodávce vody a odvádění odpadních vod** (§ 8 odst. 6, 16, 17) – obvykle až před zahájením odběru.

## Varianty
- **Zdroj vody: veřejný vodovod** (tento krok) **x studna** – hydrogeologie řeší krok hydrogeologicky-pruzkum.
- **Odpadní vody: veřejná kanalizace** (tento krok) **x žumpa / domovní ČOV / vsak** – posouzení
  v kroku hydrogeologicky-pruzkum, dokončení (kolaudace, kanalizační přípojka, zkoušky) v kroku voda-a-odpadni-vody.
- Připojení na kanalizaci lze v obcích s kanalizací v některých případech uložit rozhodnutím (§ 3 odst. 8 zákona 274/2001 Sb.).

## Co požaduje vyhláška č. 131/2024 Sb.
Příloha č. 1 (dokumentace pro povolení stavby) v dokladové části vyžaduje **vyjádření** vlastníků infrastruktury
(bod 3.1 a 3.2), nikoli smlouvy o připojení. Smlouvy o připojení v prověřeném znění přílohy uvedeny nejsou.
Napojení (přípojky, napojovací místa) se do dokumentace promítá v situaci a technických zprávách; stavba
přípojek může podléhat samostatnému režimu povolování dle stavebního zákona (neověřeno).

## Nejistoty
- Paragraf energetického zákona o právu na připojení a o podílu na nákladech neuveden (nebylo ověřeno
  aktuální číslování ve znění po novelách).
- Sazby podílu na nákladech a lhůty podle vyhlášky 16/2016 Sb. jsou ze znění ke 4/2026 (zakonyprolidi.cz);
  prověřit, zda od té doby nedošlo ke změně, a ceny u konkrétního distributora (např. nadstandardní náklady na VN).
- Plyn: podmínky GasNet a prováděcí předpisy (vyhl. o podmínkách připojení k plynárenské soustavě) nebyly ověřeny.
- Zda a kdy je vhodné uzavřít smlouvy o připojení již před povolením stavby (platnost rezervace příkonu
  30/60 dnů od návrhu smlouvy) – doporučení, ne zákonná povinnost; konzultovat s distributorem.
- Povolování samotných přípojek podle stavebního zákona ve znění novely 215/2026 Sb. neověřeno.
