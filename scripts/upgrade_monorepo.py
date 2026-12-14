#!/usr/bin/env python3
r"""
upgrade_monorepo.py — Upgrades mahmagha/huawei_certs with:
  1. Track-named PDF outputs (<track>.pdf, <track>_duplex.pdf, etc.)
  2. Portrait & Landscape compilation (simplex & duplex) via \ifportraitmode
  3. Comprehensive 16-track Master PDF builder (scripts/build_master.py)
  4. Root Makefile with all / portrait / master / release / verify-all targets

Usage:
    mkdir -p ~/Projects/huawei/scripts
    cd ~/Projects/huawei
    python3 scripts/upgrade_monorepo.py
"""

from pathlib import Path
import re

ROOT = Path.cwd()
COMMON = ROOT / "common"
SCRIPTS = ROOT / "scripts"
BINDERS = ROOT / "binders"

TRACK_ORDER = [
    ("HCIA", "hcia-datacom",       "HCIA-Datacom V1.0 / V2.0"),
    ("HCIA", "hcia-ct",            "HCIA-CT V1.0 (Communication Technology)"),
    ("HCIP", "hcip-core",          "HCIP-Datacom-Core Technology (H12-821)"),
    ("HCIP", "hcip-arst",          "HCIP-Datacom-Advanced Routing & Switching (H12-831)"),
    ("HCIP", "hcip-campus",        "HCIP-Datacom-Campus Network Planning & Deployment (H12-841)"),
    ("HCIP", "hcip-wan",           "HCIP-Datacom-WAN Planning & Deployment (H12-871)"),
    ("HCIP", "hcip-dcn",           "HCIP-Data Center Network"),
    ("HCIP", "hcip-sdwan",         "HCIP-Datacom-SD-WAN Planning & Deployment"),
    ("HCIP", "hcip-netauto",       "HCIP-Datacom-Network Automation Developer"),
    ("HCIP", "hcip-ensd",          "HCIP-Datacom-Enterprise Network Solution Design"),
    ("HCIP", "hcip-sa",            "HCIP-Datacom Solution Architect V1.0"),
    ("HCIP", "hcip-carrier-ip",    "HCIP-Datacom-Carrier IP Bearer V1.0"),
    ("HCIP", "hcip-carrier-cloud", "HCIP-Datacom-Carrier Cloud Bearer V1.0"),
    ("HCIE", "hcie-datacom",       "HCIE-Datacom V1.0 (H12-891 / H12-892)"),
    ("HCIE", "hcie-dcn",           "HCIE-Data Center Network V1.0"),
    ("HCIE", "hcie-carrier",       "HCIE-Datacom-Carrier V1.0"),
]

# ------------------------------------------------------------------------------
# 1. Patch common/hw_binder.sty for \ifportraitmode
# ------------------------------------------------------------------------------
PORTRAIT_STY_HOOK = r"""
% ---- Portrait Mode Support (injected by upgrade_monorepo.py) -----------------
\makeatletter
\@ifundefined{ifportraitmode}{\newif\ifportraitmode\portraitmodefalse}{}
\makeatother
\ifportraitmode
  \ifduplexprint
    \geometry{a4paper, portrait, inner=1.1cm, outer=0.75cm, top=0.95cm, bottom=0.95cm, includefoot=false}
  \else
    \geometry{a4paper, portrait, left=0.80cm, right=0.80cm, top=0.95cm, bottom=0.95cm, includefoot=false}
  \fi
  \renewcommand{\hwTabStyle}[4]{%
    \fontsize{\fpeval{0.82*(#1)}}{\fpeval{0.82*(#2)}}\selectfont
    \renewcommand{\arraystretch}{#3}%
    \setlength{\tabcolsep}{\fpeval{0.72*(#4)}pt}%
  }
\fi
"""


