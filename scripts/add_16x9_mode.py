#!/usr/bin/env python3
r"""
add_16x9_mode.py — Adds 16:9 widescreen presentation mode (320mm x 180mm) to:
  1. common/hw_binder.sty  (\ifslidesmode geometry + vertical fit)
  2. common/binder.mk      (slides target -> <track>_16x9.pdf)
  3. scripts/build_master.py (--mode slides -> dist/huawei-all-tracks_16x9.pdf)
  4. Root Makefile         (make slides, make master-slides, make release)
"""

from pathlib import Path
import re

ROOT = Path.cwd()

# ------------------------------------------------------------------------------
# 1. Patch common/hw_binder.sty
# ------------------------------------------------------------------------------
SLIDES_STY_HOOK = r"""
% ---- 16:9 Widescreen Presentation Mode (320mm x 180mm) -----------------------
\@ifundefined{ifslidesmode}{\newif\ifslidesmode\slidesmodefalse}{}
\ifslidesmode
  \geometry{paperwidth=320mm, paperheight=180mm, left=0.85cm, right=1.45cm, top=0.65cm, bottom=0.65cm, includefoot=false}
  \renewcommand{\hwTabStyle}[4]{%
    \fontsize{\fpeval{0.92*(#1)}}{\fpeval{0.90*(#2)}}\selectfont
    \renewcommand{\arraystretch}{\fpeval{0.90*(#3)}}%
    \setlength{\tabcolsep}{#4}%
  }
\fi
"""

sty = ROOT / "common/hw_binder.sty"
txt = sty.read_text(encoding="utf-8")
if "ifslidesmode" not in txt:
    if r"\endinput" in txt:
        txt = txt.replace(r"\endinput", SLIDES_STY_HOOK + "\n\\endinput", 1)
    else:
        txt = txt + "\n" + SLIDES_STY_HOOK
    sty.write_text(txt, encoding="utf-8", newline="\n")
    print(" [OK] Patched common/hw_binder.sty with \\ifslidesmode (16:9)")
else:
    print(" [SKIP] common/hw_binder.sty already has \\ifslidesmode")

# ------------------------------------------------------------------------------
# 2. Patch common/binder.mk
# ------------------------------------------------------------------------------
bmk = ROOT / "common/binder.mk"
btxt = bmk.read_text(encoding="utf-8")
if "PDF_SLIDES" not in btxt:
    btxt = btxt.replace(
        "PDF_PORTRAIT_DUPLEX := $(TRACK_SLUG)_portrait_duplex.pdf",
        "PDF_PORTRAIT_DUPLEX := $(TRACK_SLUG)_portrait_duplex.pdf\nPDF_SLIDES          := $(TRACK_SLUG)_16x9.pdf",
        1,
    )
    btxt = btxt.replace(
        ".PHONY: all simplex duplex portrait portrait-duplex all-variants",
        ".PHONY: all simplex duplex portrait portrait-duplex slides all-variants",
        1,
    )
    slides_rule = """
slides:
\t@mkdir -p tikzcache
\t@echo "==> Pass 1 ($(TRACK_SLUG) 16:9 presentation)"
\t@$(PDFLATEX) "\\newif\\ifslidesmode\\slidesmodetrue\\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
\t@echo "==> Pass 2 ($(TRACK_SLUG) 16:9 presentation)"
\t@$(PDFLATEX) "\\newif\\ifslidesmode\\slidesmodetrue\\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
\t@cp -f main.pdf "$(PDF_SLIDES)"
\t@echo "Built $(PDF_SLIDES)"

all-variants: simplex duplex portrait portrait-duplex slides"""
    btxt = btxt.replace("all-variants: simplex duplex portrait portrait-duplex", slides_rule.lstrip("\n"), 1)
    btxt = btxt.replace(
        '"$(PDF_PORTRAIT_DUPLEX)"',
        '"$(PDF_PORTRAIT_DUPLEX)" "$(PDF_SLIDES)"',
        1,
    )
    bmk.write_text(btxt, encoding="utf-8", newline="\n")
    print(" [OK] Patched common/binder.mk with slides target (<track>_16x9.pdf)")
else:
    print(" [SKIP] common/binder.mk already has slides target")

# ------------------------------------------------------------------------------
# 3. Patch scripts/build_master.py
# ------------------------------------------------------------------------------
bm = ROOT / "scripts/build_master.py"
mtxt = bm.read_text(encoding="utf-8")
if '"slides"' not in mtxt:
    mtxt = mtxt.replace(
        '"portrait-duplex": ("_portrait_duplex", "huawei-all-tracks_portrait_duplex.pdf", "portrait"),',
        '"portrait-duplex": ("_portrait_duplex", "huawei-all-tracks_portrait_duplex.pdf", "portrait"),\n'
        '    "slides":          ("_16x9",            "huawei-all-tracks_16x9.pdf",            "slides"),',
        1,
    )
    mtxt = mtxt.replace(
        'doc_opts = "10pt,a4paper,landscape" if orient == "landscape" else "10pt,a4paper"',
        'doc_opts = "10pt,a4paper,landscape" if orient in ("landscape", "slides") else "10pt,a4paper"',
        1,
    )
    mtxt = mtxt.replace(
        r'\usepackage[margin=1.1cm]{{geometry}}',
        '{geom_pkg}',
        1,
    )
    mtxt = mtxt.replace(
        '    duplex_blank =',
        '    geom_pkg = r"\\usepackage[paperwidth=320mm,paperheight=180mm,margin=0.9cm]{geometry}" if orient == "slides" else r"\\usepackage[margin=1.1cm]{geometry}"\n    duplex_blank =',
        1,
    )
    bm.write_text(mtxt, encoding="utf-8", newline="\n")
    print(" [OK] Patched scripts/build_master.py with --mode slides (16:9)")
else:
    print(" [SKIP] scripts/build_master.py already has slides mode")

# ------------------------------------------------------------------------------
# 4. Patch Root Makefile
# ------------------------------------------------------------------------------
rmk = ROOT / "Makefile"
rtxt = rmk.read_text(encoding="utf-8")
if "master-slides" not in rtxt:
    rtxt = rtxt.replace(
        ".PHONY: all simplex duplex portrait portrait-duplex master master-portrait release",
        ".PHONY: all simplex duplex portrait portrait-duplex slides master master-portrait master-slides release",
        1,
    )
    slides_make = """
slides:
\t@mkdir -p $(DIST_DIR)
\t@for t in $(TRACKS); do \\
\t  echo ">>> [16:9 SLIDES] $$t"; \\
\t  $(MAKE) -C binders/$$t slides && cp -f binders/$$t/$${t}_16x9.pdf $(DIST_DIR)/; \\
\tdone

master-slides: slides
\t@python3 scripts/build_master.py --mode slides

release: master master-portrait master-slides"""
    rtxt = rtxt.replace("release: master master-portrait", slides_make.lstrip("\n"), 1)
    rmk.write_text(rtxt, encoding="utf-8", newline="\n")
    print(" [OK] Patched root Makefile with slides & master-slides targets")
else:
    print(" [SKIP] root Makefile already has master-slides")

print("\nDone! Test with: make -C binders/hcia-ct slides")

