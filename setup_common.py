#!/usr/bin/env python3
"""
setup_common.py — Creates the shared common/ LaTeX, TikZ, Make, and QA library
for all Huawei Datacom reference binders.
"""
from pathlib import Path
import stat

ROOT = Path.cwd()

HW_BINDER_STY = r"""% ==============================================================================
% hw_binder.sty — Shared Huawei Datacom Field & Exam Reference Binder Engine
% ==============================================================================
\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{hw_binder}[2026/12/12 Shared Huawei Datacom Binder Theme]

% ---- Fallback Build Toggles (normally set in main.tex before \documentclass) -
\@ifundefined{ifdrafttabs}{\newif\ifdrafttabs\drafttabsfalse}{}
\@ifundefined{ifextcache}{\newif\ifextcache\extcachefalse}{}
\@ifundefined{ifduplexprint}{\newif\ifduplexprint\duplexprintfalse}{}

% ---- Fallback Track Metadata (overridden in each binder's track_config.tex) --
\@ifundefined{hwTrackTitle}{\newcommand{\hwTrackTitle}{Huawei Datacom Field \& Exam Reference Binder}}{}
\@ifundefined{hwTrackSubject}{\newcommand{\hwTrackSubject}{Huawei Datacom Quick Reference}}{}
\@ifundefined{hwBinderRev}{\newcommand{\hwBinderRev}{Huawei Datacom Field \& Exam Binder \textbullet\ Rev 1.0}}{}
\@ifundefined{hwTabItems}{\newcommand{\hwTabItems}{1/Idx}}{}
\newcommand{\binderrev}{\hwBinderRev}
\newcommand{\tabitems}{\hwTabItems}

% ---- Fonts & Encoding --------------------------------------------------------
\RequirePackage[utf8]{inputenc}
\RequirePackage[T1]{fontenc}
\RequirePackage{lmodern}
\RequirePackage[scaled=0.95]{helvet}
\renewcommand{\familydefault}{\sfdefault}
\RequirePackage{microtype}

% ---- Page Geometry (A4 Landscape, Duplex-Aware Outer Tab Margin) -------------
\ifduplexprint
  \RequirePackage[a4paper,landscape,top=8mm,bottom=9mm,inner=10mm,outer=14mm]{geometry}
\else
  \RequirePackage[a4paper,landscape,top=8mm,bottom=9mm,left=10mm,right=14mm]{geometry}
\fi
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}

% ---- Core Layout, Math & Table Packages --------------------------------------
\RequirePackage[table]{xcolor}
\RequirePackage{tabularx}
\RequirePackage{array}
\RequirePackage{booktabs}
\RequirePackage{multirow}
\RequirePackage{makecell}
\RequirePackage{amsmath,amssymb}
\RequirePackage{enumitem}

% ---- Exact Hex Color Palette -------------------------------------------------
% Structural
\definecolor{headerbg}{HTML}{1E293B}     % Slate dark
\definecolor{rowalt}{HTML}{F8FAFC}       % Alternating row tint
\definecolor{hybridbg}{HTML}{EEF2F6}     % Highlighted row / callout tint
\definecolor{rulegray}{HTML}{CBD5E1}     % Table & tab borders
\definecolor{shellfill}{HTML}{ECEFF1}    % Diagram / inactive tab fill
\definecolor{shellline}{HTML}{263238}    % Diagram strokes
\definecolor{pinfill}{HTML}{111111}      % Dark accents
\definecolor{withdrawnred}{HTML}{C62828} % Warnings, traps, critical rules

% Semantic Accents
\definecolor{ceeBlue}{HTML}{2563EB}
\definecolor{ceeGreen}{HTML}{16A34A}
\definecolor{ceeRed}{HTML}{DC2626}
\definecolor{ceeYellow}{HTML}{EAB308}
\definecolor{wireOrange}{HTML}{EA580C}
\definecolor{wireBrown}{HTML}{854D0E}
\definecolor{ceeViolet}{HTML}{7E22CE}
\definecolor{fiberAqua}{HTML}{06B6D4}
\definecolor{ceeGrey}{HTML}{94A3B8}

% ---- TikZ & Optional Externalization -----------------------------------------
\RequirePackage{tikz}
\usetikzlibrary{
  positioning,
  arrows.meta,
  shapes.geometric,
  shapes.multipart,
  calc,
  fit,
  backgrounds,
  decorations.pathreplacing
}

\ifextcache
  \usetikzlibrary{external}
  \tikzexternalize[prefix=tikzcache/, optimize=false]
  \newif\ifhc@ext\tikzifexternalizing{\hc@exttrue}{\hc@extfalse}
  \newcommand{\hc@ifext}{\ifhc@ext\expandafter\@firstoftwo\else\expandafter\@secondoftwo\fi}
\else
  \newcommand{\hc@ifext}{\@secondoftwo}
\fi

\newcommand{\cachetikz}[2]{%
  \hc@ifext{%
    \tikzsetnextfilename{fig-#1}#2%
  }{%
    \@ifundefined{hc@tikzbox@#1}{%
      \expandafter\newsavebox\csname hc@tikzbox@#1\endcsname
      \ifextcache\tikzsetnextfilename{fig-#1}\fi
      \global\setbox\csname hc@tikzbox@#1\endcsname=\hbox{#2}%
    }{}%
    \expandafter\usebox\csname hc@tikzbox@#1\endcsname
  }%
}

% ---- Dynamic Real Page Count (Zero Hardcoding) -------------------------------
\newcommand{\totalpages}{??}
\newcommand{\settotalpages}[1]{\gdef\totalpages{#1}}
\AddToHook{shipout/before}{%
  \hc@ifext{}{%
    \if@filesw
      \immediate\write\@auxout{\string\settotalpages{\the\value{page}}}%
    \fi
  }%
}

% ---- Auto-Scaling Clickable Edge Tabs (Dynamic Font & Gap) -------------------
\newcount\hc@tabcount
\hc@tabcount=0
\@for\hc@tmp:=\hwTabItems\do{\advance\hc@tabcount by 1}

\pgfmathsetmacro{\hc@tabtop}{8.0}
\pgfmathsetmacro{\hc@tabspan}{191.0}
\ifnum\hc@tabcount>22\relax
  \pgfmathsetmacro{\hc@tabgap}{0.70}
  \def\hc@tabfsize{5.9}
  \def\hc@tabflead{6.3}
\else
  \pgfmathsetmacro{\hc@tabgap}{0.75}
  \def\hc@tabfsize{6.2}
  \def\hc@tabflead{6.6}
\fi
\pgfmathsetmacro{\hc@tabh}{(\hc@tabspan - (\the\hc@tabcount - 1)*\hc@tabgap)/\the\hc@tabcount}
\pgfmathsetmacro{\hc@tabstep}{\hc@tabh + \hc@tabgap}
\pgfmathsetmacro{\hc@tabw}{10.2}
\pgfmathsetmacro{\hc@tabwact}{11.2}

\newcommand{\drawpagetabs}[1]{%
  \ifdrafttabs
  \else
    \hc@ifext{}{%
      \ifextcache\tikzexternaldisable\fi
      \begin{tikzpicture}[remember picture, overlay]
        \newif\ifhc@leftedge
        \hc@leftedgefalse
        \ifduplexprint
          \ifodd\value{page}\else\hc@leftedgetrue\fi
        \fi

        \foreach \idx/\lbl [count=\tabpos] in \hwTabItems {%
          \pgfmathsetmacro{\hc@ytop}{-(\hc@tabtop + (\tabpos - 1)*\hc@tabstep)}%
          \pgfmathsetmacro{\hc@ybot}{\hc@ytop - \hc@tabh}%
          \pgfmathsetmacro{\hc@ymid}{0.5*(\hc@ytop + \hc@ybot)}%
          \ifnum\idx=#1\relax
            \def\hc@tfill{headerbg}%
            \def\hc@tline{headerbg}%
            \def\hc@ttext{white}%
            \let\hc@tw\hc@tabwact
          \else
            \def\hc@tfill{shellfill}%
            \def\hc@tline{rulegray}%
            \def\hc@ttext{headerbg!85}%
            \let\hc@tw\hc@tabw
          \fi

          \ifhc@leftedge
            \filldraw[fill=\hc@tfill, draw=\hc@tline, line width=0.45pt, rounded corners=1.2pt]
              ($(current page.north west) + (-1.0mm, \hc@ytop mm)$) rectangle
              ($(current page.north west) + (\hc@tw mm, \hc@ybot mm)$);
            \node[inner sep=0pt, outer sep=0pt, anchor=center]
              at ($(current page.north west) + (0.5*\hc@tw mm, \hc@ymid mm)$) {%
                \hyperlink{tabpage:\idx}{%
                  \vbox to \hc@tabh mm{\vfil
                    \hbox to \hc@tw mm{\hfil\color{\hc@ttext}\sffamily\bfseries\fontsize{\hc@tabfsize}{\hc@tabflead}\selectfont\lbl\hfil}%
                  \vfil}%
                }%
              };
          \else
            \filldraw[fill=\hc@tfill, draw=\hc@tline, line width=0.45pt, rounded corners=1.2pt]
              ($(current page.north east) + (-\hc@tw mm, \hc@ytop mm)$) rectangle
              ($(current page.north east) + (1.0mm, \hc@ybot mm)$);
            \node[inner sep=0pt, outer sep=0pt, anchor=center]
              at ($(current page.north east) + (-0.5*\hc@tw mm, \hc@ymid mm)$) {%
                \hyperlink{tabpage:\idx}{%
                  \vbox to \hc@tabh mm{\vfil
                    \hbox to \hc@tw mm{\hfil\color{\hc@ttext}\sffamily\bfseries\fontsize{\hc@tabfsize}{\hc@tabflead}\selectfont\lbl\hfil}%
                  \vfil}%
                }%
              };
          \fi
        }%

        \ifhc@leftedge
          \node[anchor=south west, inner sep=0pt, font=\tiny\color{black!45}]
            at ($(current page.south west) + (14mm, 3.6mm)$) {\hwBinderRev};
        \else
          \node[anchor=south east, inner sep=0pt, font=\tiny\color{black!45}]
            at ($(current page.south east) + (-14mm, 3.6mm)$) {\hwBinderRev};
        \fi
      \end{tikzpicture}%
      \ifextcache\tikzexternalenable\fi
    }%
  \fi
}

% ---- Two-Line Sheet Header (Auto-Targets, Auto-Bookmarks, Auto-Tabs) ---------
\newcommand{\pageheader}[3][]{%
  \noindent\hypertarget{tabpage:\the\value{page}}{}%
  \if\relax\detokenize{#1}\relax
    \pdfbookmark[1]{#2}{bm:p\the\value{page}}%
  \else
    \pdfbookmark[1]{#1}{bm:p\the\value{page}}%
  \fi
  \drawpagetabs{\the\value{page}}%
  {\Large\bfseries\color{headerbg}#2}\par\vspace{1.2pt}%
  \noindent{\small\color{black!65}#3}\hfill\mbox{\small\bfseries\color{headerbg}Page~\thepage\ of~\totalpages}\par
  \vspace{2.2pt}{\color{headerbg}\hrule height 0.8pt}\vspace{4.5pt}%
}

% ---- Section Bars, Inline Pills, Directory Badges & CLI Helpers --------------
\newcommand{\sectitle}[2][headerbg]{%
  \par\vspace{3pt}%
  \noindent{\color{#1}\rule[-1.6pt]{2.6pt}{9.5pt}}\hspace{4.5pt}%
  {\footnotesize\bfseries\color{headerbg}#2}\par\vspace{2pt}%
}

\newcommand{\rpbadge}[3]{%
  {\setlength{\fboxsep}{1.2pt}%
   \colorbox{#2}{\textcolor{#1}{\sffamily\bfseries\fontsize{6.2}{6.6}\selectfont\vphantom{Ag}#3}}}%
}

\newcommand{\idxlink}[2]{%
  \hyperlink{tabpage:#1}{\rpbadge{white}{headerbg}{P#1}\hspace{3.5pt}\textcolor{headerbg}{\bfseries #2}}%
}

% Fixed-width directory badges (eliminates P1..P9 vs P10..P24 jitter)
\newcommand{\dirlink}[2]{%
  \hyperlink{tabpage:#1}{%
    {\setlength{\fboxsep}{0.95pt}%
     \colorbox{headerbg}{\makebox[1.55em][c]{\textcolor{white}{\sffamily\bfseries\fontsize{5.6}{6.0}\selectfont\vphantom{Ag}P#1}}}}%
    \hspace{4.0pt}\textcolor{headerbg}{\bfseries #2}%
  }%
}
\newcommand{\dombadge}[2]{%
  {\setlength{\fboxsep}{0.95pt}%
   \colorbox{#1}{\makebox[1.16cm][c]{\textcolor{white}{\sffamily\bfseries\fontsize{5.5}{5.9}\selectfont\vphantom{Ag}#2}}}}%
}
\newcommand{\dirhline}{\arrayrulecolor{rulegray!65}\hline\arrayrulecolor{rulegray}}

\newcommand{\cmd}[1]{{\ttfamily\color{headerbg}#1}}
\newcommand{\trap}[1]{\rpbadge{white}{withdrawnred}{TRAP}\hspace{3pt}{\color{withdrawnred}\bfseries #1}}

\newcommand{\notebox}[3][hybridbg]{%
  \par\vspace{3pt}%
  \noindent\colorbox{#1}{%
    \parbox{\dimexpr\linewidth-2\fboxsep\relax}{%
      \scriptsize{\bfseries\color{#2}#3}%
    }%
  }\par\vspace{2pt}%
}

% ---- Table Styling & Struts --------------------------------------------------
\renewcommand{\tabularxcolumn}[1]{m{#1}}
\newcolumntype{L}{>{\raggedright\arraybackslash}X}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\newcolumntype{R}{>{\raggedleft\arraybackslash}X}
\newcolumntype{M}[1]{>{\raggedright\arraybackslash}m{#1}}
\newcolumntype{N}[1]{>{\raggedleft\arraybackslash}m{#1}}
\newcolumntype{K}[1]{>{\centering\arraybackslash}m{#1}}

\newcommand{\hdrstrut}{\rule[-3.2pt]{0pt}{11.2pt}}
\newcommand{\subhdrstrut}{\rule[-2.4pt]{0pt}{9.2pt}}
\newcommand{\hdrtext}[1]{{\color{white}\bfseries #1}}
\newcommand{\tabhline}{\arrayrulecolor{rulegray}\hline}
\newcommand{\grprule}{\arrayrulecolor{headerbg!55}\specialrule{0.75pt}{0pt}{0pt}\arrayrulecolor{rulegray}}
\newcommand{\tabbottomrule}{\arrayrulecolor{headerbg}\specialrule{0.95pt}{0pt}{0pt}\arrayrulecolor{rulegray}}

% Compact helper to set uniform table typography before \begin{tabularx}
% Usage: \hwTabStyle{7.3}{9.4}{1.34}{2.8pt}
\newcommand{\hwTabStyle}[4]{%
  \fontsize{#1}{#2}\selectfont
  \setlength{\tabcolsep}{#4}%
  \renewcommand{\arraystretch}{#3}%
  \rowcolors{2}{rowalt}{white}%
}

% Compact list defaults
\setlist[itemize]{nosep,leftmargin=9pt,label=\textcolor{headerbg}{\tiny$\blacksquare$},itemsep=1.2pt}
\setlist[enumerate]{nosep,leftmargin=12pt,itemsep=1.2pt}

% ---- Hyperref (MUST BE LOADED LAST) ------------------------------------------
\RequirePackage[
  hidelinks,
  bookmarks=true,
  bookmarksopen=true,
  bookmarksnumbered=false,
  pdfpagemode=UseOutlines,
  pdfauthor={Network Engineering Field Reference}
]{hyperref}
\hypersetup{
  pdftitle=\hwTrackTitle,
  pdfsubject=\hwTrackSubject
}
"""

