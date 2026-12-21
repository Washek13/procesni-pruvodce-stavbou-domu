---
id: overeni-siti-a-pristupu
nazev: Ověření přístupu a dostupnosti sítí
faze: pozemek
popis: >
  Ověří se, zda je pozemek napojen na veřejně přístupnou pozemní komunikaci (nebo zda je
  k němu přístup zajištěn věcným právem) a zda a za kolik lze připojit elektřinu, vodu,
  kanalizaci, případně plyn a datové sítě. Kde síť chybí, připadá v úvahu vlastní řešení
  (studna, žumpa, domovní ČOV, vsak), které je třeba prověřit dřív, než se pozemek koupí.
vstupy:
  - Parcelní číslo, katastrální mapa, výpis z katastru (vlastník přístupové cesty, věcná břemena)
  - Zamýšlená poloha domu na pozemku
vystupy:
  - Informace o vzdálenosti a kapacitě sítí od jejich vlastníků a provozovatelů (mapy sítí, předběžná vyjádření)
  - Ověřený přístup z veřejně přístupné pozemní komunikace, nebo zapsaná služebnost cesty
  - Představa o připojení sjezdu na místní komunikaci nebo silnici (povolení podle § 10 zákona o pozemních komunikacích, při povolení domu)
  - Volba varianty vody (vodovod × studna), odpadních vod (kanalizace × ČOV × žumpa) a srážkových vod (vsak, akumulace, odvod)
zavisi_na:
  - overeni-katastru
zdroje:
  - nazev: Zákon č. 283/2021 Sb., stavební zákon (znění od 1. 1. 2027) – stavební pozemek dopravně napojený na veřejně přístupnou komunikaci nebo s přístupem přes věcné právo; parkování, odpadní a srážkové vody
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 140 odst. 2 a 3"
  - nazev: Vyhláška č. 146/2024 Sb., o požadavcích na výstavbu (ve znění vyhlášky 97/2026 Sb.) – šířka veřejného prostranství s komunikací k pozemku RD; technická infrastruktura pod terénem
    url: https://e-sbirka.gov.cz/sb/2024/146
    paragraf: "§ 9 odst. 1, § 12"
  - nazev: Zákon č. 215/2026 Sb. – zrušení vyhlášky 146/2024 Sb. a přechodné použití zrušených prováděcích předpisů
    url: https://e-sbirka.gov.cz/sb/2026/215
    paragraf: "čl. II body 31 a 53, čl. LXXXIV bod 10"
  - nazev: Zákon č. 13/1997 Sb., o pozemních komunikacích – připojení sousední nemovitosti (sjezd)
    url: https://e-sbirka.gov.cz/sb/1997/13
    paragraf: "§ 10"
  - nazev: Zákon č. 274/2001 Sb., o vodovodech a kanalizacích – přípojka jako samostatná stavba; povinnost umožnit připojení v mezích kapacity
    url: https://e-sbirka.gov.cz/sb/2001/274
    paragraf: "§ 3, § 8 odst. 5"
  - nazev: Zákon č. 458/2000 Sb., energetický zákon – povinnost provozovatele distribuční soustavy stanovit místo, způsob, termín a podmínky připojení
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: "§ 25 odst. 10 písm. a)"
  - nazev: "MMR – metodické sdělení k účinnosti a přechodným ustanovením novely 215/2026 Sb. (listopad 2026)"
    url: https://novystavebnizakon.gov.cz/media/bikddige/metodicke-sdeleni-k-ucinnosti-a-prechodnym-ustanovenim.pdf
    paragraf: "s. 23 (bod 31), s. 38 (bod 53)"
planovane_zmeny:
  - popis: "§ 140 odst. 2 SZ: k napojení na kapacitně vyhovující veřejně přístupnou komunikaci přibývá alternativa „nebo k němu byl zajištěn přístup prostřednictvím věcného práva“; slovo „vždy“ se vypouští. Nový § 140 odst. 3 písm. d) chce na pozemku řešit i zelenou infrastrukturu (ekosystémové funkce)."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
  - popis: "Novela 215/2026 Sb. ruší vyhlášku 146/2024 Sb. (čl. LXXXIV bod 10). Podrobné požadavky na výstavbu (§ 152 odst. 1) má nově stanovit nařízení vlády (§ 333 odst. 1). Do jeho účinnosti, nejpozději do 31. 12. 2027, se postupuje podle zrušené vyhlášky (čl. II bod 53). V řízeních zahájených před 1. 1. 2027 stačí splnit dosavadní požadavky, je-li to pro stavebníka příznivější (čl. II bod 31)."
    ucinnost: "2027-01-01"
    zdroj: https://e-sbirka.gov.cz/sb/2026/215
doba:
  min: 7
  obvykle: 21
  max: 60
  poznamka: Dotazy na správce sítí (ČEZ Distribuce, EG.D, PREdistribuce, vodárny, plynárny) a obec se
    obvykle vyřizují desítkami dnů; mapové podklady lze zjistit za dny. Delší při nutnosti jednat s obcí
    o prodloužení sítí nebo se soukromým vlastníkem cesty.
  zdroj: https://e-sbirka.gov.cz/sb/2000/458
