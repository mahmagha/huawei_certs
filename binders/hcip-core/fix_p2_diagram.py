#!/usr/bin/env python3
r"""
fix_p2_diagram.py — Clean Corridor Layout for Page 2 \tikzDevicePipeline
Fixes label-over-arrow and wire-over-title collisions in macros_igp.tex by:
  1. Expanding the white corridor between Control Plane and Data Plane (0.95 cm)
     with two non-crossing horizontal lanes (Blue FIB at y=2.52, Red Punt at y=2.13).
  2. Placing crisp white-filled pill labels centered on each horizontal lane
     (zero collision with arrowheads, dashed borders, or neighboring arrows).
  3. Anchoring the green Data Plane header to the top-right (clear of both
     vertical wires entering/leaving the Uplink LPU on the left).
  4. Clearing only tikzcache/fig-igp-device-pipeline* so rebuild takes ~2s.

Usage:
    cd ~/Projects/hcip-core
    python3 fix_p2_diagram.py
    make duplex && make
"""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path.cwd()

NEW_PIPELINE_MACRO = r"""% ---- P02: Modular Switch 3-Plane Architecture & Forwarding Pipeline ----------
\newcommand{\tikzDevicePipeline}{%
  \cachetikz{igp-device-pipeline}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      box/.style={draw=shellline, line width=0.55pt, rounded corners=2pt, inner sep=2.5pt, align=center},
      wirelbl/.style={rounded corners=1.2pt, inner sep=1.5pt, fill=white, line width=0.45pt, font=\sffamily\bfseries\fontsize{5.2}{5.7}\selectfont, align=center}
    ]
      % Control & Management Plane (Top: y = 2.80 .. 4.25)
      \draw[fill=ceeBlue!7, draw=ceeBlue!55, dashed, rounded corners=2.5pt, line width=0.55pt]
        (0, 2.80) rectangle (14.4, 4.25);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.8}{6.4}\selectfont, text=ceeBlue]
        at (0.14, 4.19) {CONTROL \& MANAGEMENT PLANE (MPU)};

      \node[box, fill=white, minimum width=3.1cm, minimum height=0.92cm, font=\sffamily\fontsize{5.7}{6.5}\selectfont, align=center] (proto) at (2.15, 3.41)
        {\textbf{Routing Protocols}\\OSPF / IS-IS / BGP / Static\\$\to$ Protocol RIBs};
      \node[box, fill=ceeBlue!15, draw=ceeBlue, minimum width=2.5cm, minimum height=0.92cm, font=\sffamily\fontsize{5.7}{6.5}\selectfont, align=center] (corerib) at (6.05, 3.41)
        {\textbf{Core IP RIB}\\Pref $\to$ Cost Selection\\Best Routes Only};
      \node[box, fill=white, minimum width=2.5cm, minimum height=0.92cm, font=\sffamily\fontsize{5.7}{6.5}\selectfont, align=center] (mpucpu) at (9.55, 3.41)
        {\textbf{MPU CPU / CP-CAR}\\ARP, OSPF, BGP, STP\\Rate-Limited Punt};
      \node[box, fill=ceeYellow!18, draw=wireBrown!75, minimum width=2.4cm, minimum height=0.92cm, font=\sffamily\fontsize{5.7}{6.5}\selectfont, align=center] (cmu) at (12.95, 3.41)
        {\textbf{Monitoring Plane}\\CMU / Env Sensors\\Temp / Fan / Power};

      \draw[->, ceeBlue, line width=0.65pt] (proto.east) -- (corerib.west);

      % Data / Forwarding Plane (Bottom: y = 0.00 .. 1.85)
      \draw[fill=ceeGreen!6, draw=ceeGreen!60, rounded corners=2.5pt, line width=0.55pt]
        (0, 0.00) rectangle (14.4, 1.85);
      \node[anchor=north east, font=\sffamily\bfseries\fontsize{5.8}{6.4}\selectfont, text=ceeGreen!85!black]
        at (14.26, 1.79) {DATA / FORWARDING PLANE (LPU + SFU) — Forwarding-Control Decoupling};

      \node[box, fill=white, minimum width=3.7cm, minimum height=1.16cm, font=\sffamily\fontsize{5.6}{6.4}\selectfont, align=center] (ulpu) at (2.35, 0.76)
        {\textbf{Uplink LPU (Ingress PFE)}\\1. Rx Signal \& Parse Frame\\2. Query Local \textbf{FIB} / MAC\\3. Slice / Fragment Cells};

      \node[box, fill=ceeGreen!16, draw=ceeGreen!80!black, minimum width=2.7cm, minimum height=1.16cm, font=\sffamily\fontsize{5.6}{6.4}\selectfont, align=center] (sfu) at (7.20, 0.76)
        {\textbf{SFU (Switch Fabric)}\\Non-Blocking Internal\\High-Speed Crossbar\\(All LPUs Interconnect)};

      \node[box, fill=white, minimum width=3.7cm, minimum height=1.16cm, font=\sffamily\fontsize{5.6}{6.4}\selectfont, align=center] (dlpu) at (12.05, 0.76)
        {\textbf{Downlink LPU (Egress PFE)}\\1. Reassemble Cells\\2. L2 Encap / QoS / ACL\\3. Tx Optical / Elec Signal};

      % Service packet fast path (thick green)
      \draw[->, ceeGreen!80!black, line width=1.15pt] (ulpu.east) -- node[above=1.5pt, font=\sffamily\bfseries\fontsize{5.3}{5.8}\selectfont, text=ceeGreen!80!black] {Cells + Out-Slot} (sfu.west);
      \draw[->, ceeGreen!80!black, line width=1.15pt] (sfu.east) -- node[above=1.5pt, font=\sffamily\bfseries\fontsize{5.3}{5.8}\selectfont, text=ceeGreen!80!black] {Switched Cells} (dlpu.west);

      % Upper corridor lane (y = 2.52): FIB Download (blue dashed down, zero crossings)
      \draw[->, ceeBlue, dashed, line width=0.80pt]
        (corerib.south) -- (6.05, 2.52) -- (1.55, 2.52) -- ([xshift=-0.80cm]ulpu.north);
      \node[wirelbl, draw=ceeBlue!55, text=ceeBlue] at (3.80, 2.52) {Download FIB};

      % Lower corridor lane (y = 2.13): Protocol Pkt Punt (red dotted up, zero crossings)
      \draw[->, withdrawnred, densely dotted, line width=0.90pt]
        ([xshift=1.10cm]ulpu.north) -- (3.45, 2.13) -- (9.55, 2.13) -- (mpucpu.south);
      \node[wirelbl, draw=withdrawnred!55, text=withdrawnred] at (6.85, 2.13) {Protocol Pkt Punt};
    \end{tikzpicture}%
  }%
}"""


