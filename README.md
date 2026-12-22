# Huawei Datacom & CT Certification Reference Binders

A LaTeX/TikZ monorepo producing field & exam quick-reference binders for **all 17 Huawei Datacom & CT certification tracks** (HCIA, HCIP, and HCIE), plus a curated, **zero-redundancy master compendium** across 8 unified domains with a consolidated 4-sheet **Master Exam Traps** appendix (80 distinct traps, zero repetition).

Every track compiles from a single `.tex` source into **5 formats**:

| Mode | Make Target | Output Filename | Layout |
| --- | --- | --- | --- |
| Landscape Simplex | `make simplex` | `<track>.pdf` | A4 landscape with clickable right-edge tabs |
| Landscape Duplex | `make duplex` | `<track>_duplex.pdf` | A4 landscape with mirrored outer-edge tabs for two-sided print |
| Portrait Simplex | `make portrait` | `<track>_portrait.pdf` | A4 portrait with stacked full-width blocks |
| Portrait Duplex | `make portrait-duplex` | `<track>_portrait_duplex.pdf` | A4 portrait with mirrored outer-edge tabs |
| 16:9 Presentation | `make slides` | `<track>_16x9.pdf` | 288 mm × 162 mm single-column slides with auto-fit `(Cont.)` overflow |

## Prerequisites

- **TeX Live** (`pdflatex` with `tikz`, `tabularx`, `geometry`, `hyperref`, `pdfpages`, `microtype`, `lmodern`, `helvet`, `xcolor`, `booktabs`, `enumitem`)
- **Python 3.10+**
- **Poppler utilities** (`pdfinfo`, `pdftoppm`) and **Pillow** (`python3-pil`) for page audits
- **qpdf** for mapping logical sheet destinations in 16:9 master slide builds
- **GNU Make** & **`flock`** (`util-linux`)

On Ubuntu / WSL:

```bash
sudo apt update && sudo apt install -y texlive-full poppler-utils qpdf python3 python3-pil make util-linux
```

## Quick Start

```bash
# Build all 17 tracks (all 5 formats) + all 5 deduplicated master compendiums in parallel
make -j$(nproc) release

# Build a single format across all 17 tracks
make -j$(nproc) simplex
make -j$(nproc) duplex
make -j$(nproc) portrait
make -j$(nproc) portrait-duplex
make -j$(nproc) slides

# Build deduplicated master compendiums only
make master master-portrait master-slides

# Audit existing builds: lint, page counts, overfull boxes, page fill, master integrity
make check-all

# The same audit after rebuilding every variant with an empty diagram cache (slow)
make verify-all

# Clean all generated build artifacts and dist/
make clean-all
```

### Single-Track Workflow

```bash
# Inside any binders/<track>/ directory (or using make -C binders/<track>):
make -C binders/hcie-dcn              # Build hcie-dcn.pdf (landscape simplex)
make -C binders/hcie-dcn all-variants # Build all 5 formats for one track
make -C binders/hcie-dcn verify       # Rebuild all 5 formats, then lint and audit pages & logs
make -C binders/hcie-dcn check        # The same audit without rebuilding
make -C binders/hcie-dcn png-audit    # Render 150 DPI PNGs into audit_png/
```

## Included Tracks (17)

