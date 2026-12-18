#!/usr/bin/env bash
# Spustí všechny kontroly průvodce. Návratový kód 1, pokud některá selže.
#   skripty/kontroly.sh            # formát, návaznosti, odkazy (odkazy z cache max. 24 h)
#   skripty/kontroly.sh --bez-site # bez kontroly odkazů (offline, rychlé)
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"
chyba=0
echo "== Formát kroků a závislosti (generuj_diagram.py --kontrola)"
python3 skripty/generuj_diagram.py --kontrola || chyba=1
echo "== Návaznosti vstupů a výstupů (navaznosti.py)"
python3 skripty/navaznosti.py || chyba=1
echo "== Varianty (varianty.py --kontrola)"
python3 skripty/varianty.py --kontrola || chyba=1
if [ "${1:-}" != "--bez-site" ]; then
  echo "== Dostupnost odkazů (kontrola_odkazu.py)"
  python3 skripty/kontrola_odkazu.py --cache 24 || chyba=1
fi
exit $chyba
