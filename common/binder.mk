# ==============================================================================
# common/binder.mk — Incremental Build & Audit Engine for All 17 Huawei Binders
# Outputs track-named PDFs (rebuilt ONLY when .tex or common/ sources change):
#   <track>.pdf                  (Landscape Simplex — default)
#   <track>_duplex.pdf           (Landscape Duplex)
#   <track>_portrait.pdf         (Portrait Simplex)
#   <track>_portrait_duplex.pdf  (Portrait Duplex)
#   <track>_16x9.pdf             (16:9 Presentation)
# ==============================================================================

SHELL := /bin/bash
TRACK_SLUG := $(notdir $(CURDIR))
COMMON_DIR := ../../common
VALIDATOR  := $(COMMON_DIR)/tools/validate_tex.py

TEXINPUTS_ENV := TEXINPUTS="$(COMMON_DIR)//:"
PDFLATEX      := $(TEXINPUTS_ENV) pdflatex -shell-escape -halt-on-error -interaction=nonstopmode

PDF_SIMPLEX         := $(TRACK_SLUG).pdf
PDF_DUPLEX          := $(TRACK_SLUG)_duplex.pdf
PDF_PORTRAIT        := $(TRACK_SLUG)_portrait.pdf
PDF_PORTRAIT_DUPLEX := $(TRACK_SLUG)_portrait_duplex.pdf
PDF_SLIDES          := $(TRACK_SLUG)_16x9.pdf

TRACK_SRCS  := $(wildcard *.tex)
COMMON_SRCS := $(wildcard $(COMMON_DIR)/*.sty) $(COMMON_DIR)/binder.mk
DEPS        := $(TRACK_SRCS) $(COMMON_SRCS)

define build_variant
	@mkdir -p tikzcache
	@( \
	  flock -x 9; \
	  rm -f main.aux main.out; \
	  echo "==> Pass 1 ($(TRACK_SLUG) $(1))"; \
	  $(PDFLATEX) -draftmode '$(2)' >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }; \
	  refs=$$(grep -E 'newlabel|settotalpages' main.aux | md5sum); \
	  echo "==> Pass 2 ($(TRACK_SLUG) $(1))"; \
	  $(PDFLATEX) '$(2)' >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }; \
	  if [ "$$refs" != "$$(grep -E 'newlabel|settotalpages' main.aux | md5sum)" ]; then \
	    echo "==> Pass 3 ($(TRACK_SLUG) $(1)): page references changed"; \
	    $(PDFLATEX) '$(2)' >/dev/null || { echo "Build failed — tail of main.log:"; tail -n 35 main.log; exit 1; }; \
	  fi; \
	  cp -f main.log "$(basename $(3)).log"; \
	  cp -f main.pdf "$(3)"; \
	  echo "Built $(3)"; \
	) 9>.build.lock
endef

.PHONY: all simplex duplex portrait portrait-duplex slides all-variants check verify png-audit clean clean-cache

all: simplex

simplex: $(PDF_SIMPLEX)
duplex: $(PDF_DUPLEX)
portrait: $(PDF_PORTRAIT)
portrait-duplex: $(PDF_PORTRAIT_DUPLEX)
slides: $(PDF_SLIDES)
all-variants: $(PDF_SIMPLEX) $(PDF_DUPLEX) $(PDF_PORTRAIT) $(PDF_PORTRAIT_DUPLEX) $(PDF_SLIDES)

$(PDF_SIMPLEX): $(DEPS)
	$(call build_variant,landscape simplex,\input{main.tex},$@)

$(PDF_DUPLEX): $(DEPS)
	$(call build_variant,landscape duplex,\newif\ifduplexprint\duplexprinttrue\input{main.tex},$@)

$(PDF_PORTRAIT): $(DEPS)
	$(call build_variant,portrait simplex,\newif\ifportraitmode\portraitmodetrue\input{main.tex},$@)

$(PDF_PORTRAIT_DUPLEX): $(DEPS)
	$(call build_variant,portrait duplex,\newif\ifportraitmode\portraitmodetrue\newif\ifduplexprint\duplexprinttrue\input{main.tex},$@)

$(PDF_SLIDES): $(DEPS)
	$(call build_variant,16:9 presentation,\newif\ifslidesmode\slidesmodetrue\input{main.tex},$@)

# Audit the already-built variants: lint, page counts, overfull boxes, references
check:
	@python3 "$(VALIDATOR)" .
	@fail=0; \
	 audit() { \
	   pages=$$(pdfinfo "$$1" | awk '/^Pages:/ {print $$2}'); \
	   log="$${1%.pdf}.log"; \
	   [ -f "$$log" ] || { echo "ERROR: $$log missing, rebuild $$1"; fail=1; return; }; \
	   oh=$$(grep -c "^Overfull .hbox" "$$log"); \
	   ov=$$(grep -c "^Overfull .vbox" "$$log"); \
	   ur=$$(grep -cE "undefined on input line|There were undefined references" "$$log"); \
	   printf ' -> %-40s %3s pages, overfull h/v %s/%s, undefined refs %s\n' "$$1" "$$pages" "$$oh" "$$ov" "$$ur"; \
	   if [ "$$pages" != "$$2" ]; then echo "ERROR: $$1 has $$pages pages, expected $$2"; fail=1; fi; \
	   if ! pdftotext -f "$$pages" -l "$$pages" "$$1" - | grep -qE "(Page|Slide) $$pages of $$pages"; then echo "ERROR: $$1 prints a wrong page total"; fail=1; fi; \
	   if [ $$((oh + ov + ur)) -gt 0 ]; then echo "ERROR: $$1 has layout or reference problems, see $$log"; fail=1; fi; \
	 }; \
	 for f in "$(PDF_SIMPLEX)" "$(PDF_DUPLEX)" "$(PDF_PORTRAIT)" "$(PDF_PORTRAIT_DUPLEX)"; do audit "$$f" "$(EXPECTED_PAGES)"; done; \
	 audit "$(PDF_SLIDES)" "$(EXPECTED_SLIDES)"; \
	 exit $$fail

# Same audit after rebuilding all five variants with an empty diagram cache
verify:
	@$(MAKE) clean-cache
	@$(MAKE) -B all-variants
	@$(MAKE) check

png-audit: $(PDF_SIMPLEX)
	@mkdir -p audit_png
	@rm -f audit_png/*.png
	@pdftoppm -png -r 150 "$(PDF_SIMPLEX)" audit_png/page
	@echo "Rendered PNG audit sheets to audit_png/"

clean-cache:
	@rm -rf tikzcache/*
	@echo "Cleared tikzcache/"

clean:
	@rm -f *.aux *.log *.out *.toc *.auxlock *.dpth *.md5 .build.lock main.pdf \
	       "$(PDF_SIMPLEX)" "$(PDF_DUPLEX)" "$(PDF_PORTRAIT)" "$(PDF_PORTRAIT_DUPLEX)" "$(PDF_SLIDES)"
	@rm -rf tikzcache audit_png
