# ==============================================================================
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

TRACKS := \
  hcia-datacom hcia-ct \
  hcip-core hcip-arst hcip-campus hcip-wan hcip-dcn hcip-sdwan \
  hcip-netauto hcip-ensd hcip-sa hcip-carrier-ip hcip-carrier-cloud \
  hcie-datacom hcie-dcn hcie-carrier

DIST_DIR := dist

.PHONY: all simplex duplex portrait portrait-duplex slides master master-portrait master-slides release verify-all clean-all

all: simplex duplex

simplex:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \
	  echo ">>> [SIMPLEX] $$t"; \
	  $(MAKE) -C binders/$$t simplex && cp -f binders/$$t/$$t.pdf $(DIST_DIR)/; \
	done

duplex:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \
	  echo ">>> [DUPLEX] $$t"; \
	  $(MAKE) -C binders/$$t duplex && cp -f binders/$$t/$${t}_duplex.pdf $(DIST_DIR)/; \
	done

portrait:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \
	  echo ">>> [PORTRAIT SIMPLEX] $$t"; \
	  $(MAKE) -C binders/$$t portrait && cp -f binders/$$t/$${t}_portrait.pdf $(DIST_DIR)/; \
	done

portrait-duplex:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \
	  echo ">>> [PORTRAIT DUPLEX] $$t"; \
	  $(MAKE) -C binders/$$t portrait-duplex && cp -f binders/$$t/$${t}_portrait_duplex.pdf $(DIST_DIR)/; \
	done

master: simplex duplex
	@python3 scripts/build_master.py --mode simplex
	@python3 scripts/build_master.py --mode duplex

master-portrait: portrait portrait-duplex
	@python3 scripts/build_master.py --mode portrait
	@python3 scripts/build_master.py --mode portrait-duplex

slides:
	@mkdir -p $(DIST_DIR)
	@for t in $(TRACKS); do \
	  echo ">>> [16:9 SLIDES] $$t"; \
	  $(MAKE) -C binders/$$t slides && cp -f binders/$$t/$${t}_16x9.pdf $(DIST_DIR)/; \
	done

master-slides: slides
	@python3 scripts/build_master.py --mode slides

release: master master-portrait master-slides
	@echo "================================================================"
	@echo " Release Complete! All PDFs exported to $(DIST_DIR)/"
	@echo "================================================================"
	@ls -lh $(DIST_DIR)/*.pdf

verify-all:
	@for t in $(TRACKS); do \
	  $(MAKE) -C binders/$$t verify || exit 1; \
	done
	@echo "ALL 16 TRACKS VERIFIED SUCCESSFULLY!"

clean-all:
	@for t in $(TRACKS); do \
	  $(MAKE) -C binders/$$t clean; \
	done
	@rm -rf $(DIST_DIR) .master_build
