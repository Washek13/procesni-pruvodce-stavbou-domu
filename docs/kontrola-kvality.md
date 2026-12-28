# Kontrola kvality průvodce (red team, 18.–19. 12. 2026)

Nezávislá kontrola všech 36 kroků, které měly stav `overeno`. Každý citovaný paragraf, lhůta,
poplatek a bod novely 215/2026 Sb. se znovu porovnal s primárním textem z e-Sbírky
(`skripty/stahni_predpis.py`), a to ve znění platném 18. 12. 2026 i ve znění od 1. 1. 2027.
Kontrolu dělali čtyři kontroloři, kteří kroky nepsali.

## Výsledek v číslech

| | počet |
|---|---|
| kontrolovaných kroků | 36 |
| bez nálezu | 16 |
| opraveno (chyba nebo chybějící zdroj) | 20 |
| vráceno na `rozpracovano` | 0 |

Žádný krok nebylo nutné vracet: všechny nálezy šly opravit z primárního textu. Drobné nejistoty
jsou zapsané v sekci Nejistoty / Otevřené otázky jednotlivých kroků.

## Co sedělo
- Čísla paragrafů stavebního zákona a lhůty kolaudace (§ 230–238), předběžné informace (§ 174, 30 dnů),
  souhlasů účastníků (§ 212a) a stavebního deníku.
- Poplatky podle sazebníku 634/2004 Sb. (pol. 17 bod 3, pol. 18 bod 5, vklad 2 000 Kč) – v obou zněních.
- Účinnost novely: rozlišení bodů účinných od 1. 12. 2026 (čl. LXXXV písm. a) a od 1. 1. 2027 bylo
  ve většině kroků správně.

## Typické chyby, které se našly
1. **Znění od 2027 vydávané za dnešní** (nejčastější typ): § 162 odst. 4 (odpovědnost projektanta),
   § 224 odst. 3 (nepodstatné odchylky), § 167 (dokumentace skutečného provedení), § 30 odst. 4
   (odvolání proti rozhodnutí inspektora), § 246, ochranné pásmo plynu „zastavitelné území“.
   Opačně § 193 odst. 4 (DTM) platí už od 1. 12. 2026, krok uváděl 2027.
2. **Špatná čísla bodů novely nebo jejich obsah**: body 498–503 místo 500–503; body 495–499 připsány
   změně § 230 odst. 3, kterou nemění; čl. XIII popsán zavádějícím způsobem.
3. **Chybný odkaz na předpis**: souřadnice S-JTSK připsány příloze č. 1 vyhl. 131/2024 (jsou v příl. 2 a 4);
   povinnosti z § 15 zákona o odpadech vztaženy i na nepodnikajícího stavebníka; ochrana podle
   zákona 39/2020 Sb. vztažena na kupujícího místo zájemce.
4. **Věcné chyby**: vsak srážkové vody nepotřebuje povolení k nakládání s vodami (§ 8 odst. 3 písm. i), j)
   vodního zákona); RD lze stavět i v zastavitelném území obce bez ÚP, ne jen v zastavitelné ploše;
   krajský úřad projekt geologických prací neschvaluje, jen se k němu vyjadřuje.
5. **Tvrzení bez zdroje**: doplněny zdroje (např. zrušení poplatku za dělení – čl. LVII bod 1; situační
   výkres u souhlasů – čl. I bod 471; poplatek za předběžnou informaci – pol. 17 bod 3).
6. **Rozpory mezi kroky**: les 50 m vs. 30 m (platí 30 m už dnes, § 14 odst. 2 zákona 289/1995 Sb.);
   „úředně oprávněný“ vs. „autorizovaný“ zeměměřický inženýr (správně autorizovaný, § 12 a § 16e
   zákona 200/1994 Sb.); geometrický plán pro dělení se v návaznostech pároval s plánem pro budovu.
7. **Lhůty kolaudace po novele**: doplněn § 200a – kolaudace má vlastní 15denní lhůty, které mají přednost
   před 30 dny § 196; předčasné užívání vlastní lhůtu nemá, od 2027 platí 30 dnů.

## Odkazy a skripty
- Nový skript `skripty/kontrola_odkazu.py` (zařazen do `skripty/kontrola.sh`, tedy i do kontroly na GitHubu):
  u e-Sbírky ověřuje přes API, že předpis s daným číslem existuje, ostatní URL stahuje.
  Výsledek první kontroly: 112 odkazů, 0 nefunkčních, 2 servery automatické klienty blokují
  (hzscr.gov.cz, sfzp.gov.cz – certifikát), v prohlížeči fungují.
- Při psaní skriptu se našla chyba ve všech generátorech: hlavička kroku se dělila podle prvního „---“,
  takže URL obsahující „---“ (krok voda-a-odpadni-vody) uřízla zbytek hlavičky. Opraveno ve všech skriptech.

## Neopravené rozpory v krocích mimo kontrolovanou sadu
- `zmena-povoleni` popisuje § 224 odst. 3 ve znění od 2027 bez data.
- `kolaudace-autorizovanym-inspektorem` cituje § 30 odst. 4 bez upozornění, že platí až od 1. 1. 2027.
- `pripojky-vody-a-kanalizace` počítá s povolením zvláštního užívání silnice pro výkop přípojky; u přípojky
  povolené spolu s domem to podle § 25 odst. 6 písm. c) bodu 3 zákona 13/1997 Sb. možná není nutné.

## Druhé kolo: namátková kontrola 26. 12. 2026
Pět kroků, které se od prvního kola skoro neměnily, znovu porovnáno s e-Sbírkou (znění k 26. 12. 2026 i k 1. 1. 2027).
Všechny odkazy fungují. Všech pět zůstává `overeno`.

| krok | nález a oprava |
|---|---|
| `souhlasy-ucastniku-rizeni` | Mezi účastníky chyběli držitelé věcných práv (§ 182 odst. 1 písm. c), d)). Ověření podpisu stojí 50 Kč, ne 30 Kč (položka 5 písm. a) sazebníku). Doplněna forma souhlasu vlastníka (§ 187 odst. 3, 4), vyloučení odvolání (§ 311 odst. 4, 5) a podnět k přezkumu osvědčení (§ 212a odst. 3–5). Nová otevřená otázka: souhlas u spoluvlastněného sousedního pozemku. |
| `predbezna-informace` | Lhůty, poplatek i body novely 387–395 sedí. Doplněno omezení u řízení s velkým počtem účastníků, neformální konzultace a to, že informace o výjimkách a vázanost platí až od 2027. |
| `architektonicka-studie` | Znění od 2027 vydávané za dnešní: odchylné požadavky dnes může stanovit jen ÚP s prvky regulačního plánu (§ 138 odst. 2). § 12 vyhl. 146/2024 upravuje vedení sítí pod terénem, ne napojení domu (to je § 143 odst. 2 SZ). Doplněny změny § 137, § 138 a § 157. |
| `dokonceni-stavby` | Bez věcné chyby. Chyběly plánované změny (§ 224 odst. 3, dokumentace pro provádění u RD) a dnešní vymezení odchylek. |
| `dokumentace-skutecneho-provedeni` | Pasport stavební úřad nařídí, neudělá-li ho vlastník sám (§ 245 odst. 3), ne „může nařídit“. Jinak sedí. |