def patch_hw_binder_sty() -> None:
    sty = COMMON / "hw_binder.sty"
    if not sty.exists():
        print(" [WARN] common/hw_binder.sty not found — skipping style patch")
        return
    txt = sty.read_text(encoding="utf-8")
    if "Portrait Mode Support" in txt:
        print(" [SKIP] common/hw_binder.sty already has portrait support")
        return
    if r"\endinput" in txt:
        txt = txt.replace(r"\endinput", PORTRAIT_STY_HOOK + "\n\\endinput", 1)
    else:
        txt = txt + "\n" + PORTRAIT_STY_HOOK
    sty.write_text(txt, encoding="utf-8", newline="\n")
    print(" [OK] Patched common/hw_binder.sty with \\ifportraitmode")


# ------------------------------------------------------------------------------
# 2. Patch all binders/*/main.tex to honor \ifportraitmode
# ------------------------------------------------------------------------------
def patch_all_main_tex() -> None:
    patched = 0
    for _, slug, _ in TRACK_ORDER:
        m = BINDERS / slug / "main.tex"
        if not m.exists():
            continue
        txt = m.read_text(encoding="utf-8")
        if "ifportraitmode" in txt:
            continue
        old_block = r"\@ifundefined{ifduplexprint}{\newif\ifduplexprint\duplexprintfalse}{}"
        new_block = (
            old_block
            + "\n"
            + r"\@ifundefined{ifportraitmode}{\newif\ifportraitmode\portraitmodefalse}{}"
        )
        txt = txt.replace(old_block, new_block, 1)
        txt = txt.replace(
            r"\documentclass[10pt,a4paper,landscape]{article}",
            "\\ifportraitmode\n  \\documentclass[10pt,a4paper]{article}\n\\else\n  \\documentclass[10pt,a4paper,landscape]{article}\n\\fi",
            1,
        )
        m.write_text(txt, encoding="utf-8", newline="\n")
        patched += 1
    print(f" [OK] Patched {patched} binders/*/main.tex files for portrait/landscape")


