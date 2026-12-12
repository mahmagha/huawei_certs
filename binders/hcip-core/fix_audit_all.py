#!/usr/bin/env python3
r"""
fix_audit_all.py — Comprehensive Visual, Technical & Typography Upgrade (P01-P24)

Applies all fixes identified in the full 24-page PDF audit:
  1. 3 Graphical Diagram Fixes (selectively invalidates only those 3 in tikzcache/):
     - P10 (\tikzBgpRrLoops in macros_bgp_pol.tex): widens inter-cluster corridor
       (1.90 cm) for white-backed IBGP/CL:[1.1] pill, increases diagonal link
       separation, and moves the red Anti-Loop banner into a dedicated strip below
       both clusters.
     - P16 (\tikzIpvSixHeaderNdp in macros_l2_mcast_v6.tex): aligns Ver (4b): 6
       onto a single crisp row matching Traffic Class & Flow Label (0 overlap with
       Payload Length).
     - P19 (\tikzIpsecPacketMode in macros_sec_ha_wlan.tex): increases vertical
       separation between the Encrypted and Authenticated curly braces by 0.20 cm.

  2. 5 Technical & CLI Accuracy Fixes:
     - P01 & P09: aligns "12-rule (+ ECMP)" terminology with the 12 numbered boxes
       and official H12-821 course deck.
     - P02: clarifies Huawei EBGP & IBGP preference = 255 (unlike Cisco 20/200).
     - P04: corrects RFC 3101 (Type 5 E1/E2 beats equal-cost Type 7 N1/N2) vs
       rfc1583 compatible distinction.
     - P05: corrects P-bit vs nssa suppress-forwarding-address (FA=0.0.0.0 in
       translated Type 5) vs nssa no-import-route.
     - P22: corrects VRP SNMPv3 system-view syntax for authentication-mode and
       privacy-mode under snmp-agent usm-user v3.

  3. Calibrated Typography & Vertical Fill Upgrade (P02-P24):
     - Upgrades body table font sizes from ~6.2pt to 6.8-7.7pt with generous
       \arraystretch (1.20-1.50) and section spacing calibrated per-page & per-column
       to bring vertical page fill from 43-65% up to ~80-90% and balance uneven
       columns (P06, P08, P09, P12, P14, P15, P16, P17, P18, P19, P21, P22, P23).
     - Proportionally widens fixed M{...cm}/K{...cm} columns to match the new font
       size (while keeping >= 4.0 cm for every stretchable L column) to prevent
       Overfull \hbox warnings.

Usage:
    cd ~/Projects/hcip-core
    python3 fix_audit_all.py
    ./build_and_verify.sh
"""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path.cwd()

# ==============================================================================
# 1. THREE DIAGRAM FIXES (P10, P16, P19)
# ==============================================================================