## Třetí kolo: nové kroky o studni, žumpě, ČOV a vsakování (28. a 29. 12. 2026)
Devět kroků, které vznikly 22.–25. 12. 2026, porovnáno s e-Sbírkou (znění k 28. 12. 2026 i k 1. 1. 2027) dvěma kontrolory,
kteří je nepsali. `povoleni-domovni-cov` zůstává `rozpracovano` (čeká na nevydaná nařízení vlády), ostatní `overeno`.

| krok | nález a oprava |
|---|---|
| `povoleni-studny` | Pokuta 70 Kč/m³ (§ 116 odst. 4 VZ) i poplatek 5 000 Kč sedí, poplatek jen je-li i dům jednoduchou stavbou. Odstavce § 115 VZ měly číslování od 2027 bez data. Měření odběru se řídí povoleným množstvím, ne spotřebou (§ 10 odst. 1 písm. a)). Doplněno prodloužení (§ 12 odst. 4) a povolení průzkumného vrtu v záplavovém území (§ 14 odst. 1 písm. c)). |
| `provedeni-studny` | Zákaz svépomoci od 2027 (§ 159 odst. 2 písm. b) SZ) i vrt nad 30 m (§ 3 písm. f) z. 61/1988) sedí. Doplněno, že zákaz platí i pro dříve povolené studny (čl. II bod 31). Opraven rok ceníku a datum změny ČSN 75 5115. |
| `rozbor-vody-ze-studny` | Amonné ionty, dusitany a mangan jsou v kráceném rozboru jen při určité úpravě vody (příl. 5 vyhl. 252/2004). Limit radonu vyhláška nestanoví. Požadavek banky neměl zdroj, je v otevřených otázkách. |
| `uzivani-studny` | Bez věcné chyby. Doplněno včasné prodloužení povolení (§ 12 odst. 4 VZ). |
| `volba-zumpa-nebo-cov` | Technická revize a zahrnutí vypouštění do povolení záměru platí až od 1. 1. 2027, datum chybělo. Doplněn zdroj ke svépomoci. |
| `povoleni-domovni-cov` | Lhůta je dnes v § 115 odst. 10 VZ, od 2027 v odst. 9. Doplněna četnost vzorků a klasifikace CE pro povrchové vody (NV 401/2015) a dokončení běžících řízení (čl. XLVIII bod 1). Nová otevřená otázka: ČOV povolená před 1. 1. 2027 bez povolení k vypouštění. |
| `provedeni-domovni-cov` | Horní cena neodpovídala ceníku (230 000 → 195 000 Kč). Rozestavěná čistírna a svépomoc: čl. II bod 31. |
| `provoz-domovni-cov` | Revize, osvobození od měření a pokuta za neprovedenou revizi platí až od 1. 1. 2027. Doplněn úřad pro oznámení dokončení a pokuta za neudržování (§ 119 VZ). |
| `provedeni-zumpy` | Horní cena neodpovídala ceníku (160 000 → 130 000 Kč bez DPH). |

Vsakování doplněno 29. 12. 2026 (e-Sbírka ve znění k 29. 12. 2026 i k 1. 1. 2027, TNV 75 9011, pomůcka MMR 2019, ceníky). Všechny tři
kroky zůstávají `overeno`, citované paragrafy a účinnost od 1. 12. 2026 (čl. XLVII body 3 a 4, čl. LXXXV písm. a)) sedí.

| krok | nález a oprava |
|---|---|
| `pruzkum-vsakovani` | Paragrafy sedí. „Co nejdál od hranice pozemku“ nemělo zdroj, odstraněno. Doplněny další problematické podmínky podle MMR (blízkost sklepa, svah) a DPH u ceníků. |
| `navrh-vsakovani` | 72 hodin je jen v pomůcce MMR, ne v TNV. Příjezd k rodinnému domu nepotřebuje humus ani filtr jako parkoviště (MMR, tab. 1). „Firmy“ byla jedna firma. Doplněno, že podzemní vsak má být výjimka (TNV čl. 5.1.3.4), a zelená infrastruktura od 2027 (§ 140 odst. 3 písm. d) SZ). |
| `provedeni-vsakovani` | Zkouška vsaku byla až po zásypu, patří před něj; doplněna tolerance 10 % (TNV, příloha I). Čištění i po každém velkém dešti a provozní řád (MMR 7.2.5 a 7.2.6). Zákaz svépomoci neplatí „jen“ pro vodní díla. Ceny pocházejí od jedné firmy. |

# Podrobné zprávy kontrolorů

## Fáze pozemek

### vyhledani-pozemku – opraveno
- Sedělo: § 12 písm. h)–k) a § 122 SZ ve znění od 1. 1. 2027 (body 21–23 novely), čl. II bod 24 zákona 215/2026 Sb. (čtení pojmů v ÚP); OZ § 2135, § 2137 (lhůta 10 let u nemovitosti), § 2140.
- Chyby a opravy: tvrzení „RD lze postavit jen v zastavitelné ploše“ bylo příliš úzké. V obci bez ÚP lze stavby pro bydlení povolovat ve vymezeném zastavitelném území (§ 139 odst. 2, § 12 písm. h) ve znění od 2027). Opraveno na „jen v zastavitelném území (zastavitelná plocha ÚP, v obci bez ÚP vymezené zastavitelné území)“.
- Nejistoty: žádné.
- Rozpory s jinými kroky: žádné.

### overeni-uzemniho-planu – bez nálezu
- Sedělo: § 174 odst. 1–7 (2027) a § 174 odst. 1–3 (2026), body 387–395 novely; lhůta 30 dnů; § 12 písm. h), i), j), k), n), p); § 105, § 108; § 116–121, § 122; § 123 odst. 3 (nejvýše 4 roky); § 139 odst. 2; čl. II body 9, 10, 12, 24, 56 (čl. II účinný už od 1. 12. 2026 podle čl. LXXXV písm. a)); položka 17 bod 3 sazebníku 1 000 Kč (oba dny shodně).
- Chyby a opravy: žádné.
- Nejistoty: zůstávají existující otevřené otázky (poplatek za předběžnou informaci pořizovatele a obce; kdo v roce 2027 odpovídá za ÚP pořízený ORP).
- Rozpory s jinými kroky: predbezna-informace (stav rozpracovano) uvádí 1 000 Kč jen podle sekundárních zdrojů a lhůtu „ověřit po novele“. Tady je obojí ověřeno (položka 17 bod 3; § 174), takže v rozporu nejsou, jen tamten krok zaostává.

### overeni-katastru – opraveno
- Sedělo: KZ § 9 odst. 1 a 2, § 10, § 22, § 23, § 24, § 49, § 52 odst. 1; položka 119 sazebníku; vyhláška 357/2013 § 23 odst. 2 písm. a)–e); OZ § 1917, § 1920 odst. 1, § 1921 odst. 1 (doslovně).
- Chyby a opravy: výčet částí LV byl neúplný. § 23 odst. 2 vyhlášky dělí LV na části A, B, B1, C, D, E a F, takže jsem doplnil E (nabývací listiny) a F (údaje pro daňové účely). Do otevřených otázek jsem doplnil zákonnou lhůtu 30 dnů pro zápis poznámky (§ 33 písm. c) KZ).
- Nejistoty: lhůta 6 měsíců podle § 1921 odst. 1 OZ je obecné pravidlo. U kupní smlouvy platí zvláštní úprava, § 2112 (u skryté vady nejvýše 2 roky) a u stavby § 2129 odst. 2. Která lhůta platí pro právní vadu koupeného pozemku, z textu jednoznačně neplyne. Zapsal jsem to jako drobnou nejistotu, stav jsem nechal.
- Rozpory s jinými kroky: žádné.

