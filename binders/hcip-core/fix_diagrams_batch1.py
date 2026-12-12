#!/usr/bin/env python3
r"""
fix_diagrams_batch1.py — Visual Collision Fixes for 3 TikZ Diagrams:
  1. Page 06 (\tikzIsisAreas in macros_igp.tex):
     - Taller Area boxes (y=0..3.05) so "Area 49.0002 (L2 Backbone)" sits
       cleanly above R4 (zero overlap).
     - Wider link corridor (x=5.20..6.70) with red border at x=5.95 and
       white-backed "L2 Adj" pills centered inside Area 49.0002's link span
       (clear of border, dashed box, and R4/R5).
     - Dedicated bottom strip for the ATT=1 / Route Leaking callout (zero
       overlap with R1--R3 line or R3 box).
  2. Page 07 (\tikzIsisSync in macros_igp.tex):
     - Taller panes (y=0..3.30) with generous spacing below header boxes
       (0.24 cm clear air above message 1) and 0.58 cm vertical step between
       all 4 arrows.
     - Wider lifeline span (4.85 cm) so white-backed labels sit cleanly
       between lifelines without clipping arrows or header boxes.
  3. Page 15 (\tikzPimSmFlow in macros_l2_mcast_v6.tex):
     - Raised RP node (y=2.85) with separated parallel diagonal arrows (1/5
       and 2/3) so sloped labels never touch each other or box corners.
     - Wrapped Step 4 red label onto 2 compact lines placed BELOW the direct
       SPT arrow inside the 6.14 cm gap between Src DR and Rcv DR (zero
       overlap with Src DR, Rcv DR, or diagonal arrows).

Selectively clears ONLY those 3 diagrams from tikzcache/ for a ~3s rebuild.

Usage:
    cd ~/Projects/hcip-core
    python3 fix_diagrams_batch1.py
    make duplex && make
"""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path.cwd()

NEW_ISIS_AREAS = r"""% ---- P06: IS-IS L1 / L1-2 / L2 Area Hierarchy & Route Leaking ----------------
\newcommand{\tikzIsisAreas}{%
  \cachetikz{igp-isis-areas}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      rtr/.style={draw=headerbg, fill=white, line width=0.55pt, rounded corners=2pt, minimum width=1.42cm, minimum height=0.66cm, font=\sffamily\bfseries\fontsize{5.4}{6.0}\selectfont, align=center}
    ]
      % Area 49.0001 (left: x = 0.00 .. 5.20, y = 0.55 .. 3.05)
      \draw[fill=fiberAqua!9, draw=fiberAqua!75, dashed, rounded corners=2.5pt, line width=0.55pt]
        (0.00, 0.55) rectangle (5.20, 3.05);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.5}{6.0}\selectfont, text=fiberAqua!75!black]
        at (0.12, 2.98) {Area 49.0001 (L1 Stub-like)};

      % Area 49.0002 (right: x = 6.70 .. 12.25, y = 0.55 .. 3.05)
      \draw[fill=ceeBlue!8, draw=ceeBlue!65, dashed, rounded corners=2.5pt, line width=0.55pt]
        (6.70, 0.55) rectangle (12.25, 3.05);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.5}{6.0}\selectfont, text=ceeBlue]
        at (6.82, 2.98) {Area 49.0002 (L2 Backbone)};

      % Routers (generous clearance below area titles at y = 2.98)
      \node[rtr, align=center] (r1) at (1.00, 1.68) {R1 (L1)\\\normalfont\fontsize{4.9}{5.4}\selectfont L1 LSDB};
      \node[rtr, fill=ceeViolet!12, draw=ceeViolet, align=center] (r2) at (4.20, 2.25) {R2 (L1/2)\\\normalfont\fontsize{4.9}{5.4}\selectfont L1+L2};
      \node[rtr, fill=ceeViolet!12, draw=ceeViolet, align=center] (r3) at (4.20, 1.10) {R3 (L1/2)\\\normalfont\fontsize{4.9}{5.4}\selectfont L1+L2};
      \node[rtr, fill=ceeBlue!12, draw=ceeBlue, align=center] (r4) at (8.70, 2.25) {R4 (L2)\\\normalfont\fontsize{4.9}{5.4}\selectfont L2 LSDB};
      \node[rtr, fill=ceeBlue!12, draw=ceeBlue, align=center] (r5) at (8.70, 1.10) {R5 (L2)\\\normalfont\fontsize{4.9}{5.4}\selectfont L2 LSDB};

      \node[font=\sffamily\fontsize{5.1}{5.7}\selectfont, align=left, text=headerbg] (net1) at (10.95, 2.25) {\cmd{192.168.10.0/24}\\(via R4)};
      \node[font=\sffamily\fontsize{5.1}{5.7}\selectfont, align=left, text=headerbg] (net2) at (10.95, 1.10) {\cmd{192.168.20.0/24}\\(via R5)};

      % Links
      \draw[line width=0.7pt, fiberAqua!75!black] (r1.east) -- node[above=1pt, sloped, font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=fiberAqua!75!black] {L1 Adj} (r2.west);
      \draw[line width=0.7pt, fiberAqua!75!black] (r1.east) -- node[below=1pt, sloped, font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=fiberAqua!75!black] {L1 Adj} (r3.west);
      \draw[line width=0.75pt, ceeBlue] (r2.east) -- (r4.west);
      \draw[line width=0.75pt, ceeBlue] (r3.east) -- (r5.west);
      \draw[line width=0.7pt, ceeBlue] (r4) -- (r5);
      \draw[line width=0.6pt, shellline] (r4.east) -- (net1.west);
      \draw[line width=0.6pt, shellline] (r5.east) -- (net2.west);

      % Clean white-backed L2 Adj pills positioned strictly inside x=6.80..7.90 (clear of border & R4/R5)
      \node[fill=white, draw=ceeBlue!50, rounded corners=1.2pt, inner sep=1.3pt, font=\sffamily\bfseries\fontsize{4.8}{5.3}\selectfont, text=ceeBlue] at (7.35, 2.25) {L2 Adj};
      \node[fill=white, draw=ceeBlue!50, rounded corners=1.2pt, inner sep=1.3pt, font=\sffamily\bfseries\fontsize{4.8}{5.3}\selectfont, text=ceeBlue] at (7.35, 1.10) {L2 Adj};

      % Boundary indicator centered cleanly in corridor x = 5.95
      \draw[withdrawnred, densely dotted, line width=0.85pt] (5.95, 0.50) -- (5.95, 3.10);
      \node[fill=white, inner sep=1.5pt, font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=withdrawnred, align=center] at (5.95, 1.68) {Area\\Border\\(On Link)};

      % Dedicated bottom note bar (completely clear of Area boxes & links)
      \node[fill=ceeYellow!18, draw=wireBrown!70, rounded corners=1.5pt, inner sep=2.2pt, minimum width=12.25cm, font=\sffamily\fontsize{5.0}{5.5}\selectfont, align=center] at (6.125, 0.18)
        {\textbf{L1 Inter-Area Rule:} R2 \& R3 set \textbf{ATT=1} in L1 LSPs $\to$ R1 installs default route \cmd{0/0}; configure \textbf{L2$\to$L1 Route Leaking} to prevent sub-optimal exit.};
    \end{tikzpicture}%
  }%
}"""