NEW_P10_RR = r"""% ---- P10: BGP Route Reflector Rules & Loop Prevention ------------------------
\newcommand{\tikzBgpRrLoops}{%
  \cachetikz{bgp-rr-loops}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      rtr/.style={draw=headerbg, fill=white, line width=0.55pt, rounded corners=2pt, minimum width=1.42cm, minimum height=0.62cm, font=\sffamily\bfseries\fontsize{5.2}{5.8}\selectfont, align=center},
      note/.style={rounded corners=1.5pt, inner sep=2.0pt, font=\sffamily\fontsize{5.0}{5.5}\selectfont, align=center}
    ]
      % AS 200 container (y = 0.54 .. 3.22)
      \draw[fill=ceeBlue!5, draw=ceeBlue!55, dashed, rounded corners=2.5pt, line width=0.55pt]
        (0.00, 0.54) rectangle (13.40, 3.22);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.5}{6.0}\selectfont, text=ceeBlue]
        at (0.14, 3.16) {AS 200 — Route Reflector (RR) Reflection \& Anti-Loop Mechanics};

      % Cluster 1 box (left: x = 0.22 .. 5.75)
      \draw[fill=ceeViolet!7, draw=ceeViolet!60, rounded corners=2pt, line width=0.5pt]
        (0.22, 0.70) rectangle (5.75, 2.82);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.1}{5.6}\selectfont, text=ceeViolet]
        at (0.32, 2.76) {Cluster 1 (ID: 10.0.1.1)};

      % Cluster 2 box (right: x = 7.65 .. 13.18 -> wide 1.90 cm corridor!)
      \draw[fill=fiberAqua!8, draw=fiberAqua!70!black, rounded corners=2pt, line width=0.5pt]
        (7.65, 0.70) rectangle (13.18, 2.82);
      \node[anchor=north west, font=\sffamily\bfseries\fontsize{5.1}{5.6}\selectfont, text=fiberAqua!75!black]
        at (7.75, 2.76) {Cluster 2 (ID: 10.0.2.2)};

      % Routers (generous vertical separation 2.12 vs 1.16)
      \node[rtr, fill=white, align=center] (c1) at (1.22, 2.12) {C1 (Client)\\\normalfont\fontsize{4.7}{5.2}\selectfont 10.0.3.3};
      \node[rtr, fill=white, align=center] (c2) at (1.22, 1.16) {C2 (Client)\\\normalfont\fontsize{4.7}{5.2}\selectfont 10.0.4.4};
      \node[rtr, fill=ceeViolet!14, draw=ceeViolet, align=center] (rr1) at (4.72, 1.64) {RR1\\\normalfont\fontsize{4.7}{5.2}\selectfont 10.0.1.1};
      \node[rtr, fill=fiberAqua!16, draw=fiberAqua!80!black, align=center] (rr2) at (8.68, 1.64) {RR2\\\normalfont\fontsize{4.7}{5.2}\selectfont 10.0.2.2};
      \node[rtr, fill=white, align=center] (nc) at (12.18, 2.12) {R5 (Non-Cli)\\\normalfont\fontsize{4.7}{5.2}\selectfont 10.0.5.5};
      \node[rtr, fill=ceeGreen!12, draw=ceeGreen!80!black, align=center] (c3) at (12.18, 1.16) {C3 (Client)\\\normalfont\fontsize{4.7}{5.2}\selectfont 10.0.6.6};

      % IBGP links & arrows
      \draw[->, ceeGreen!80!black, line width=0.75pt] (c1.east) -- node[above=1.5pt, sloped, font=\sffamily\fontsize{4.7}{5.2}\selectfont, text=ceeGreen!80!black] {1. Prefix} (rr1.west);
      \draw[->, ceeViolet, line width=0.75pt] (rr1.west) -- node[below=1.5pt, sloped, font=\sffamily\fontsize{4.7}{5.2}\selectfont, text=ceeViolet] {Reflect (Orig=C1)} (c2.east);
      \draw[<->, ceeBlue, line width=0.8pt] (rr1.east) -- (rr2.west);
      \node[fill=white, draw=ceeBlue!55, rounded corners=1.2pt, inner sep=1.4pt, font=\sffamily\bfseries\fontsize{4.7}{5.3}\selectfont, text=ceeBlue, align=center] at (6.70, 1.64) {IBGP\\CL:[1.1]};
      \draw[->, withdrawnred, dashed, line width=0.7pt] (nc.west) -- node[above=1.5pt, sloped, font=\sffamily\fontsize{4.6}{5.1}\selectfont, text=withdrawnred] {Non-Cli $\not\to$ Non-Cli} (rr2.east);
      \draw[->, fiberAqua!80!black, line width=0.75pt] (rr2.east) -- node[below=1.5pt, sloped, font=\sffamily\fontsize{4.7}{5.2}\selectfont, text=fiberAqua!80!black] {CL:[2.2, 1.1]} (c3.west);

      % Dedicated full-width Anti-Loop bar cleanly BELOW AS 200 box
      \node[note, fill=withdrawnred!10, draw=withdrawnred, text=withdrawnred, minimum width=13.40cm, align=center] at (6.70, 0.20)
        {\textbf{Anti-Loop Rules:} Speaker drops update if own RID appears in \textbf{Originator\_ID}; RR drops update if own CID appears in \textbf{Cluster\_List}.};
    \end{tikzpicture}%
  }%
}"""