HW_TIKZ_STY = r"""% ==============================================================================
% hw_tikz.sty — Shared Huawei Datacom TikZ Primitives, Styles & Layout Helpers
% Eliminates redundant boilerplate and prevents recurring visual overlaps.
% ==============================================================================
\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{hw_tikz}[2026/12/12 Shared Huawei Datacom TikZ Library]

\RequirePackage{hw_binder}

% ---- Explicit Background Layer (Panes/Zones never cover arrows or text) ------
\pgfdeclarelayer{hwbg}
\pgfsetlayers{hwbg,main}

% ---- Unified TikZ Component Styles -------------------------------------------
\tikzset{
  % Master picture defaults (always use [hw pic] on new diagrams)
  hw pic/.style={>=Latex, font=\sffamily, x=1cm, y=1cm},

  % Semantic accent tints (pair with any box/dev/state/step/seg style)
  hw blue/.style={fill=ceeBlue!12, draw=ceeBlue},
  hw green/.style={fill=ceeGreen!14, draw=ceeGreen!80!black},
  hw orange/.style={fill=wireOrange!14, draw=wireOrange},
  hw violet/.style={fill=ceeViolet!12, draw=ceeViolet},
  hw aqua/.style={fill=fiberAqua!12, draw=fiberAqua!80!black},
  hw red/.style={fill=withdrawnred!12, draw=withdrawnred},
  hw yellow/.style={fill=ceeYellow!18, draw=wireBrown!75},
  hw muted/.style={fill=shellfill, draw=shellline},
  hw dark/.style={fill=headerbg, draw=headerbg, text=white},

  % Core node primitives (all explicitly align=center to satisfy validator #6)
  hw box/.style={
    draw=headerbg, fill=white, line width=0.55pt, rounded corners=2pt,
    inner sep=2.2pt, align=center, font=\sffamily\fontsize{5.3}{6.0}\selectfont
  },
  hw dev/.style={
    draw=headerbg, fill=white, line width=0.55pt, rounded corners=2pt,
    minimum width=1.48cm, minimum height=0.66cm, inner sep=2pt,
    align=center, font=\sffamily\bfseries\fontsize{5.3}{5.9}\selectfont
  },
  hw state/.style={
    draw=headerbg, fill=white, line width=0.6pt, rounded corners=2.2pt,
    minimum width=1.78cm, minimum height=0.72cm, inner sep=2pt,
    align=center, font=\sffamily\bfseries\fontsize{5.5}{6.1}\selectfont
  },
  hw step/.style={
    draw=shellline, fill=white, line width=0.5pt, rounded corners=1.8pt,
    minimum width=2.18cm, minimum height=0.64cm, inner sep=2pt,
    align=center, font=\sffamily\fontsize{5.2}{5.8}\selectfont
  },
  hw dec/.style={
    draw=withdrawnred, fill=withdrawnred!10, line width=0.55pt, rounded corners=2pt,
    inner sep=2.2pt, align=center, font=\sffamily\bfseries\fontsize{5.2}{5.8}\selectfont
  },
  hw seg/.style={
    draw=headerbg, fill=rowalt, line width=0.5pt, minimum height=0.48cm,
    inner sep=1.8pt, align=center, font=\sffamily\bfseries\fontsize{5.1}{5.6}\selectfont
  },
  hw note/.style={
    draw=shellline, fill=hybridbg, line width=0.5pt, rounded corners=1.8pt,
    inner sep=2.4pt, align=center, font=\sffamily\fontsize{5.0}{5.7}\selectfont
  },

  % Labels: transparent by default (no white cutouts on tinted panes);
  % use hw pill ONLY when text intentionally sits on top of a link/wire.
  hw lbl/.style={
    font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont,
    inner sep=1.2pt, align=center
  },
  hw pill/.style={
    rounded corners=1.2pt, inner sep=1.4pt, fill=white,
    draw=rulegray, line width=0.45pt,
    font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, align=center
  },

  % Arrows & links
  hw arr/.style={->, headerbg, line width=0.72pt},
  hw biarr/.style={<->, headerbg, line width=0.70pt},
  hw dasharr/.style={->, headerbg, dashed, line width=0.68pt},
  hw link/.style={headerbg, line width=0.70pt},
  hw lifeline/.style={draw=rulegray!90!black, dashed, line width=0.55pt}
}

% ---- Reusable Macro Helpers (Inside tikzpicture) -----------------------------

% Standardized 2nd-line muted subtitle inside hw dev / hw state / hw box
\newcommand{\hwSub}[1]{\\{\normalfont\fontsize{4.8}{5.3}\selectfont #1}}

% Tinted pane with safe north-west title (drawn on background layer)
% Usage: \hwPane{x1,y1}{x2,y2}{titleColor}{Title Text}
\newcommand{\hwPane}[4]{%
  \begin{pgfonlayer}{hwbg}%
    \draw[fill=rowalt, draw=rulegray, rounded corners=2pt, line width=0.55pt] (#1) rectangle (#2);%
    \path (#1) rectangle (#2);%
    \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.4}{6.0}\selectfont, text=#3]
      at ($(#1 |- #2) + (0.12, -0.06)$) {#4};%
  \end{pgfonlayer}%
}

% Dashed domain/area/AS zone box with north-west title (drawn on background layer)
% Usage: \hwZone{color}{x1,y1}{x2,y2}{Title Text}
\newcommand{\hwZone}[4]{%
  \begin{pgfonlayer}{hwbg}%
    \draw[fill=#1!7, draw=#1!65, dashed, rounded corners=2.5pt, line width=0.55pt] (#2) rectangle (#3);%
    \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.4}{6.0}\selectfont, text=#1!85!black]
      at ($(#2 |- #3) + (0.12, -0.06)$) {#4};%
  \end{pgfonlayer}%
}

% Bounded callout strip (forces explicit text width so it NEVER overflows a pane)
% Usage: \hwNoteStrip[hw green]{x,y}{5.9cm}{Wrapped text}
\newcommand{\hwNoteStrip}[4][hw muted]{%
  \node[hw note, #1, text width=#3, align=center] at (#2) {#4};%
}

% Sequence-diagram actor box + vertical dashed lifeline
% Usage: \hwActor[hw blue]{nodeName}{x}{yTop}{yBot}{Label}
\newcommand{\hwActor}[6][hw blue]{%
  \node[hw dev, #1, minimum width=1.65cm, minimum height=0.56cm, align=center] (#2) at (#3, #4) {#6};%
  \draw[hw lifeline] (#2.south) -- (#3, #5);%
}
"""