### overeni-siti-a-pristupu – bez nálezu
- Sedělo: § 140 odst. 2 a 3 SZ (oba dny; body 324–326 novely, věcné právo a písm. d)); vyhl. 146/2024 § 9 odst. 1 (8 m / 6,5 m u nově vymezovaného prostranství) a § 12; čl. II body 31 a 53, čl. LXXXIV bod 10 (účinnost 1. 1. 2027); § 333 odst. 1 SZ 2027 (nařízení vlády k § 152 odst. 1); zákon 13/1997 § 10 odst. 4 a 5 (30 dnů, fikce souhlasu; novela § 10 nemění); zákon 274/2001 § 3 a § 8 odst. 5; zákon 458/2000 § 25 odst. 10 písm. a).
- Chyby a opravy: žádné.
- Nejistoty: „ve znění vyhlášky 97/2026 Sb.“ jsem v primárním textu neověřil. Otevřené otázky (nařízení vlády, šířka služebnosti 3,5 m) jsou v kroku správně označené.
- Rozpory s jinými kroky: žádné.

### deleni-sceleni-pozemku – opraveno
- Sedělo: § 4 odst. 1 (2027, bod 9 novely), § 139 a § 140 (2027), § 216–217 (2026, obsah odstavců sedí), § 197 odst. 1 písm. b) (bod 452), zrušení oddílu bodem 476, § 330 odst. 8, čl. II bod 46; položka 17 bod 1 písm. b) zrušena čl. LVII bodem 1 zákona 215/2026 Sb.; zákon 139/2002 § 12 odst. 3 (ve znění 2027 dělení výslovně zmiňuje, dnešní znění ne); KZ § 15 odst. 1 písm. d); vyhl. 357/2013 § 36 a § 85.
- Chyby a opravy: u zrušení poplatku chyběl zdroj, doplnil jsem čl. LVII bod 1 zákona 215/2026 Sb. Doplnil jsem také § 7 odst. 3 KZ: geometrický plán je součástí listiny, když se právo týká části pozemku.
- Nejistoty (drobná, stav nechán): zda se rozdělení pozemku bez změny vlastníka zapisuje vkladem s poplatkem 2 000 Kč, z § 11 KZ přímo neplyne.
- Rozpory s jinými kroky: žádné (kupni-smlouva i zamereni-a-geometricky-plan jsou v souladu).

### rezervacni-smlouva – opraveno
- Sedělo: OZ § 1746 odst. 2, § 1785, § 1786, § 1787, § 1788 odst. 1 a 2, § 560, § 561 odst. 2, § 2128 odst. 1; zákon 39/2020 § 4 odst. 1 a 2, § 14, § 19 odst. 3 (texty).
- Chyby a opravy:
  - § 14 a § 19 odst. 3 zákona 39/2020 Sb. chrání „zájemce“, tedy stranu smlouvy o realitním zprostředkování (§ 2 písm. c), typicky prodávajícího. Krok je vztahoval obecně na kupujícího. Opraveno a doplněno, že na rezervační smlouvu s kanceláří prodávajícího se tato ustanovení přímo nevztahují.
  - § 1807 OZ je vyvratitelná domněnka („má se za to“), ne „považuje se“. Opraveno.
  - Následky nesplnění u závdavku byly zjednodušené: podle § 1808 odst. 2 může strana žádat dvojnásobek, nebo splnění dluhu či náhradu škody; dvojnásobek automaticky platí jen při odstupném podle § 1809. Upřesněno.
  - Úschova podle § 4 odst. 2 je na písemnou žádost zájemce. Upřesněno.
- Nejistoty: otázka formy smlouvy o smlouvě budoucí zůstává otevřená, jak byla.
- Rozpory s jinými kroky: na krok nenavazuje žádný jiný (kupni-smlouva ho nemá v zavisi_na). Jako volitelný krok to nevadí, je to jen poznámka.

### koupe-pozemku – bez nálezu
- Sedělo: KZ § 9 odst. 1, § 10, § 14 odst. 1, § 15 odst. 1 a 2, § 16 odst. 1, § 17, § 18 odst. 1–5 (20 dnů od odeslání informace, žaloba do 30 dnů), § 33 písm. a); OZ § 1105; položka 120 písm. a) 2 000 Kč (oba dny shodně); zákon 338/1992 § 3 odst. 1, § 12c, § 13a odst. 1 a 11; zákon 386/2020 čl. I bod 1, čl. II bod 2, čl. IX.
- Chyby a opravy: žádné.
- Nejistoty: stávající otevřené otázky (lhůta rozhodnutí o vkladu, způsob placení poplatku) jsou v kroku správně označené.
- Rozpory s jinými kroky: žádné (kupni-smlouva uvádí shodně 20 dnů, 2 000 Kč, § 12, § 18).

**Souhrn:** bez nálezu 3 (overeni-uzemniho-planu, overeni-siti-a-pristupu, koupe-pozemku), opraveno 4 (vyhledani-pozemku, overeni-katastru, deleni-sceleni-pozemku, rezervacni-smlouva), vráceno na rozpracovano 0. Commity: 7ed1758 (kontrola), 2680b0c (přegenerování výstupů skriptem pushni.sh).

## Fáze příprava

### zamer-a-zadani – bez nálezu
- Sedělo: § 73 odst. 2, § 67 odst. 2, § 68 odst. 1 a 3, § 85, § 86 odst. 1, 3, 4, § 138 odst. 2, § 143 odst. 1 (obě znění); § 174 dnes (30 dnů, odst. 1–3) i od 1. 1. 2027 (odst. 1 konzultace, odst. 2 písm. a) a e), odst. 4, 5, 7); body novely 386–395 (386 = nadpis dílu) a 638 (§ 334b odst. 5, 2026 → 2030), dnešní § 334b odst. 8; § 13 písm. c), příloha č. 2 odst. 1 písm. a); § 160 odst. 2 písm. a) ve znění 2027; § 159 odst. 2; čl. II body 24 a 53; zrušení vyhl. 146/2024 čl. LXXXIV bod 10; vyhl. 146/2024 § 7, 10, 11 (znění od 1. 7. 2026).
- Chyby a opravy: žádné.
- Nejistoty: drobné. „Les do 50 m“ nemá zdroj (praktický limit). Čl. II je formálně účinný od 1. 12. 2026 (čl. LXXXV písm. a)), jeho body ale navazují na „den nabytí účinnosti“; uvedená účinnost 2027-01-01 věcně sedí.
- Rozpory s jinými kroky: nezjištěny.

