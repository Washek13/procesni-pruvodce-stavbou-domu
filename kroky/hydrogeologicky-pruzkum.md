---
id: hydrogeologicky-pruzkum
nazev: Hydrogeologický průzkum (volitelné)
faze: priprava
popis: >
  Krok je potřeba jen při vlastním zdroji vody nebo při nakládání s vodami na pozemku: vlastní studna,
  vsakování dešťové vody a vypouštění přečištěných odpadních vod z domovní ČOV do půdy (podzemních vod).
  Hydrogeolog zjistí, zda to podmínky pozemku dovolí, a vypracuje posudek pro vodoprávní úřad a projektanta.
vstupy:
  - Architektonická studie (poloha domu, zpevněných ploch, předpokládaný počet osob, plocha střech)
  - Zvolená varianta: studna, vsak dešťové vody, ČOV se vsakem
  - Výsledky inženýrskogeologického průzkumu, pokud už existují
vystupy:
  - Hydrogeologický posudek (podle varianty: využitelnost zdroje vody, vsakovací poměry, vliv vypouštění na podzemní vodu)
  - Výsledky vsakovací zkoušky (koeficient filtrace) pro návrh vsaku
  - Podklad pro žádost o povolení k nakládání s vodami (podává se vodoprávnímu úřadu, řeší fáze povolení)
zavisi_na:
  - architektonicka-studie
zdroje:
  - nazev: Zákon č. 254/2001 Sb., vodní zákon - povinnost omezit odtok srážkových vod
    url: https://www.zakonyprolidi.cz/cs/2001-254
    paragraf: "§ 5 odst. 3"
  - nazev: Zákon č. 254/2001 Sb. - vypouštění odpadních vod do podzemních vod (souhlasné vyjádření osoby s odbornou způsobilostí)
    url: https://www.zakonyprolidi.cz/cs/2001-254
    paragraf: "§ 38 odst. 8"
  - nazev: Zákon č. 254/2001 Sb. - povolení k nakládání s vodami
    url: https://www.zakonyprolidi.cz/cs/2001-254
    paragraf: "§ 8"
  - nazev: Vyhláška č. 146/2024 Sb. - studna (vzdálenosti, konstrukce)
    url: https://e-sbirka.gov.cz/sb/2024/146
    paragraf: "§ 79"
  - nazev: MŽP - prezentace Hospodaření se srážkovými vodami (§ 8 vyhl. 146/2024 Sb. dle prezentace)
    url: https://mze.gov.cz/public/portal/mze/-a84068---VGPUNlez/hospodareni-se-srazkovymi-vodami-ing.-reidinger
    paragraf: ""
  - nazev: ČSN 75 9010 Vsakovací zařízení srážkových vod (anotace)
    url: https://www.tzb-info.cz/normy/csn-75-9010-2012-02
    paragraf: ""
stav: rozpracovano
---

## Kdy se krok dělá
Krok je **volitelný**. Přeskočte ho při napojení na veřejný vodovod, kanalizaci a při odvodu dešťovky
bez vsaku. Dělá se podle variant (viz též krok voda-a-odpadni-vody ve fázi dokončení):

## Varianty
- **A. Vlastní studna** - hydrogeolog posoudí zdroj (vydatnost, jakost, ochrana). Konstrukce a vzdálenosti
  od zdrojů znečištění: § 79 vyhl. 146/2024 Sb. (minimální vzdálenosti v příloze č. 8). Rozbor pitné vody
  se dělá až po realizaci. Zda je odběr povolovaný (§ 8 vodního zákona) závisí na množství a účelu;
  řeší vodoprávní úřad.
- **B. Vsak dešťové vody** - vodní zákon (§ 5 odst. 3) ukládá stavebníkovi omezit odtok srážkových vod
  (akumulace a využití, vsak, výpar, případně zadržení a řízený odvod). Pro návrh vsaku se dělá
  **vsakovací zkouška** a průzkum geologických poměrů; postup a mezní podmínky vsaku stanoví ČSN 75 9010
  (podle anotace; text normy je placený). Bez vhodných zemin (jíly, vysoká hladina vody) vsak nelze.
- **C. ČOV se vsakem přečištěné vody** - přímé vypouštění do podzemních vod je zakázáno; vypouštění
  přes půdní vrstvy lze povolit jen tehdy, když vypouštění do povrchových vod není možné; povolení nelze vydat
  bez souhlasného vyjádření osoby s odbornou způsobilostí (hydrogeolog), omezení u obytných staveb do 15 m3/den
  (§ 38 odst. 8 vodního zákona dle zakonyprolidi.cz). V zadání bylo uvedeno § 38 odst. 7, ale v textu
  na zakonyprolidi.cz je odst. 7 o bezodtokových jímkách - správně je odst. 8.

## Postup
1. Po architektonické studii rozhodněte, které varianty chcete (a zda jsou s dispozicí pozemku reálné).
2. Objednejte hydrogeologa s odpovídající odbornou způsobilostí; vsakovací zkouška se dělá v místě plánovaného vsaku
   (ve vrtu/sondě v hloubce budoucího objektu).
3. Posudek předejte projektantovi; je podkladem pro dokumentaci pro povolení stavby (stavba vodního díla)
   a pro žádost o povolení k nakládání s vodami u vodoprávního úřadu (to řeší fáze povolení).
4. Souběh s geologickým průzkumem snižuje cenu (sdílené sondy a mobilizace).

## Nejistoty
- Odkaz na vyhl. č. 57/2016 Sb. v zadání se nepodařilo ověřit; v kroku se neuvádí.
- Paragraf 146/2024 Sb. o hospodaření se srážkovými vodami: prezentace MŽP uvádí § 8, ale text na zakonyprolidi.cz ukazuje u § 8 jiný obsah (parkování kol; zobrazena byla jen část vyhlášky). Paragraf proto není uveden jako závazný.
- Ustanovení § 20 odst. 5 vyhl. 501/2006 Sb. nebylo ověřeno (vyhláška je nahrazena novou právní úpravou).
- Zda jsou po novele 215/2026 Sb. studna a ČOV jednoduchými stavbami bez povolení stavby, neověřeno (viz voda-a-odpadni-vody).
- Meze pro povolení odběru ze studny (§ 8 vodního zákona) a limity vsaku nebyly ověřeny; ceny nejsou uvedeny.
- Text ČSN 75 9010 je placený; popis vychází jen z anotace.