| Level | Track Slug | Certification Title | Sheets |
| --- | --- | --- | ---: |
| HCIA | `hcia-datacom` | Huawei HCIA-Datacom V2.0 (H12-811) | 22 |
| HCIA | `hcia-ct` | Huawei HCIA-CT V1.0 (H14-511) | 17 |
| HCIP | `hcip-core` | Huawei HCIP-Datacom-Core (H12-821) | 24 |
| HCIP | `hcip-arst` | Huawei HCIP-Datacom-ARST V1.0 (H12-831) | 20 |
| HCIP | `hcip-campus` | Huawei HCIP-Datacom-Campus V1.5 (H12-841) | 20 |
| HCIP | `hcip-ensd` | Huawei HCIP-Datacom-ENSD V1.0 (H12-851) | 16 |
| HCIP | `hcip-wan` | Huawei HCIP-Datacom-WAN V1.0 (H12-861) | 20 |
| HCIP | `hcip-sdwan` | Huawei HCIP-Datacom-SD-WAN V1.0 (H12-871) | 20 |
| HCIP | `hcip-netauto` | Huawei HCIP-Datacom-Network Automation Developer V1.0 (H12-881) | 20 |
| HCIP | `hcip-dcn` | Huawei HCIP-Data Center Network V1.0 (H12-893) | 20 |
| HCIP | `hcip-sa` | Huawei HCIP-Datacom Solution Architect V1.0 (H12-822) | 16 |
| HCIP | `hcip-carrier-core` | Huawei HCIP-Datacom-Carrier Core Technology V1.0 (H35-821) | 19 |
| HCIP | `hcip-carrier-ip` | Huawei HCIP-Datacom-Carrier IP Bearer V1.0 (H35-822) | 16 |
| HCIP | `hcip-carrier-cloud` | Huawei HCIP-Datacom-Carrier Cloud Bearer V1.0 (H35-823) | 16 |
| HCIE | `hcie-datacom` | Huawei HCIE-Datacom V1.0 (H12-891 / H12-892) | 24 |
| HCIE | `hcie-dcn` | Huawei HCIE-Data Center Network V1.0 (H12-921 / H12-922) | 20 |
| HCIE | `hcie-carrier` | Huawei HCIE-Datacom-Carrier V1.0 (H35-831 / H35-832) | 20 |

All compiled PDFs are collected in `dist/`, including the curated master compendiums (`dist/huawei-all-tracks*.pdf`), which append the deduplicated 4-sheet `binders/master-traps/` appendix (80 non-repeating exam traps covering Domains 1–8).

## Writing Sheets

A sheet is a `\pageheader` followed by columns:

```latex
\begin{hwcol}{0.55\textwidth} ... \hwdiagram{\tikzFoo} ... \end{hwcol}%
\hfill
\begin{hwcol}{0.435\textwidth} ... \end{hwcol}
```

`hwcol` places columns side by side in landscape, stacks them in portrait, and puts them on slides in 16:9. A column that does not fill its share of the page gets a larger table font first and then taller rows, so sparse sheets still use the page. If a long command no longer fits its cell, cap the font growth of that column with `\begin{hwcol}[1.1]{...}`. For a long column, put `\hwbreak` before a `\sectitle`: the slides then continue on a new slide when the rest does not fit, and print layouts ignore it. `scripts/audit_layout.py --check` also fails when a track drops below its minimum words per page. Sizing needs the two passes that `make` runs.

The master compendiums are navigated from the cover page and the PDF bookmarks. Edge tabs inside them are print-only, because PDF merging drops links; the per-track PDFs keep clickable tabs.

## Repository Layout

- `common/hw_binder.sty` — Shared page geometry, typography, clickable edge tabs, duplex mirroring, portrait stacking, and 16:9 auto-fit slide engine
- `common/hw_tikz.sty` — Shared TikZ color tokens, layers, node styles, and diagram helpers
- `common/binder.mk` — Shared incremental per-track build & verification rules
- `common/tools/validate_tex.py` — Pre-flight LaTeX & TikZ hygiene validator
- `scripts/audit_layout.py` — Page-fill and word-density audit (`--pages` for detail, `--check` for thresholds)
- `scripts/audit_master.py` — Master compendium audit: cover, bookmarks, duplex tab side, trap uniqueness
- `.github/workflows/ci.yml` — Builds all formats and runs `make check-all`
- `binders/<track>/` — Individual track sources (`main.tex`, `track_config.tex`, `sec_*.tex`, `macros_*.tex`)
- `scripts/build_master.py` — Curates deduplicated master PDFs across all 5 modes (automatically resolving multi-slide ranges in 16:9 mode)
- `dist/` — Generated release PDFs (git-ignored)