### vyber-projektanta – opraveno
- Sedělo: § 14 písm. b), c), § 155 písm. a), § 156 odst. 1, 2 (obě znění; bod 351: 3 → 5 let a „pro pozemní stavby“), § 157 odst. 1, § 162 odst. 3 a 6, § 193 odst. 1 písm. c) od 2027 (bod 442, účinnost 1. 1. 2027); zák. 360/1992 § 16, § 17 písm. c), f), m), § 18 odst. 1 písm. a), b), c), l), odst. 2, § 19 písm. a), h); OZ § 2586, 2587, 2629 odst. 1 (5 let), 2630 odst. 1 písm. b), 2631–2634.
- Chyby a opravy: tvrzení „projektant odpovídá za soulad dokumentace s právními předpisy (§ 162 odst. 4)“ platí až od 1. 1. 2027 (věta vložená bodem 370). Dnešní § 162 odst. 4 obsahuje jen větu o odchylkách. Opraveno na § 162 odst. 2 písm. b) dnes a § 162 odst. 4 větu první od 1. 1. 2027. Do zdrojů doplněny body 355 a 370.
- Nejistoty: beze změny (obor autorizovaného technika, honoráře).
- Rozpory s jinými kroky: nezjištěny.

### zamereni-pozemku – opraveno
- Sedělo: zák. 200/1994 § 3 odst. 1 písm. b), odst. 3, 4, § 4 odst. 1 písm. c), k), § 12 odst. 1, 2, § 16 odst. 1, 2 (text ověřovací doložky), § 16e, § 16f odst. 1 písm. a), c); vyhl. 31/1995 § 13 odst. 1 písm. a), g), § 13a odst. 1 (měřítka 1:200/1:500/1:1000); NV 159/2023 § 2 odst. 1 písm. b) bod 1, písm. c) bod 2; § 155 písm. c), § 158 odst. 4; vyhl. 131/2024 příloha č. 1 C.3 písm. a), e), f); čl. XXI a XXII novely (§ 4b odst. 8).
- Chyby a opravy: (1) „polohu stavby uvádíte souřadnicemi X, Y v S-JTSK (vyhl. 131/2024, příloha č. 1, A.1.1)“: příloha č. 1 (obecná DPP) souřadnice v A.1.1 nemá. Mají je příloha č. 2 (vodní díla) a č. 4 (soubor staveb). Opraveno text i zdroj (příloha č. 4, A.1.1 písm. b)). (2) Čl. XXII: „stavby dokončené po 1. 1. 2027“ opraveno na „počínaje 1. 1. 2027“.
- Nejistoty: beze změny.
- Rozpory s jinými kroky: nezjištěny.

### geologicky-a-radonovy-pruzkum – opraveno
- Sedělo: atomový zákon § 98 odst. 1–4, § 9 odst. 2 písm. h) bod 5, § 193 odst. 1 a 4 (500 000 Kč). Věcně je stejný v obou zněních, mění se jen názvy ministerstev. Vyhl. 422/2016: § 96 odst. 1–6 (prahy 10/30, 20/70, 30/100 kBq/m3), § 97 odst. 1–3 (300 a 3 000 Bq/m3), příloha č. 19 bod 5.1.2. Vyhl. 146/2024: § 17 odst. 1, § 18 (0,15 m / 0,5 m), § 22 odst. 2. Vyhl. 131/2024 příloha č. 1 B.1 písm. d), B.3.9. Zák. 62/1988: § 2 odst. 1 písm. d), odst. 3, § 3 odst. 1, 3, 5, § 7 odst. 1 (30 dnů), § 9a odst. 3 (15 dní).
- Chyby a opravy: (1) „schvalování projektu krajským úřadem“ u vrtů nad 30 m / 100 m: podle § 6 odst. 3 jde o zaslání projektu krajskému úřadu k vyjádření nejméně 30 dní předem. Opraveno. (2) „výsledky se odevzdávají ČGS (§ 12)“: povinnost „zadavatele“ v § 12 odst. 1 se týká zadavatele z průzkumného území (§ 4a). Pro organizaci platí § 12 odst. 4. Upřesněno. (3) V plánované změně čl. XIII se popis tvářil, že pravidlo „povolení záměru jen na základě vyjádření krajského úřadu“ je nové. To ale platí už dnes (§ 13 odst. 3 věta druhá). Novela mění jen větu třetí (vojenské újezdy) a ruší § 22a odst. 5. Opraveno, doplněny zdroje.
- Nejistoty: beze změny.
- Rozpory s jinými kroky: nezjištěny.

### architektonicka-studie – bez nálezu
- Sedělo: § 157 (studie není projektovou dokumentací), § 67, § 68 odst. 3, § 73 odst. 2, § 85, § 86 odst. 1, 3, 4, § 137 odst. 2–4, § 138 odst. 2, § 143, § 156 odst. 3 (bod 352), § 174 od 2027 (odst. 1, 2 písm. e), 4, 5, 7), čl. II body 31 a 53; vyhl. 146/2024 § 7, 10, 11 (2 m), 12.
- Chyby a opravy: žádné.
- Nejistoty: beze změny.
- Rozpory s jinými kroky: nezjištěny.

### vyjadreni-spravcu-siti – opraveno
- Sedělo: § 168 písm. b); § 180 odst. 1, 3 (dnes „vždy“, od 2027 „v rozsahu nezbytném“, bod 406); § 181 odst. 1 (30/60 dnů → 30 + 15 dnů, bod 407) a odst. 5 (fikce souhlasu, bod 409); čl. II bod 40; § 184 odst. 2 písm. f) (bod 413); § 302 odst. 5; EZ § 46 odst. 3, 5, 8; zák. 274/2001 § 23 odst. 3, 4; čl. II body 9, 10, 42, 47, 53.
- Chyby a opravy: (1) Krok doporučoval podání přes Portál stavebníka (§ 180 odst. 2) a doručení podle § 181 odst. 2 a 3. Tato ustanovení se ale v přechodném období nepoužijí (§ 334b odst. 2; dnes do 31. 12. 2027, od 1. 1. 2027 do 31. 12. 2030). Opraveno, doplněn zdroj § 334b. (2) § 193 odst. 4 (DTM, neexistence nezapsaných sítí) je v dnešním znění: bod 446 je podle čl. LXXXV písm. a) účinný od 1. 12. 2026. Zdroj i plánovaná změna tvrdily „od 1. 1. 2027“, opraveno (ucinnost 2026-12-01). (3) OP plynu (§ 68 odst. 2 písm. a) EZ): dnes „v zastavěném území obce“, „zastavitelné“ až od 1. 1. 2027 (čl. XLIII bod 39 novely). Opraveno.
- Nejistoty: doplněno (drobné). Od kdy běží tříletá lhůta čl. II bod 47, když je čl. II účinný od 1. 12. 2026 (1. 12. 2026, nebo 1. 1. 2027).
- Rozpory s jinými kroky: povolovaci-rizeni uvádí bod 446 správně jako účinný od 1. 12. 2026, ten tedy nyní sedí.