NEW_P16_IPV6 = r"""% ---- P16: IPv6 40-Byte Fixed Header & Extension Chain ------------------------
\newcommand{\tikzIpvSixHeaderNdp}{%
  \cachetikz{ipv6-hdr-chain}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      fld/.style={draw=headerbg, fill=white, line width=0.5pt, minimum height=0.48cm, font=\sffamily\fontsize{5.0}{5.5}\selectfont, align=center},
      ext/.style={draw=ceeBlue, fill=ceeBlue!10, rounded corners=1.5pt, minimum height=0.50cm, font=\sffamily\bfseries\fontsize{5.0}{5.5}\selectfont, align=center}
    ]
      % IPv6 40-Byte Fixed Header (left half: x = 0.00 .. 6.36, 4 exact rows of 0.48 cm)
      \node[anchor=west, font=\sffamily\bfseries\fontsize{5.4}{5.9}\selectfont, text=ceeBlue]
        at (0.00, 2.46) {IPv6 Fixed 40-Byte Header (No Checksum, No IHL, No Frag!)};

      % Row 1 (y = 1.96): exact widths 1.26 + 1.80 + 3.30 = 6.36 cm
      \node[fld, fill=ceeBlue!14, minimum width=1.26cm] at (0.63, 1.96) {\textbf{Ver: 6} (4b)};
      \node[fld, fill=ceeBlue!14, minimum width=1.80cm] at (2.16, 1.96) {\textbf{Traffic Class (8b)}};
      \node[fld, fill=ceeBlue!14, minimum width=3.30cm] at (4.71, 1.96) {\textbf{Flow Label (20b)}};

      % Row 2 (y = 1.48): exact widths 3.16 + 1.60 + 1.60 = 6.36 cm
      \node[fld, fill=rowalt, minimum width=3.16cm] at (1.58, 1.48) {\textbf{Payload Length (16b)}};
      \node[fld, fill=wireOrange!16, draw=wireOrange, minimum width=1.60cm] at (3.96, 1.48) {\textbf{Next Hdr (8b)}};
      \node[fld, fill=rowalt, minimum width=1.60cm] at (5.56, 1.48) {\textbf{Hop Limit (8b)}};

      % Row 3 & Row 4 (y = 1.00, 0.52): exact width 6.36 cm
      \node[fld, fill=ceeGreen!10, minimum width=6.36cm] at (3.18, 1.00) {\textbf{Source IPv6 Address (128 bits / 16 Bytes)}};
      \node[fld, fill=ceeGreen!10, minimum width=6.36cm] at (3.18, 0.52) {\textbf{Destination IPv6 Address (128 bits / 16 Bytes)}};

      % Extension Header Chain (right half)
      \node[anchor=west, font=\sffamily\bfseries\fontsize{5.4}{5.9}\selectfont, text=ceeViolet]
        at (6.76, 2.46) {Extension Header Chain (Next Header Pointers)};

      \node[ext, fill=headerbg, draw=headerbg, text=white, minimum width=1.50cm, align=center] (e0) at (7.56, 1.84) {IPv6 Base\\NH=0 / 43};
      \node[ext, fill=ceeViolet!12, draw=ceeViolet, minimum width=1.56cm, align=center] (e1) at (9.52, 1.84) {Hop-by-Hop\\(0) / Dest (60)};
      \node[ext, fill=wireOrange!12, draw=wireOrange, minimum width=1.56cm, align=center] (e2) at (11.48, 1.84) {Routing (43)\\/ Frag (44)};
      \node[ext, fill=ceeGreen!14, draw=ceeGreen!80!black, minimum width=1.58cm, align=center] (e3) at (13.45, 1.84) {AH(51)/ESP(50)\\$\to$ TCP/UDP/58};

      \draw[->, headerbg, line width=0.65pt] (e0) -- (e1);
      \draw[->, headerbg, line width=0.65pt] (e1) -- (e2);
      \draw[->, headerbg, line width=0.65pt] (e2) -- (e3);

      % RA M/O Flags Mini-Matrix (bottom right, cleanly aligned with header bottom)
      \node[fill=hybridbg, draw=rulegray, rounded corners=1.8pt, inner sep=2.8pt, minimum width=7.46cm, font=\sffamily\fontsize{5.0}{5.9}\selectfont, align=left] at (10.50, 0.84)
        {\textbf{ICMPv6 RA Flags (M / O):}\\
         $\bullet$ \textbf{M=0, O=0:} Pure \textbf{SLAAC} (Prefix from RA + EUI-64/Random IID)\\
         $\bullet$ \textbf{M=0, O=1:} \textbf{Stateless DHCPv6} (IP via SLAAC; DNS/NTP via DHCPv6)\\
         $\bullet$ \textbf{M=1, O=x:} \textbf{Stateful DHCPv6} (IP + DNS + lease from DHCPv6 server)};
    \end{tikzpicture}%
  }%
}"""

