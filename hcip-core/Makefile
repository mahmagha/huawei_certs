TARGET      := main
PDF         := $(TARGET).pdf
DUPLEX_PDF  := $(TARGET)_duplex.pdf
CACHE_DIR   := tikzcache

PDFLATEX    := pdflatex
FLAGS       := -shell-escape -interaction=nonstopmode -halt-on-error

TEX_SRCS    := $(TARGET).tex preamble.tex $(wildcard macros_*.tex) $(wildcard sec_*.tex)
AUX_EXTS    := aux log out fls fdb_latexmk toc synctex.gz

.PHONY: all pdf draft duplex validate clean clean-cache distclean help

all: $(PDF)

pdf: $(PDF)

$(CACHE_DIR):
	@mkdir -p $(CACHE_DIR)

# Pre-flight LaTeX hygiene validator
validate:
	@python3 validate_tex.py

# Smart 1-to-3 pass build (runs pass 2+ automatically when aux/out/totalpages change)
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

# Standard simplex build with TikZ external cache
$(PDF): $(TEX_SRCS) | $(CACHE_DIR)
	$(call RUN_LATEX,simplex cached,$(TARGET).tex)
	@if grep -q "Page [0-9]* of ??" $(TARGET).log; then \
		$(PDFLATEX) $(FLAGS) -jobname=$(TARGET) $(TARGET).tex >/dev/null; \
	fi
	@echo "Built $(PDF) (cache: $(CACHE_DIR)/)"

# Fast single-pass draft (skips edge-tab overlays, keeps TikZ cache)
draft: | $(CACHE_DIR)
	$(PDFLATEX) $(FLAGS) -jobname=$(TARGET) '\newif\ifdrafttabs\drafttabstrue\input{$(TARGET).tex}' >/dev/null || \
		{ tail -n 30 $(TARGET).log; exit 1; }
	@echo "Built draft $(PDF) (tabs disabled)"

# Two-sided duplex build with mirrored even-page tabs (outputs main_duplex.pdf)
duplex: $(TEX_SRCS) | $(CACHE_DIR)
	@rm -f $(TARGET).aux
	$(call RUN_LATEX,duplex cached,'\newif\ifduplexprint\duplexprinttrue\input{$(TARGET).tex}')
	@mv -f $(PDF) $(DUPLEX_PDF)
	@rm -f $(TARGET).aux
	@echo "Built $(DUPLEX_PDF)"

# Remove LaTeX temp files only (preserves tikzcache/ and PDFs)
clean:
	@rm -f $(foreach ext,$(AUX_EXTS),$(TARGET).$(ext))
	@echo "Cleaned auxiliary files (kept $(CACHE_DIR)/)"

# Force regeneration of all cached TikZ diagrams
clean-cache:
	@rm -rf $(CACHE_DIR)
	@echo "Cleared $(CACHE_DIR)/"

# Full wipe (aux files, tikzcache/, and PDFs)
distclean: clean clean-cache
	@rm -f $(PDF) $(DUPLEX_PDF)
	@echo "Removed PDFs"

help:
	@echo "Targets:"
	@echo "  make / make pdf     Build $(PDF) with $(CACHE_DIR)/ externalization"
	@echo "  make draft          Fast 1-pass preview (skips edge tabs, uses cache)"
	@echo "  make duplex         Build 2-sided $(DUPLEX_PDF) with mirrored tabs"
	@echo "  make validate       Run pre-flight LaTeX hygiene validator"
	@echo "  make clean          Remove temp files (keeps $(CACHE_DIR)/ & PDFs)"
	@echo "  make clean-cache    Wipe $(CACHE_DIR)/ to force diagram rebuilds"
	@echo "  make distclean      Remove all generated files, cache, and PDFs"
