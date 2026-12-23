---
id: pripojka-elektro
nazev: Připojení k distribuční soustavě elektřiny
faze: realizace
popis: >
  Distributor elektřiny (ČEZ Distribuce, EG.D nebo PREdistribuce podle území) připojí dům
  na základě smlouvy o připojení. Přípojku NN končící hlavní domovní pojistkovou nebo kabelovou
  skříní obvykle staví distributor, elektroměrový rozvaděč na veřejně přístupném místě (pilíř na
  hranici pozemku) a přívod do domu staví stavebník. Po výchozí revizi a uzavření smlouvy
  s obchodníkem distributor osadí elektroměr.
vstupy:
  - Smlouva o připojení a uhrazená záloha 50 % podílu na oprávněných nákladech (smlouvy-o-pripojeni)
  - Technické podmínky distributora (připojovací podmínky NN) a projekt elektroinstalace
  - Předané staveniště (zarizeni-staveniste)
vystupy:
  - Přípojka NN s hlavní domovní pojistkovou / kabelovou skříní a elektroměrový rozvaděč
  - Zpráva o výchozí revizi elektroměrového rozvaděče a přívodu (u PRE formulář F3 „Podklady pro uzavření smlouvy“)
  - Smlouva o sdružených službách dodávky elektřiny s obchodníkem
  - Osazený elektroměr, odběrné místo pod napětím
zavisi_na:
  - smlouvy-o-pripojeni
  - zarizeni-staveniste
zdroje:
  - nazev: Zákon č. 458/2000 Sb., energetický zákon – elektrická přípojka (kdo zřizuje, vlastnictví, kde končí)
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: "§ 45 odst. 2, 4, 6 a 8"
  - nazev: Zákon č. 458/2000 Sb. – smlouva o připojení, smlouva o zajištění služby distribuční soustavy
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: "§ 50 odst. 4 a 7"
  - nazev: Vyhláška č. 16/2016 Sb., o podmínkách připojení k elektrizační soustavě – žádost, lhůty, podíl na nákladech
    url: https://e-sbirka.gov.cz/sb/2016/16
    paragraf: "§ 4, § 8 odst. 2 a 4, § 9 odst. 2 a 3, § 12 odst. 1 a 6, příloha č. 2"
  - nazev: Nařízení vlády č. 190/2022 Sb., o vyhrazených elektrických technických zařízeních – výchozí revize, předání zprávy
    url: https://e-sbirka.gov.cz/sb/2022/190
    paragraf: "§ 6 odst. 2 písm. d) a odst. 3"
  - nazev: ČEZ Distribuce – Připojovací podmínky NN (umístění elektroměrového rozvaděče)
    url: https://www.cezdistribuce.cz/file/edee/distribuce/ppnn/2026/pripojovaci_podminky_nn.pdf
    paragraf: "kap. 3.1"
  - nazev: ČEZ Distribuce – Informace pro stavebníky (žádost přes Distribuční portál, revize, poplatky)
    url: https://www.cezdistribuce.cz/file/edee/distribuce/pro-zakazniky/a3_info_stavari.pdf
    paragraf: ""
  - nazev: PREdistribuce – Nové připojení NN (žádost F2, lhůty, podklady F3)
    url: https://www.predistribuce.cz/cs/potrebuji-zaridit/zakaznici/pripojeni-k-distribucni-soustave/nove-pripojeni-nn/
    paragraf: ""
  - nazev: PREdistribuce – podniková norma MM 501 (elektroměrové rozvaděče)
    url: https://www.predistribuce.cz/cs/potrebuji-zaridit/spolupracujici-firmy/podnikove-normy/podnikove-normy/mereni/mm501/
    paragraf: ""
  - nazev: EG.D – Nové připojení elektřiny (nízké napětí) – online žádost se zákresem do mapy, lhůty, výpis z revizní zprávy
    url: https://www.egd.cz/nove-pripojeni-elektriny-nizke-napeti
    paragraf: "Jak dlouho připojení trvá; Krok za krokem 1–7 (načteno 19. 12. 2026)"
  - nazev: EG.D – Připojovací podmínky NN z hlediska požadavků na umístění, provedení a zapojení měřicích souprav (platnost od 1. 1. 2026)
    url: https://www.egd.cz/sites/default/files/2026-12/egd_pripojovaci_podminky_nn_01_01_2026_0_1226.pdf
    paragraf: "kap. 6.4, 6.8, 6.9 (umístění ER u RD), 7.2–7.4, 10.1 (hlavní jistič), 19.1–19.3 (výpis z revizní zprávy) – PDF načteno v prohlížeči 21. 12. 2026"
  - nazev: Zákon č. 283/2021 Sb. – elektrická přípojka NN zřizovaná distributorem jako drobná stavba
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "příloha č. 1 odst. 1 písm. a) bod 30; příloha č. 2 odst. 1 písm. g)"
planovane_zmeny:
  - popis: "Novela 215/2026 Sb., čl. XLIII body 34 a 36: v § 45 odst. 2 energetického zákona se „zastavěné území“ nahrazuje „zastavitelným územím“; distributor zřizuje přípojku NN v zastavitelném území i mimo ně do 50 m včetně, žadatel mimo zastavitelné území nad 50 m."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 30
  obvykle: 120
  max: 540
  poznamka: 'Samotná realizace u distributora: od týdnů u běžné přípojky po 5–19 měsíců, pokud je nutné
    rozšíření sítě (ČEZ). Závisí na distributorovi a vzdálenosti sítě.'
  zdroj: https://www.cez.cz/cs/clanky/co-vsechno-obnasi-pripojeni-elektriny-do-novostavby-182486