NEW_P19_IPSEC = r"""% ---- P19: IPsec AH vs ESP — Transport Mode vs Tunnel Mode Anatomy ------------
\newcommand{\tikzIpsecPacketMode}{%
  \cachetikz{sec-ipsec-anatomy}{%
    \begin{tikzpicture}[
      >=Latex,
      font=\sffamily,
      seg/.style={draw=headerbg, line width=0.5pt, minimum height=0.48cm, font=\sffamily\bfseries\fontsize{5.0}{5.5}\selectfont, align=center}
    ]
      % Row 1: Original IP Packet
      \node[anchor=west, font=\sffamily\bfseries\fontsize{5.2}{5.7}\selectfont, text=headerbg] at (0.0, 2.38) {Original IP:};
      \node[seg, fill=rowalt, minimum width=1.85cm] (o1) at (3.65, 2.38) {Orig IP Hdr};
      \node[seg, fill=ceeBlue!12, draw=ceeBlue, minimum width=3.55cm] (o2) at (6.35, 2.38) {TCP / UDP + Payload};

      % Row 2: ESP Transport Mode (Host-to-Host)
      \node[anchor=west, font=\sffamily\bfseries\fontsize{5.2}{5.7}\selectfont, text=ceeBlue] at (0.0, 1.56) {ESP Transport:};
      \node[seg, fill=rowalt, minimum width=1.85cm] (t1) at (3.65, 1.56) {Orig IP Hdr};
      \node[seg, fill=ceeViolet!16, draw=ceeViolet, minimum width=1.35cm] (t2) at (5.25, 1.56) {ESP Hdr};
      \node[seg, fill=ceeGreen!16, draw=ceeGreen!80!black, minimum width=3.20cm] (t3) at (7.525, 1.56) {TCP/UDP + Data};
      \node[seg, fill=ceeGreen!16, draw=ceeGreen!80!black, minimum width=1.25cm] (t4) at (9.75, 1.56) {ESP Trl};
      \node[seg, fill=wireOrange!18, draw=wireOrange, minimum width=1.35cm] (t5) at (11.05, 1.56) {ESP Auth};

      % Row 3: ESP Tunnel Mode (Site-to-Site GW — Most Common)
      \node[anchor=west, font=\sffamily\bfseries\fontsize{5.2}{5.7}\selectfont, text=withdrawnred] at (0.0, 0.72) {ESP Tunnel:};
      \node[seg, fill=withdrawnred!14, draw=withdrawnred, minimum width=1.85cm] (u0) at (3.65, 0.72) {New IP Hdr};
      \node[seg, fill=ceeViolet!16, draw=ceeViolet, minimum width=1.35cm] (u1) at (5.25, 0.72) {ESP Hdr};
      \node[seg, fill=ceeGreen!16, draw=ceeGreen!80!black, minimum width=1.55cm] (u2) at (6.70, 0.72) {Orig IP Hdr};
      \node[seg, fill=ceeGreen!16, draw=ceeGreen!80!black, minimum width=2.45cm] (u3) at (8.70, 0.72) {TCP/UDP + Data};
      \node[seg, fill=ceeGreen!16, draw=ceeGreen!80!black, minimum width=1.15cm] (u4) at (10.50, 0.72) {ESP Trl};
      \node[seg, fill=wireOrange!18, draw=wireOrange, minimum width=1.35cm] (u5) at (11.75, 0.72) {ESP Auth};

      % Coverage braces underneath Row 3 (generous 0.62 cm gap between brace 1 & brace 2)
      \draw[decorate, decoration={brace, amplitude=3pt, mirror}, ceeGreen!80!black, line width=0.7pt]
        (5.95, 0.40) -- (11.05, 0.40) node[midway, below=3pt, font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=ceeGreen!80!black] {Encrypted (AES / SM4)};
      \draw[decorate, decoration={brace, amplitude=3pt, mirror}, ceeViolet, line width=0.7pt]
        (4.58, -0.22) -- (11.05, -0.22) node[midway, below=3pt, font=\sffamily\bfseries\fontsize{4.9}{5.4}\selectfont, text=ceeViolet] {Authenticated by ESP Auth (HMAC-SHA256) — New IP Hdr NOT auth (NAT-T OK!)};
    \end{tikzpicture}%
  }%
}"""

