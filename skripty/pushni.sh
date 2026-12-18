#!/usr/bin/env bash
# Pushne lokální commity do main při souběžné práci více vláken.
# Při konfliktu v DIAGRAM.md (vygenerovaný soubor) ho přegeneruje a pokračuje.
# Použití: skripty/pushni.sh [pocet_pokusu]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
pokusy=${1:-5}
for i in $(seq 1 "$pokusy"); do
  git fetch -q origin main
  if ! git rebase -q origin/main; then
    konflikty=$(git diff --name-only --diff-filter=U)
    if [ "$konflikty" = "DIAGRAM.md" ]; then
      git checkout -q --theirs DIAGRAM.md || true
      python3 skripty/generuj_diagram.py >/dev/null
      git add DIAGRAM.md
      GIT_EDITOR=true git rebase --continue
    else
      echo "Konflikt mimo DIAGRAM.md: $konflikty – vyřeš ručně (git rebase --abort pro návrat)." >&2
      exit 1
    fi
  fi
  python3 skripty/generuj_diagram.py --kontrola >/dev/null
  python3 skripty/generuj_diagram.py >/dev/null
  if ! git diff --quiet DIAGRAM.md; then
    git commit -q -m "Přegenerovat DIAGRAM.md" DIAGRAM.md
  fi
  if git push -q origin HEAD:main; then
    echo "Pushnuto (pokus $i)."; exit 0
  fi
  sleep $((i * 3))
done
echo "Push se nepodařil ani po $pokusy pokusech." >&2
exit 1
