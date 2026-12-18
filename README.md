# Procesní průvodce stavbou rodinného domu

Průvodce stavbou rodinného domu „na zelené louce“ v České republice, od nákupu
pozemku po kolaudaci. Vychází z platných předpisů a sleduje i jejich plánované změny.
Každý krok procesu má popis, vstupy, výstupy, závislosti na ostatních krocích
a odkazy na zdroje.

➡️ **[Procesní diagram](DIAGRAM.md)**

## Struktura repozitáře

```
kroky/                   jeden soubor = jeden krok procesu (Markdown s YAML hlavičkou)
skripty/generuj_diagram.py   generátor diagramu a kontrola dat
skripty/dalsi_krok.py    výběr dalšího kroku k doplnění a zámky proti souběhu
.vcelky/zamky/           zámky kroků, na kterých právě pracuje automatický běh
DIAGRAM.md               vygenerovaný Mermaid diagram (needitovat ručně)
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
