#!/usr/bin/env bash
set -euo pipefail

echo "============================================================"
echo "  HCIA-Datacom V2.0 Binder — Apply Option A & Verify Build  "
echo "============================================================"

if [ ! -f "main.tex" ] || [ ! -f "Makefile" ]; then
  echo "ERROR: Run this script inside your ~/Projects/hcia project folder." >&2
  exit 1
fi

# 1. Apply Option A (Pages 21-22 + TikZ macros + main.tex/tabs/index patches)
python3 add_v2_pages.py

# 2. Check if main.tex had an extra blank page risk (sec_mgmt_sdn ending with \clearpage)
if tail -n 5 sec_mgmt_sdn.tex | grep -q '\\clearpage'; then
  echo "==> sec_mgmt_sdn.tex already ends with \\clearpage; removing duplicate in main.tex"
  python3 -c '
import pathlib
p = pathlib.Path("main.tex")
s = p.read_text(encoding="utf-8")
s = s.replace("\\input{sec_mgmt_sdn}\n\\clearpage\n\\input{sec_v2_delta}",
              "\\input{sec_mgmt_sdn}\n\\input{sec_v2_delta}")
p.write_text(s, encoding="utf-8")
'
fi

# 3. Clean stale cache entries & build simplex PDF (2-pass via Makefile)
echo "==> Building simplex main.pdf (22 pages)..."
make clean-cache
make

# 4. Verify PDF page count, new TikZ cache artifacts & log cleanliness
echo ""
echo "==================== BUILD VERIFICATION ===================="
if command -v pdfinfo >/dev/null 2>&1; then
  PAGES=$(pdfinfo main.pdf | awk '/^Pages:/ {print $2}')
  echo "  PDF Page Count : ${PAGES} (expected: 22)"
  if [ "${PAGES}" != "22" ]; then
    echo "  WARNING: Page count is ${PAGES} instead of 22! Check for vertical overflow or duplicate \\clearpage."
  fi
else
  echo "  (pdfinfo not installed; check main.log for Output written on main.pdf)"
  grep "Output written on main.pdf" main.log || true
fi

echo "  New TikZ Cache :"
ls -lh tikzcache/fig-spineleafvxlan.pdf tikzcache/fig-troubleshootflow.pdf 2>/dev/null || \
  echo "  WARNING: New TikZ cached PDFs not found in tikzcache/!"

OVERFULL=$(grep -c "Overfull \\\\hbox" main.log || true)
WARNS=$(grep -cE "LaTeX Warning|Package .* Warning" main.log || true)
echo "  Overfull hbox  : ${OVERFULL}"
echo "  LaTeX Warnings : ${WARNS}"
if [ "${OVERFULL}" -gt 0 ]; then
  echo "--- Overfull hbox details ---"
  grep -n "Overfull \\\\hbox" main.log | head -n 15
fi

# 5. Optional duplex build if --duplex passed
if [ "${1:-}" = "--duplex" ]; then
  echo ""
  echo "==> Building 2-sided print edition (main_duplex.pdf)..."
  make duplex
fi
echo "============================================================"
