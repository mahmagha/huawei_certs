# ==============================================================================
# common/binder.mk — Shared Makefile Engine for All Huawei Datacom Binders
# Included by each binder's thin Makefile:
#   TRACK_NAME     := HCIP-Datacom-Core (H12-821)
#   EXPECTED_PAGES := 24
#   include ../../common/binder.mk
# ==============================================================================

COMMON_DIR := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))
export TEXINPUTS := $(COMMON_DIR)//:$(TEXINPUTS)

TARGET     := main
PDF        := $(TARGET).pdf
DUPLEX_PDF := $(TARGET)_duplex.pdf
CACHE_DIR  := tikzcache
AUDIT_DIR  := audit_png

PDFLATEX   := pdflatex
FLAGS      := -shell-escape -interaction=nonstopmode -halt-on-error

COMMON_DEPS := $(wildcard $(COMMON_DIR)/*.sty)
TEX_SRCS    := $(TARGET).tex $(wildcard track_config.tex preamble.tex macros_*.tex sec_*.tex) $(COMMON_DEPS)
AUX_EXTS    := aux log out fls fdb_latexmk toc synctex.gz

.PHONY: all pdf draft duplex validate verify png-audit clean clean-cache distclean help

all: $(PDF)

pdf: $(PDF)

$(CACHE_DIR):
	@mkdir -p $(CACHE_DIR)

validate:
	@python3 "$(COMMON_DIR)/tools/validate_tex.py"

verify:
	@TRACK_NAME="$(TRACK_NAME)" EXPECTED_PAGES="$(EXPECTED_PAGES)" \
		bash "$(COMMON_DIR)/tools/build_and_verify.sh"

define RUN_LATEX
	@pass=1; \
	while [ $$pass -le 3 ]; do \
		echo "==> Pass $$pass ($(1))"; \
		$(PDFLATEX) $(FLAGS) -jobname=$(TARGET) $(2) >/dev/null || \
			{ echo "Build failed — tail of $(TARGET).log:"; tail -n 30 $(TARGET).log; exit 1; }; \
		if grep -qE "Rerun to get|Label\(s\) may have changed|totalpages" $(TARGET).log || [ $$pass -eq 1 -a ! -f $(TARGET).aux ]; then \
			pass=$$((pass + 1)); \
		else \
			break; \
		fi; \
	done
endef

$(PDF): $(TEX_SRCS) | $(CACHE_DIR)
	$(call RUN_LATEX,simplex cached,$(TARGET).tex)
	@if grep -q "Page [0-9]* of ??" $(TARGET).log; then \
		$(PDFLATEX) $(FLAGS) -jobname=$(TARGET) $(TARGET).tex >/dev/null; \
	fi
	@echo "Built $(PDF) (cache: $(CACHE_DIR)/)"

draft: | $(CACHE_DIR)
	$(PDFLATEX) $(FLAGS) -jobname=$(TARGET) '\newif\ifdrafttabs\drafttabstrue\input{$(TARGET).tex}' >/dev/null || \
		{ tail -n 30 $(TARGET).log; exit 1; }
	@echo "Built draft $(PDF) (tabs disabled)"

duplex: $(TEX_SRCS) | $(CACHE_DIR)
	@rm -f $(TARGET).aux
	$(call RUN_LATEX,duplex cached,'\newif\ifduplexprint\duplexprinttrue\input{$(TARGET).tex}')
	@mv -f $(PDF) $(DUPLEX_PDF)
	@rm -f $(TARGET).aux
	@echo "Built $(DUPLEX_PDF)"

png-audit: $(PDF)
	@mkdir -p $(AUDIT_DIR)
	@rm -f $(AUDIT_DIR)/page-*.png
	@pdftoppm -png -r 150 $(PDF) $(AUDIT_DIR)/page
	@echo "Rendered PNG audit sheets to $(AUDIT_DIR)/"

clean:
	@rm -f $(foreach ext,$(AUX_EXTS),$(TARGET).$(ext))
	@echo "Cleaned auxiliary files (kept $(CACHE_DIR)/)"

clean-cache:
	@rm -rf $(CACHE_DIR)
	@echo "Cleared $(CACHE_DIR)/"

distclean: clean clean-cache
	@rm -rf $(PDF) $(DUPLEX_PDF) $(AUDIT_DIR)
	@echo "Removed PDFs and audit PNGs"

help:
	@echo "Targets: all | pdf | draft | duplex | validate | verify | png-audit | clean | clean-cache | distclean"
