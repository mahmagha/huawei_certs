# ==============================================================================
# Root Makefile — Incremental & Parallel Build Engine (mahmagha/huawei_certs)
#
# Supports parallel execution:  make -j$(nproc) release
# Only rebuilds tracks whose .tex or common/ dependencies actually changed.
# ==============================================================================

SHELL := /bin/bash

TRACKS := \
  hcia-datacom hcia-ct \
  hcip-core hcip-arst hcip-campus hcip-wan hcip-dcn hcip-sdwan \
  hcip-netauto hcip-ensd hcip-sa hcip-carrier-core hcip-carrier-ip hcip-carrier-cloud \
  hcie-datacom hcie-dcn hcie-carrier

MASTER_AUX := master-traps
ALL_BINDERS := $(TRACKS) $(MASTER_AUX)

DIST_DIR      := dist
COMMON_DEPS   := $(wildcard common/*.sty) common/binder.mk
MASTER_SCRIPT := scripts/build_master.py

SIMPLEX_PDFS         := $(foreach t,$(TRACKS),$(DIST_DIR)/$(t).pdf)
DUPLEX_PDFS          := $(foreach t,$(TRACKS),$(DIST_DIR)/$(t)_duplex.pdf)
PORTRAIT_PDFS        := $(foreach t,$(TRACKS),$(DIST_DIR)/$(t)_portrait.pdf)
PORTRAIT_DUPLEX_PDFS := $(foreach t,$(TRACKS),$(DIST_DIR)/$(t)_portrait_duplex.pdf)
SLIDES_PDFS          := $(foreach t,$(TRACKS),$(DIST_DIR)/$(t)_16x9.pdf)

.PHONY: all simplex duplex portrait portrait-duplex slides \
        master master-portrait master-slides release check-all verify-all clean-all

all: simplex duplex
simplex: $(SIMPLEX_PDFS)
duplex: $(DUPLEX_PDFS)
portrait: $(PORTRAIT_PDFS)
portrait-duplex: $(PORTRAIT_DUPLEX_PDFS)
slides: $(SLIDES_PDFS)

master: $(DIST_DIR)/huawei-all-tracks.pdf $(DIST_DIR)/huawei-all-tracks_duplex.pdf
master-portrait: $(DIST_DIR)/huawei-all-tracks_portrait.pdf $(DIST_DIR)/huawei-all-tracks_portrait_duplex.pdf
master-slides: $(DIST_DIR)/huawei-all-tracks_16x9.pdf

release: master master-portrait master-slides
	@echo "================================================================"
	@echo " Release Up-to-Date in $(DIST_DIR)/"
	@echo "================================================================"

$(DIST_DIR):
	@mkdir -p $(DIST_DIR)

define track_rules
TRACK_DEPS_$(1) := $$(wildcard binders/$(1)/*.tex) $$(COMMON_DEPS)

binders/$(1)/$(1).pdf: $$(TRACK_DEPS_$(1))
	@echo ">>> [SIMPLEX] $(1)"
	@$$(MAKE) -C binders/$(1) simplex

binders/$(1)/$(1)_duplex.pdf: $$(TRACK_DEPS_$(1))
	@echo ">>> [DUPLEX] $(1)"
	@$$(MAKE) -C binders/$(1) duplex

binders/$(1)/$(1)_portrait.pdf: $$(TRACK_DEPS_$(1))
	@echo ">>> [PORTRAIT SIMPLEX] $(1)"
	@$$(MAKE) -C binders/$(1) portrait

binders/$(1)/$(1)_portrait_duplex.pdf: $$(TRACK_DEPS_$(1))
	@echo ">>> [PORTRAIT DUPLEX] $(1)"
	@$$(MAKE) -C binders/$(1) portrait-duplex

binders/$(1)/$(1)_16x9.pdf: $$(TRACK_DEPS_$(1))
	@echo ">>> [16:9 SLIDES] $(1)"
	@$$(MAKE) -C binders/$(1) slides

$(DIST_DIR)/$(1).pdf: binders/$(1)/$(1).pdf | $(DIST_DIR)
	@cp -f $$< $$@

$(DIST_DIR)/$(1)_duplex.pdf: binders/$(1)/$(1)_duplex.pdf | $(DIST_DIR)
	@cp -f $$< $$@

$(DIST_DIR)/$(1)_portrait.pdf: binders/$(1)/$(1)_portrait.pdf | $(DIST_DIR)
	@cp -f $$< $$@

$(DIST_DIR)/$(1)_portrait_duplex.pdf: binders/$(1)/$(1)_portrait_duplex.pdf | $(DIST_DIR)
	@cp -f $$< $$@

$(DIST_DIR)/$(1)_16x9.pdf: binders/$(1)/$(1)_16x9.pdf | $(DIST_DIR)
	@cp -f $$< $$@
endef

$(foreach t,$(ALL_BINDERS),$(eval $(call track_rules,$(t))))

$(DIST_DIR)/huawei-all-tracks.pdf: $(SIMPLEX_PDFS) binders/master-traps/master-traps.pdf $(MASTER_SCRIPT)
	@python3 $(MASTER_SCRIPT) --mode simplex

$(DIST_DIR)/huawei-all-tracks_duplex.pdf: $(DUPLEX_PDFS) binders/master-traps/master-traps_duplex.pdf $(MASTER_SCRIPT)
	@python3 $(MASTER_SCRIPT) --mode duplex

$(DIST_DIR)/huawei-all-tracks_portrait.pdf: $(PORTRAIT_PDFS) binders/master-traps/master-traps_portrait.pdf $(MASTER_SCRIPT)
	@python3 $(MASTER_SCRIPT) --mode portrait

$(DIST_DIR)/huawei-all-tracks_portrait_duplex.pdf: $(PORTRAIT_DUPLEX_PDFS) binders/master-traps/master-traps_portrait_duplex.pdf $(MASTER_SCRIPT)
	@python3 $(MASTER_SCRIPT) --mode portrait-duplex

$(DIST_DIR)/huawei-all-tracks_16x9.pdf: $(SLIDES_PDFS) binders/master-traps/master-traps_16x9.pdf $(MASTER_SCRIPT)
	@python3 $(MASTER_SCRIPT) --mode slides

# Audit existing builds without recompiling (page counts, logs, fill, master integrity)
check-all: release
	@for t in $(ALL_BINDERS); do $(MAKE) --no-print-directory -C binders/$$t check || exit 1; done
	@python3 scripts/audit_layout.py --check
	@python3 scripts/audit_master.py

verify-all:
	@for t in $(ALL_BINDERS); do \
	  $(MAKE) -C binders/$$t verify || exit 1; \
	done
	@$(MAKE) check-all
	@echo "ALL 17 TRACKS + MASTER TRAPS APPENDIX VERIFIED SUCCESSFULLY!"

clean-all:
	@for t in $(ALL_BINDERS); do \
	  $(MAKE) -C binders/$$t clean; \
	done
	@rm -rf $(DIST_DIR) .master_build
