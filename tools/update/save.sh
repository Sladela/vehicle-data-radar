#!/bin/bash
# Saves the changed files in the project.   bash save.sh "<message>" <folders>
m="$1"; shift
git config user.name "Vehicle Data Radar"
git config user.email "vehicle-data-radar@users.noreply.github.com"
git add "$@"
git diff --cached --quiet && { echo "nothing new"; exit 0; }
git commit -qm "$m"
git stash -uq 2>/dev/null
for i in 1 2 3 4 5; do git pull --rebase -q && git push -q && exit 0; sleep $((i*7)); done
exit 1