### smlouvy-o-pripojeni – bez nálezu
- Sedělo: EZ § 25 odst. 10 písm. a), § 28 odst. 1 písm. a), odst. 2 písm. g), § 62 odst. 1 písm. a), odst. 2 písm. a). Vyhl. 16/2016 (stejné znění 18. 12. 2026 i 1. 1. 2027): § 3 odst. 1, § 4 odst. 1 písm. a), § 6 odst. 5, § 8 odst. 2, 4, § 9 odst. 2, 3 (30/60 dnů), § 10 odst. 1 (48 měsíců), § 12 odst. 1, 4, 6 (záloha 50 %, 15 dnů), 8 (NN 0 %), § 13 odst. 1, příloha č. 2 (800 Kč/A, 320 Kč/A). Vyhl. 62/2011: § 4 odst. 7, § 5 odst. 3 (30/60 dnů, 12 měsíců), odst. 7, § 7 odst. 2, 4. Zák. 274/2001 § 3 odst. 1, 2, 6, 8, § 8 odst. 5, 6, 16, 17, § 36 odst. 1. § 184 odst. 2 písm. f). Čl. LXXXIV bod 3 a čl. LXXXV písm. b) (1. 1. 2028).
- Chyby a opravy: žádné.
- Nejistoty: beze změny.
- Rozpory s jinými kroky: nezjištěny.

### provadeci-dokumentace – bez nálezu (doplněna drobná nejistota)
- Sedělo: § 157 odst. 1 písm. d), § 158 odst. 2, § 160 odst. 2 písm. a), b), e) (obě znění; body 354–356, 365–367, účinnost 1. 1. 2027), § 161 odst. 2, 3, § 271 odst. 1, § 276 odst. 2, § 284 odst. 4; vyhl. 131/2024 § 7 odst. 2, příloha č. 9 (D.1–D.4, výkaz výměr); zák. 406/2000 § 7 odst. 1; čl. LXXXIV bod 9.
- Chyby a opravy: žádné.
- Nejistoty: doplněno (drobné). § 7 odst. 1 zák. 406/2000 dál žádá PENB „zpracovaný podle DPS“ na vyžádání stavebního úřadu, i když DPS u RD od 2027 není povinná.
- Rozpory s jinými kroky: nezjištěny.

### rozpocet-stavby – bez nálezu
- Sedělo: zák. 235/2004 § 47 odst. 1 (21 % / 12 %), § 48a odst. 1 písm. b) (RD do 350 m2), odst. 6, § 49 odst. 1; znění 18. 12. 2026 a 1. 1. 2027 jsou totožná. Dále vyhl. 131/2024 § 7 odst. 2, příloha č. 9; § 160 odst. 2 písm. a) ve znění 2027; čl. II bod 53.
- Chyby a opravy: žádné. Ceny a rezerva jsou správně označené jako mimoprávní odhad.
- Nejistoty: beze změny.
- Rozpory s jinými kroky: nezjištěny (smlouva-o-dilo uvádí DPH shodně).

### vyber-zhotovitele – bez nálezu
- Sedělo: § 14 písm. d)–g), § 155 písm. b), § 159 odst. 1, 2 (obě znění; body 360–364), § 160 odst. 2 písm. a), c), § 161 odst. 2, § 163–165, § 165 odst. 1 (3 → 5 let, bod 372); zák. 360/1992 § 18 odst. 1 písm. i), § 19 písm. e); zák. 455/1991 příloha č. 2 (Provádění staveb).
- Chyby a opravy: žádné.
- Nejistoty: beze změny.
- Rozpory s jinými kroky: nezjištěny.

---
Souhrn: bez nálezu 6 (zamer-a-zadani, architektonicka-studie, smlouvy-o-pripojeni, provadeci-dokumentace, rozpocet-stavby, vyber-zhotovitele), opraveno 4 (vyber-projektanta, zamereni-pozemku, geologicky-a-radonovy-pruzkum, vyjadreni-spravcu-siti), vráceno na rozpracovano 0.
Commity: 6d89daf, 879c126, ff2fdb9, 0bf7012 (+ automatické přegenerování výstupů skriptem pushni.sh).

## Povolení a realizace

### predbezna-informace – opraveno
- Sedělo: § 174 odst. 1–3 (dnes): lhůta 30 dnů pro stavební úřad i dotčený orgán, obsah předběžné informace, náležitosti žádosti; zařazení do hlavy II části šesté (Úkony před zahájením řízení); plánovaná změna 2028 (čl. II body 9 a 10 novely 215/2026: obecní a krajské SÚ zanikají 31. 12. 2027, územní pracoviště ÚRÚ krajů v ORP, § 17b odst. 3).
- Chyby a opravy: poplatek byl uveden jako 0–1 000 Kč se sekundárním zdrojem a poznámkou „ověřit“ → podle sazebníku 634/2004 Sb. položka 17 bod 3 „Vydání předběžné informace“ 1 000 Kč (stejně v obou zněních); min/max 1 000, zdroj změněn na zákon, přidán do zdrojů. Zakonna_lhuta „ověřit po novele“ → potvrzeno 30 dnů, od 1. 1. 2027 § 174 odst. 2 a 3. Doplněna plánovaná změna od 1. 1. 2027 (čl. I body 387–395): přečíslování odstavců, nové okruhy (soulad s ÚPD, účastníci, § 137/138, § 224), předběžná informace obce/kraje (odst. 4) a pořizovatele (odst. 5), vázanost podle odst. 7.
- Nejistoty: zda se položka 17 bod 3 vybírá i za předběžnou informaci dotčeného orgánu, obce či pořizovatele (text položky je obecný; stejná nejistota je zapsaná v kroku overeni-uzemniho-planu).
- Rozpory s jinými kroky: žádné.

### souhlasy-ucastniku-rizeni – opraveno
- Sedělo: § 182 odst. 1 (účastníci), § 184 odst. 2 písm. d), § 212 odst. 1 (podmínky zrychleného řízení: ÚP, ne EIA, § 193, souhlasy všech), § 212 odst. 2; od 2027 § 190 odst. 6 (souhlas nelze vzít zpět) a § 212a (povolení uplynutím lhůty).
- Chyby a opravy: tvrzení „od 1. 12. 2026 se nevyžaduje vyznačení souhlasu na situačním výkresu“ bez zdroje → doplněno: čl. I bod 471 novely 215/2026, účinný od 1. 12. 2026 podle čl. LXXXV písm. a) (ověřeno, znění 2026-12-18 už vyznačení nevyžaduje). V plánované změně upřesněno, že lhůta 30 dnů je lhůta podle § 196 a osvědčení se vydává do 15 dnů (§ 212a odst. 1 a 2).
- Nejistoty: žádné podstatné.
- Rozpory s jinými kroky: žádné (povoleni-zameru uvádí § 212a shodně).

### oznameni-zahajeni-stavby – opraveno (drobně)
- Sedělo: § 160 odst. 2 písm. a)–f) v obou zněních (vč. nového písm. a) a b) od 2027), § 197 odst. 3 (štítek; nové znění 2027), § 198 odst. 1 a 4 (2 roky / max 7 let / 10 let, prodloužení o 2 roky), § 17 vyhl. 149/2024 Sb. (náležitosti štítku), § 22 odst. 2 zák. 20/1987 Sb., § 15 odst. 1 zák. 309/2006 Sb. (30 prac. dnů a >20 osob, 500 člověkodnů, 8 dnů, stejnopis, údaje mohou být součástí štítku), čl. LXXXIV bod 11 a čl. II bod 53 novely.
- Chyby a opravy: v kroku 3 chyběla alternativa „nebo osoby, která bude vykonávat stavební dozor“ z § 160 odst. 2 písm. c) → doplněno.
- Nejistoty: žádné nové.
- Rozpory s jinými kroky: žádné.

