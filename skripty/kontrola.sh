#!/usr/bin/env bash
# Spustí všechny kontroly průvodce (totéž dělá GitHub Actions při každém pushi):
#   1. validace kroků (generuj_diagram.py --kontrola --prisne),
#   2. návaznosti vstupů a výstupů (navaznosti.py --prisne), varianty (varianty.py --kontrola),
#      slovníček (slovnicek.py --kontrola) a fronta práce včeliček (fronta.py --kontrola),
#   3. testy skriptů (pytest),
#   4. dostupnost odkazů (kontrola_odkazu.py; selže jen na 404 / neexistujícím předpisu),
#   5. aktuálnost vygenerovaných souborů (DIAGRAM.md, docs/index.html, docs/casova-osa.md,
#      přehledy pro stavebníka z generuj_seznamy.py).
# Použití: skripty/kontrola.sh            # vše
#          skripty/kontrola.sh --bez-testu  # bez pytestu
#          skripty/kontrola.sh --bez-odkazu # bez kontroly odkazů (offline)
# Zastaralé vygenerované soubory opravíš: skripty/pushni.sh (přegeneruje a pushne).
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"
selhalo=()
krok() {
  local nazev=$1; shift
  echo "::group::$nazev"
  if "$@"; then echo "OK"; else selhalo+=("$nazev"); fi
  echo "::endgroup::"
}

krok "Validace kroků" python3 skripty/generuj_diagram.py --kontrola --prisne
krok "Návaznosti" python3 skripty/navaznosti.py --prisne
krok "Varianty" python3 skripty/varianty.py --kontrola
krok "Slovníček" python3 skripty/slovnicek.py --kontrola
krok "Fronta práce" python3 skripty/fronta.py --kontrola
case " $* " in *" --bez-testu "*) ;; *) krok "Testy skriptů" python3 -m pytest -q tests ;; esac
case " $* " in *" --bez-odkazu "*) ;; *) krok "Dostupnost odkazů" python3 skripty/kontrola_odkazu.py --cache 24 ;; esac

echo "::group::Aktuálnost vygenerovaných souborů"
GENEROVANE=(DIAGRAM.md docs/index.html docs/casova-osa.md docs/kontrolni-seznam.md
  docs/registr-dokumentu.md docs/lhuty-a-poplatky.md docs/pozor-na.md docs/varianty.md docs/slovnicek.md)
python3 skripty/generuj_diagram.py >/dev/null && python3 skripty/generuj_web.py >/dev/null \
  && python3 skripty/casova_osa.py >/dev/null && python3 skripty/generuj_seznamy.py --tise >/dev/null \
  && python3 skripty/varianty.py >/dev/null && python3 skripty/slovnicek.py >/dev/null || selhalo+=("generování")
if ! git diff --quiet -- "${GENEROVANE[@]}"; then
  git --no-pager diff --stat -- "${GENEROVANE[@]}"
  echo "Vygenerované soubory nejsou aktuální. Spusť skripty/pushni.sh, nebo:"
  echo "  python3 skripty/generuj_diagram.py && python3 skripty/generuj_web.py && python3 skripty/casova_osa.py && python3 skripty/generuj_seznamy.py && python3 skripty/slovnicek.py"
  selhalo+=("vygenerované soubory nejsou aktuální")
else
  echo "OK"
fi
echo "::endgroup::"

if [ ${#selhalo[@]} -gt 0 ]; then
  echo "Selhalo:" >&2; printf '  - %s\n' "${selhalo[@]}" >&2; exit 1
fi
echo "Všechny kontroly prošly."
