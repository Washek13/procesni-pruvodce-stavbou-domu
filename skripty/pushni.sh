#!/usr/bin/env bash
# Pushne lokální commity do main při souběžné práci více vláken.
# Při konfliktu ve vygenerovaných souborech (DIAGRAM.md, docs/index.html,
# docs/casova-osa.md) je přegeneruje a pokračuje.
# Použití: skripty/pushni.sh [pocet_pokusu]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
pokusy=${1:-5}
for i in $(seq 1 "$pokusy"); do
  git fetch -q origin main
  if ! git rebase -q origin/main; then
    konflikty=$(git diff --name-only --diff-filter=U)
    jine=$(echo "$konflikty" | grep -v -x -e DIAGRAM.md -e docs/index.html -e docs/casova-osa.md || true)
    if [ -z "$jine" ]; then
      git checkout -q --theirs -- $konflikty || true
      python3 skripty/generuj_diagram.py >/dev/null
      python3 skripty/generuj_web.py >/dev/null
      python3 skripty/casova_osa.py >/dev/null
      git add DIAGRAM.md docs/index.html docs/casova-osa.md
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
  if [ -n "$(git status --porcelain -- DIAGRAM.md docs/index.html docs/casova-osa.md)" ]; then
    git add DIAGRAM.md docs/index.html docs/casova-osa.md
    git commit -q -m "Přegenerovat DIAGRAM.md, webovou verzi a časovou osu" -- DIAGRAM.md docs/index.html docs/casova-osa.md
  fi
  if git push -q origin HEAD:main; then
    echo "Pushnuto (pokus $i)."; exit 0
  fi
  sleep $((i * 3))
done
echo "Push se nepodařil ani po $pokusy pokusech." >&2
exit 1