# ==============================================================================
# 2. FIVE TECHNICAL & CLI ACCURACY PATCHES
# ==============================================================================

TECH_PATCHES = [
    (
        "sec_index.tex",
        "Well-Known/Optional matrix, Huawei 13-step best-path, BGP ECMP",
        "Well-Known/Optional matrix, Huawei 12-rule best-path, BGP ECMP",
        "Align P01 index with 12-rule BGP selection funnel",
    ),
    (
        "sec_bgp.tex",
        r"13-Step Selection \& BGP ECMP",
        r"12-Rule Selection (+ ECMP) \& Tie-Breakers",
        "Align P09 subtitle with 12 numbered selection steps + ECMP",
    ),
    (
        "sec_arch_ospf.tex",
        r"Internal pref: EBGP (255) vs IBGP (255)",
        r"Both EBGP \& IBGP = 255 on Huawei (unlike Cisco 20/200)",
        "Clarify Huawei EBGP/IBGP preference on P02",
    ),
    (
        "sec_arch_ospf.tex",
        r"Note: E1 vs N1 (same cost $\to$ E1/N1 equal on Huawei RFC 3101; verify RFC 3101 \cmd{rfc1583 compatible}).",
        r"Under RFC 3101 (Huawei default), equal-cost \textbf{Type 5 (E1/E2) beats Type 7 (N1/N2)}. (\cmd{rfc1583 compatible} controls legacy multi-area ASBR path preference.)",
        "Correct RFC 3101 vs rfc1583 compatible note on P04",
    ),
    (
        "sec_arch_ospf.tex",
        r"(e.g., ABR-originated Type 7 default route has P=0, or \cmd{nssa suppress-forwarding-address}).",
        r"(e.g., ABR-originated Type 7 default route has P=0, or \cmd{nssa no-import-route} blocks local import; \cmd{nssa suppress-forwarding-address} clears FA to 0.0.0.0 in translated Type 5).",
        "Correct P-bit vs nssa suppress-forwarding-address on P05",
    ),
    (
        "sec_svc_wlan.tex",
        r"\cmd{snmp-agent usm-user v3 U1 group G1} $\to$ \cmd{authentication-mode sha2-256} + \cmd{privacy-mode aes128}",
        r"\cmd{snmp-agent usm-user v3 U1 group G1}\newline \cmd{snmp-agent usm-user v3 U1 authentication-mode sha2-256}\newline \cmd{snmp-agent usm-user v3 U1 privacy-mode aes128}",
        "Correct Huawei VRP SNMPv3 system-view CLI syntax on P22",
    ),
]

