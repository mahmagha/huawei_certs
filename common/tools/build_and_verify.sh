#!/usr/bin/env bash
set -euo pipefail

TRACK_SLUG="$(basename "$PWD")"
TRACK_NAME="${TRACK_NAME:-${TRACK_SLUG}}"
EXPECTED_PAGES="${EXPECTED_PAGES:-}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "================================================================"
echo " ${TRACK_NAME} — Pre-Flight & Build Audit"
echo "================================================================"

echo "[1/5] Running pre-flight LaTeX hygiene validator..."
python3 "${SCRIPT_DIR}/validate_tex.py"

echo "[2/5] Clearing TikZ external cache and building duplex ${TRACK_SLUG}_duplex.pdf..."
make clean-cache
make duplex

echo "[3/5] Building simplex ${TRACK_SLUG}.pdf (reusing tikzcache/)..."
make

echo "[4/5] Auditing PDF page counts..."
for f in "${TRACK_SLUG}.pdf" "${TRACK_SLUG}_duplex.pdf"; do
  if command -v pdfinfo >/dev/null 2>&1; then
    PAGES=$(pdfinfo "$f" | awk '/^Pages:/ {print $2}')
    echo " -> $f: $PAGES pages"
    if [ -n "${EXPECTED_PAGES}" ] && [ "$PAGES" != "${EXPECTED_PAGES}" ]; then
      echo " [WARN] Expected ${EXPECTED_PAGES} pages in $f, got $PAGES!"
    fi
  else
    echo " -> $f built (install poppler-utils for pdfinfo check)"
  fi
done

echo "[5/5] Auditing main.log for Overfull boxes and unresolved references..."
OVERFULL_H=$(grep -c "Overfull \\\\hbox" main.log || true)
OVERFULL_V=$(grep -c "Overfull \\\\vbox" main.log || true)
UNDEF_REF=$(grep -cE "Undefined|Page [0-9]* of \?\?" main.log || true)
echo " -> Overfull \hbox count : $OVERFULL_H"
echo " -> Overfull \vbox count : $OVERFULL_V"
echo " -> Unresolved refs/??   : $UNDEF_REF"

if [ "$OVERFULL_H" -gt 0 ]; then
  echo "--- Overfull \hbox details ---"
  grep -n "Overfull \\\\hbox" main.log | head -n 20
fi
if [ "$OVERFULL_V" -gt 0 ]; then
  echo "--- Overfull \vbox details ---"
  grep -n "Overfull \\\\vbox" main.log | head -n 20
fi

echo "Done."