### stavbyvedouci-a-dozor – bez nálezu
- Sedělo: § 155 písm. b), § 159 odst. 1 a 2 (dnes i 2027; povinný stavbyvedoucí u staveb pro bydlení, vypuštění památek, nové výjimky OZE a vodní díla), § 161 odst. 2 a 3, § 163 odst. 1 písm. c), § 164, § 165 (3 → 5 let praxe od 2027), § 166 odst. 2; zák. 360/1992 § 17 písm. k), § 18 odst. 1 písm. i), § 19 písm. e); příloha č. 2 odst. 1 písm. a) SZ; zák. 309/2006 § 14 odst. 1, 2, 9 a § 15 odst. 1 a 2; NV 591/2006 příloha č. 5 body 1, 7, 11.
- Chyby a opravy: žádné.
- Nejistoty: ponechána existující otevřená otázka k plánu BOZP bez koordinátora.
- Rozpory s jinými kroky: žádné.

### stavebni-denik – opraveno (drobně)
- Sedělo: § 166 odst. 1–5, § 163 odst. 2 písm. d), § 167 písm. c) (od 2027 § 167 odst. 1 písm. c), 10 let), § 10 a příloha č. 12 vyhl. 131/2024 Sb. (části A, B.1, B.2, C), čl. LXXXIV bod 9 a čl. II bod 53 novely.
- Chyby a opravy: lhůta zápisu „nejpozději následující pracovní den“ / „nejdéle po týdnu“ → podle přílohy č. 12 části C bodu 2 „nejpozději následující den, ve kterém se na stavbě pracuje“ a „nejdéle za období jednoho pracovního týdne“.
- Nejistoty: žádné nové.
- Rozpory s jinými kroky: žádné.

### zarizeni-staveniste – opraveno
- Sedělo: § 9 a § 164 odst. 1 písm. c) a f) SZ, příloha č. 2 odst. 1 písm. m) (obě znění), příloha č. 12 vyhl. 131/2024 část B bod 2 písm. a) a v), část C bod 1; § 15 vyhl. 16/2016 Sb. (krátkodobé připojení, odst. 4 bez podílu na oprávněných nákladech); § 25 odst. 1 a 2 zák. 13/1997 Sb.; § 15 odst. 2 písm. b) a c) zák. 541/2020 Sb. (i nepodnikající FO, výjimka pro množství podle § 59).
- Chyby a opravy: (1) § 15 odst. 2 písm. f) zák. 541/2020 Sb. byl podán jako povinnost i nepodnikajícího stavebníka, ale podle § 15 odst. 1 se na nepodnikající FO vztahují jen povinnosti, kde je to výslovně uvedeno (u písm. f) není) → upřesněno v textu i v názvu zdroje. (2) Doplněno, že podle § 25 odst. 6 písm. c) bodů 2 a 3 zák. 13/1997 Sb. je zvláštním užíváním umístění zařízení staveniště/skládky, ale stavební práce jen tehdy, nepodléhají-li povolení záměru (platí i od 2027).
- Nejistoty: dopsáno do Otevřených otázek – zda výkop přípojky povolené spolu s RD v silnici vyžaduje povolení zvláštního užívání (výstup kroku i vstup pripojky-vody-a-kanalizace to předpokládají). Ceník ČEZ (kap. 3.8 PPNN) a doporučení EG.D stojí jen na webech distributorů (neprimární).
- Rozpory s jinými kroky: pripojky-vody-a-kanalizace (vstup „povolení zvláštního užívání komunikace pro výkop v silnici“) – možná nadbytečné podle § 25 odst. 6 písm. c) bodu 3, neopraveno.

### vytyceni-stavby – bez nálezu
- Sedělo: § 163 odst. 1 písm. b) (obě znění, změna „pro povolení záměru“ → „pro povolení stavby“), § 155 písm. c), § 12 odst. 2 zák. 200/1994 Sb., § 13 odst. 1 písm. f), g), h) a odst. 3 vyhl. 31/1995 Sb., příloha č. 12 vyhl. 131/2024 část B bod 2 písm. h).
- Chyby a opravy: žádné.
- Nejistoty: žádné.
- Rozpory s jinými kroky: žádné.

### kontrolni-prohlidky-stavby – opraveno (drobně)
- Sedělo: § 160 odst. 2 písm. f), § 227 odst. 1–5, § 292 odst. 3 a 4 (obě znění beze změny), § 19 odst. 1 a 2 vyhl. 149/2024 Sb., čl. LXXXIV bod 11 a čl. II bod 53 novely.
- Chyby a opravy: popis – povinnost účastnit se je omezena „pokud tomu nebrání vážné důvody“ (§ 160 odst. 2 písm. f) → doplněno; výčet osob na výzvu doplněn o hlavního projektanta a stavební dozor a doručení do vlastních rukou (§ 292 odst. 3); zápis výsledku do deníku doplněn o zdroj (příloha č. 12 vyhl. 131/2024 část B bod 2 písm. t).
- Nejistoty: žádné nové.
- Rozpory s jinými kroky: žádné.

### provedeni-stavby – bez nálezu
- Sedělo: § 153, § 163 odst. 1 písm. d) a f) a odst. 2, § 164, § 224 (znění dnes i od 2027 vč. „mechanické odolnosti a stability“, „jiných nepodstatných změn“, posouzení jen v rozsahu změny, „vydá“ místo „může vydat“ v odst. 5), § 233 odst. 2 a 3; § 22 odst. 1 písm. c) a odst. 2 vyhl. 146/2024 Sb. (obě znění shodná); § 98 zák. 263/2016 Sb.; NV 190/2022 Sb. § 6 a § 10 odst. 2; příloha č. 12 vyhl. 131/2024 část B bod 2 písm. l), m), n); čl. LXXXIV bod 10 novely.
- Chyby a opravy: žádné.
- Nejistoty: tvrzení „měření radonu v hotovém RD zákon nevyžaduje“ je bez zdroje (z § 98 zák. 263/2016 Sb. plyne jen povinnost radonového indexu u žádosti); drobné, neměněno. Normy ČSN zůstávají v Otevřených otázkách.
- Rozpory s jinými kroky: žádné (zmena-povoleni, dokonceni-stavby a dokumentace-skutecneho-provedeni popisují § 224 shodně).

**Souhrn:** 9 kroků – bez nálezu 3 (stavbyvedouci-a-dozor, vytyceni-stavby, provedeni-stavby), opraveno 6 (predbezna-informace, souhlasy-ucastniku-rizeni, oznameni-zahajeni-stavby, stavebni-denik, zarizeni-staveniste, kontrolni-prohlidky-stavby), vráceno na rozpracovano 0. Commity: f84129a, 8bfea0a (plus automatické přegenerování 6db8439 a c4a4f1f od pushni.sh).

## Realizace a dokončení