# ==============================================================================
# 3. CALIBRATED PER-PAGE, PER-COLUMN TYPOGRAPHY & FILL UPGRADE (P02-P24)
# Format: page_num -> ( (left_fs, left_bl, left_stretch, left_vspace),
#                       (right_fs, right_bl, right_stretch, right_vspace) )
# ==============================================================================

PAGE_TYPO = {
    2:  ((7.1, 8.9, 1.28, 6), (7.1, 8.9, 1.30, 6)),
    3:  ((7.2, 9.2, 1.32, 7), (7.2, 9.2, 1.32, 7)),
    4:  ((7.3, 9.4, 1.36, 7), (7.4, 9.5, 1.38, 7)),
    5:  ((7.4, 9.6, 1.40, 8), (7.5, 9.7, 1.42, 8)),
    6:  ((7.1, 9.0, 1.28, 6), (7.4, 9.5, 1.38, 7)),
    7:  ((7.2, 9.2, 1.32, 6), (7.2, 9.2, 1.32, 6)),
    8:  ((7.0, 8.8, 1.26, 6), (7.4, 9.5, 1.38, 7)),
    9:  ((6.9, 8.7, 1.22, 5), (7.3, 9.4, 1.36, 7)),
    10: ((7.3, 9.4, 1.36, 7), (7.4, 9.5, 1.38, 7)),
    11: ((7.3, 9.4, 1.34, 7), (7.4, 9.5, 1.38, 7)),
    12: ((6.9, 8.7, 1.22, 5), (7.6, 9.8, 1.46, 8)),
    13: ((7.4, 9.6, 1.38, 8), (7.4, 9.6, 1.40, 8)),
    14: ((7.3, 9.4, 1.36, 7), (7.5, 9.7, 1.42, 8)),
    15: ((7.0, 8.9, 1.26, 6), (7.3, 9.4, 1.36, 7)),
    16: ((7.2, 9.2, 1.32, 7), (7.5, 9.7, 1.42, 8)),
    17: ((7.2, 9.2, 1.32, 7), (7.5, 9.7, 1.44, 8)),
    18: ((7.7, 10.0, 1.48, 9), (7.5, 9.7, 1.42, 8)),
    19: ((7.0, 8.9, 1.26, 6), (7.5, 9.7, 1.42, 7)),
    20: ((7.7, 10.0, 1.50, 9), (7.7, 10.0, 1.50, 9)),
    21: ((7.1, 9.1, 1.32, 7), (7.4, 9.6, 1.42, 8)),
    22: ((7.6, 9.8, 1.44, 9), (7.8, 10.2, 1.52, 9)),
    23: ((7.3, 9.4, 1.36, 7), (7.6, 9.8, 1.44, 8)),
    24: ((6.8, 8.3, 1.18, 4), (6.7, 8.1, 1.16, 4)),
}


def replace_block(path: Path, pattern: str, replacement: str, label: str) -> None:
    txt = path.read_text(encoding="utf-8")
    rx = re.compile(pattern, re.S)
    if not rx.search(txt):
        raise RuntimeError(f"Could not find {label} in {path.name}")
    new_txt = rx.sub(lambda _: replacement, txt, count=1)
    path.write_text(new_txt, encoding="utf-8", newline="\n")
    print(f"  [DIAG] Updated {label} in {path.name}")


