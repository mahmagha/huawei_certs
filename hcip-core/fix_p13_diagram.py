#!/usr/bin/env python3
r"""
fix_p13_diagram.py — Fix Overflowing Green Sync Box on Page 13 (\tikzRstpStackMad)
Updates macros_l2_mcast_v6.tex by:
  1. Adding `text width=5.95cm` and an explicit 2-line wrap (`\\`) to the green
     "2. Sync" callout box so it stays strictly inside the left pane
     (x = 0.24 .. 6.36 inside 0.00 .. 6.60) instead of overflowing behind the
     right iStack/MAD pane.
  2. Increasing both pane heights from 2.55 cm to 2.75 cm so the 2-line green
     box and the right Relay Device box sit cleanly with generous top/bottom air.
  3. Selectively clearing only tikzcache/fig-l2-rstp-mad* for a ~2s rebuild.

Usage:
    cd ~/Projects/hcip-core
    python3 fix_p13_diagram.py
    make duplex && make
"""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path.cwd()

NEW_RSTP_MAD = r"""% ---- P13: RSTP P/A Handshake + iStack Split-Brain & MAD ----------------------
\newcommand{\tikzRstpStackMad}{%
  \cachetikz{l2-rstp-mad}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      sw/.style={draw=headerbg, fill=white, line width=0.55pt, rounded corners=2pt, minimum width=1.65cm, minimum height=0.68cm, font=\sffamily\bfseries\fontsize{5.2}{5.8}\selectfont, align=center},
      box/.style={draw=shellline, line width=0.5pt, rounded corners=1.8pt, inner sep=2.4pt, font=\sffamily\fontsize{5.0}{5.8}\selectfont, align=center}
    ]
      % Left pane: RSTP Fast P/A Handshake (y = 0.00 .. 2.75)
      \draw[fill=rowalt, draw=rulegray, rounded corners=2pt] (0.00, 0.00) rectangle (6.60, 2.75);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.4}{5.9}\selectfont, text=wireOrange]
        at (0.12, 2.68) {RSTP Fast P/A Handshake (P2P Full-Duplex Only)};

      \node[sw, fill=wireOrange!14, draw=wireOrange, align=center] (up) at (1.35, 1.72) {Upstream SW\\\normalfont\fontsize{4.8}{5.3}\selectfont DP (Discarding)};
      \node[sw, fill=ceeBlue!12, draw=ceeBlue, align=center] (dn) at (5.25, 1.72) {Downstream SW\\\normalfont\fontsize{4.8}{5.3}\selectfont RP (Syncs Non-Edge)};

      \draw[->, wireOrange, line width=0.75pt] ([yshift=0.14cm]up.east) -- node[above=1.5pt, font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=wireOrange] {1. Proposal (P=1)} ([yshift=0.14cm]dn.west);
      \draw[->, ceeGreen!80!black, line width=0.75pt] ([yshift=-0.14cm]dn.west) -- node[below=1.5pt, font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=ceeGreen!80!black] {3. Agreement (A=1)} ([yshift=-0.14cm]up.east);

      % Bounded 2-line Sync callout strictly inside left pane (x = 0.24 .. 6.36)
      \node[box, fill=ceeGreen!10, draw=ceeGreen!70!black, text width=5.95cm, align=center] at (3.30, 0.52)
        {\textbf{2. Sync:} Downstream blocks all non-edge DPs first, then sends \textbf{Agreement}\\$\to$ Both DP \& RP jump straight to \textbf{Forwarding} ($<1$\,s)!};

      % Right pane: iStack / CSS Split-Brain & MAD (y = 0.00 .. 2.75)
      \draw[fill=rowalt, draw=rulegray, rounded corners=2pt] (6.90, 0.00) rectangle (13.90, 2.75);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.4}{5.9}\selectfont, text=ceeBlue]
        at (7.02, 2.68) {iStack / CSS Split-Brain \& MAD Recovery};

      \node[sw, fill=ceeGreen!14, draw=ceeGreen!80!black, align=center] (m1) at (8.35, 1.82) {SW1 (Master)\\\normalfont\fontsize{4.8}{5.3}\selectfont Active Stack A};
      \node[sw, fill=withdrawnred!12, draw=withdrawnred, align=center] (m2) at (12.45, 1.82) {SW2 (New Master)\\\normalfont\fontsize{4.8}{5.3}\selectfont Compete $\to$ Recovery};
      \node[sw, fill=ceeViolet!10, draw=ceeViolet, minimum width=2.45cm, minimum height=0.54cm, align=center] (rel) at (10.40, 0.52) {Relay Device (Eth-Trunk)\\\normalfont\fontsize{4.7}{5.2}\selectfont Relay MAD via LACP};

      % Broken stack link
      \draw[withdrawnred, dashed, line width=0.8pt] (m1.east) -- node[above=1.5pt, font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=withdrawnred] {Stack Link Fail ($\times$)} (m2.west);
      % Direct MAD link
      \draw[<->, wireOrange, line width=0.7pt] ([yshift=-0.20cm]m1.east) -- node[below=1.5pt, font=\sffamily\bfseries\fontsize{4.7}{5.2}\selectfont, text=wireOrange] {Direct MAD (Dedicated Link)} ([yshift=-0.20cm]m2.west);
      % Relay MAD links
      \draw[<->, ceeViolet, line width=0.65pt] (m1.south) -- (rel.west);
      \draw[<->, ceeViolet, line width=0.65pt] (m2.south) -- (rel.east);
    \end{tikzpicture}%
  }%
}"""


def main() -> int:
    target = ROOT / "macros_l2_mcast_v6.tex"
    if not target.exists():
        print("ERROR: macros_l2_mcast_v6.tex not found in current directory.", file=sys.stderr)
        return 1

    txt = target.read_text(encoding="utf-8")
    pattern = re.compile(
        r"% ---- P13: RSTP P/A Handshake \+ iStack Split-Brain & MAD ----------------------.*?(?=\n\n% ---- P14:)",
        re.S,
    )
    if not pattern.search(txt):
        print("ERROR: Could not locate \\tikzRstpStackMad in macros_l2_mcast_v6.tex.", file=sys.stderr)
        return 1

    new_txt = pattern.sub(lambda _: NEW_RSTP_MAD, txt, count=1)
    target.write_text(new_txt, encoding="utf-8", newline="\n")
    print("  [OK] Updated \\tikzRstpStackMad in macros_l2_mcast_v6.tex")

    cache_dir = ROOT / "tikzcache"
    removed = 0
    if cache_dir.exists():
        for f in cache_dir.glob("fig-l2-rstp-mad*"):
            f.unlink()
            removed += 1
    print(f"  [OK] Cleared {removed} cached file(s) for fig-l2-rstp-mad")

    print("\nRunning pre-flight LaTeX validator...")
    res = subprocess.run([sys.executable, str(ROOT / "validate_tex.py")], cwd=ROOT)
    if res.returncode != 0:
        return res.returncode

    print("\nDone! Rebuild on WSL Ubuntu (~2s):")
    print("  make duplex && make")
    return 0


if __name__ == "__main__":
    sys.exit(main())