### pripojka-elektro – opraveno
- Sedělo: § 45 odst. 2, 4, 6, 8 a § 50 odst. 4 a 7 energetického zákona (znění k 18. 12. 2026); vyhl. 16/2016 § 4 odst. 4, § 8 odst. 2 (15 dnů) a 4 (15 pracovních dnů NN), § 9 odst. 2 a 3 (30 dnů), § 12 odst. 1 a 6 (záloha 50 %, 15 dnů), příloha č. 2 (800 Kč/A třífázové, 320 Kč/A jednofázové, 3×25 A = 20 000 Kč), § 15; NV 190/2022 § 6 odst. 2 písm. d) a odst. 3; SZ příloha č. 1 odst. 1 písm. a) bod 30, příloha č. 2 odst. 1 písm. g) (dnes i od 1. 1. 2027 stejné).
- Chyby a opravy: chyběla změna § 45 odst. 2 EZ od 1. 1. 2027 (čl. XLIII body 34 a 36 novely 215/2026 Sb.: „zastavěné“ → „zastavitelné“ území, v písm. a) se doplňuje limit 50 m). Doplněno do planovane_zmeny a do bodu 4 textu.
- Nejistoty: od 1. 1. 2027 text výslovně neříká, kdo zřizuje přípojku NN delší než 50 m v zastavitelném území (písm. a) pokrývá jen přípojky do 50 m, písm. c) jen území mimo zastavitelné). Doplněno do otevřené otázky. Neprimární zdroje (ČEZ, PRE, EG.D) obsahově neověřeny.
- Rozpory s jinými kroky: nenalezeny.

### pripojky-vody-a-kanalizace – opraveno
- Sedělo: zák. 274/2001 § 3 odst. 1, 2, 6, 7, § 8 odst. 5, 6, 16, 17; vyhl. 428/2001 § 28 odst. 1; vyhl. 31/1995 § 13 odst. 3; NV 591/2006 příloha č. 5 bod 7; SZ příloha č. 1 odst. 1 písm. a) bod 32 (do 100 m), příloha č. 2 odst. 1 písm. g), o), p); § 159 odst. 2 písm. b) od 1. 1. 2027 (vodní díla nejde stavět svépomocí, bod 361 novely).
- Chyby a opravy: text tvrdil, že vsak potřebuje povolení k nakládání s vodami. Podle § 8 odst. 3 písm. i) a j) vodního zákona (dnes i od 1. 1. 2027) ho k vsakování ani k akumulaci srážkové vody potřeba není. Opraveno a § 8 v hlavičce zpřesněn (odst. 1 písm. b) a c), odst. 3 písm. i)). V planovane_zmeny byl vsakovací objekt bez opory označen za vodní dílo. Upraveno: studna a ČOV podle § 55 odst. 1 písm. c) a j), jímka a přípojky nejsou vodní díla (§ 55 odst. 3). U studny doplněn i limit 500 m³ za měsíc.
- Nejistoty: zda je vsakovací objekt vodním dílem (a tedy od 2027 nejde stavět svépomocí). Z textu to jednoznačně neplyne (§ 55 odst. 1 písm. l), odst. 3 a 4), doplněno do Otevřených otázek.
- Rozpory s jinými kroky: nenalezeny.

### dokonceni-stavby – bez nálezu
- Sedělo: § 160 odst. 2, § 161 odst. 1, § 166 odst. 1 (RD potřebuje stavební deník) a odst. 3 (10 let), § 167 písm. c) a d) (od 1. 1. 2027 odst. 1), § 224 odst. 3 (od 2027 jiné znění), § 233 odst. 2 a 3; zrušení vyhl. 146/2024 od 1. 1. 2027 (čl. LXXXIV bod 10); NV 190/2022 § 6 odst. 3.
- Chyby a opravy: žádné.
- Nejistoty: žádné podstatné.
- Rozpory s jinými kroky: nenalezeny.

### zamereni-a-geometricky-plan – opraveno
- Sedělo: SZ § 232 odst. 2 písm. b), c), g) (dnes i od 2027 stejně), § 230 odst. 3; zák. 200/1994 § 4b odst. 4, 7, 8, 9, § 12 odst. 1 a 2, § 16f odst. 1; čl. XXI a XXII novely (§ 4b odst. 8 od 2027); vyhl. 393/2020 § 5; zák. 256/2013 § 30 odst. 1; vyhl. 357/2013 § 2 písm. c), § 11 odst. 1 písm. m), § 79 odst. 1 písm. d), § 84, § 85; sazebník položka 119 písm. d) (100 Kč za 20 parcel); zák. 111/2009 § 42, 44; zák. 128/2000 § 31, 31a, 32.
- Chyby a opravy: (1) planovane_zmeny připisovaly novele (body 495–499) zavedení čísla GP a identifikátoru DTM do oznámení dokončení podle § 230 odst. 3. Tyto body ale mění § 230 odst. 1, 2, 4 a 6–8, odst. 3 ne. Opraveno. (2) Odkaz „§ 246 SZ“ u výzvy obci k přidělení čísla platí až od 1. 1. 2027: bod 531 není v čl. LXXXV písm. a) a dnešní § 246 je obecné procesní ustanovení. Text opraven, přidána plánovaná změna k 1. 1. 2027. (3) U nového RD jde o „vyznačení“, ne o „změnu“ obvodu budovy (§ 79 odst. 1 písm. d) vyhl.).
- Nejistoty: beze změny (lhůta potvrzení GP, praxe DTM u budov).
- Rozpory s jinými kroky: nenalezeny.

### dokumentace-skutecneho-provedeni – opraveno
- Sedělo: § 232 odst. 2 písm. a), § 233 odst. 1 a 2, § 245 odst. 1–4 (dnes i od 2027 stejně), § 162 odst. 4, § 254–255; vyhl. 131/2024 § 1 odst. 1, § 9, příloha č. 11 (část D – zjednodušené výkresy skutečného provedení); čl. II bod 53 novely.
- Chyby a opravy: krok tvrdil, že text je „ověřen k 18. 12. 2026 a shodný k 1. 1. 2027“. To neplatí pro § 167 ani § 224 odst. 3. (1) § 224 odst. 3 dnes zní „nezasahuje do nosných konstrukcí, nemění se způsob užívání“, znění s „mechanickou odolností a stabilitou, účelem užívání a jinými nepodstatnými změnami“ platí až od 1. 1. 2027 (bod 486). Opraveno, uvedena obě znění. (2) § 167 dnes nemá odstavce a písm. d) dnes výslovně obsahuje „dokumentaci skutečného provedení stavby, včetně její geodetické části“. Tvrzení, že pojem DSPS je v zákoně jen v § 245, tedy dnes neplatí (pojem odpadá až od 1. 1. 2027, body 374 a 376). Opraveno v textu i hlavičce. (3) planovane_zmeny: „body 498–503“ → „500–503“ (498 a 499 se týkají § 230). Přidána plánovaná změna 2027 (§ 167, § 224). (4) Doplněno, že od 1. 1. 2027 SZ dokumentaci pro provádění stavby u RD nevyžaduje (§ 160 odst. 2 písm. a), body 365–366).
- Nejistoty: beze změny (přečíslování příloh po nařízení vlády).
- Rozpory s jinými kroky: zmena-povoleni (sekce „Kdy je změna potřeba“) popisuje nepodstatné odchylky v § 224 odst. 3 bez data ve znění od 1. 1. 2027 (dnes platí „nosné konstrukce, způsob užívání“). Neopraveno, není to můj krok.