# ------------------------------------------------------------------------------
# 3. Update common/binder.mk for track-named outputs + portrait/duplex targets
# ------------------------------------------------------------------------------
BINDER_MK = r"""# ==============================================================================
# common/binder.mk — Shared Build & Audit Engine for All 16 Huawei Binders
# Outputs track-named PDFs:
#   <track>.pdf                  (Landscape Simplex — default)
#   <track>_duplex.pdf           (Landscape Duplex)
#   <track>_portrait.pdf         (Portrait Simplex)
#   <track>_portrait_duplex.pdf  (Portrait Duplex)
# ==============================================================================

SHELL := /bin/bash
TRACK_SLUG := $(notdir $(CURDIR))
COMMON_DIR := ../../common
VALIDATOR  := $(COMMON_DIR)/validate_tex.py

TEXINPUTS_ENV := TEXINPUTS="$(COMMON_DIR)//:"
PDFLATEX      := $(TEXINPUTS_ENV) pdflatex -shell-escape -halt-on-error -interaction=nonstopmode

PDF_SIMPLEX         := $(TRACK_SLUG).pdf
PDF_DUPLEX          := $(TRACK_SLUG)_duplex.pdf
PDF_PORTRAIT        := $(TRACK_SLUG)_portrait.pdf
PDF_PORTRAIT_DUPLEX := $(TRACK_SLUG)_portrait_duplex.pdf

.PHONY: all simplex duplex portrait portrait-duplex all-variants verify png-audit clean clean-cache

all: simplex

simplex:
	@mkdir -p tikzcache
	@echo "==> Pass 1 ($(TRACK_SLUG) landscape simplex)"
	@$(PDFLATEX) "\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@echo "==> Pass 2 ($(TRACK_SLUG) landscape simplex)"
	@$(PDFLATEX) "\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@cp -f main.pdf "$(PDF_SIMPLEX)"
	@echo "Built $(PDF_SIMPLEX)"

duplex:
	@mkdir -p tikzcache
	@echo "==> Pass 1 ($(TRACK_SLUG) landscape duplex)"
	@$(PDFLATEX) "\newif\ifduplexprint\duplexprinttrue\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@echo "==> Pass 2 ($(TRACK_SLUG) landscape duplex)"
	@$(PDFLATEX) "\newif\ifduplexprint\duplexprinttrue\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@cp -f main.pdf "$(PDF_DUPLEX)"
	@echo "Built $(PDF_DUPLEX)"

portrait:
	@mkdir -p tikzcache
	@echo "==> Pass 1 ($(TRACK_SLUG) portrait simplex)"
	@$(PDFLATEX) "\newif\ifportraitmode\portraitmodetrue\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@echo "==> Pass 2 ($(TRACK_SLUG) portrait simplex)"
	@$(PDFLATEX) "\newif\ifportraitmode\portraitmodetrue\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@cp -f main.pdf "$(PDF_PORTRAIT)"
	@echo "Built $(PDF_PORTRAIT)"

portrait-duplex:
	@mkdir -p tikzcache
	@echo "==> Pass 1 ($(TRACK_SLUG) portrait duplex)"
	@$(PDFLATEX) "\newif\ifportraitmode\portraitmodetrue\newif\ifduplexprint\duplexprinttrue\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@echo "==> Pass 2 ($(TRACK_SLUG) portrait duplex)"
	@$(PDFLATEX) "\newif\ifportraitmode\portraitmodetrue\newif\ifduplexprint\duplexprinttrue\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@cp -f main.pdf "$(PDF_PORTRAIT_DUPLEX)"
	@echo "Built $(PDF_PORTRAIT_DUPLEX)"

all-variants: simplex duplex portrait portrait-duplex

verify:
	@echo "================================================================"
	@echo " $(TRACK_NAME) — Pre-Flight & Build Audit"
	@echo "================================================================"
	@echo "[1/5] Running pre-flight LaTeX hygiene validator..."
	@python3 "$(VALIDATOR)" .
	@echo "[2/5] Clearing TikZ external cache and building duplex $(PDF_DUPLEX)..."
	@$(MAKE) clean-cache
	@$(MAKE) duplex
	@echo "[3/5] Building simplex $(PDF_SIMPLEX) (reusing tikzcache/)..."
	@$(MAKE) simplex
	@echo "[4/5] Auditing PDF page counts..."
	@P_SIM=$$(pdfinfo "$(PDF_SIMPLEX)" | awk '/^Pages:/ {print $$2}'); \
	 P_DUP=$$(pdfinfo "$(PDF_DUPLEX)"  | awk '/^Pages:/ {print $$2}'); \
	 echo " -> $(PDF_SIMPLEX): $$P_SIM pages"; \
	 echo " -> $(PDF_DUPLEX): $$P_DUP pages"; \
	 if [ "$$P_SIM" != "$(EXPECTED_PAGES)" ] || [ "$$P_DUP" != "$(EXPECTED_PAGES)" ]; then \
	   echo "ERROR: Expected $(EXPECTED_PAGES) pages!"; exit 1; \
	 fi
	@echo "[5/5] Auditing main.log for Overfull boxes and unresolved references..."
	@OH=$$(grep -c "Overfull \\\\hbox" main.log || true); \
	 OV=$$(grep -c "Overfull \\\\vbox" main.log || true); \
	 UR=$$(grep -c "undefined on input line\|Reference .* undefined" main.log || true); \
	 echo " -> Overfull \\hbox count : $$OH"; \
	 echo " -> Overfull \\vbox count : $$OV"; \
	 echo " -> Unresolved refs/??   : $$UR"
	@echo "Done."

png-audit:
	@mkdir -p audit_png
	@rm -f audit_png/*.png
	@pdftoppm -png -r 150 "$(PDF_SIMPLEX)" audit_png/page
	@echo "Rendered PNG audit sheets to audit_png/"

clean-cache:
	@rm -rf tikzcache/*
	@echo "Cleared tikzcache/"

clean:
	@rm -f *.aux *.log *.out *.toc *.auxlock *.dpth *.md5 main.pdf \
	       "$(PDF_SIMPLEX)" "$(PDF_DUPLEX)" "$(PDF_PORTRAIT)" "$(PDF_PORTRAIT_DUPLEX)"
	@rm -rf tikzcache audit_png
"""