NEW_ISIS_SYNC = r"""% ---- P07: IS-IS LSDB Sync — Broadcast (DIS) vs P2P ---------------------------
\newcommand{\tikzIsisSync}{%
  \cachetikz{igp-isis-sync}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      hdr/.style={draw=headerbg, fill=headerbg, text=white, rounded corners=1.5pt, minimum width=1.55cm, minimum height=0.42cm, font=\sffamily\bfseries\fontsize{5.3}{5.8}\selectfont, align=center},
      msg/.style={font=\sffamily\fontsize{5.0}{5.5}\selectfont, fill=white, inner sep=1.2pt, align=center}
    ]
      % Left pane: Broadcast (DIS)
      \draw[fill=rowalt, draw=rulegray, rounded corners=2pt] (0.00, 0.00) rectangle (6.80, 3.28);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.5}{6.0}\selectfont, text=fiberAqua!80!black]
        at (0.12, 3.21) {Broadcast Network (DIS Periodic CSNP — No PSNP ACK)};

      \node[hdr, fill=fiberAqua!80!black, draw=fiberAqua!80!black] (b1) at (0.98, 2.66) {New Rtr (R3)};
      \node[hdr] (b2) at (5.82, 2.66) {DIS (R2)};
      \draw[shellline, line width=0.55pt] (b1.south) -- (0.98, 0.14);
      \draw[shellline, line width=0.55pt] (b2.south) -- (5.82, 0.14);

      \draw[->, ceeBlue, line width=0.72pt] (0.98, 1.98) -- node[above=2pt, msg] {1. Multicast Own LSP (MAC: -14 / -15)} (5.82, 1.98);
      \draw[->, wireOrange, line width=0.72pt] (5.82, 1.40) -- node[above=2pt, msg] {2. Periodic CSNP every \textbf{10\,s} (All Headers)} (0.98, 1.40);
      \draw[->, ceeViolet, line width=0.72pt] (0.98, 0.82) -- node[above=2pt, msg] {3. PSNP Request (Missing / Newer LSPs)} (5.82, 0.82);
      \draw[->, ceeGreen!80!black, line width=0.72pt] (5.82, 0.24) -- node[above=2pt, msg] {4. Multicast Requested LSPs (Synced!)} (0.98, 0.24);

      % Right pane: P2P Link
      \draw[fill=rowalt, draw=rulegray, rounded corners=2pt] (7.10, 0.00) rectangle (13.90, 3.28);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.5}{6.0}\selectfont, text=ceeBlue]
        at (7.22, 3.21) {Point-to-Point Link (Initial CSNP + Explicit PSNP ACK)};

      \node[hdr, fill=ceeBlue, draw=ceeBlue] (p1) at (8.08, 2.66) {R1 (P2P)};
      \node[hdr, fill=ceeBlue, draw=ceeBlue] (p2) at (12.92, 2.66) {R2 (P2P)};
      \draw[shellline, line width=0.55pt] (p1.south) -- (8.08, 0.14);
      \draw[shellline, line width=0.55pt] (p2.south) -- (12.92, 0.14);

      \draw[<->, wireOrange, line width=0.72pt] (8.08, 1.98) -- node[above=2pt, msg] {1. Exchange CSNP Once on Adj Up} (12.92, 1.98);
      \draw[->, ceeViolet, line width=0.72pt] (12.92, 1.40) -- node[above=2pt, msg] {2. PSNP Request Missing LSP (R1.00-00)} (8.08, 1.40);
      \draw[->, ceeBlue, line width=0.72pt] (8.08, 0.82) -- node[above=2pt, msg] {3. Send LSP (Starts 5\,s Retransmit Timer)} (12.92, 0.82);
      \draw[->, ceeGreen!80!black, line width=0.72pt] (12.92, 0.24) -- node[above=2pt, msg] {4. \textbf{PSNP ACK} (Stops Retransmission)} (8.08, 0.24);
    \end{tikzpicture}%
  }%
}"""