BINDER_MK = r"""# ==============================================================================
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
"""

VALIDATE_TEX_PY = r'''#!/usr/bin/env python3
r"""
validate_tex.py — Pre-Flight LaTeX & TikZ Hygiene Validator (v3, Monorepo-Aware)
Checks all .tex files in the current binder directory for:
  1. Balanced braces { } (ignoring escaped \{ \} and comments)
  2. Exact tabularx column counts per row + at least one stretchable L/C/R/X column
  3. Trailing \par immediately after \end{tabularx}
  4. Zero unescaped & outside tabular/matrix/align environments
  5. Zero un-doubled #1..#9 inside zero-argument \newcommand{\tikz...}{...}
  6. Explicit align= option on every multiline TikZ \node containing \\
  7. Zero stray whitespace inside \tabitems / \hwTabItems
  8. No trailing \clearpage at end of sec_*.tex files
  9. No direct \tikzifexternalizing wrapping blank lines or \par
 10. Zero digits or non-letter chars in \newcommand / \renewcommand macro names
"""

from pathlib import Path
import re
import sys


def strip_comment(line: str) -> str:
    out = []
    i = 0
    while i < len(line):
        if line[i] == "%":
            bs = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                bs += 1
                j -= 1
            if bs % 2 == 0:
                break
        out.append(line[i])
        i += 1
    return "".join(out)


def count_tabularx_cols(spec: str) -> tuple[int, bool]:
    s = spec.strip()
    while True:
        m = re.search(r"\\\*\{(\d+)\}\{([^{}]*)\}", s)
        if not m:
            break
        s = s[: m.start()] + (m.group(2) * int(m.group(1))) + s[m.end() :]
    cleaned = []
    i = 0
    while i < len(s):
        if s[i] in "><@!" and i + 1 < len(s) and s[i + 1] == "{":
            depth = 1
            i += 2
            while i < len(s) and depth > 0:
                if s[i] == "{":
                    depth += 1
                elif s[i] == "}":
                    depth -= 1
                i += 1
            continue
        cleaned.append(s[i])
        i += 1
    s = "".join(cleaned)
    cols = 0
    has_stretch = False
    i = 0
    while i < len(s):
        ch = s[i]
        if ch in "lcrLCRX":
            cols += 1
            if ch in "LCRX":
                has_stretch = True
            i += 1
        elif ch in "pmbMKN" and i + 1 < len(s) and s[i + 1] == "{":
            cols += 1
            depth = 1
            i += 2
            while i < len(s) and depth > 0:
                if s[i] == "{":
                    depth += 1
                elif s[i] == "}":
                    depth -= 1
                i += 1
        else:
            i += 1
    return cols, has_stretch


def count_unescaped_amps(text: str) -> int:
    cnt = 0
    for m in re.finditer(r"&", text):
        idx = m.start()
        bs = 0
        j = idx - 1
        while j >= 0 and text[j] == "\\":
            bs += 1
            j -= 1
        if bs % 2 == 0:
            cnt += 1
    return cnt


def extract_brace_group(text: str, start_brace: int) -> tuple[str, int]:
    depth = 0
    i = start_brace
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[start_brace + 1 : i], i + 1
        i += 1
    return text[start_brace + 1 :], len(text)


def validate_file(path: Path) -> list[str]:
    errors: list[str] = []
    raw_lines = path.read_text(encoding="utf-8").splitlines()
    clean_lines = [strip_comment(ln) for ln in raw_lines]
    clean_text = "\n".join(clean_lines)

    # 1. Balanced braces
    depth = 0
    for lineno, ln in enumerate(clean_lines, 1):
        i = 0
        while i < len(ln):
            if ln[i] == "\\" and i + 1 < len(ln):
                i += 2
                continue
            if ln[i] == "{":
                depth += 1
            elif ln[i] == "}":
                depth -= 1
                if depth < 0:
                    errors.append(f"{path.name}:{lineno}: Unexpected closing brace '}}'")
                    depth = 0
            i += 1
    if depth != 0:
        errors.append(f"{path.name}: Unbalanced braces (net open count = {depth})")

    # 2 & 3. tabularx checks
    tab_pat = re.compile(r"\\begin\{tabularx\}\s*\{[^{}]*\}\s*\{")
    pos = 0
    tab_ranges: list[tuple[int, int]] = []
    while True:
        m = tab_pat.search(clean_text, pos)
        if not m:
            break
        spec, body_start = extract_brace_group(clean_text, m.end() - 1)
        end_m = re.search(r"\\end\{tabularx\}", clean_text[body_start:])
        if not end_m:
            lineno = clean_text[: m.start()].count("\n") + 1
            errors.append(f"{path.name}:{lineno}: Unclosed tabularx environment")
            break
        body_end = body_start + end_m.start()
        after_end = body_start + end_m.end()
        tab_ranges.append((m.start(), after_end))

        expected_cols, has_stretch = count_tabularx_cols(spec)
        lineno = clean_text[: m.start()].count("\n") + 1
        if not has_stretch:
            errors.append(
                f"{path.name}:{lineno}: tabularx spec '{spec}' missing stretchable L/C/R/X column"
            )

        tail_chunk = clean_text[after_end : after_end + 12].lstrip()
        if not tail_chunk.startswith(r"\par"):
            end_ln = clean_text[:after_end].count("\n") + 1
            errors.append(f"{path.name}:{end_ln}: \\end{{tabularx}} not immediately followed by \\par")

        body = clean_text[body_start:body_end]
        rows = re.split(r"\\\\(?:\[[^\]]*\])?", body)
        for row in rows:
            stripped = re.sub(
                r"\\(rowcolor|tabhline|dirhline|grprule|tabbottomrule|hline|cline|toprule|midrule|bottomrule|specialrule)(\{[^}]*\})*",
                "",
                row,
            ).strip()
            if not stripped:
                continue
            mc_extra = 0
            for mc in re.finditer(r"\\multicolumn\{(\d+)\}", stripped):
                mc_extra += int(mc.group(1)) - 1
            amps = count_unescaped_amps(stripped)
            actual_cols = amps + 1 + mc_extra
            if expected_cols > 0 and actual_cols != expected_cols:
                row_ln = clean_text[: body_start + body.find(row)].count("\n") + 1
                errors.append(
                    f"{path.name}:{row_ln}: tabularx row has {actual_cols} cols, expected {expected_cols}"
                )
        pos = after_end

    for env in ("tabular", "array", "align", "align*", "aligned", "matrix", "pmatrix", "bmatrix", "cases"):
        for m in re.finditer(rf"\\begin\{{{re.escape(env)}\}}", clean_text):
            em = re.search(rf"\\end\{{{re.escape(env)}\}}", clean_text[m.end() :])
            if em:
                tab_ranges.append((m.start(), m.end() + em.end()))

    # 4. Zero unescaped & outside table/align environments
    for m in re.finditer(r"&", clean_text):
        idx = m.start()
        bs = 0
        j = idx - 1
        while j >= 0 and clean_text[j] == "\\":
            bs += 1
            j -= 1
        if bs % 2 != 0:
            continue
        if not any(s <= idx <= e for s, e in tab_ranges):
            lineno = clean_text[:idx].count("\n") + 1
            errors.append(f"{path.name}:{lineno}: Unescaped '&' outside tabular/align environment")

    # 5. Zero un-doubled #1..#9 inside zero-arg \newcommand{\tikz...}{...}
    for m in re.finditer(r"\\newcommand\s*\{\\tikz[A-Za-z@]*\}\s*(?!\[)\{", clean_text):
        body, _ = extract_brace_group(clean_text, m.end() - 1)
        for pm in re.finditer(r"(?<!#)#([1-9])", body):
            lineno = clean_text[: m.end() + pm.start()].count("\n") + 1
            errors.append(
                f"{path.name}:{lineno}: Single '#{pm.group(1)}' inside zero-arg TikZ macro (use '##{pm.group(1)}')"
            )

    # 6. Explicit align= on every multiline TikZ \node containing \\
    for m in re.finditer(r"\\node\b", clean_text):
        scan = m.end()
        opts = ""
        while scan < len(clean_text) and clean_text[scan].isspace():
            scan += 1
        if scan < len(clean_text) and clean_text[scan] == "[":
            depth_b = 1
            opt_start = scan + 1
            scan += 1
            while scan < len(clean_text) and depth_b > 0:
                if clean_text[scan] == "[":
                    depth_b += 1
                elif clean_text[scan] == "]":
                    depth_b -= 1
                scan += 1
            opts = clean_text[opt_start : scan - 1]
        semi = clean_text.find(";", scan)
        if semi == -1:
            continue
        brace_idx = clean_text.find("{", scan, semi)
        if brace_idx == -1:
            continue
        node_body, _ = extract_brace_group(clean_text, brace_idx)
        # Skip if using \hwSub or a built-in hw style that already sets align=center
        has_hw_style = bool(re.search(r"\bhw\s+(box|dev|state|step|dec|seg|note|lbl|pill)\b", opts))
        if r"\\" in node_body and "align=" not in opts and not has_hw_style:
            lineno = clean_text[: m.start()].count("\n") + 1
            errors.append(
                f"{path.name}:{lineno}: Multiline TikZ \\node (contains \\\\) missing explicit 'align=' option"
            )

    # 7. Zero stray spaces inside \tabitems or \hwTabItems
    if path.name in ("preamble.tex", "track_config.tex"):
        raw_text = "\n".join(raw_lines)
        for tm in re.finditer(r"\\(?:re)?newcommand\{\\(?:tabitems|hwTabItems)\}\{", raw_text):
            ti_raw, _ = extract_brace_group(raw_text, tm.end() - 1)
            ti_tex = re.sub(r"%[^\n]*\n[ \t]*", "", ti_raw).strip()
            if re.search(r",\s+", ti_tex) or re.search(r"\s+,", ti_tex):
                errors.append(f"{path.name}: Stray whitespace around commas in tab manifest")

    # 8. No trailing \clearpage at end of sec_*.tex files
    if path.name.startswith("sec_"):
        non_empty = [ln.strip() for ln in clean_lines if ln.strip()]
        if non_empty and re.match(r"^\\(clearpage|newpage)\b", non_empty[-1]):
            errors.append(
                f"{path.name}: Ends with trailing \\clearpage/\\newpage (main.tex already inserts \\clearpage)"
            )

    # 9. No direct \tikzifexternalizing wrapping blank lines or \par
    for m in re.finditer(r"\\tikzifexternalizing\s*\{", clean_text):
        b1, next_i = extract_brace_group(clean_text, m.end() - 1)
        b2 = ""
        if next_i < len(clean_text) and clean_text[next_i] == "{":
            b2, _ = extract_brace_group(clean_text, next_i)
        if "\n\n" in b1 or r"\par" in b1 or "\n\n" in b2 or r"\par" in b2:
            lineno = clean_text[: m.start()].count("\n") + 1
            errors.append(
                f"{path.name}:{lineno}: Direct \\tikzifexternalizing wraps \\par or blank lines (use \\hc@ifext)"
            )

    # 10. Zero digits or invalid chars inside \newcommand / \renewcommand macro names
    for m in re.finditer(r"\\(?:re)?newcommand\*?\s*\{\\([^}]+)\}", clean_text):
        mname = m.group(1)
        if not re.fullmatch(r"[A-Za-z@]+", mname):
            lineno = clean_text[: m.start()].count("\n") + 1
            errors.append(
                f"{path.name}:{lineno}: Invalid LaTeX macro name '\\{mname}' (letters only; digits break TeX!)"
            )

    return errors


def main() -> int:
    tex_files = sorted(Path.cwd().glob("*.tex"))
    if not tex_files:
        print("ERROR: No .tex files found in current directory.")
        return 1
    all_errors: list[str] = []
    for tf in tex_files:
        all_errors.extend(validate_file(tf))

    if all_errors:
        print(f"VALIDATION FAILED ({len(all_errors)} issue(s)):")
        for err in all_errors:
            print(f"  [FAIL] {err}")
        return 1

    print(f"VALIDATION PASSED: {len(tex_files)} .tex files checked — 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''

BUILD_VERIFY_SH = r'''#!/usr/bin/env bash
set -euo pipefail

