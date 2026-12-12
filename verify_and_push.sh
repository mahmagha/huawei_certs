#!/usr/bin/env bash
set -euo pipefail

AUTO_PUSH=false
if [ "${1:-}" = "--push" ]; then
  AUTO_PUSH=true
fi

echo "================================================================"
echo " Verifying Migrated Binders (hcip-core & hcia-datacom)"
echo "================================================================"

for slug in hcip-core hcia-datacom; do
  echo ""
  echo ">>> Verifying binders/${slug} ..."
  (cd "binders/${slug}" && make verify)
done

echo ""
echo "================================================================"
echo " Git Status"
echo "================================================================"
git status -s

if [ "$AUTO_PUSH" = false ]; then
  echo ""
  read -r -p "Stage all changes, commit, and push to origin master? [y/N] " reply
  case "$reply" in
    [yY]|[yY][eE][sS]) ;;
    *) echo "Stopped before commit. Push manually when ready."; exit 0 ;;
  esac
fi

git add -A
if git diff --cached --quiet; then
  echo "Nothing new to commit."
else
  git commit -m "Extract shared common/ engine and migrate hcia-datacom + hcip-core"
fi
git push origin master
echo "Pushed to origin master."