NEW_PIM_SM = r"""% ---- P15: PIM-SM Architecture — Register, RPT & RPT-to-SPT Switchover --------
\newcommand{\tikzPimSmFlow}{%
  \cachetikz{mcast-pim-sm}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      nd/.style={draw=headerbg, fill=white, line width=0.55pt, rounded corners=2pt, minimum width=1.45cm, minimum height=0.66cm, font=\sffamily\bfseries\fontsize{5.2}{5.7}\selectfont, align=center},
      lbl/.style={font=\sffamily\fontsize{4.9}{5.4}\selectfont, fill=white, inner sep=1pt, align=center}
    ]
      % Nodes (RP raised to y = 2.85 for generous diagonal separation)
      \node[nd, fill=ceeBlue!12, draw=ceeBlue, align=center] (src) at (0.85, 1.32) {Source S\\\normalfont\fontsize{4.7}{5.2}\selectfont 10.1.1.10};
      \node[nd, fill=wireOrange!14, draw=wireOrange, align=center] (sdr) at (3.55, 1.32) {Src DR\\\normalfont\fontsize{4.7}{5.2}\selectfont First-Hop};
      \node[nd, fill=ceeViolet!16, draw=ceeViolet, minimum width=1.85cm, align=center] (rp) at (7.35, 2.85) {RP (Root of RPT)\\\normalfont\fontsize{4.7}{5.2}\selectfont Static or BSR/C-RP};
      \node[nd, fill=ceeGreen!14, draw=ceeGreen!80!black, align=center] (rdr) at (11.15, 1.32) {Rcv DR\\\normalfont\fontsize{4.7}{5.2}\selectfont Last-Hop};
      \node[nd, fill=ceeBlue!12, draw=ceeBlue, align=center] (rcv) at (13.75, 1.32) {Receiver\\\normalfont\fontsize{4.7}{5.2}\selectfont IGMP Join};

      % Step 0: Source & IGMP
      \draw[->, headerbg, line width=0.7pt] (src) -- (sdr);
      \draw[<-, headerbg, line width=0.7pt] (rdr) -- node[above=1.5pt, lbl] {IGMP} (rcv);

      % Left Diagonal: Step 2 (Register up) & Step 3 ((S,G) Join down) well separated
      \draw[->, wireOrange, dashed, line width=0.8pt]
        ([xshift=-0.10cm]sdr.north) -- node[above=2pt, sloped, lbl, text=wireOrange] {\textbf{2.} Unicast Register (Encap)} ([yshift=0.14cm]rp.west);
      \draw[->, ceeViolet, line width=0.75pt]
        ([yshift=-0.16cm]rp.west) -- node[below=2pt, sloped, lbl, text=ceeViolet] {\textbf{3.} (S,G) Join / Reg-Stop} ([xshift=0.38cm]sdr.north);

      % Right Diagonal: Step 1 ((*,G) Join up) & Step 5 (RPT-Prune up) well separated
      \draw[->, ceeGreen!80!black, line width=0.8pt]
        ([xshift=0.10cm]rdr.north) -- node[above=2pt, sloped, lbl, text=ceeGreen!80!black] {\textbf{1.} (*,G) Join $\to$ RPT} ([yshift=0.14cm]rp.east);
      \draw[->, withdrawnred, dotted, line width=0.8pt]
        ([xshift=-0.38cm]rdr.north) -- node[below=2pt, sloped, lbl, text=withdrawnred] {\textbf{5.} (S,G) RPT-Prune} ([yshift=-0.16cm]rp.east);

      % Step 4: RPT-to-SPT Switchover (Direct arrow + compact 2-line label BELOW arrow)
      \draw[->, withdrawnred, line width=1.0pt] (rdr.west) -- (sdr.east);
      \node[fill=white, draw=withdrawnred!45, rounded corners=1.2pt, inner sep=1.8pt, font=\sffamily\fontsize{4.9}{5.6}\selectfont, text=withdrawnred, align=center] at (7.35, 0.85)
        {\textbf{4. RPT$\to$SPT Switchover:} Rcv DR sends \textbf{(S,G) Join} directly toward S\\(Huawei default: immediate on 1st pkt, \cmd{spt-switch-threshold 0})};

      % Bottom summary banner cleanly separated below Step 4 box
      \node[fill=hybridbg, draw=rulegray, rounded corners=1.5pt, inner sep=2.2pt, minimum width=13.5cm, font=\sffamily\fontsize{5.0}{5.5}\selectfont, align=center] at (7.30, 0.18)
        {\textbf{PIM-SM Summary:} (*,G) RPT connects Receivers to RP $\vert$ (S,G) SPT connects Source to RP, then Rcv DR switches to direct \textbf{(S,G) SPT} and prunes RP!};
    \end{tikzpicture}%
  }%
}"""


