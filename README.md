# Procesní průvodce stavbou rodinného domu

[![Kontrola dat](https://github.com/Washek13/procesni-pruvodce-stavbou-domu/actions/workflows/kontrola.yml/badge.svg?branch=main)](https://github.com/Washek13/procesni-pruvodce-stavbou-domu/actions/workflows/kontrola.yml)

Průvodce stavbou rodinného domu „na zelené louce“ v České republice: od hledání
pozemku až po zápis hotového domu do katastru. Vychází z platných předpisů
(zejména stavebního zákona č. 283/2021 Sb.) a sleduje i schválené změny, hlavně
novelu č. 215/2026 Sb. účinnou po etapách od 1. 1. 2027.

➡️ **[Interaktivní webová verze](docs/index.html)** (stáhnout a otevřít v prohlížeči, nebo přes GitHub Pages – viz níže)
· **[Procesní diagram s kritickou cestou](DIAGRAM.md)**
· **[Časová osa a orientační náklady](docs/casova-osa.md)**

> Průvodce je informativní a nenahrazuje právní ani odbornou radu.
> Kroky ve stavu `rozpracovano` ještě nejsou plně ověřené v primárních zdrojích.

## Jak průvodce číst

1. **Začněte diagramem.** Každý obdélník je jeden krok, šipka vede od kroku, který musí
   proběhnout dřív, ke kroku, který na něj navazuje. Kliknutím na krok otevřete jeho popis.
2. **Žlutá páteř je kritická cesta** – řetězec povinných kroků, který určuje, co na sebe
   musí čekat. Zpoždění kteréhokoli z nich posune celou stavbu.
3. **Čárkované kroky a šipky jsou volitelné** – podle situace je vynecháte (studna, domovní
   ČOV, plyn, dělení pozemku, zrychlené řízení, předčasné užívání…) nebo volíte jednu
   z alternativ (kolaudace u stavebního úřadu, nebo u autorizovaného inspektora).
4. **V popisu kroku** najdete:
   - **Vstupy** – co musíte mít, než krok začne (dokumenty, rozhodnutí, podklady),
   - **Výstupy** – co krok vyprodukuje; výstupy jsou vstupy navazujících kroků
     a jmenují se stejně (viz [slovník dokumentů](dokumenty.yaml)),
   - **Závisí na** – předchozí kroky,
   - **Zdroje** – předpisy s paragrafy a odkazy (přednostně do [e-Sbírky](https://e-sbirka.gov.cz)),
   - **Plánované změny** – co se mění a od kdy,
   - podrobný postup, lhůty, poplatky a otevřené otázky.

## Fáze a kritická cesta v kostce

| Fáze | Co se v ní řeší | Klíčový výstup |
|---|---|---|
| 1. Pozemek | záměr a rozpočet, výběr pozemku, prověrky (územní plán, katastr, sítě, rizika), financování, kupní smlouva | pozemek ve vlastnictví stavebníka |
| 2. Příprava a projekt | zadání, projektant, zaměření a průzkumy, studie, vyjádření správců sítí, dokumentace pro povolení, rozpočet, zhotovitel, úvěr | dokumentace pro povolení stavby |
| 3. Povolení stavby | závazná stanoviska, žádost, řízení, volitelně vodní díla a souhlasy sousedů | pravomocné rozhodnutí o povolení záměru |
| 4. Realizace | stavbyvedoucí, oznámení zahájení, stavební deník, staveniště, vytyčení, stavba, přípojky | dokončená stavba |
| 5. Dokončení a kolaudace | zaměření a geometrický plán, revize, PENB, doklady, žádost, prohlídka | kolaudační rozhodnutí a zápis do katastru |

Kritická cesta (aktuální podoba se generuje do [DIAGRAM.md](DIAGRAM.md#kritická-cesta)):

> záměr a rozpočet → vyhledání pozemku → prověrky → kupní smlouva → vklad do katastru →
> zadání → projektant → studie → vyjádření správců sítí → dokumentace pro povolení →
> rozpočet → výběr zhotovitele → financování stavby → smlouva o dílo → stavbyvedoucí →
> oznámení zahájení → stavební deník → staveniště → vytyčení → provedení stavby →
> dokončení → zaměření a geometrický plán → dokumentace skutečného provedení → PENB →
> žádost o kolaudaci → závěrečná prohlídka → kolaudační rozhodnutí → zápis do katastru

Podle odhadované doby kroků je delší větev rozpočet → zhotovitel → úvěr → smlouva o dílo než
samotné povolení (stanoviska → žádost → řízení → povolení záměru), které běží souběžně. Obě
větve se potkávají u stavbyvedoucího: stavět se smí až s pravomocným povolením i podepsanou
smlouvou o dílo (nebo rozhodnutím stavět svépomocí). Další souběžné větve, které mohou cestu zdržet, pokud začnou pozdě: smlouvy
o připojení a přípojky (před kolaudací), revize a doklady k vodě (před žádostí o kolaudaci).

Diagram i [časová osa](docs/casova-osa.md) určují kritickou cestu podle odhadované doby kroků;
časová osa navíc ukáže celkovou dobu a orientační náklady.

Přehledy jednotlivých fází: [pozemek](docs/pozemek.md), [kolaudace](docs/kolaudace.md).

## Struktura repozitáře

```
kroky/                     jeden soubor = jeden krok procesu (Markdown s YAML hlavičkou)
dokumenty.yaml             slovník dokumentů, které si kroky předávají (jednotné názvy)
data/varianty.yaml         rozhodovací body a varianty (svépomoc, dřevostavba, inspektor, OZE…)
skripty/varianty.py        kontrola variant a přehled docs/varianty.md
data/slovnicek.yaml        slovníček pojmů pro laiky (vysvětlení, předpis, tvary k podtržení na webu)
skripty/slovnicek.py       kontrola slovníčku a přehled docs/slovnicek.md
DIAGRAM.md                 vygenerovaný Mermaid diagram s kritickou cestou (needitovat ručně)
docs/index.html            vygenerovaná webová verze (needitovat ručně)
docs/casova-osa.md         vygenerovaná časová osa a náklady
docs/kontrolni-seznam.md   vygenerované přehledy pro stavebníka (také registr-dokumentu.md,
                           lhuty-a-poplatky.md, pozor-na.md)
skripty/generuj_diagram.py generátor diagramu a kontrola dat
skripty/navaznosti.py      kontrola souladu vstupů, výstupů a závislostí
skripty/kontrola_odkazu.py kontrola dostupnosti odkazů (URL), u e-Sbírky existence předpisu
skripty/generuj_web.py     generátor webové verze (šablona skripty/web_sablona.html)
skripty/casova_osa.py      kritická cesta podle doby, celková doba a náklady -> docs/casova-osa.md
skripty/generuj_seznamy.py přehledy pro stavebníka (kontrolní seznam, registr dokumentů, lhůty
                           a poplatky, pozor na) -> docs/*.md a záložky webu
data/registr-dokumentu.yaml kdo dokument vydává a jak dlouho platí (k id z dokumenty.yaml)
data/lhuty.yaml            zákonné a smluvní lhůty (s krokem a paragrafem)
data/pozor-na.yaml         časté chyby a pasti (s krokem)
skripty/dopln_odhady.py    vloží odhady doby a nákladů z YAML souboru do kroků
skripty/dalsi_krok.py      výběr dalšího kroku k doplnění a zámky proti souběhu
skripty/stahni_predpis.py  stažení aktuálního i budoucího znění předpisu z e-Sbírky
skripty/pushni.sh          push do main při souběžné práci (přegeneruje diagram a web)
.vcelky/zamky/             zámky kroků, na kterých právě pracuje automatický běh
skripty/fronta.py          fronta práce pro automatické běhy (prace/fronta.yaml)
requirements.txt           závislosti skriptů (PyYAML)
```

## Formát kroku

Soubor `kroky/<id>.md`. Název souboru musí odpovídat `id`.

```yaml
---
id: zadost-o-kolaudaci        # jednoznačný identifikátor, malá písmena a pomlčky
nazev: Podání žádosti o kolaudační rozhodnutí   # krátký název do diagramu
faze: dokonceni               # pozemek | priprava | povoleni | realizace | dokonceni
volitelne: false              # nepovinné; volitelný krok lze označit i „(volitelné)“ v názvu
popis: >                      # 1–3 věty, co krok je a proč se dělá
  ...
vstupy:                       # co je potřeba mít před zahájením kroku
  - PENB podle skutečného provedení
  - Případně vyhodnocení zkušebního provozu   # „Případně…“ = volitelný vstup
vystupy:                      # co krok vyprodukuje
  - Žádost o kolaudační rozhodnutí (podaná)
zavisi_na:                    # id kroků, které musí proběhnout dřív (jen přímé předchůdce)
  - dokumentace-skutecneho-provedeni
zdroje:                       # odkazy na předpisy a metodiky
  - nazev: Zákon č. 283/2021 Sb., stavební zákon
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 230–235"
planovane_zmeny:              # nepovinné: schválené nebo připravované změny
  - popis: ...
    ucinnost: "2027-01-01"    # datum účinnosti (ISO), pokud je známé
    zdroj: https://...
stav: rozpracovano            # rozpracovano | overeno
---

Volný text v Markdownu: podrobný postup, lhůty, tipy, otevřené otázky.
```

### Doba a náklady (nepovinná pole)

Orientační odhady pro časovou osu a rozpočet. Patří do hlavičky před `stav:`.
Vždy jde o **orientační** hodnoty; u každé položky uveď zdroj.

```yaml
doba:                         # doba trvání samotného kroku v kalendářních dnech,
  min: 15                     # počítáno od dokončení kroků v zavisi_na
  obvykle: 30                 # nepovinné, typická praxe (jinak průměr min a max)
  max: 90
  zakonna_lhuta: "30 dnů od zahájení řízení (§ … SZ)"   # nepovinné, text
  volitelne: true             # nepovinné: krok se dělá jen v některých případech
  poznamka: ...               # nepovinné: z čeho odhad vychází, na čem závisí
  zdroj: https://...          # nepovinné
naklady:                      # seznam položek v Kč vč. DPH, cenová úroveň 2026; [] = nic nestojí
  - polozka: Správní poplatek za povolení stavby RD
    typ: poplatek             # poplatek | sluzba | stavba | pozemek | jine
    min: 5000
    max: 5000
    volitelne: true           # nepovinné: položka jen pro některé varianty
    poznamka: ...             # nepovinné
    zdroj: https://...        # povinné
```

Kontrolu polí dělá `generuj_diagram.py --kontrola` (celá čísla, min ≤ obvykle ≤ max,
známý typ, zdroj u každé položky).

```bash
python skripty/casova_osa.py              # kritická cesta a souhrn -> docs/casova-osa.md
python skripty/casova_osa.py --vypis      # jen souhrn na výstup
python skripty/dopln_odhady.py odhady.yaml   # vloží odhady ze souboru do kroků (respektuje zámky)
```

`casova_osa.py` počítá tři scénáře (min, obvykle, max) metodou kritické cesty:
krok začne, až skončí všechny jeho závislosti; nezávislé kroky běží souběžně.
Volitelné kroky mají v základním odhadu nulovou dobu (`--s-volitelnymi` je započte).
Kroky, které pole ještě nemají, v přehledu označí.

### Pravidla pro vstupy, výstupy a závislosti

- **Stejný dokument = stejný název.** Ve vstupech i výstupech použij název ze
  [slovníku `dokumenty.yaml`](dokumenty.yaml) (např. „Rozhodnutí o povolení záměru“,
  „Dokumentace pro povolení stavby“, „Smlouva o dílo“); upřesnění patří do závorky.
  Nový dokument nejdřív přidej do slovníku.
- **Výrobce lze uvést výslovně** id kroku v závorce: „Smlouva s projektantem (vyber-projektanta)“.
- **Volitelný vstup** začíná „Případně“ nebo „Volitelně“ (případně obsahuje „je-li…“);
  nevyžaduje závislost na kroku, který ho vyrábí.
- **`zavisi_na` obsahuje jen přímé předchůdce.** Hrana, která už plyne z jiné cesty přes
  povinné kroky, je nadbytečná. Přes volitelný krok se nepočítá: když A → (volitelný) → B
  a zároveň A → B, přímá hrana zůstává.
- **Zdroje:** zákony a vyhlášky odkazuj do e-Sbírky (`https://e-sbirka.gov.cz/sb/<rok>/<číslo>`)
  s paragrafem; název ve tvaru „Zákon č. 283/2021 Sb. – stručně, čeho se odkaz týká“.

### Varianty a rozhodovací body

Kde se stavebník rozhoduje mezi možnostmi, popisuje je centrálně
[`data/varianty.yaml`](data/varianty.yaml); přehled je v [docs/varianty.md](docs/varianty.md)
a ve webové verzi v záložce **Varianty** a v detailu každého ovlivněného kroku.

| Rozhodnutí | Možnosti |
|---|---|
| Kdo stavbu provede | generální dodavatel (na klíč) · dílčí dodavatelé · svépomoc se stavbyvedoucím |
| Projekt | individuální · typový (katalogový) dům |
| Konstrukce | zděná · montovaná dřevostavba |
| Kdo kolauduje | stavební úřad · autorizovaný inspektor (povolení stavby inspektor vydat nemůže) |
| Vytápění a energie | tepelné čerpadlo · fotovoltaika · plyn · jiné (lze kombinovat) |
| Voda a odpady | vodovod a kanalizace · studna · žumpa nebo ČOV |
| Vedlejší stavby | povolit s domem · později jako drobné stavby |

Pravidlo: **nový krok** vzniká jen tam, kde varianta přidává samostatnou činnost s vlastními
vstupy a výstupy (např. `fotovoltaika`, `tepelne-cerpadlo`, `vedlejsi-stavby-a-oploceni`,
`kolaudace-autorizovanym-inspektorem`); taková varianta se uvede v `kroky` a krok je
`volitelne: true`. Kde varianta jen mění obsah existujícího kroku (svépomoc, dřevostavba,
typový dům…), zapíše se jako `dopady` u dotčených kroků a krok se nemění.

```yaml
rozhodnuti:
  - id: zpusob-realizace
    nazev: Kdo stavbu provede
    popis: ...
    rozhoduje_se_v: [zamer-a-zadani, vyber-zhotovitele]   # id kroků
    vice_moznosti: false          # true = možnosti lze kombinovat
    moznosti:
      - id: svepomoc
        nazev: Svépomoc se stavbyvedoucím
        popis: ...
        vhodne_kdyz: ...          # nepovinné
        vyhody: [...]             # nepovinné
        rizika: [...]             # nepovinné
        kroky: [fotovoltaika]     # nepovinné: kroky, které varianta přidává
        dopady:                   # nepovinné: jak varianta mění jiné kroky
          - krok: stavbyvedouci-a-dozor
            text: ...
        zdroje: [{nazev: ..., url: https://e-sbirka.gov.cz/..., paragraf: ...}]
```

```bash
python skripty/varianty.py --kontrola       # kontrola (id, odkazy na kroky, zdroje)
python skripty/varianty.py                  # přegeneruje docs/varianty.md
python skripty/varianty.py --krok penb      # jak varianty mění jeden krok
```

## Kontrola a generování

```bash
pip install -r requirements.txt
python skripty/generuj_diagram.py --kontrola  # formát, id, cykly + souhrn návazností
python skripty/navaznosti.py                  # nesoulady vstupů/výstupů a nadbytečné hrany
python skripty/navaznosti.py --podrobne       # i nerozpoznané položky a nevyužité výstupy
python skripty/navaznosti.py --krok penb      # rozbor jednoho kroku (co odkud přichází)
python skripty/navaznosti.py --navrh          # navržené zavisi_na podle toku dokumentů
python skripty/navaznosti.py --opravit --jen <id…>  # zapíše navržené zavisi_na
python skripty/kontrola_odkazu.py             # nefunkční odkazy (CHYBA = 404, neexistující předpis)
python skripty/kontrola_odkazu.py --podrobne  # i odkazy, které server automaticky blokuje
python skripty/generuj_diagram.py             # přegeneruje DIAGRAM.md
python skripty/generuj_web.py                 # přegeneruje docs/index.html
skripty/kontrola.sh                           # všechny kontroly naráz (jako GitHub Actions)
```

### Automatická kontrola na GitHubu

Při každém pushi (a pull requestu) spustí GitHub Actions workflow
[`.github/workflows/kontrola.yml`](.github/workflows/kontrola.yml) skript `skripty/kontrola.sh`:

1. validace kroků – `generuj_diagram.py --kontrola --prisne` (varování jsou chyby),
2. návaznosti – `navaznosti.py --prisne` (jakýkoli nesoulad vstupů a výstupů je chyba),
3. testy skriptů – `pytest` nad složkou [`tests/`](tests/) (funkce skriptů na umělých datech
   i kontroly skutečných kroků),
4. dostupnost odkazů – `kontrola_odkazu.py` (selže jen na 404 nebo neexistujícím předpisu v e-Sbírce;
   servery, které automatické klienty blokují, se hlásí jako NEOVERENO a kontrolu neshodí),
5. aktuálnost vygenerovaných souborů – po přegenerování se `DIAGRAM.md`, `docs/index.html`
   a `docs/casova-osa.md` nesmí lišit od commitnutých.

Výsledek ukazuje odznak nahoře v README. Když kontrola selže na zastaralých vygenerovaných
souborech, stačí spustit `skripty/pushni.sh` (přegeneruje je a pushne).

`navaznosti.py` rozpozná v textu vstupů a výstupů dokumenty ze slovníku, spojí výrobce
se spotřebiteli a hlásí:

- **chybějící hranu** – povinný vstup vyrábí krok, který není (ani nepřímo) předchůdcem,
- **vstup, který vzniká později** – rozpor v pořadí kroků,
- **vstup bez výrobce** – dokument, který žádný krok nevyrábí (vnější dokumenty jsou ve
  slovníku označené `externi: true`),
- **nadbytečnou hranu** – závislost, která už plyne z jiné cesty.

Odkaz na krok, který ještě neexistuje, je v `generuj_diagram.py` jen varování a v diagramu
se zobrazí jako čárkovaný zástupný uzel; přepínač `--prisne` z varování udělá chyby.

## Webová verze

`docs/index.html` je jediný soubor bez závislostí: data kroků jsou v něm vložená,
takže stačí ho otevřít v prohlížeči (i offline). Obsahuje:

- procesní diagram rozdělený do pásů podle fází, uvnitř fáze zleva doprava podle závislostí,
- detail kroku po kliknutí: popis, vstupy, výstupy, předchozí a navazující kroky, zdroje,
  plánované změny předpisů (s rozlišením, zda už jsou účinné) a podrobnosti z těla souboru,
- zvýraznění kritické cesty (nejdelší řetězec povinných kroků, stejná jako v `DIAGRAM.md`),
- zvýraznění všech předchůdců (modře) a následníků (oranžově) vybraného kroku,
- vypínání volitelných větví, filtr stavu ověření a fulltextové hledání (bez ohledu na diakritiku),
- odkaz na konkrétní krok přes adresu, např. `index.html#penb`.

```bash
python skripty/generuj_web.py      # přegeneruje docs/index.html
```

### Přehledy pro stavebníka

Záložky v záhlaví webu (a soubory v `docs/`) nabízejí praktické přehledy, které se generují
z kroků a dat skriptem `skripty/generuj_seznamy.py`:

- [Kontrolní seznam](docs/kontrolni-seznam.md) – kroky po fázích s dokumenty, které mít připravené
  a které získat (kdo je vydává), obvyklou dobou a poplatky; na webu se zaškrtnutí ukládá jen v prohlížeči (nikam se neodesílá)
  a tlačítky Exportovat/Importovat se dá zálohovat nebo přenést do jiného prohlížeče jako soubor JSON,
- [Registr dokumentů](docs/registr-dokumentu.md) – kdo dokument vydává, kde vzniká, kde se použije, platnost,
- [Lhůty a poplatky](docs/lhuty-a-poplatky.md) – zákonné a smluvní lhůty a správní poplatky,
- [Pozor na](docs/pozor-na.md) – časté chyby a plánované změny předpisů podle data účinnosti.

Každý přehled jde na webu vytisknout nebo uložit do PDF (tlačítko „Tisknout / PDF“).
Ručně doplňované údaje jsou v `data/registr-dokumentu.yaml`, `data/lhuty.yaml` a `data/pozor-na.yaml`;
skript vypíše nesoulady (neznámý krok, dokument bez údajů, dokument bez výrobce nebo spotřebitele).

```bash
python skripty/generuj_seznamy.py           # přegeneruje docs/*.md, vypíše varování v datech
python skripty/generuj_seznamy.py --prisne  # varování = chyba
```

Vzhled a chování se mění v šabloně `skripty/web_sablona.html`, ne ve vygenerovaném souboru.
`skripty/pushni.sh` přegeneruje diagram i webovou verzi automaticky před každým pushem.

### Zveřejnění přes GitHub Pages (volitelné)

Stránka zatím není nikde zveřejněná. Pokud ji chcete mít na adrese
`https://washek13.github.io/procesni-pruvodce-stavbou-domu/`:

1. Na GitHubu otevřete repozitář → **Settings** → **Pages**.
2. V části **Build and deployment** zvolte **Source: GitHub Actions** (nic dalšího se nevybírá).
3. Otevřete záložku **Actions** → **Nasazení na GitHub Pages** → **Run workflow** (větev main).
4. Za minutu až dvě se stránka objeví na uvedené adrese a po každé změně v `docs/` se sama
   aktualizuje (workflow [`.github/workflows/pages.yml`](.github/workflows/pages.yml)).

Dokud Pages takto zapnuté nejsou, workflow nasazení jen přeskočí. Jednodušší alternativa bez
workflow: **Source: Deploy from a branch**, větev **main**, složka **/docs**, **Save**.

U soukromého repozitáře vyžaduje GitHub Pages placený tarif; veřejná stránka je pak dostupná komukoli.

## Průběžné doplňování

Naplánované automatické běhy („včeličky“) průvodce doplňují, ověřují a udržují:

- **Plánovačka** jednou týdně (neděle večer) projde repozitář – kontroly, rozpracované kroky,
  otevřené otázky, zastaralá data, skripty – a připraví úkoly do fronty `prace/fronta.yaml`
  (skill [`.claude/skills/planovat-praci`](.claude/skills/planovat-praci/SKILL.md)).
- **Pracovní včeličky** jednou denně po půlnoci berou úkoly z fronty podle priority; když je fronta
  prázdná, doplňují kroky podle skillu [`.claude/skills/doplnit-krok`](.claude/skills/doplnit-krok/SKILL.md).

```bash
python skripty/fronta.py                # čekající úkoly ve frontě
python skripty/fronta.py --vse          # včetně hotových a návrhů čekajících na schválení
python skripty/dalsi_krok.py            # kandidáti podle priority
python skripty/dalsi_krok.py --zamky    # kdo na čem právě pracuje
```

Úkol označený `schvaleni: potreba` je jen návrh; včeličky ho vezmou, až se pole smaže.

Průvodce vznikal od konce: nejdřív kolaudace, pak postupně zpět až k nákupu pozemku.