def main() -> int:
    target = ROOT / "macros_igp.tex"
    if not target.exists():
        print("ERROR: macros_igp.tex not found in current directory.", file=sys.stderr)
        return 1

    txt = target.read_text(encoding="utf-8")
    pattern = re.compile(
        r"% ---- P02: Modular Switch 3-Plane Architecture & Forwarding Pipeline ----------.*?(?=\n% ---- P03/P04:)",
        re.S,
    )
    if not pattern.search(txt):
        print("ERROR: Could not locate \\tikzDevicePipeline block in macros_igp.tex.", file=sys.stderr)
        return 1

    new_txt = pattern.sub(lambda _: NEW_PIPELINE_MACRO + "\n", txt, count=1)
    target.write_text(new_txt, encoding="utf-8", newline="\n")
    print("  [OK] Updated \\tikzDevicePipeline in macros_igp.tex")

    # Invalidate only the single cached diagram so rebuild is fast
    cache_dir = ROOT / "tikzcache"
    removed = 0
    if cache_dir.exists():
        for f in cache_dir.glob("fig-igp-device-pipeline*"):
            f.unlink()
            removed += 1
    print(f"  [OK] Cleared {removed} cached file(s) for fig-igp-device-pipeline")

    print("\nRunning pre-flight LaTeX validator...")
    res = subprocess.run([sys.executable, str(ROOT / "validate_tex.py")], cwd=ROOT)
    if res.returncode != 0:
        return res.returncode

    print("\nDone! Rebuild on WSL Ubuntu (rebuilds only fig-igp-device-pipeline):")
    print("  make duplex && make")
    return 0


if __name__ == "__main__":
    sys.exit(main())