def write_binder_mk() -> None:
    (COMMON / "binder.mk").write_text(BINDER_MK.lstrip("\n"), encoding="utf-8", newline="\n")
    print(" [OK] Updated common/binder.mk (track-named outputs + portrait/duplex)")


# ------------------------------------------------------------------------------
# 4. Create scripts/build_master.py (Comprehensive 16-Track Master PDF)
# ------------------------------------------------------------------------------
BUILD_MASTER_PY = r'''#!/usr/bin/env python3
r"""
build_master.py — Builds the comprehensive 16-track Huawei Datacom & CT Master PDF
with a Cover Page, clickable Master Table of Contents, and PDF outline bookmarks.

Usage:
    python3 scripts/build_master.py --mode simplex          # dist/huawei-all-tracks.pdf
    python3 scripts/build_master.py --mode duplex           # dist/huawei-all-tracks_duplex.pdf
    python3 scripts/build_master.py --mode portrait         # dist/huawei-all-tracks_portrait.pdf
    python3 scripts/build_master.py --mode portrait-duplex  # dist/huawei-all-tracks_portrait_duplex.pdf
"""

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BINDERS = ROOT / "binders"
DIST = ROOT / "dist"
BUILD = ROOT / ".master_build"

TRACKS = [
    ("HCIA", "hcia-datacom",       "HCIA-Datacom V1.0 / V2.0"),
    ("HCIA", "hcia-ct",            "HCIA-CT V1.0 (Communication Technology)"),
    ("HCIP", "hcip-core",          "HCIP-Datacom-Core Technology (H12-821)"),
    ("HCIP", "hcip-arst",          "HCIP-Datacom-Advanced Routing \\& Switching (H12-831)"),
    ("HCIP", "hcip-campus",        "HCIP-Datacom-Campus Network Planning \\& Deployment (H12-841)"),
    ("HCIP", "hcip-wan",           "HCIP-Datacom-WAN Planning \\& Deployment (H12-871)"),
    ("HCIP", "hcip-dcn",           "HCIP-Data Center Network"),
    ("HCIP", "hcip-sdwan",         "HCIP-Datacom-SD-WAN Planning \\& Deployment"),
    ("HCIP", "hcip-netauto",       "HCIP-Datacom-Network Automation Developer"),
    ("HCIP", "hcip-ensd",          "HCIP-Datacom-Enterprise Network Solution Design"),
    ("HCIP", "hcip-sa",            "HCIP-Datacom Solution Architect V1.0"),
    ("HCIP", "hcip-carrier-ip",    "HCIP-Datacom-Carrier IP Bearer V1.0"),
    ("HCIP", "hcip-carrier-cloud", "HCIP-Datacom-Carrier Cloud Bearer V1.0"),
    ("HCIE", "hcie-datacom",       "HCIE-Datacom V1.0 (H12-891 / H12-892)"),
    ("HCIE", "hcie-dcn",           "HCIE-Data Center Network V1.0"),
    ("HCIE", "hcie-carrier",       "HCIE-Datacom-Carrier V1.0"),
]

MODE_MAP = {
    "simplex":         ("",                 "huawei-all-tracks.pdf",                 "landscape"),
    "duplex":          ("_duplex",          "huawei-all-tracks_duplex.pdf",          "landscape"),
    "portrait":        ("_portrait",        "huawei-all-tracks_portrait.pdf",        "portrait"),
    "portrait-duplex": ("_portrait_duplex", "huawei-all-tracks_portrait_duplex.pdf", "portrait"),
}


def get_pages(pdf: Path) -> int:
    out = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":")[1].strip())
    return 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=list(MODE_MAP.keys()), default="simplex")
    args = ap.parse_args()

    suffix, out_name, orient = MODE_MAP[args.mode]
    DIST.mkdir(exist_ok=True)
    BUILD.mkdir(exist_ok=True)

    # Verify all 16 PDFs exist and count pages
    entries = []
    cur_page = 3 if "duplex" in args.mode else 2  # Cover/TOC takes 1 page (+ blank back in duplex)
    for level, slug, title in TRACKS:
        pdf_path = BINDERS / slug / f"{slug}{suffix}.pdf"
        if not pdf_path.exists():
            raise SystemExit(f"ERROR: Missing {pdf_path}. Run 'make {args.mode}' first.")
        pages = get_pages(pdf_path)
        entries.append((level, slug, title, pdf_path.resolve(), cur_page, pages))
        cur_page += pages

    total_pages = cur_page - 1
    doc_opts = "10pt,a4paper,landscape" if orient == "landscape" else "10pt,a4paper"

    rows = []
    for level, slug, title, _, start_p, pages in entries:
        rows.append(
            f"\\textbf{{{level}}} & \\hyperlink{{trk:{slug}}}{{\\textbf{{{title}}}}} & "
            f"\\texttt{{{slug}}} & {pages} & \\hyperlink{{trk:{slug}}}{{p.\\,{start_p}}} \\\\ \\hline"
        )

    includes = []
    for level, slug, title, pdf_path, _, _ in entries:
        bm_title = title.replace(r"\&", "&")
        includes.append(
            f"\\phantomsection\\hypertarget{{trk:{slug}}}{{}}\n"
            f"\\pdfbookmark[1]{{[{level}] {bm_title}}}{{bm:{slug}}}\n"
            f"\\includepdf[pages=-,fitpaper=true]{{{pdf_path.as_posix()}}}\n"
        )

    duplex_blank = "\\clearpage\\thispagestyle{empty}\\mbox{}\\clearpage\n" if "duplex" in args.mode else "\\clearpage\n"

    tex = rf"""\documentclass[{doc_opts}]{{article}}
\usepackage[margin=1.2cm]{{geometry}}
\usepackage{{pdfpages}}
\usepackage{{xcolor}}
\usepackage{{tabularx}}
\usepackage{{hyperref}}
\usepackage{{bookmark}}
\hypersetup{{
  colorlinks=true,
  linkcolor=blue!60!black,
  pdftitle={{Huawei Complete 16-Track Datacom \& CT Reference Compendium}},
  pdfsubject={{All 16 Huawei HCIA / HCIP / HCIE Reference Binders}}
}}
\begin{{document}}
\thispagestyle{{empty}}
\begin{{center}}
  {{\LARGE\bfseries Huawei Complete 16-Track Datacom \& CT Compendium}}\\[4pt]
  {{\normalsize Mode: \texttt{{{args.mode}}} \textbullet\ 16 Certification Tracks \textbullet\ {total_pages} Total Pages}}
\end{{center}}
\vspace{{6pt}}
\renewcommand{{\arraystretch}}{{1.28}}
\footnotesize
\begin{{tabularx}}{{\linewidth}}{{|l|X|l|r|r|}}
  \hline
  \textbf{{Level}} & \textbf{{Certification Track (Click to Jump)}} & \textbf{{Folder}} & \textbf{{Pages}} & \textbf{{Start}} \\ \hline
  {chr(10).join(rows)}
\end{{tabularx}}
{duplex_blank}
{chr(10).join(includes)}
\end{{document}}
"""

    tex_file = BUILD / f"master_{args.mode}.tex"
    tex_file.write_text(tex, encoding="utf-8", newline="\n")

    for p in (1, 2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex_file.name],
            cwd=BUILD,
            check=True,
            stdout=subprocess.DEVNULL,
        )

    out_pdf = DIST / out_name
    out_pdf.write_bytes((BUILD / f"master_{args.mode}.pdf").read_bytes())
    print(f" [OK] Built {out_pdf} ({total_pages} pages)")


if __name__ == "__main__":
    main()
'''


