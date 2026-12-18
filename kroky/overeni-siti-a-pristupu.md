---
id: overeni-siti-a-pristupu
nazev: Ověření přístupu a dostupnosti sítí
faze: pozemek
popis: >
  Ověří se, zda je pozemek napojen na veřejně přístupnou pozemní komunikaci a zda a za kolik
  lze připojit elektřinu, vodu, kanalizaci, případně plyn a datové sítě. Kde síť chybí,
  připadá v úvahu vlastní řešení (studna, žumpa, domovní ČOV, vsak), které je třeba
  prověřit dřív, než se pozemek koupí.
vstupy:
  - Parcelní číslo, katastrální mapa
  - Zamýšlená poloha domu na pozemku
vystupy:
  - Informace o vzdálenosti a kapacitě sítí od jejich správců (předběžná vyjádření, mapy sítí)
  - Ověřený přístup z veřejně přístupné komunikace (vlastnictví cesty, věcné břemeno, smlouva)
  - Volba varianty vody a odpadních vod pro další fáze
zavisi_na:
  - vyhledani-pozemku
zdroje:
  - nazev: Zákon č. 283/2021 Sb. – stavební pozemek musí být dopravně napojen na veřejně přístupnou komunikaci
    url: https://www.zakonyprolidi.cz/cs/2021-283
    paragraf: "§ 140 odst. 2"
  - nazev: Vyhláška č. 146/2024 Sb., o požadavcích na výstavbu – veřejný prostor a komunikace k pozemku RD
    url: https://www.zakonyprolidi.cz/cs/2024-146
    paragraf: "§ 9, § 12"
  - nazev: Zákon č. 13/1997 Sb., o pozemních komunikacích (připojení sjezdu)
    url: https://e-sbirka.gov.cz/sb/1997/13
    paragraf: "§ 10"
  - nazev: Zákon č. 274/2001 Sb., o vodovodech a kanalizacích (přípojky)
    url: https://e-sbirka.gov.cz/sb/2001/274
    paragraf: ""
  - nazev: Zákon č. 458/2000 Sb., energetický zákon (připojení k distribuční soustavě)
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: ""
planovane_zmeny:
  - popis: "Novela 215/2026 Sb. ruší vyhlášku 146/2024 Sb.; do vydání nového prováděcího předpisu se podle sekundárních zdrojů postupuje podle dosavadních požadavků. Ověřit nástupnický předpis."
    ucinnost: "2027-01-01"
    zdroj: https://www.zakonyprolidi.cz/cs/2026-215
stav: rozpracovano
---

## Postup
- Přístup: cesta k pozemku musí být veřejně přístupná pozemní komunikace, nebo musí být
  přístup zajištěn přes vlastní pozemek či věcným břemenem (služebností cesty) zapsaným
  v katastru. Polní cesta v soukromém vlastnictví bez břemene je velké riziko.
- Elektřina: u distributora (ČEZ Distribuce, EG.D, PREdistribuce podle regionu) zjistit
  možnost připojení; žádost o připojení se podává až v přípravě, ale vzdálenost a kapacitu
  sítě lze zjistit předem.
- Voda a kanalizace: provozovatel vodovodu a kanalizace v obci. Pokud nejsou, prověřit
  podmínky pro studnu, žumpu nebo ČOV (viz krok [voda-a-odpadni-vody](voda-a-odpadni-vody.md)
  a [proverka-rizik-pozemku](proverka-rizik-pozemku.md)).
- Pokud musí sítě nebo komunikaci prodloužit obec či správce, zjistit plán a kdo to platí
  (často plánovací smlouva s obcí).

## Nejistoty
- Konkrétní minimální šířka přístupové cesty k jednomu RD (údaj 3,5 m z praxe) – ověřit
  v předpisu po novele.