def replace_block(path: Path, pattern: str, replacement: str, label: str) -> None:
    txt = path.read_text(encoding="utf-8")
    rx = re.compile(pattern, re.S)
    if not rx.search(txt):
        raise RuntimeError(f"Could not find {label} block in {path.name}")
    new_txt = rx.sub(lambda _: replacement, txt, count=1)
    path.write_text(new_txt, encoding="utf-8", newline="\n")
    print(f"  [OK] Updated {label} in {path.name}")


def main() -> int:
    print(f"Patching 3 diagrams (P06 IS-IS Areas, P07 IS-IS Sync, P15 PIM-SM) in: {ROOT}")

    replace_block(
        ROOT / "macros_igp.tex",
        r"% ---- P06: IS-IS L1 / L1-2 / L2 Area Hierarchy & Route Leaking ----------------.*?(?=\n\n% ---- P07:)",
        NEW_ISIS_AREAS,
        r"\tikzIsisAreas",
    )
    replace_block(
        ROOT / "macros_igp.tex",
        r"% ---- P07: IS-IS LSDB Sync — Broadcast \(DIS\) vs P2P ---------------------------.*\Z",
        NEW_ISIS_SYNC + "\n",
        r"\tikzIsisSync",
    )
    replace_block(
        ROOT / "macros_l2_mcast_v6.tex",
        r"% ---- P15: PIM-SM Architecture — Register, RPT & RPT-to-SPT Switchover --------.*?(?=\n\n% ---- P16:)",
        NEW_PIM_SM,
        r"\tikzPimSmFlow",
    )

    # Selectively clear ONLY the 3 modified diagrams from tikzcache/
    cache_dir = ROOT / "tikzcache"
    removed = 0
    if cache_dir.exists():
        for stem in ("fig-igp-isis-areas*", "fig-igp-isis-sync*", "fig-mcast-pim-sm*"):
            for f in cache_dir.glob(stem):
                f.unlink()
                removed += 1
    print(f"  [OK] Cleared {removed} cached file(s) for the 3 updated diagrams")

    print("\nRunning pre-flight LaTeX validator...")
    res = subprocess.run([sys.executable, str(ROOT / "validate_tex.py")], cwd=ROOT)
    if res.returncode != 0:
        return res.returncode

    print("\nDone! Rebuild on WSL Ubuntu (rebuilds only those 3 diagrams):")
    print("  make duplex && make")
    return 0


if __name__ == "__main__":
    sys.exit(main())