def write_build_master() -> None:
    SCRIPTS.mkdir(exist_ok=True)
    p = SCRIPTS / "build_master.py"
    p.write_text(BUILD_MASTER_PY.lstrip("\n"), encoding="utf-8", newline="\n")
    p.chmod(0o755)
    print(" [OK] Created scripts/build_master.py")


# ------------------------------------------------------------------------------
# 5. Create Root Makefile
# ------------------------------------------------------------------------------
ROOT_MAKEFILE = """# ==============================================================================
# Root Makefile — mahmagha/huawei_certs (All 16 Huawei Datacom & CT Binders)
#
# Common Targets:
#   make all              Build all 16 tracks (Landscape Simplex + Duplex) -> dist/
#   make portrait         Build all 16 tracks (Portrait Simplex + Duplex)  -> dist/
#   make master           Build comprehensive dist/huawei-all-tracks*.pdf (Landscape)
#   make master-portrait  Build comprehensive dist/huawei-all-tracks_portrait*.pdf
#   make release          Build EVERYTHING (16 tracks + Master, all 4 modes) -> dist/
#   make verify-all       Run full pre-flight lint + build audit on all 16 tracks
#   make clean-all        Clean all 16 binders and dist/
# ==============================================================================

SHELL := /bin/bash

TRACKS := \\
  hcia-datacom hcia-ct \\
  hcip-core hcip-arst hcip-campus hcip-wan hcip-dcn hcip-sdwan \\
  hcip-netauto hcip-ensd hcip-sa hcip-carrier-ip hcip-carrier-cloud \\
  hcie-datacom hcie-dcn hcie-carrier

DIST_DIR := dist

.PHONY: all simplex duplex portrait portrait-duplex master master-portrait release verify-all clean-all

all: simplex duplex

simplex:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \\
	  echo ">>> [SIMPLEX] $$t"; \\
	  $(MAKE) -C binders/$$t simplex && cp -f binders/$$t/$$t.pdf $(DIST_DIR)/; \\
	done

duplex:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \\
	  echo ">>> [DUPLEX] $$t"; \\
	  $(MAKE) -C binders/$$t duplex && cp -f binders/$$t/$${t}_duplex.pdf $(DIST_DIR)/; \\
	done

portrait:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \\
	  echo ">>> [PORTRAIT SIMPLEX] $$t"; \\
	  $(MAKE) -C binders/$$t portrait && cp -f binders/$$t/$${t}_portrait.pdf $(DIST_DIR)/; \\
	done

portrait-duplex:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \\
	  echo ">>> [PORTRAIT DUPLEX] $$t"; \\
	  $(MAKE) -C binders/$$t portrait-duplex && cp -f binders/$$t/$${t}_portrait_duplex.pdf $(DIST_DIR)/; \\
	done

master: simplex duplex
	@python3 scripts/build_master.py --mode simplex
	@python3 scripts/build_master.py --mode duplex

master-portrait: portrait portrait-duplex
	@python3 scripts/build_master.py --mode portrait
	@python3 scripts/build_master.py --mode portrait-duplex

release: master master-portrait
	@echo "================================================================"
	@echo " Release Complete! All PDFs exported to $(DIST_DIR)/"
	@echo "================================================================"
	@ls -lh $(DIST_DIR)/*.pdf

verify-all:
	@for t in $(TRACKS); do \\
	  $(MAKE) -C binders/$$t verify || exit 1; \\
	done
	@echo "ALL 16 TRACKS VERIFIED SUCCESSFULLY!"

clean-all:
	@for t in $(TRACKS); do \\
	  $(MAKE) -C binders/$$t clean; \\
	done
	@rm -rf $(DIST_DIR) .master_build
"""


def write_root_makefile() -> None:
    (ROOT / "Makefile").write_text(ROOT_MAKEFILE.lstrip("\n"), encoding="utf-8", newline="\n")
    print(" [OK] Created root Makefile")


def main() -> None:
    patch_hw_binder_sty()
    patch_all_main_tex()
    write_binder_mk()
    write_build_master()
    write_root_makefile()
    print("\nMonorepo upgrade complete! Test with:")
    print("  make -C binders/hcia-ct all-variants")
    print("  make master          # Landscape simplex + duplex (all 16 + master)")
    print("  make master-portrait # Portrait simplex + duplex (all 16 + master)")


if __name__ == "__main__":
    main()