### penb – bez nálezu
- Sedělo: zák. 406/2000 § 7 odst. 1 (všechny tři věty), odst. 5, § 7a odst. 1 písm. a) a d), odst. 2, 4, 5, § 10 odst. 1 písm. b), § 12 odst. 1 písm. f), g) bod 2, odst. 2 (5 000 000 / 200 000 Kč); § 7 a § 7a se k 1. 1. 2027 nemění; vyhl. 264/2020 § 3 odst. 2, § 6 odst. 1, § 7–9, § 8 odst. 2 (beze změny 2027); čl. XLII a čl. IV bod 1 novely (MPO → Ministerstvo hospodářství); SZ § 232 odst. 2 písm. h).
- Chyby a opravy: žádné.
- Nejistoty: stav transpozice EPBD IV je stejně jako v kroku jen sekundární (bez primárního textu).
- Rozpory s jinými kroky: nenalezeny.

### predcasne-uzivani – opraveno (drobně)
- Sedělo: § 236 odst. 1–7, § 238 odst. 1–4 (3 roky celkem, dnes i od 2027); body 511–514 a 517–521 účinné od 1. 12. 2026; sazebník položka 18 bod 7 (1 000 / 2 000 / 5 000 Kč) a bod 9 (2 000 Kč), shodně i od 2027; vyhl. 149/2024 § 12 a příloha č. 11; čl. II body 10, 53, 55; § 34 SZ (2027).
- Chyby a opravy: v otevřené otázce k lhůtě doplněno, že od 1. 1. 2027 se § 196 odst. 1 písm. a) výslovně vztahuje i na rozhodnutí vydávané jako první úkon (ustanovení ale stojí v části o povolení záměru).
- Nejistoty: použitelnost lhůty § 196 zůstává otevřená.
- Rozpory s jinými kroky: nenalezeny.

### zkusebni-provoz – bez nálezu
- Sedělo: § 237 odst. 1–6, § 238 (3 roky, prodloužení i z moci úřední), § 232 odst. 2 písm. f); sazebník položka 18 bod 8 a 9; vyhl. 149/2024 § 13 a příloha č. 12; body 515–521 účinné od 1. 12. 2026.
- Chyby a opravy: žádné.
- Nejistoty: tvrzení „dříve 1 rok“ (předchozí znění § 238 odst. 2 u zkušebního provozu) nelze z dostupných textů ověřit, protože starší znění není k dispozici. Jde o drobnost, stav ponechán.
- Rozpory s jinými kroky: nenalezeny.

### zaverecna-kontrolni-prohlidka – bez nálezu
- Sedělo: § 233, § 234 odst. 1 (15 dnů, 5 dnů, „nedohodnou-li se jinak“) a odst. 2, § 235 odst. 2 písm. e), odst. 3 písm. b), odst. 4; § 284 odst. 2 a 3; body 501–506 (účinné od 1. 12. 2026) a bod 531 (§ 246 od 1. 1. 2027) jsou správně datované.
- Chyby a opravy: žádné.
- Nejistoty: drobnost – „zrušeno vyrozumění hlavního projektanta“ (bod 504, zrušená poslední věta) nelze bez starého znění ověřit obsahově.
- Rozpory s jinými kroky: nenalezeny.

### kolaudacni-rozhodnuti – opraveno
- Sedělo: § 230 odst. 1, § 233, § 235 odst. 1–6, § 283 odst. 3, § 330 odst. 10; body 507–510 (od 1. 12. 2026); sazebník položka 18 bod 5 (1 000 Kč); osvobození při nedodržení lhůty je v textu sazebníku až ve znění od 1. 1. 2027 (čl. LVII bod 7, čl. LVIII, čl. II bod 45); čl. II body 9, 10, 35; § 34 (2027).
- Chyby a opravy: tvrzení „o odvolání proti rozhodnutí AI rozhoduje stavební úřad, který vydal povolení (§ 30 odst. 4)“ platí až od 1. 1. 2027. Nové znění § 30 zavádí čl. I bod 77, který není mezi body účinnými od 1. 12. 2026, a dnešní § 30 odst. 4 upravuje správní obvody obecních stavebních úřadů. Opraveno v textu i hlavičce. Do otevřených otázek doplněna mezera v prosinci 2026 a znění § 196 odst. 1 písm. a) od 2027.
- Nejistoty: kdo je v prosinci 2026 nadřízeným orgánem AI. Použitelnost § 196 na kolaudaci.
- Rozpory s jinými kroky: kolaudace-autorizovanym-inspektorem (ř. ~62) cituje § 30 odst. 4 (nadřízený orgán AI) bez upozornění, že platí až od 1. 1. 2027. Neopraveno.

## Další poznámka mimo moje kroky
- zadost-o-povoleni-stavby: koordinátor zmínil commit adf60ea „osvobození od 1. 12. 2026“. Text kroku ale správně uvádí účinnost od 1. 1. 2027 (čl. LVII bod 7). Ve znění sazebníku k 18. 12. 2026 osvobození není, objevuje se až ve znění k 1. 1. 2027. Rozpor tedy může být jen v popisu commitu.

## Souhrn
Bez nálezu: 4 (dokonceni-stavby, penb, zkusebni-provoz, zaverecna-kontrolni-prohlidka) / opraveno: 6 (pripojka-elektro, pripojky-vody-a-kanalizace, zamereni-a-geometricky-plan, dokumentace-skutecneho-provedeni, predcasne-uzivani, kolaudacni-rozhodnuti) / vráceno na rozpracovano: 0.
Commity: 67e1e24, e74eb7f (plus automatické přegenerování edac74d, 4a64f81).

## Rozpory v datech a návaznostech

## Oprava nálezů (navaznosti, les, geodet)
1. GP dělení: vzor "geometrický plán pro rozdělení" přidán do gp-deleni a výstup kroku přeformulován na "Geometrický plán pro rozdělení pozemku" – dříve ho zachytil vzor gp-budova. Povolení dělení: dokument nikdo nevyráběl; přidán výstup (jen do 31. 12. 2026, § 216–217 SZ zrušeny novelou 215/2026) a označen koncový. Protokol o závěrečné kontrolní prohlídce: § 234 SZ protokol nezmiňuje, doplněn výstup kroku zaverecna-kontrolni-prohlidka s odkazem na § 18 správního řádu 500/2004 (protokol o ústním jednání); koncový (kolaudacni-rozhodnuti se neměnilo).
2. Koncové: předávací protokol, doklady o odpadech, o výrobcích, o TČ, provedená TČ/FVE/vedlejší stavby, potvrzení PDS, protokol o kontrolní prohlídce, souhlas k vrtům, doklady o splnění podmínek, rozhodnutí o změně povolení. Rezervační smlouva doplněna jako vstup kupni-smlouva, souhlasy účastníků propojeny přes vzor.
3. Les: 30 m platí už dnes i od 1. 1. 2027 (§ 14 odst. 2 zák. 289/1995; od 2027 doplněna věta, že k dotčení vzdálenějších pozemků se stanovisko nevydává – novela 215/2026 čl. XXV bod 3). 50 m zůstalo jen u zákazu ohně (§ 20 odst. 2). Opraveno v proverka-rizik-pozemku a zamer-a-zadani.
4. Geodet: podle § 12 a § 16e zák. 200/1994 ověřuje autorizovaný zeměměřický inženýr (autorizace Česká komora zeměměřičů); "úředně oprávněný" zákon nezná, zák. 360/1992 zeměměřiče neupravuje (ČKAIT autorizuje jiné obory). Sjednoceno na "autorizovaný ZI" v deleni-sceleni-pozemku a vytyceni-stavby.
