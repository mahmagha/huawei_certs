#!/usr/bin/env python3
r"""
fix_p12_diagram.py — Fix Title-Behind-Block Overlap on Page 12 (\tikzMqcPbrFlow)
Updates macros_bgp_pol.tex by:
  1. Expanding both panes from y=2.55 to y=3.15 with titles anchored at y=3.08.
  2. Shifting ASBR1 down to y=2.26 (0.18 cm clear air below the red title) and
     ASBR2 to y=0.56 (0.16 cm above bottom border), opening a 0.90 cm center
     corridor for the red anti-loop note at y=1.41 (0.26 cm clear air above/below).
  3. Centering OSPF, IS-IS, and all 3 MQC pipeline blocks at y=1.41 so left and
     right panes align cleanly.
  4. Selectively clearing only tikzcache/fig-pol-mqc-redist* for a ~2s rebuild.

Usage:
    cd ~/Projects/hcip-core
    python3 fix_p12_diagram.py
    make duplex && make
"""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path.cwd()

NEW_MQC_REDIST = r"""% ---- P12: Dual-Point Redistribution Loop Fix & MQC Pipeline ------------------
\newcommand{\tikzMqcPbrFlow}{%
  \cachetikz{pol-mqc-redist}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      box/.style={draw=headerbg, fill=white, line width=0.55pt, rounded corners=2pt, inner sep=2.2pt, align=center, font=\sffamily\fontsize{5.3}{6.0}\selectfont}
    ]
      % Left half: Dual-Point Redistribution Tagging (y = 0.00 .. 3.15)
      \draw[fill=rowalt, draw=rulegray, rounded corners=2pt] (0.00, 0.00) rectangle (6.65, 3.15);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.5}{6.0}\selectfont, text=withdrawnred]
        at (0.12, 3.08) {Dual-Point Redistribution: Tagging + Pref Anti-Loop};

      \node[box, fill=ceeGreen!10, draw=ceeGreen!80!black, minimum width=1.15cm, align=center] (os) at (0.95, 1.41) {\textbf{OSPF}\\Pref 10\\ASE 150};
      \node[box, fill=ceeBlue!12, draw=ceeBlue, minimum width=1.50cm, align=center] (asbr1) at (3.32, 2.26) {\textbf{ASBR1}\\Set Tag 100\\Deny Tag 200};
      \node[box, fill=ceeBlue!12, draw=ceeBlue, minimum width=1.50cm, align=center] (asbr2) at (3.32, 0.56) {\textbf{ASBR2}\\Set Tag 200\\Deny Tag 100};
      \node[box, fill=fiberAqua!12, draw=fiberAqua!80!black, minimum width=1.15cm, align=center] (is) at (5.70, 1.41) {\textbf{IS-IS}\\Pref 15\\Wide Cost};

      \draw[<->, ceeGreen!80!black, line width=0.65pt] (os.east) -- (asbr1.west);
      \draw[<->, ceeGreen!80!black, line width=0.65pt] (os.east) -- (asbr2.west);
      \draw[<->, fiberAqua!80!black, line width=0.65pt] (asbr1.east) -- (is.west);
      \draw[<->, fiberAqua!80!black, line width=0.65pt] (asbr2.east) -- (is.west);
      \node[font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=withdrawnred, align=center]
        at (3.32, 1.41) {Tag Blocks Feedback\\+ Raise IS-IS Pref $>$ 150};

      % Right half: MQC 3-Stage Pipeline (y = 0.00 .. 3.15)
      \draw[fill=rowalt, draw=rulegray, rounded corners=2pt] (6.95, 0.00) rectangle (13.95, 3.15);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.5}{6.0}\selectfont, text=ceeViolet]
        at (7.07, 3.08) {MQC Modular QoS \& Interface PBR Processing Pipeline};

      \node[box, fill=ceeBlue!12, draw=ceeBlue, minimum width=2.05cm, minimum height=1.50cm, align=center] (c) at (8.20, 1.41)
        {\textbf{1. Classifier}\\(\cmd{operator or/and})\\Match ACL, VLAN,\\DSCP, MAC, 802.1p};
      \node[box, fill=ceeViolet!12, draw=ceeViolet, minimum width=2.05cm, minimum height=1.50cm, align=center] (b) at (10.55, 1.41)
        {\textbf{2. Behavior}\\Action: \cmd{permit}/\cmd{deny},\\\cmd{redirect} (PBR),\\CAR, Remark, Mirror};
      \node[box, fill=ceeGreen!12, draw=ceeGreen!80!black, minimum width=1.85cm, minimum height=1.50cm, align=center] (p) at (12.80, 1.41)
        {\textbf{3. Policy}\\Bind C $\to$ B\\Apply: IF / VLAN\\/ Global (In/Out)};

      \draw[->, headerbg, line width=0.75pt] (c) -- (b);
      \draw[->, headerbg, line width=0.75pt] (b) -- (p);
    \end{tikzpicture}%
  }%
}"""


def main() -> int:
    target = ROOT / "macros_bgp_pol.tex"
    if not target.exists():
        print("ERROR: macros_bgp_pol.tex not found in current directory.", file=sys.stderr)
        return 1

    txt = target.read_text(encoding="utf-8")
    pattern = re.compile(
        r"% ---- P12: Dual-Point Redistribution Loop Fix & MQC Pipeline ------------------.*\Z",
        re.S,
    )
    if not pattern.search(txt):
        print("ERROR: Could not locate \\tikzMqcPbrFlow in macros_bgp_pol.tex.", file=sys.stderr)
        return 1

    new_txt = pattern.sub(lambda _: NEW_MQC_REDIST + "\n", txt, count=1)
    target.write_text(new_txt, encoding="utf-8", newline="\n")
    print("  [OK] Updated \\tikzMqcPbrFlow in macros_bgp_pol.tex")

    cache_dir = ROOT / "tikzcache"
    removed = 0
    if cache_dir.exists():
        for f in cache_dir.glob("fig-pol-mqc-redist*"):
            f.unlink()
            removed += 1
    print(f"  [OK] Cleared {removed} cached file(s) for fig-pol-mqc-redist")

    print("\nRunning pre-flight LaTeX validator...")
    res = subprocess.run([sys.executable, str(ROOT / "validate_tex.py")], cwd=ROOT)
    if res.returncode != 0:
        return res.returncode

    print("\nDone! Rebuild on WSL Ubuntu (~2s):")
    print("  make duplex && make")
    return 0


if __name__ == "__main__":
    sys.exit(main())
