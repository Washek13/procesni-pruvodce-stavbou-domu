---
id: dokonceni-stavby
nazev: Dokončení stavebních prací a převzetí díla
faze: realizace
popis: >
  Zhotovitel (nebo stavebník při svépomoci) dokončí stavbu podle ověřené dokumentace,
  zapíše dokončení do stavebního deníku a předá dílo stavebníkovi předávacím protokolem
  se soupisem vad a nedodělků. Drobné změny proti projektu se evidují jako nepodstatné
  odchylky (posoudí je stavební úřad až při kolaudaci); podstatné odchylky vyžadují změnu
  povolení ještě před dokončením.
vstupy:
  - Pravomocné povolení stavby (rozhodnutí o povolení záměru)
  - Ověřená dokumentace pro povolení a dokumentace pro provádění stavby
  - Stavební deník / jednoduchý záznam o stavbě
vystupy:
  - Dokončená stavba
  - Předávací protokol (zhotovitel → stavebník) se soupisem vad a nedodělků
  - Seznam nepodstatných odchylek od dokumentace pro povolení
  - Doklady o vlastnostech použitých výrobků (prohlášení o vlastnostech, certifikáty)
zavisi_na:
  - provedeni-stavby
  - kontrolni-prohlidky-stavby   # jen pokud je povolení stanoví
  - pripojka-elektro
  - pripojky-vody-a-kanalizace
  - pripojka-plynu               # volitelné
  - zmena-povoleni               # volitelné, jen při podstatné změně
zdroje:
  - nazev: Zákon č. 283/2021 Sb., stavební zákon – povinnosti stavebníka a dokumentace na stavbě
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 160, § 161"
  - nazev: Zákon č. 283/2021 Sb. – stavební deník
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 166, § 167 písm. c)"
  - nazev: Zákon č. 283/2021 Sb. – nepodstatné odchylky
    url: https://e-sbirka.gov.cz/sb/2021/283
    paragraf: "§ 233"
  - nazev: MMR – Kolaudační řízení krok za krokem (příručka ISSŘ)
    url: https://mmr.gov.cz/getmedia/c10337e2-1290-415e-8d71-d47ebfd2d064/Kolaudacni-rizeni-krok-za-krokem_1.pdf.aspx?ext=.pdf
    paragraf: ""
stav: rozpracovano
---

## Poznámky
- Stavební deník upravuje § 166 (vede zhotovitel, po dokončení předá originál stavebníkovi), uchování vlastníkem 10 let § 167 písm. c); obsah příloha č. 12 vyhl. 131/2024 Sb. (ověřeno v e-Sbírce 18. 12. 2026). Viz krok stavebni-denik.
- Nepodstatné odchylky: § 224 odst. 3 (od 1. 1. 2027 v upraveném znění, viz krok provedeni-stavby).
- Nepodstatné odchylky posuzuje stavební úřad nebo autorizovaný inspektor při kolaudaci a uvede je v kolaudačním rozhodnutí (§ 233 odst. 2).
