#!/usr/bin/env bash
# Pushne lokální commity do main při souběžné práci více vláken.
# Při konfliktu ve vygenerovaných souborech (DIAGRAM.md, docs/index.html,
# docs/casova-osa.md a přehledy pro stavebníka) je přegeneruje a pokračuje.
# Použití: skripty/pushni.sh [pocet_pokusu]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
pokusy=${1:-5}
SEZNAMY="docs/kontrolni-seznam.md docs/registr-dokumentu.md docs/lhuty-a-poplatky.md docs/pozor-na.md docs/varianty.md docs/slovnicek.md"
GENEROVANE="DIAGRAM.md docs/index.html docs/casova-osa.md $SEZNAMY"
for i in $(seq 1 "$pokusy"); do
  git fetch -q origin main
  if ! git rebase -q origin/main; then
    konflikty=$(git diff --name-only --diff-filter=U)
    jine=$(echo "$konflikty" | grep -v -x -e DIAGRAM.md -e docs/index.html -e docs/casova-osa.md $(printf -- '-e %s ' $SEZNAMY) || true)
    if [ -z "$jine" ]; then
      git checkout -q --theirs -- $konflikty || true
      python3 skripty/generuj_diagram.py >/dev/null
      python3 skripty/generuj_web.py >/dev/null
      python3 skripty/casova_osa.py >/dev/null
      python3 skripty/generuj_seznamy.py --tise >/dev/null
      python3 skripty/varianty.py >/dev/null
      python3 skripty/slovnicek.py >/dev/null
      git add $GENEROVANE
      GIT_EDITOR=true git rebase --continue
    else
      echo "Konflikt mimo vygenerované soubory: $jine – vyřeš ručně (git rebase --abort pro návrat)." >&2
      exit 1
    fi
  fi
  python3 skripty/generuj_diagram.py --kontrola >/dev/null
  python3 skripty/generuj_diagram.py >/dev/null
  python3 skripty/generuj_web.py >/dev/null
  python3 skripty/casova_osa.py >/dev/null
  python3 skripty/generuj_seznamy.py --tise >/dev/null
  python3 skripty/varianty.py >/dev/null
  python3 skripty/slovnicek.py >/dev/null
  if [ -n "$(git status --porcelain -- $GENEROVANE)" ]; then
    git add $GENEROVANE
    git commit -q -m "Přegenerovat DIAGRAM.md, webovou verzi, časovou osu a přehledy" -- $GENEROVANE
  fi
  if git push -q origin HEAD:main; then
    echo "Pushnuto (pokus $i)."; exit 0
  fi
  sleep $((i * 3))
done
echo "Push se nepodařil ani po $pokusy pokusech." >&2
exit 1