def scale_minipage_chunk(mp_text: str, new_fs: float, new_bl: float, new_st: float, new_vs: int) -> str:
    """Safely upgrade font size, arraystretch, itemize font, vspace, and fixed column widths."""
    # Scale each table block {\fontsize{old_fs}{old_bl}\selectfont ... \begin{tabularx}{...}{spec} ... \end{tabularx}\par}
    def scale_table_block(m: re.Match) -> str:
        blk = m.group(0)
        fm = re.search(r"\\fontsize\{([0-9.]+)\}\{([0-9.]+)\}\\selectfont", blk)
        if not fm:
            return blk
        old_fs = float(fm.group(1))
        ratio = new_fs / old_fs
        # Cap fixed-column scale slightly if table has 3+ fixed cols so L column stays wide
        spec_m = re.search(r"\\begin\{tabularx\}\{\\linewidth\}\{", blk)
        if spec_m:
            # Find balanced spec
            idx = spec_m.end() - 1
            depth = 0
            j = idx
            while j < len(blk):
                if blk[j] == "{":
                    depth += 1
                elif blk[j] == "}":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            old_spec = blk[idx + 1 : j]
            fixed_count = len(re.findall(r"[MKN]\{[0-9.]+cm\}", old_spec))
            col_ratio = min(ratio, 1.15 if fixed_count <= 2 else 1.09)

            def widen_col(cm_m: re.Match) -> str:
                ctype = cm_m.group(1)
                val = float(cm_m.group(2))
                new_val = round(val * col_ratio, 2)
                return f"{ctype}{{{new_val:.2f}cm}}"

            new_spec = re.sub(r"([MKN])\{([0-9.]+)cm\}", widen_col, old_spec)
            blk = blk[: idx + 1] + new_spec + blk[j:]

        blk = re.sub(
            r"\\fontsize\{[0-9.]+\}\{[0-9.]+\}\\selectfont",
            f"\\\\fontsize{{{new_fs:.1f}}}{{{new_bl:.1f}}}\\\\selectfont",
            blk,
            count=1,
        )
        blk = re.sub(
            r"\\renewcommand\{\\arraystretch\}\{[0-9.]+\}",
            f"\\\\renewcommand{{\\\\arraystretch}}{{{new_st:.2f}}}",
            blk,
            count=1,
        )
        return blk

    # Match each {...\begin{tabularx}...\end{tabularx}\par\n  } block
    mp_text = re.sub(
        r"\{%\s*\n\s*\\fontsize\{[0-9.]+\}\{[0-9.]+\}\\selectfont.*?\\end\{tabularx\}\\par\s*\n\s*\}",
        scale_table_block,
        mp_text,
        flags=re.S,
    )

    # Also scale \begin{itemize}\fontsize{...}{...}\selectfont
    mp_text = re.sub(
        r"\\begin\{itemize\}\\fontsize\{[0-9.]+\}\{[0-9.]+\}\\selectfont",
        f"\\\\begin{{itemize}}\\\\fontsize{{{new_fs:.1f}}}{{{new_bl:.1f}}}\\\\selectfont\\\\setlength{{\\\\itemsep}}{{2.4pt}}",
        mp_text,
    )

    # Gently open vertical gaps between stacked sections (\vspace{2pt} -> \vspace{Npt})
    mp_text = re.sub(r"\\vspace\{2pt\}", f"\\\\vspace{{{new_vs}pt}}", mp_text)
    return mp_text


