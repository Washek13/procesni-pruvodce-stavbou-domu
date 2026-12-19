---
id: pripojka-plynu
nazev: Připojení k plynárenské distribuční soustavě (volitelné)
faze: realizace
popis: >
  Volitelná větev, pokud bude dům vytápěn nebo zásoben plynem. Stavebník požádá
  distributora (GasNet, EG.D, Pražská plynárenská Distribuce) o připojení, uzavře smlouvu
  o připojení a na vlastní náklady nechá postavit plynovodní přípojku a odběrné plynové
  zařízení. Po tlakové zkoušce a výchozí revizi distributor osadí plynoměr.
vstupy:
  - Smlouva o připojení a technické podmínky distributora (smlouvy-o-pripojeni)
  - Projekt plynovodní přípojky a odběrného plynového zařízení
  - Předané staveniště (zarizeni-staveniste)
vystupy:
  - Plynovodní přípojka ukončená hlavním uzávěrem plynu (HUP), odběrné plynové zařízení
  - Protokol o tlakové zkoušce a zpráva o výchozí revizi plynového zařízení
  - Smlouva s dodavatelem plynu, osazený plynoměr
zavisi_na:
  - smlouvy-o-pripojeni
  - zarizeni-staveniste
zdroje:
  - nazev: Zákon č. 458/2000 Sb. – hlavní uzávěr plynu odděluje odběrné plynové zařízení od přípojky
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: "§ 2 odst. 2 písm. b) bod 2"
  - nazev: Zákon č. 458/2000 Sb. – plynovodní přípojka (zřizuje a hradí ten, v jehož prospěch vzniká; provoz a údržba)
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: "§ 66"
  - nazev: Zákon č. 458/2000 Sb. – smlouva o připojení
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: "§ 72 odst. 3"
  - nazev: Vyhláška č. 62/2011 Sb., o podmínkách připojení k plynárenské soustavě – žádost, lhůty, podíl na nákladech
    url: https://e-sbirka.gov.cz/sb/2011/62
    paragraf: "§ 4 odst. 1 a 7, § 5 odst. 2, 3 a 7, § 7 odst. 2 a 4, příloha č. 4 (znění beze změny i k 1. 1. 2027)"
  - nazev: Nařízení vlády č. 191/2022 Sb., o vyhrazených technických plynových zařízeních – třída, výchozí revize
    url: https://e-sbirka.gov.cz/sb/2022/191
    paragraf: "§ 5, § 6, § 18, § 19 odst. 2"
  - nazev: Zákon č. 250/2021 Sb., o bezpečnosti práce v souvislosti s provozem vyhrazených technických zařízení – oprávnění k montáži a revizím
    url: https://e-sbirka.gov.cz/sb/2021/250
    paragraf: "§ 7, § 8"
  - nazev: Zákon č. 283/2021 Sb. – plynovodní přípojka do 4 bar a 100 m jako drobná stavba
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "příloha č. 1 odst. 1 písm. a) bod 31; příloha č. 2 odst. 1 písm. g)"
  - nazev: Zákon č. 458/2000 Sb. – ERÚ schvaluje Řád provozovatele distribuční soustavy v plynárenství; povinnosti PDS (připojit každého, kdo splňuje podmínky; Řád PDS předložit ERÚ a zveřejnit)
    url: https://e-sbirka.gov.cz/sb/2000/458
    paragraf: "§ 17 odst. 7 písm. g); § 59 odst. 8 písm. d), w)"
  - nazev: ERÚ – Cenový výměr č. 10/2026, kterým se stanovují regulované ceny související s dodávkou plynu (ERV 12/2026, účinnost 1. 1. 2027)
    url: https://eru.gov.cz/energeticky-regulacni-vestnik-122026
    paragraf: "bod (1.2), (13), (28)"
  - nazev: Směrnice (EU) 2024/1275 (EPBD IV) – budovy s nulovými emisemi, zákaz pobídek na fosilní kotle
    url: https://eur-lex.europa.eu/eli/dir/2024/1275/oj
    paragraf: "čl. 7 odst. 1, čl. 11 odst. 1, čl. 17 odst. 15, čl. 35 odst. 1"
doba:
  min: 30
  obvykle: 60
  max: 180
  volitelne: true
  poznamka: Smlouva do 30 dnů od úplné žádosti, pak výstavba přípojky, tlaková zkouška, revize a osazení
    plynoměru; závisí na vzdálenosti plynovodu a vytížení firem.
  zdroj: https://e-sbirka.gov.cz/sb/2011/62
naklady:
  - polozka: Plynovodní přípojka vč. výkopu a dokumentace
    typ: stavba
    min: 30000
    max: 100000
    volitelne: true
    poznamka: ČEZ uvádí cca 30 000 Kč (spodní hranice) podle délky; horní hranice je odhad pro delší přípojky
      a povrchy.
    zdroj: https://www.cez.cz/cs/clanky/plyn/plynova-pripojka.-jak-ji-zapojit-a-kolik-stoji-174057
  - polozka: Tlaková zkouška a výchozí revize plynového zařízení
    typ: sluzba
    min: 3000
    max: 8000
    volitelne: true
    poznamka: Odhad; revize je podmínkou osazení plynoměru.
    zdroj: https://www.cez.cz/cs/clanky/plyn/plynova-pripojka.-jak-ji-zapojit-a-kolik-stoji-174057
stav: rozpracovano
---

