# Procesní průvodce stavbou rodinného domu

Průvodce stavbou rodinného domu „na zelené louce“ v České republice, od nákupu
pozemku po kolaudaci. Vychází z platných předpisů a sleduje i jejich plánované změny.
Každý krok procesu má popis, vstupy, výstupy, závislosti na ostatních krocích
a odkazy na zdroje.

➡️ **[Interaktivní webová verze](docs/index.html)** (stáhnout a otevřít v prohlížeči, nebo přes GitHub Pages – viz níže)
· **[Procesní diagram v Mermaidu](DIAGRAM.md)**
· **[Časová osa a orientační náklady](docs/casova-osa.md)**

## Struktura repozitáře

```
kroky/                   jeden soubor = jeden krok procesu (Markdown s YAML hlavičkou)
skripty/generuj_diagram.py   generátor diagramu a kontrola dat
skripty/dalsi_krok.py    výběr dalšího kroku k doplnění a zámky proti souběhu
skripty/casova_osa.py    kritická cesta, celková doba a náklady -> docs/casova-osa.md
skripty/dopln_odhady.py  vloží odhady doby a nákladů z YAML souboru do kroků
data/odhady-cekajici/    odhady doby a nákladů, které ještě čekají na vložení do kroků
.vcelky/zamky/           zámky kroků, na kterých právě pracuje automatický běh
skripty/generuj_web.py   generátor webové verze (šablona skripty/web_sablona.html)
DIAGRAM.md               vygenerovaný Mermaid diagram (needitovat ručně)
docs/index.html          vygenerovaná webová verze průvodce (needitovat ručně)
requirements.txt         závislosti skriptu (PyYAML)
```

## Formát kroku

Soubor `kroky/<id>.md`. Název souboru musí odpovídat `id`.

```yaml
---
id: kolaudace                 # jednoznačný identifikátor, malá písmena a pomlčky
nazev: Kolaudace stavby       # krátký název, zobrazí se v diagramu
faze: dokonceni               # pozemek | priprava | povoleni | realizace | dokonceni
popis: >                      # 1–3 věty, co krok je a proč se dělá
  ...
vstupy:                       # co je potřeba mít před zahájením kroku
  - ...
vystupy:                      # co krok vyprodukuje
  - ...
zavisi_na:                    # id kroků, které musí proběhnout dřív
  - dokonceni-stavby
zdroje:                       # odkazy na předpisy a metodiky
  - nazev: Zákon č. 283/2021 Sb., stavební zákon
    url: https://www.zakonyprolidi.cz/cs/2021-283
    paragraf: "§ 230–235"
planovane_zmeny:              # nepovinné: schválené nebo připravované změny
  - popis: ...
    ucinnost: "2027-01-01"    # datum účinnosti (ISO), pokud je známé
    zdroj: https://...
stav: rozpracovano            # rozpracovano | overeno
---

Volný text v Markdownu: podrobný postup, lhůty, tipy, otevřené otázky.
```

Šipka v diagramu vede od předchozího kroku k následujícímu (`zavisi_na` → krok).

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
python skripty/dopln_odhady.py data/odhady-cekajici/*.yaml   # vloží čekající odhady (respektuje zámky)
```

`casova_osa.py` počítá tři scénáře (min, obvykle, max) metodou kritické cesty:
krok začne, až skončí všechny jeho závislosti; nezávislé kroky běží souběžně.
Volitelné kroky mají v základním odhadu nulovou dobu (`--s-volitelnymi` je započte).
Kroky, které pole ještě nemají, vezme z `data/odhady-cekajici/` a v přehledu je označí.

## Generování diagramu

```bash
pip install -r requirements.txt
python skripty/generuj_diagram.py            # přegeneruje DIAGRAM.md
python skripty/generuj_diagram.py --kontrola # jen kontrola dat
python skripty/generuj_diagram.py --kontrola --prisne # i chybějící závislosti jsou chyba
```

Skript kontroluje povinná pole, jedinečnost `id` a cykly. Odkaz na krok, který ještě
neexistuje, je jen varování a v diagramu se zobrazí jako čárkovaný zástupný uzel
(průvodce vzniká od konce). Přepínač `--prisne` z varování udělá chyby.
Diagram se vykreslí přímo na GitHubu, protože GitHub umí bloky ```` ```mermaid ````.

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

Vzhled a chování se mění v šabloně `skripty/web_sablona.html`, ne ve vygenerovaném souboru.
`skripty/pushni.sh` přegeneruje diagram i webovou verzi automaticky před každým pushem.

### Zveřejnění přes GitHub Pages (volitelné)

Stránka zatím není nikde zveřejněná. Pokud ji chcete mít na adrese
`https://washek13.github.io/procesni-pruvodce-stavbou-domu/`:

1. Na GitHubu otevřete repozitář → **Settings** → **Pages**.
2. V části **Build and deployment** zvolte **Source: Deploy from a branch**.
3. Vyberte větev **main** a složku **/docs**, uložte (**Save**).
4. Za minutu až dvě se stránka objeví na uvedené adrese a po každém pushu se sama aktualizuje.

U soukromého repozitáře vyžaduje GitHub Pages placený tarif; veřejná stránka je pak dostupná komukoli.

## Průběžné doplňování

Naplánované automatické běhy doplňují průvodce krok po kroku podle skillu
[`.claude/skills/doplnit-krok`](.claude/skills/doplnit-krok/SKILL.md).

```bash
python skripty/dalsi_krok.py            # kandidáti podle priority
python skripty/dalsi_krok.py --zamky    # kdo na čem právě pracuje
```

## Postup tvorby

Průvodce vzniká od konce: nejdřív kolaudace, pak postupně zpět až k nákupu pozemku.

> Upozornění: průvodce je informativní a nenahrazuje právní ani odbornou radu.
> Vždy ověřte aktuální znění předpisů.