def upgrade_section_typography() -> None:
    for sf in sorted(ROOT.glob("sec_*.tex")):
        if sf.name == "sec_index.tex":
            continue
        txt = sf.read_text(encoding="utf-8")
        pages = re.split(r"(?=\\pageheader\[)", txt)
        out_pages = []
        changed = False
        for pg in pages:
            hm = re.search(r"\\pageheader\[(\d+)\s", pg)
            if not hm:
                out_pages.append(pg)
                continue
            pno = int(hm.group(1))
            if pno not in PAGE_TYPO:
                out_pages.append(pg)
                continue
            left_cfg, right_cfg = PAGE_TYPO[pno]
            # Find all minipages on this page
            mps = list(re.finditer(r"\\begin\{minipage\}\[t\]\{([0-9.]+)\\textwidth\}.*?\\end\{minipage\}", pg, re.S))
            if not mps:
                out_pages.append(pg)
                continue

            # For P24, mp[0] is full-width diagram banner (0.995), mp[1] is left, mp[2] is right
            new_pg_parts = []
            last_end = 0
            content_mps = [m for m in mps if float(m.group(1)) < 0.90]
            for m in mps:
                new_pg_parts.append(pg[last_end : m.start()])
                chunk = m.group(0)
                if m in content_mps:
                    ci = content_mps.index(m)
                    cfg = left_cfg if ci == 0 else right_cfg
                    chunk = scale_minipage_chunk(chunk, *cfg)
                    changed = True
                new_pg_parts.append(chunk)
                last_end = m.end()
            new_pg_parts.append(pg[last_end:])
            out_pages.append("".join(new_pg_parts))

        if changed:
            sf.write_text("".join(out_pages), encoding="utf-8", newline="\n")
            print(f"  [TYPO] Upgraded typography & vertical fill in {sf.name}")


def main() -> int:
    print(f"Applying full PDF audit fixes in: {ROOT}\n")

    # 1. Diagram fixes
    replace_block(
        ROOT / "macros_bgp_pol.tex",
        r"% ---- P10: BGP Route Reflector Rules & Loop Prevention ------------------------.*?(?=\n\n% ---- P11:)",
        NEW_P10_RR,
        r"\tikzBgpRrLoops (P10)",
    )
    replace_block(
        ROOT / "macros_l2_mcast_v6.tex",
        r"% ---- P16: IPv6 40-Byte Fixed Header & Extension Chain ------------------------.*\Z",
        NEW_P16_IPV6 + "\n",
        r"\tikzIpvSixHeaderNdp (P16)",
    )
    replace_block(
        ROOT / "macros_sec_ha_wlan.tex",
        r"% ---- P19: IPsec AH vs ESP — Transport Mode vs Tunnel Mode Anatomy ------------.*?(?=\n\n% ---- P21:)",
        NEW_P19_IPSEC,
        r"\tikzIpsecPacketMode (P19)",
    )

    # Clear ONLY the 3 modified diagrams from tikzcache/
    cache_dir = ROOT / "tikzcache"
    removed = 0
    if cache_dir.exists():
        for stem in ("fig-bgp-rr-loops*", "fig-ipv6-hdr-chain*", "fig-sec-ipsec-anatomy*"):
            for f in cache_dir.glob(stem):
                f.unlink()
                removed += 1
    print(f"  [CACHE] Cleared {removed} cached file(s) for P10/P16/P19 diagrams\n")

    # 2. Technical & CLI corrections
    for fname, old, new, desc in TECH_PATCHES:
        p = ROOT / fname
        txt = p.read_text(encoding="utf-8")
        if old in txt:
            p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
            print(f"  [TECH] {fname}: {desc}")
        elif new in txt:
            print(f"  [SKIP] {fname}: already applied ({desc})")
        else:
            print(f"  [WARN] Pattern not found in {fname}: {desc}", file=sys.stderr)
            return 1

    print()
    # 3. Typography & fill upgrade across P02-P24
    upgrade_section_typography()

    print("\nRunning pre-flight LaTeX hygiene validator (10 checks)...")
    res = subprocess.run([sys.executable, str(ROOT / "validate_tex.py")], cwd=ROOT)
    if res.returncode != 0:
        print("Validation failed!", file=sys.stderr)
        return res.returncode

    print("\nAll audit fixes applied cleanly! Rebuild & verify on WSL Ubuntu:")
    print("  ./build_and_verify.sh")
    return 0


if __name__ == "__main__":
    sys.exit(main())