## Postup
1. Žádost o připojení odběrného plynového zařízení k distribuční soustavě se podává před připojením nového zařízení
   (§ 4 odst. 1 vyhl. 62/2011 Sb.), náležitosti jsou v příloze č. 4. Distributor může do 14 dnů vyzvat k doplnění
   (§ 5 odst. 2) a návrh smlouvy o připojení předloží domácnosti do 30 kalendářních dnů od úplné žádosti
   (§ 5 odst. 3). Návrh je závazný 12 měsíců a po tu dobu je kapacita vyhrazena (§ 5 odst. 3 a 7).
2. Uzavřít smlouvu o připojení. Podíl na oprávněných nákladech distributora se u připojení odběrného plynového
   zařízení zákazníka neplatí (§ 7 odst. 2); oprávněné náklady navíc nikdy nezahrnují zřízení přípojky (§ 7 odst. 4).
   Otázka DPH z podílu na nákladech připojení (která se řeší u elektřiny) tu proto nevzniká; DPH platíte z ceny
   za stavbu přípojky a odběrného zařízení podle faktury zhotovitele. Distributor je povinen připojit každého, kdo
   splňuje podmínky (§ 59 odst. 8 písm. d) energetického zákona). Vyhláška č. 62/2011 Sb. se k 1. 1. 2027 nemění
   (znění v e-Sbírce k 18. 12. 2026 a k 1. 1. 2027 je shodné).
3. Přípojku hradí ten, v jehož prospěch byla zřízena, a je jejím vlastníkem (§ 66 odst. 2 energetického zákona).
   Provoz a údržbu musí zajistit distributorem nebo oprávněnou osobou (§ 66 odst. 3), distributor ji musí na
   písemnou žádost za úplatu provozovat (§ 66 odst. 4). Montáž smí provádět jen firma s oprávněním podle
   zák. 250/2021 Sb. (§ 7, § 8). Přípojka do 4 bar a 100 m se souhlasem distributora je drobná stavba
   (příloha č. 1 odst. 1 písm. a) bod 31 stavebního zákona).
4. Přípojka končí hlavním uzávěrem plynu, za ním začíná odběrné plynové zařízení (§ 2 odst. 2 písm. b) bod 2
   energetického zákona). HUP a měření bývají ve skříni na hranici pozemku, přesné umístění určí distributor.
5. Domovní plynovod (skupina F) a kotel (skupina G) do 50 kW jsou vyhrazená plynová zařízení II. třídy
   (§ 5 odst. 1, § 6 NV 191/2022 Sb.). Před uvedením do provozu musí mít výchozí revizi; zajišťuje ji firma, která
   dělala montáž, a zpráva je nedílnou součástí dodávky (§ 18 odst. 1 a 2). Součástí revize je kontrola dokladů
   o tlakových zkouškách a revizi spalinové cesty (§ 18 odst. 6). Provozní revize u RD v užívání vlastníka
   nařízení nepředepisuje (§ 19 odst. 2).
6. Smlouva s dodavatelem plynu; o montáž plynoměru žádá zpravidla dodavatel, distributor ho osadí. Podrobná pravidla
   (připojovací podmínky, technické požadavky na HUP a měření) stanoví Řád provozovatele distribuční soustavy, který
   schvaluje ERÚ a distributor zveřejňuje (§ 17 odst. 7 písm. g), § 59 odst. 8 písm. w) energetického zákona). Regulované
   ceny distribuce plynu pro rok 2027 stanoví cenový výměr ERÚ č. 10/2026 (účinnost 1. 1. 2027; ceny jsou bez DPH, bod (1.2));
   cenu za připojení domácnosti výměr nestanoví, protože podíl na nákladech se neplatí.
7. **Plyn v novostavbě a EPBD IV:** od 1. 1. 2030 musí být všechny nové budovy budovami s nulovými emisemi (čl. 7 odst. 1
   směrnice 2024/1275), které „nezpůsobují na místě žádné uhlíkové emise z fosilních paliv“ (čl. 11 odst. 1) – plynový kotel
   v domě by tento standard nesplnil. Od 1. 1. 2025 se nesmějí poskytovat finanční pobídky na samostatné kotle na fosilní paliva
   (čl. 17 odst. 15). Pro konkrétní stavbu rozhoduje česká úprava ke dni právní moci povolení záměru (§ 7 odst. 1 zák.
   č. 406/2000 Sb.); transpozice zatím neproběhla (viz energeticke-hodnoceni-v-projektu). Kdo povolení získá s plynovým
   vytápěním, musí počítat s tím, že dotace na kotel nedostane.

## Otevřené otázky
- Postupy, portály, formuláře a aktuální Řády provozovatele distribuční soustavy GasNet, EG.D a Pražské plynárenské Distribuce
  neověřeny: weby gasnet.cz, egd.cz a ppdistribuce.cz odmítají automatický přístup (18. 12. 2026). Na eru.gov.cz jsou dohledatelné
  jen návrhy změn řádů, ne konsolidované schválené znění. Ověřit ručně v prohlížeči (dokument „Řád provozovatele distribuční soustavy“).
- Česká transpozice EPBD IV: návrh novely zákona č. 406/2000 Sb. (MPO, připomínkové řízení do 20. 10. 2026) zavádí standard budovy
  s nulovými emisemi pro novou výstavbu; od kdy a zda bude plynový kotel v novém RD v ČR fakticky vyloučen, není do schválení novely jisté.