TRACK_NAME="${TRACK_NAME:-$(basename "$PWD")}"
EXPECTED_PAGES="${EXPECTED_PAGES:-}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "================================================================"
echo " ${TRACK_NAME} — Pre-Flight & Build Audit"
echo "================================================================"

echo "[1/5] Running pre-flight LaTeX hygiene validator..."
python3 "${SCRIPT_DIR}/validate_tex.py"

echo "[2/5] Clearing TikZ external cache and building duplex main_duplex.pdf..."
make clean-cache
make duplex

echo "[3/5] Building simplex main.pdf (reusing tikzcache/)..."
make

echo "[4/5] Auditing PDF page counts..."
for f in main.pdf main_duplex.pdf; do
  if command -v pdfinfo >/dev/null 2>&1; then
    PAGES=$(pdfinfo "$f" | awk '/^Pages:/ {print $2}')
    echo " -> $f: $PAGES pages"
    if [ -n "${EXPECTED_PAGES}" ] && [ "$PAGES" != "${EXPECTED_PAGES}" ]; then
      echo " [WARN] Expected ${EXPECTED_PAGES} pages in $f, got $PAGES!"
    fi
  else
    echo " -> $f built (install poppler-utils for pdfinfo check)"
  fi
done

echo "[5/5] Auditing main.log for Overfull boxes and unresolved references..."
OVERFULL_H=$(grep -c "Overfull \\\\hbox" main.log || true)
OVERFULL_V=$(grep -c "Overfull \\\\vbox" main.log || true)
UNDEF_REF=$(grep -cE "Undefined|Page [0-9]* of \?\?" main.log || true)
echo " -> Overfull \hbox count : $OVERFULL_H"
echo " -> Overfull \vbox count : $OVERFULL_V"
echo " -> Unresolved refs/??   : $UNDEF_REF"

if [ "$OVERFULL_H" -gt 0 ]; then
  echo "--- Overfull \hbox details ---"
  grep -n "Overfull \\\\hbox" main.log | head -n 20
fi
if [ "$OVERFULL_V" -gt 0 ]; then
  echo "--- Overfull \vbox details ---"
  grep -n "Overfull \\\\vbox" main.log | head -n 20
fi

echo "Done."
'''

FILES = {
    "common/hw_binder.sty": (HW_BINDER_STY, False),
    "common/hw_tikz.sty": (HW_TIKZ_STY, False),
    "common/binder.mk": (BINDER_MK, False),
    "common/tools/validate_tex.py": (VALIDATE_TEX_PY, True),
    "common/tools/build_and_verify.sh": (BUILD_VERIFY_SH, True),
}


def main() -> None:
    for rel, (content, is_exec) in FILES.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        if is_exec:
            p.chmod(p.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        print(f" [OK] {rel}")


if __name__ == "__main__":
    main()
