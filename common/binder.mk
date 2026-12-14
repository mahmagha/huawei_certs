# ==============================================================================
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
PDF_SLIDES          := $(TRACK_SLUG)_16x9.pdf

.PHONY: all simplex duplex portrait portrait-duplex slides all-variants verify png-audit clean clean-cache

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

slides:
	@mkdir -p tikzcache
	@echo "==> Pass 1 ($(TRACK_SLUG) 16:9 presentation)"
	@$(PDFLATEX) "\newif\ifslidesmode\slidesmodetrue\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@echo "==> Pass 2 ($(TRACK_SLUG) 16:9 presentation)"
	@$(PDFLATEX) "\newif\ifslidesmode\slidesmodetrue\input{main.tex}" >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }
	@cp -f main.pdf "$(PDF_SLIDES)"
	@echo "Built $(PDF_SLIDES)"

all-variants: simplex duplex portrait portrait-duplex slides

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
	       "$(PDF_SIMPLEX)" "$(PDF_DUPLEX)" "$(PDF_PORTRAIT)" "$(PDF_PORTRAIT_DUPLEX)" "$(PDF_SLIDES)"
	@rm -rf tikzcache audit_png