naklady:
  - polozka: Podíl na oprávněných nákladech distributora (hlavní jistič 3×25 A až 3×32 A)
    typ: poplatek
    min: 15750
    max: 24640
    poznamka: Hodnoty ČEZ Distribuce k 8/2025 vč. DPH (3×25 A cca 15 750 Kč, 3×32 A cca 24 640 Kč); vyhl.
      16/2016 Sb. uvádí 800 Kč/A bez DPH. Jiní distributoři a vyšší jističe jsou dražší.
    zdroj: https://www.usetreno.cz/clanky/elektricka-pripojka/
  - polozka: Elektroměrový rozvaděč/pilíř, přívod do domu, zemní práce
    typ: stavba
    min: 15000
    max: 60000
    poznamka: Odhad; závisí na délce přívodu a zemních pracích. U přípojky nad 50 m mimo zastavěné území
      hradí přípojku žadatel (§ 45 energetického zákona), tedy výrazně více.
    zdroj: https://www.usetreno.cz/clanky/elektricka-pripojka/
  - polozka: Výchozí revize elektroinstalace
    typ: sluzba
    min: 3000
    max: 8000
    poznamka: Odhad podle rozsahu instalace; cenu revizního technika si ověřte nabídkou.
    zdroj: https://www.cez.cz/cs/clanky/co-vsechno-obnasi-pripojeni-elektriny-do-novostavby-182486
stav: overeno
---

## Postup a lhůty (vyhl. 16/2016 Sb.)
1. Žádost o připojení podat co nejdřív, ideálně už v přípravě (krok smlouvy-o-pripojeni): realizace u distributora
   může trvat měsíce (ČEZ i EG.D uvádějí u zcela nového odběru 5–19 měsíců). Žádost lze podat listinně
   i elektronicky (§ 4 odst. 4).
   - **ČEZ Distribuce**: online přes Distribuční portál (dip.cezdistribuce.cz); počet fází a hlavní jistič, druh
     odběru, spotřebiče, katastrální mapa se zákresem stavby.
   - **PREdistribuce**: formulář F2 se situací 1:500 nebo 1:1000, podání na zákaznickém centru PRE.
   - **EG.D**: online formulář; situační plánek se zakreslí přímo do mapy ve formuláři. Potřeba: jistič a počet fází,
     druh odběru, plánované spotřebiče a příkon. Návrh smlouvy do 15 pracovních dnů (e-mailem s el. podpisem nebo poštou),
     podpis do 30 dnů, první část poplatku do 15 dnů; smlouva je zároveň daňovým dokladem. Elektrikář připraví rozvaděč
     podle smlouvy a Připojovacích podmínek NN EG.D a vystaví výpis z revizní zprávy, který jde dodavateli nebo EG.D
     online formulářem (ověřeno na egd.cz 19. 12. 2026).
2. Distributor může do 15 dnů vyzvat k doplnění (§ 8 odst. 2) a návrh smlouvy o připojení na NN předloží do
   15 pracovních dnů od úplné žádosti (§ 8 odst. 4). Od předložení návrhu je příkon rezervován (§ 9 odst. 2).
   Návrh je třeba přijmout do 30 dnů, jinak rezervace zaniká (§ 9 odst. 3).
3. Do 15 dnů od uzavření smlouvy zaplatit zálohu 50 % podílu na oprávněných nákladech (§ 12 odst. 6).
   Podíl je paušální částka: měrný podíl × rezervovaný příkon (§ 12 odst. 1). Pro NN je 800 Kč/A u třífázového
   a 320 Kč/A u jednofázového připojení (příloha č. 2), pro 3×25 A tedy 20 000 Kč.