naklady:
  - polozka: Informace o stávajících sítích od správců (situace, vyjádření k existenci sítí)
    typ: sluzba
    min: 0
    max: 3000
    poznamka: Základní informace o poloze sítí a možnosti připojení bývá zdarma nebo za symbolický poplatek;
      závazná vyjádření se řeší až v přípravě. Orientační odhad, ceník správců se liší.
    zdroj: https://e-sbirka.gov.cz/sb/2001/274
  - polozka: Právní ošetření přístupu (věcné břemeno cesty, smlouva s vlastníkem cesty) – návrh smlouvy
      a vklad do katastru
    typ: sluzba
    min: 2000
    max: 12000
    volitelne: true
    poznamka: Zahrnuje vklad práva do katastru 2 000 Kč (viz koupe-pozemku) a případnou advokátní smlouvu;
      jen pokud přístup není přes veřejnou komunikaci nebo vlastní pozemek.
    zdroj: https://www.aksmarda.cz/rady-a-tipy/kolik-stoji-prevod-nemovitosti/
stav: overeno
---

## Postup
- **Přístup**: stavební pozemek musí být dopravně napojen na kapacitně vyhovující veřejně
  přístupnou pozemní komunikaci (§ 140 odst. 2 SZ). Od 1. 1. 2027 stačí i přístup
  zajištěný věcným právem, typicky služebností cesty zapsanou v katastru. Polní cesta
  v soukromém vlastnictví bez služebnosti je velké riziko.
- **Šířka ulice**: nově vymezované veřejné prostranství, jehož součástí je komunikace
  k pozemku rodinného domu, musí být široké nejméně 8 m, při jednosměrném provozu
  6,5 m (§ 9 odst. 1 vyhlášky 146/2024 Sb.). Požadavek se týká nově vymezovaných
  prostranství (nové ulice v lokalitě), ne stávajících cest.
- **Sjezd**: souvisí-li připojení pozemku na silnici nebo místní komunikaci se záměrem
  podle stavebního zákona, rozhodne o něm stavební úřad v povolení záměru. K žádosti se
  přikládá vyjádření vlastníka komunikace a Policie ČR; když vlastník nereaguje do 30 dnů,
  platí, že s připojením souhlasí (§ 10 odst. 4 a 5 zákona 13/1997 Sb.).
- **Elektřina**: provozovatel distribuční soustavy (ČEZ Distribuce, EG.D, PREdistribuce
  podle regionu) stanoví místo, způsob, termín a podmínky připojení (§ 25 odst. 10
  písm. a) energetického zákona). Žádost o připojení se podává až v přípravě, vzdálenost
  a kapacitu sítě ale zjistíte předem.
- **Voda a kanalizace**: vlastník nebo provozovatel vodovodu a kanalizace musí umožnit
  připojení, pokud to dovolují kapacitní a technické možnosti (§ 8 odst. 5 zákona
  274/2001 Sb.). Přípojka je samostatná stavba (§ 3). Pokud síť chybí, prověřte studnu,
  žumpu nebo ČOV (viz [voda-a-odpadni-vody](voda-a-odpadni-vody.md)
  a [proverka-rizik-pozemku](proverka-rizik-pozemku.md)). Na pozemku musí být vyřešeno
  zneškodňování odpadních vod a hospodaření se srážkovými vodami (§ 140 odst. 3 SZ).
- **Sítě pod terénem**: v zastavitelné ploše a zastavěném území se sítě umisťují pod terén
  (§ 12 vyhlášky 146/2024 Sb.).
- Pokud musí sítě nebo komunikaci prodloužit obec či správce, zjistěte plán a kdo to platí
  (často plánovací smlouva s obcí).

## Otevřená otázka
- Nařízení vlády podle § 333 odst. 1 SZ, které má nahradit vyhlášku 146/2024 Sb.,
  k 22. 12. 2026 nevyšlo (Sbírka končí č. 294/2026) a jeho návrh není zveřejněn. Plán
  legislativních prací vlády počítá s účinností od ledna 2028. Šířky podle § 9 odst. 1 vyhlášky
  se proto použijí i v roce 2027, nejdéle do 31. 12. 2027 (čl. II bod 53; MMR k tomu dodává, že se
  nepoužijí jen části vyhlášek, které by byly v rozporu s novelou). Jaké parametry převezme
  nařízení, zatím není známo. Požadavek na napojení nebo na přístup zajištěný věcným právem
  plyne přímo ze zákona (§ 140 odst. 2) a na vyhlášce nezávisí.
- Minimální šířka soukromé přístupové cesty (služebnosti) k jednomu RD předpis přímo
  nestanoví. Údaj 3,5 m z praxe vychází z požárních předpisů a není ověřen.