4. Přípojku NN zřizuje na své náklady distributor v zastavěném území a mimo ně do 50 m; mimo zastavěné území nad
   50 m ji zřizuje žadatel (§ 45 odst. 2 energetického zákona). Od 1. 1. 2027 rozhoduje „zastavitelné“ místo „zastavěného“
   území: distributor v zastavitelném území i mimo ně do 50 m včetně, žadatel mimo zastavitelné území nad 50 m
   (§ 45 odst. 2 ve znění čl. XLIII bodů 34 a 36 zák. 215/2026 Sb.). Vlastníkem je ten, kdo ji uhradil (§ 45 odst. 4);
   vlastník může písemně požádat distributora, aby ji za úplatu provozoval (§ 45 odst. 6). Přípojka končí hlavní
   domovní pojistkovou skříní (venkovní vedení) nebo kabelovou skříní (kabel), které jsou její součástí a umisťují
   se na objektu, na hranici nebo v blízkosti hranice nemovitosti (§ 45 odst. 8).
5. Stavebník nechá na svůj náklad postavit elektroměrový rozvaděč a přívod do domu. U RD ho distributoři chtějí
   na veřejně přístupném místě, tj. na hranici pozemku (obvykle pilíř v oplocení), s dvířky otevíratelnými zvenku
   (ČEZ PPNN kap. 3.1; PRE MM 501: těsně u přípojkové skříně, neuzamykatelné místo).
   **EG.D** (Připojovací podmínky NN od 1. 1. 2026): u RD rozvaděč vně objektu na trvale veřejně přístupném,
   neuzamykatelném místě; u nepřístupného pozemku na hranici pozemku v pilíři v oplocení, dvířka otevíratelná zvenku
   trnovým klíčem 6 × 6 mm, zámky nepřípustné; přesné umístění stanoví smlouva o připojení (kap. 6.4). Před rozvaděčem
   volný prostor hloubky aspoň 80 cm (kap. 6.8), střed elektroměru 1 000–1 700 mm a spodní hrana rozvaděče aspoň 600 mm
   nad definitivně upraveným terénem (kap. 6.9). Rozvaděč s označením CE a prohlášením o shodě; kombinovaný pilíř
   s HUP je možný, ale elektro a plyn musí být plynotěsně oddělené (kap. 7.2, 7.4). Hlavní jistič s vypínací
   schopností aspoň 10 kA, charakteristika B, C jen po souhlasu EG.D (kap. 10.1). Způsob umístění a zapojení
   měření je třeba projednat s EG.D před zahájením elektroinstalačních prací; jinak EG.D nemusí měření osadit (kap. 2).
6. Výchozí revize: elektroinstalace i rozvaděč jsou vyhrazené elektrické zařízení a před uvedením do provozu musí
   mít výchozí revizi; zprávu předá dodavatel montáže odběrateli (§ 6 NV 190/2022 Sb.). U ČEZ se revizní zpráva
   spolu se smlouvou o připojení předkládá obchodníkovi; PRE chce formulář F3 od revizního technika (platnost 3 měsíce).
   EG.D u nového odběrného místa chce formulář „Výpis z revizní zprávy / Záznam o provedené dílčí kontrole OM“
   (adresa, hlavní jistič, spotřebiče a zdroje, údaje pro sazbu); dokud není připojeno hlavní domovní vedení, stačí
   záznam o dílčí kontrole. U výrobny (FVE) chce celou zprávu o výchozí revizi podle ČSN 33 1500 (kap. 19.1–19.3).
7. Smlouva s obchodníkem s elektřinou (smlouva o sdružených službách), který zajistí i distribuci; distributor
   pak osadí elektroměr.

Vede-li přípojka NN do 100 m (drobná stavba) přes silnici, místní komunikaci nebo chodník, potřebují výkopové práce
povolení zvláštního užívání; žádá o ně zhotovitel, u přípojky stavěné distributorem tedy jeho dodavatel. Podrobnosti
v kroku [pripojky-vody-a-kanalizace](pripojky-vody-a-kanalizace.md).

Staveništní odběr viz krok zarizeni-staveniste (krátkodobé připojení, § 15 vyhl. 16/2016 Sb.).

## Otevřené otázky
- Pozemek „na zelené louce“ v zastavitelné ploše nemusí být v zastavěném území, což do 31. 12. 2026 mění, kdo platí
  přípojku nad 50 m (§ 45 odst. 2). Od 1. 1. 2027 nové znění § 45 odst. 2 písm. a) pokrývá v zastavitelném území jen
  přípojku do 50 m a písm. c) jen území mimo zastavitelné; kdo zřizuje přípojku nad 50 m v zastavitelném území, text
  výslovně neřeší. Ověřit výklad u distributora.
- Zda se podíl na oprávněných nákladech fakturuje s DPH, žádný z přečtených primárních zdrojů neuvádí.
- Postup EG.D ověřen na egd.cz 19. 12. 2026, požadavky EG.D na umístění rozvaděče z PDF Připojovacích podmínek NN
  (od 1. 1. 2026) přečteny v prohlížeči 21. 12. 2026. ČEZ a PRE ověřeny z jejich dokumentů (18. 12. 2026), zákon
  a vyhláška v e-Sbírce.
