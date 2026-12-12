#!/usr/bin/env python3
"""
gen_arst_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-06)
Huawei HCIP-Datacom-Advanced Routing & Switching Technology V1.0 (H12-831)
20 Pages (10 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    cd ~/Projects/huawei/binders/hcip-arst
    python3 gen_arst_phase1.py
    make verify
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-ARST V1.0 (H12-831) Field \& Exam Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-Advanced Routing \& Switching Technology V1.0 (H12-831)}
\newcommand{\hwBinderRev}{HCIP-Datacom-ARST V1.0 (H12-831) Field \& Exam Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/IGP1,3/IGP2,4/IGP3,5/BGP1,6/BGP2,7/V6Stat,8/OSPFv3,9/ISISv6,10/BGP4+,%
  11/VLAN+,12/L2Sec1,13/L2Sec2,14/MPLS,15/LDP,16/VPN1,17/VPN2,18/NetOM,19/Tshoot,20/Cutover%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom-ARST V1.0 (H12-831)
EXPECTED_PAGES := 20
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom-ARST V1.0 (H12-831) Field & Exam Binder
% 20 Pages (10 Duplex A4 Landscape Sheets) | Shared common/ Monorepo Engine
% ==============================================================================

\makeatletter
\@ifundefined{ifdrafttabs}{\newif\ifdrafttabs\drafttabsfalse}{}
\@ifundefined{ifextcache}{\newif\ifextcache\extcachetrue}{}
\@ifundefined{ifduplexprint}{\newif\ifduplexprint\duplexprintfalse}{}
\makeatother

\ifduplexprint
  \PassOptionsToClass{twoside}{article}
\fi

\documentclass[10pt,a4paper,landscape]{article}

\input{track_config}
\usepackage{hw_binder}
\usepackage{hw_tikz}

\input{macros_igp_bgp}
\input{macros_v6_eth}
\input{macros_mpls_ops}

\begin{document}

\input{sec_index}     % Pg 01 [Idx] Clickable 20-sheet directory, exam weights & defaults
\clearpage
\input{sec_igp_adv}   % Pg 02-04 [IGP1-3] OSPF Fast Conv, Route Control, FA/Overflow, IS-IS Adv
\clearpage
\input{sec_bgp_adv}   % Pg 05-06 [BGP1-2] Regex, AS-Path/Comm, ORF, Peer Group, GTSM & RR Design
\clearpage
\input{sec_ipv6_rt}   % Pg 07-10 [V6Stat, OSPFv3, ISISv6, BGP4+] IPv6 Routing & Dual-Stack
\clearpage
\input{sec_eth_adv}   % Pg 11-13 [VLAN+, L2Sec1-2] Super/MUX VLAN, QinQ & L2 Switch Security
\clearpage
\input{sec_mpls_vpn}  % Pg 14-17 [MPLS, LDP, VPN1-2] MPLS, LDP, BGP/MPLS IP VPN & OSPF VPN
\clearpage
\input{sec_ops_mig}   % Pg 18-20 [NetOM, Tshoot, Cutover] Network O&M, Troubleshooting & Cutover

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 20-Sheet Directory & H12-831 Defaults
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-ARST V1.0 (H12-831) Field \& Exam Reference Binder}{Clickable 20-Sheet Directory, Exam Domain Weights, VRP Advanced Defaults \& Shared Monorepo Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 20-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.8}{8.5}{1.44}{3.2pt}
    \begin{tabularx}{\linewidth}{M{3.35cm} L K{1.34cm} M{2.10cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core H12-831 Topics, Mechanisms \& VRP CLI} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 20-sheet directory, exam weights, VRP defaults, Make targets & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{OSPF Fast Conv} & PRC, Intelligent Timer math, IP FRR LFA (Link/Node), BFD + \cmd{frr-binding} & \dombadge{ceeGreen}{IGP 17\%} & \cmd{sec\_igp\_adv} \\ \dirhline
      \dirlink{3}{OSPF Ctrl \& FA} & ECMP tie-breaks, Default Route matrix, LSA-out/T3 filter, Overflow, FA/P-bit & \dombadge{ceeGreen}{IGP 17\%} & \cmd{sec\_igp\_adv} \\ \dirhline
      \dirlink{4}{IS-IS Advanced} & I-SPF, Flash-Flood, \cmd{nexthop weight}, ATT-bit, Multi-Inst, TLV 24 Mode 1/2 & \dombadge{fiberAqua}{IGP 17\%} & \cmd{sec\_igp\_adv} \\ \grprule
      \dirlink{5}{BGP Policy \& ORF} & Regex Type 1--3, AS\_Path \& Comm filters, BGP ORF, Active Adv, 4B ASN & \dombadge{ceeBlue}{BGP 10\%} & \cmd{sec\_bgp\_adv} \\ \dirhline
      \dirlink{6}{BGP Scale \& Sec} & IBGP/EBGP Peer Groups, MD5/Keychain, GTSM TTL, Hierarchical/Backup RR & \dombadge{ceeBlue}{BGP 10\%} & \cmd{sec\_bgp\_adv} \\ \grprule
      \dirlink{7}{IPv6 Static \& v3} & IPv6 Static+BFD, OSPFv3 vs v2, Link-Local, Instance ID, LSA 0x2001--0x2009 & \dombadge{ceeViolet}{IPv6 20\%} & \cmd{sec\_ipv6\_rt} \\ \dirhline
      \dirlink{8}{OSPFv3 Deep Dive} & Link/Area/AS flooding scopes, Link-LSA (8) \& Intra-Prefix (9), VRP CLI & \dombadge{ceeViolet}{IPv6 20\%} & \cmd{sec\_ipv6\_rt} \\ \dirhline
      \dirlink{9}{IS-IS IPv6 \& MT} & NLPID 0x8E, TLV 232/236, Single vs Multi-Topology (\cmd{topology ipv6}), CLI & \dombadge{ceeViolet}{IPv6 20\%} & \cmd{sec\_ipv6\_rt} \\ \dirhline
      \dirlink{10}{BGP4+ Dual-Stack} & \cmd{MP\_REACH\_NLRI} (14), GUA+LLA Next-Hop, Dual-Stack RR \& Redist Lab 3 & \dombadge{ceeViolet}{IPv6 20\%} & \cmd{sec\_ipv6\_rt} \\ \grprule
      \dirlink{11}{Adv VLAN \& QinQ} & VLAN Aggregation (Super/Sub + Proxy ARP), MUX VLAN, Basic/Selective QinQ & \dombadge{wireOrange}{ETH 10\%} & \cmd{sec\_eth\_adv} \\ \dirhline
      \dirlink{12}{L2 Security I} & Port Isolation (L2/All), MAC Limit/Blackhole, Port-Sec, MAC Flap, MACsec & \dombadge{wireOrange}{ETH 10\%} & \cmd{sec\_eth\_adv} \\ \dirhline
      \dirlink{13}{L2 Security II} & Traffic Suppression vs Storm Control, DHCP Snooping, DAI, IPSG Binding CLI & \dombadge{wireOrange}{ETH 10\%} & \cmd{sec\_eth\_adv} \\ \grprule
      \dirlink{14}{MPLS Core \& LSP} & 32-bit Shim (Label/EXP/S/TTL), Special 0--3, FTN/NHLFE/ILM, Static LSP & \dombadge{wireBrown}{MPLS 19\%} & \cmd{sec\_mpls\_vpn} \\ \dirhline
      \dirlink{15}{MPLS LDP Engine} & UDP/TCP 646, Discovery/Session, DU/DoD, Ordered/Indep, Liberal/Cons, PHP & \dombadge{wireBrown}{MPLS 19\%} & \cmd{sec\_mpls\_vpn} \\ \dirhline
      \dirlink{16}{MPLS VPN Core} & PE/P/CE, VRF, RD vs RT, 96b VPNv4, Two-Label Data Plane (Outer+Inner) & \dombadge{wireBrown}{MPLS 19\%} & \cmd{sec\_mpls\_vpn} \\ \dirhline
      \dirlink{17}{VPN Deploy/OSPF} & Intranet, Extranet, Hub \& Spoke, OSPF Sham-Link, Domain-ID, DN-Bit/Tag & \dombadge{wireBrown}{MPLS 19\%} & \cmd{sec\_mpls\_vpn} \\ \grprule
      \dirlink{18}{Network O\&M} & Routine inspection KPIs, Info-Center (10 channels, Sev 0--7), NQA/Mirroring & \dombadge{withdrawnred}{O\&M 7\%} & \cmd{sec\_ops\_mig} \\ \dirhline
      \dirlink{19}{Troubleshooting} & 7-step process, Top-Down/Bottom-Up/Divide-Conquer, IGP/BGP/MPLS playbooks & \dombadge{withdrawnred}{TSH 10\%} & \cmd{sec\_ops\_mig} \\ \dirhline
      \dirlink{20}{Network Cutover} & Cutover concepts, Pre-Cutover prep/risk, Execution/Verify, Rollback \& Close & \dombadge{withdrawnred}{CUT 7\%} & \cmd{sec\_ops\_mig} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{H12-831 Exam Blueprint \& Companion Path}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.05cm} K{1.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Exam Domain} & \hdrtext{Weight} & \hdrtext{High-Yield Exam Focus} \\
      \textbf{IPv6 Routing} & \textbf{20\%} & OSPFv3 LSAs (8/9), IS-IS MT, BGP4+ \\ \tabhline
      \textbf{MPLS Technology} & \textbf{19\%} & Label ops, LDP PHP, BGP/MPLS VPN, DN-bit \\ \tabhline
      \textbf{Advanced IGP} & \textbf{17\%} & LFA FRR, Int-Timer, FA rules, IS-IS TLV 24 \\ \tabhline
      \textbf{Advanced BGP} & \textbf{10\%} & Regex, ORF, GTSM, Hierarchical RR loops \\ \tabhline
      \textbf{Advanced Ethernet} & \textbf{10\%} & Super/MUX VLAN, QinQ, Port-Sec, IPSG \\ \tabhline
      \textbf{Troubleshooting} & \textbf{10\%} & Structured process, neighbor/route fault trees \\ \tabhline
      \textbf{O\&M + Cutover} & \textbf{7\% + 7\%} & Info-Center levels, Cutover Pre/Mid/Post \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Exam Format: \normalfont Code \textbf{H12-831 V1.0} $\vert$ 90\,min $\vert$ Pass \textbf{600/1000} $\vert$ Pairs with \textbf{H12-821 (Core)} to earn full HCIP-Datacom-ARST certification.}

  \vspace{6pt}
  \sectitle[wireOrange]{ARST High-Frequency VRP Defaults \& Numbers}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / Feature} & \hdrtext{Default Value / Exam Trap} \\
      \textbf{OSPF Int-Timer} & Orig: \cmd{500/1000/5000\,ms}; Arr: \cmd{500/500/1000\,ms}; SPF: \cmd{500/1000/10000\,ms} \\ \tabhline
      \textbf{OSPF Overflow / Stub} & Overflow exit timer = \textbf{5\,s}; \cmd{stub-router on-startup} = \textbf{500\,s} (metric 65535) \\ \tabhline
      \textbf{IS-IS Flash / Ext} & \cmd{flash-flood}: \textbf{5} LSPs / \textbf{10\,ms}; Max \textbf{50} virtual sys = \textbf{13,056} LSPs \\ \tabhline
      \textbf{BGP GTSM} & Valid TTL range: $[255 - \text{hops} + 1,\; 255]$ (e.g., \cmd{hops 1} $\to$ TTL 255 only!) \\ \tabhline
      \textbf{MPLS / LDP} & Reserved labels \textbf{0--15} (Impl-Null = \textbf{3}); LDP UDP/TCP \textbf{646}; DU+Ordered+Liberal \\ \tabhline
      \textbf{OSPFv3 / IS-IS v6} & OSPFv3 Proto \textbf{89} (\cmd{FF02::5/.6}); IS-IS NLPID \textbf{0x8E}, MT requires \cmd{wide} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{6pt}
  \sectitle[headerbg]{Shared Monorepo Build Controls (\cmd{common/binder.mk})}
  {%
    \hwTabStyle{7.1}{9.0}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Command} & \hdrtext{Action} \\
      \cmd{make verify} & Lint (\cmd{validate\_tex.py}) + build duplex \& simplex + audit log/pages \\ \tabhline
      \cmd{make} / \cmd{make duplex} & Fast cached simplex (\cmd{main.pdf}) or mirrored duplex (\cmd{main\_duplex.pdf}) \\ \tabhline
      \cmd{make png-audit} & Render 150\,DPI PNGs into \cmd{audit\_png/} for visual inspection \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

MACROS_IGP_BGP = r"""% ==============================================================================
% macros_igp_bgp.tex — Shared hw_tikz Diagrams for Pages 02-06 (IGP & BGP Adv)
% ==============================================================================

% ---- P02: OSPF IP FRR (LFA Link/Node) + Intelligent Timer Backoff ------------
\newcommand{\tikzOspfFrrTimer}{%
  \cachetikz{arst-ospf-frr-timer}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: OSPF IP FRR LFA Link & Node Protection
      \hwPane{0.00, 0.00}{6.70, 3.05}{ceeGreen!85!black}{OSPF IP FRR: LFA Link \& Node-and-Link Protection}

      \node[hw dev, hw blue, minimum width=1.12cm, minimum height=0.58cm] (s) at (0.88, 1.72) {S (Src)\hwSub{Root}};
      \node[hw dev, hw red, minimum width=1.22cm, minimum height=0.58cm] (e) at (3.35, 2.26) {E (Primary)\hwSub{Fault Node}};
      \node[hw dev, hw green, minimum width=1.22cm, minimum height=0.58cm] (n) at (3.35, 1.14) {N (Backup)\hwSub{LFA Hop}};
      \node[hw dev, hw violet, minimum width=1.12cm, minimum height=0.58cm] (d) at (5.82, 1.72) {D (Dst)\hwSub{Target}};

      \draw[hw dasharr, withdrawnred, line width=0.80pt] (s.east) -- node[hw lbl, above=1pt, sloped, text=withdrawnred] {Primary ($\times$)} (e.west);
      \draw[hw link, shellline] (e.east) -- node[hw lbl, above=1pt, sloped, text=headerbg] {Cost 5} (d.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (s.east) -- node[hw lbl, below=1pt, sloped, text=ceeGreen!80!black] {LFA $<$50ms} (n.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (n.east) -- node[hw lbl, below=1pt, sloped, text=ceeGreen!80!black] {Cost 5} (d.west);

      \hwNoteStrip[hw green]{3.35, 0.36}{6.22cm}{\textbf{Link:} $D(N,D) < D(N,S)+D(S,D)$ \quad $\vert$ \quad \textbf{Node:} $D(N,D) < D(N,E)+D(E,D)$}

      % Right Pane: Intelligent Timer Exponential Backoff
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeBlue}{Intelligent Timer Backoff (LSA Originate / Arrival / SPF)}

      \node[hw box, hw green, minimum width=1.32cm, minimum height=0.66cm] (t1) at (7.92, 1.96) {\textbf{1st Trigger}\hwSub{start (500ms)}};
      \node[hw box, hw blue, minimum width=1.32cm, minimum height=0.66cm] (t2) at (9.58, 1.96) {\textbf{2nd Trigger}\hwSub{hold (1s)}};
      \node[hw box, hw orange, minimum width=1.32cm, minimum height=0.66cm] (t3) at (11.24, 1.96) {\textbf{3rd Trigger}\hwSub{$2\times$hold (2s)}};
      \node[hw box, hw red, minimum width=1.32cm, minimum height=0.66cm] (t4) at (12.90, 1.96) {\textbf{n-th Cap}\hwSub{max (5s/10s)}};

      \draw[hw arr] (t1.east) -- (t2.west);
      \draw[hw arr] (t2.east) -- (t3.west);
      \draw[hw arr] (t3.east) -- (t4.west);

      \draw[hw dasharr, ceeGreen!80!black, line width=0.75pt]
        (t4.south) -- (12.90, 1.18) -- (7.92, 1.18) -- (t1.south);
      \node[hw lbl, text=ceeGreen!80!black] at (10.41, 0.96) {After 3 consecutive \cmd{max} intervals $\to$ Reset to \cmd{start-interval}};

      \hwNoteStrip[hw blue]{10.40, 0.36}{6.28cm}{\textbf{Backoff Formula ($n \ge 2$):} $\text{Interval}_n = \min(\text{hold-interval} \times 2^{n-2},\;\text{max-interval})$}
    \end{tikzpicture}%
  }%
}

% ---- P03: OSPF Forwarding Address (FA) Fix & LSDB Overflow FSM ---------------
\newcommand{\tikzOspfFaOverflow}{%
  \cachetikz{arst-ospf-fa-ovf}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Forwarding Address (FA) Eliminates Suboptimal Path
      \hwPane{0.00, 0.00}{6.85, 3.05}{wireOrange}{OSPF Forwarding Address (FA) — Suboptimal Path Fix}

      \node[hw dev, hw orange, minimum width=1.32cm, minimum height=0.58cm] (r1) at (0.95, 1.72) {R1 (Ext)\hwSub{10.1.123.1}};
      \node[hw dev, hw blue, minimum width=1.36cm, minimum height=0.58cm] (r2) at (3.55, 2.30) {R2 (ASBR)\hwSub{Import Static}};
      \node[hw dev, hw green, minimum width=1.36cm, minimum height=0.58cm] (r3) at (3.55, 1.12) {R3 (OSPF)\hwSub{10.1.123.3}};
      \node[hw dev, hw muted, minimum width=1.18cm, minimum height=0.58cm] (r4) at (6.00, 1.12) {R4\hwSub{Area 0}};

      \draw[hw link] (r4.west) -- node[hw lbl, above=1pt, text=headerbg] {OSPF} (r3.east);
      \draw[hw dasharr, ceeBlue] (r2.south) -- node[hw lbl, right=1pt, text=ceeBlue, align=left] {T5 LSA\\FA=.123.1} (r3.north);
      \draw[hw dasharr, withdrawnred] (r2.west) -- node[hw lbl, above=1pt, sloped, text=withdrawnred] {No FA (Subopt)} (r1.east);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (r3.west) -- node[hw lbl, below=1pt, sloped, text=ceeGreen!80!black] {With FA (Direct)} (r1.east);

      \hwNoteStrip[hw orange]{3.42, 0.36}{6.35cm}{\textbf{Non-Zero FA Rules:} OSPF on ext IF + non-silent + Broadcast/NBMA + IF in OSPF network.}

      % Right Pane: OSPF LSDB Overflow 3-Phase State Machine
      \hwPane{7.15, 0.00}{13.80, 3.05}{withdrawnred}{OSPF LSDB Overflow Control (RFC 1765)}

      \node[hw state, hw green, minimum width=1.60cm, minimum height=0.68cm] (st1) at (8.20, 1.66) {Normal\hwSub{Ext $<$ Limit}};
      \node[hw state, hw red, minimum width=1.72cm, minimum height=0.68cm] (st2) at (10.50, 1.66) {Overflow\hwSub{Del Self Ext}};
      \node[hw state, hw blue, minimum width=1.60cm, minimum height=0.68cm] (st3) at (12.78, 1.66) {Timer Check\hwSub{Def 5s Exp}};

      \draw[hw arr, withdrawnred] (st1.east) -- node[hw lbl, above=1pt, text=withdrawnred] {$\ge$Limit} (st2.west);
      \draw[hw arr, wireOrange] (st2.east) -- node[hw lbl, above=1pt, text=wireOrange] {5s} (st3.west);
      \draw[hw dasharr, withdrawnred] (st3.south) -- (12.78, 1.02) -- (10.50, 1.02) -- (st2.south);
      \node[hw lbl, text=withdrawnred] at (11.64, 0.86) {Still $\ge$ Limit (Restart 5s)};
      \draw[hw arr, ceeGreen!80!black] (st3.north) -- (12.78, 2.34) -- (8.20, 2.34) -- (st1.north);
      \node[hw lbl, text=ceeGreen!80!black] at (10.50, 2.50) {Ext $<$ Limit $\to$ Exit \& Regen Self LSAs};

      \hwNoteStrip[hw red]{10.48, 0.36}{6.15cm}{\textbf{Rule:} Set identical \cmd{lsdb-overflow-limit} on ALL routers; default ASE is exempt.}
    \end{tikzpicture}%
  }%
}

% ---- P04: IS-IS LSP Fragment Extension (Mode-1 vs Mode-2 & TLV 24) -----------
\newcommand{\tikzIsisLspExt}{%
  \cachetikz{arst-isis-lsp-ext}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Mode-1 (Backward Compatible)
      \hwPane{0.00, 0.00}{6.75, 3.05}{wireOrange}{IS-IS LSP Fragment Extension: Mode-1 (Legacy Compatible)}

      \node[hw dev, hw blue, minimum width=1.36cm, minimum height=0.60cm] (o1) at (1.02, 1.72) {R1 (Orig)\hwSub{Normal SysID}};
      \node[hw dev, hw violet, minimum width=1.32cm, minimum height=0.56cm] (v1) at (3.38, 2.24) {R1-V1\hwSub{Virtual Sys 1}};
      \node[hw dev, hw violet, minimum width=1.32cm, minimum height=0.56cm] (v2) at (3.38, 1.18) {R1-V2\hwSub{Virtual Sys 2}};
      \node[hw dev, hw orange, minimum width=1.36cm, minimum height=0.60cm] (r2) at (5.72, 1.72) {R2 (Legacy)\hwSub{Ignores TLV 24}};

      \draw[hw link, ceeBlue] (o1.east) -- node[hw lbl, above=1pt, sloped, text=ceeBlue] {Cost 0} (v1.west);
      \draw[hw link, ceeBlue] (o1.east) -- node[hw lbl, below=1pt, sloped, text=ceeBlue] {Cost 0} (v2.west);
      \draw[hw dasharr, wireOrange] (v1.east) -- node[hw lbl, above=1pt, sloped, text=wireOrange] {Sep. SPF} (r2.west);
      \draw[hw dasharr, wireOrange] (v2.east) -- node[hw lbl, below=1pt, sloped, text=wireOrange] {Sep. SPF} (r2.west);

      \hwNoteStrip[hw orange]{3.38, 0.38}{6.25cm}{Virtual nodes join SPF downstream of R1 (R1$\to$V: Cost 0; V$\to$R1: Max$-$1).}

      % Right Pane: Mode-2 (Unified TLV 24)
      \hwPane{7.05, 0.00}{13.80, 3.05}{fiberAqua!85!black}{IS-IS LSP Fragment Extension: Mode-2 (Unified TLV 24)}

      \node[hw dev, hw blue, minimum width=1.36cm, minimum height=0.60cm] (m1) at (8.08, 1.72) {R1 (Orig)\hwSub{TLV 24 Alias}};
      \node[hw dev, hw aqua, minimum width=1.32cm, minimum height=0.56cm] (mv1) at (10.42, 2.24) {R1-V1\hwSub{256 Ext LSPs}};
      \node[hw dev, hw aqua, minimum width=1.32cm, minimum height=0.56cm] (mv2) at (10.42, 1.18) {R1-V2\hwSub{256 Ext LSPs}};
      \node[hw dev, hw green, minimum width=1.36cm, minimum height=0.60cm] (m2) at (12.76, 1.72) {R2 (Modern)\hwSub{Parses TLV 24}};

      \draw[hw link, fiberAqua!80!black] (m1.east) -- (mv1.west);
      \draw[hw link, fiberAqua!80!black] (m1.east) -- (mv2.west);
      \draw[hw arr, ceeGreen!80!black] (mv1.east) -- node[hw lbl, above=1pt, sloped, text=ceeGreen!80!black] {Unified R1} (m2.west);
      \draw[hw arr, ceeGreen!80!black] (mv2.east) -- node[hw lbl, below=1pt, sloped, text=ceeGreen!80!black] {Unified R1} (m2.west);

      \hwNoteStrip[hw aqua]{10.42, 0.38}{6.25cm}{Up to \textbf{50} virtual systems $\Rightarrow$ $(1+50)\times 256 = \mathbf{13,056}$ LSP fragments (\cmd{reset isis all})!}
    \end{tikzpicture}%
  }%
}

% ---- P05: BGP Outbound Route Filtering (ORF) Workflow ------------------------
\newcommand{\tikzBgpOrfFilter}{%
  \cachetikz{arst-bgp-orf}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{BGP ORF (Outbound Route Filtering) — Pushing Inbound Prefix Policy Upstream}

      \hwActor[hw blue]{r1}{2.30}{2.34}{0.72}{R1 (Upstream Sender)\hwSub{\cmd{orf ip-prefix receive}}}
      \hwActor[hw green]{r2}{11.50}{2.34}{0.72}{R2 (Downstream Receiver)\hwSub{\cmd{orf ip-prefix send} + \cmd{ip-prefix}}}

      \draw[hw biarr, ceeBlue, line width=0.80pt] (2.30, 1.78) --
        node[hw lbl, above=1.5pt, text=ceeBlue] {1. BGP Open: Negotiate ORF Capability (Type 64 Prefix-Based) + Route-Refresh} (11.50, 1.78);
      \draw[hw arr, ceeViolet, line width=0.85pt] (11.50, 1.32) --
        node[hw lbl, above=1.5pt, text=ceeViolet] {2. Route-Refresh carrying ORF Entries (R2 pushes its inbound \cmd{ip-prefix} rules to R1)} (2.30, 1.32);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (2.30, 0.86) --
        node[hw lbl, above=1.5pt, text=ceeGreen!80!black] {3. Filtered BGP Updates ONLY (R1 drops unwanted prefixes locally BEFORE transmission!)} (11.50, 0.86);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.10cm}{\textbf{Exam Key:} Avoids manual export policy admin on R1; cuts link bandwidth \& R2 CPU load. Modes: \cmd{send}, \cmd{receive}, or \cmd{both}.}
    \end{tikzpicture}%
  }%
}

% ---- P06: Hierarchical RR, Same-Cluster Redundant RRs & GTSM (Lab 2) --------
\newcommand{\tikzBgpRrHierarchy}{%
  \cachetikz{arst-bgp-rr-hier}{%
    \begin{tikzpicture}[hw pic]
      \hwZone{ceeBlue}{2.15, 0.62}{11.65, 3.08}{AS 65100 Backbone (OSPF Area 0 + Hierarchical IBGP Route Reflectors)}

      % External Branches
      \node[hw dev, hw orange, minimum width=1.42cm, minimum height=0.62cm] (s1) at (0.88, 1.32) {S1 (AS 65001)\hwSub{Branch 1 OA/Fin}};
      \node[hw dev, hw orange, minimum width=1.42cm, minimum height=0.62cm] (s2) at (12.92, 1.32) {S2 (AS 65002)\hwSub{Branch 2 OA/Fin}};

      % AS 65100 Routers
      \node[hw dev, hw blue, minimum width=1.28cm, minimum height=0.62cm] (r1) at (3.02, 1.32) {R1 (Client)\hwSub{NH-Local}};
      \node[hw dev, hw aqua, minimum width=1.52cm, minimum height=0.62cm] (r2) at (5.12, 1.32) {R2 (L2 RR)\hwSub{CID 24.24.24.24}};
      \node[hw dev, hw aqua, minimum width=1.52cm, minimum height=0.62cm] (r4) at (8.68, 1.32) {R4 (L2 RR)\hwSub{CID 24.24.24.24}};
      \node[hw dev, hw blue, minimum width=1.28cm, minimum height=0.62cm] (r5) at (10.78, 1.32) {R5 (Client)\hwSub{NH-Local}};
      \node[hw dev, hw violet, minimum width=2.10cm, minimum height=0.60cm] (r3) at (6.90, 2.38) {R3 (L1 RR + HQ EBGP)\hwSub{Clients: R2, R4 $\vert$ S5 AS 65003}};

      % EBGP + GTSM + MD5
      \draw[hw biarr, withdrawnred, line width=0.80pt] (s1.east) -- node[hw lbl, above=1pt, text=withdrawnred] {EBGP} node[hw lbl, below=1pt, text=headerbg] {GTSM} (r1.west);
      \draw[hw biarr, withdrawnred, line width=0.80pt] (r5.east) -- node[hw lbl, above=1pt, text=withdrawnred] {EBGP} node[hw lbl, below=1pt, text=headerbg] {GTSM} (s2.west);

      % IBGP Hierarchy
      \draw[hw link, ceeBlue] (r1.east) -- (r2.west);
      \draw[hw link, ceeBlue] (r4.east) -- (r5.west);
      \draw[hw dasharr, ceeViolet] (r3.south west) -- (r2.north);
      \draw[hw dasharr, ceeViolet] (r3.south east) -- (r4.north);
      \draw[hw biarr, fiberAqua!85!black, dashed] (r2.east) -- (r4.west);
      \node[hw pill, draw=fiberAqua!70!black, text=fiberAqua!85!black] at (6.90, 1.32) {Same Cluster-ID};

      \hwNoteStrip[hw violet]{6.90, 0.24}{13.20cm}{\textbf{Anti-Loop \& Security:} Identical \cmd{cluster-id} on redundant R2/R4 drops inter-RR loops $\vert$ \cmd{valid-ttl-hops 255} + MD5 protect EBGP edges.}
    \end{tikzpicture}%
  }%
}
"""

SEC_IGP_ADV = r"""% ==============================================================================
% sec_igp_adv.tex — Pages 2-4 [IGP1-3]: OSPF Fast Conv, Ctrl, FA & IS-IS Adv
% ==============================================================================

% ==============================================================================
% PAGE 2 [IGP1]: OSPF Fast Convergence — PRC, Intelligent Timer, IP FRR & BFD
% ==============================================================================
\pageheader[02 OSPF Fast Conv]{Advanced IGP Features I: OSPF Fast Convergence (PRC, Timers, IP FRR \& BFD)}{Partial Route Calculation, Exponential Intelligent Timers, LFA Link/Node-and-Link Inequalities \& BFD FRR Binding}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{OSPF IP FRR (LFA) Inequalities \& Intelligent Timer Backoff}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzOspfFrrTimer}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{PRC \& Three OSPF Intelligent Timers (Huawei Defaults)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Default (Start/Hold/Max)} & \hdrtext{Behavior \& Huawei VRP Command (\cmd{[ospf-1]})} \\
      \textbf{PRC} (Default On) & Automatic (No CLI) & Recalculates \textbf{leaves (routes) ONLY} on existing SPT when a stub/prefix changes (no full node SPF). \\ \tabhline
      \textbf{LSA Originate} & \textbf{500 / 1000 / 5000\,ms} & \cmd{lsa-originate-interval intelligent-timer <max> <start> <hold>} (Router/Net LSAs; \cmd{0} cancels 5\,s wait; \cmd{other-type} def 5\,s). \\ \tabhline
      \textbf{LSA Arrival} & \textbf{500 / 500 / 1000\,ms} & \cmd{lsa-arrival-interval intelligent-timer <max> <start> <hold>} (throttles incoming LSA floods). \\ \tabhline
      \textbf{SPF Schedule} & \textbf{500 / 1000 / 10000\,ms} & \cmd{spf-schedule-interval intelligent-timer <max> <start> <hold>} (protects CPU during link flaps). \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Backoff Cycle Trap: \normalfont First trigger waits \cmd{start}. Subsequent triggers wait $\text{hold}\times 2^{n-2}$ until hitting \cmd{max}. After \textbf{3 consecutive} runs at \cmd{max}, timer resets back to \cmd{start}!}
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{OSPF IP FRR (Loop-Free Alternate) Rules \& Priority}
  {%
    \hwTabStyle{7.4}{9.5}{1.40}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{FRR Aspect} & \hdrtext{Mechanism \& Exam Rules ($<50$\,ms Switchover)} \\
      \textbf{Pre-Calculation} & Runs SPF from each neighbor $N$ as root; pre-installs loop-free backup next-hop into \textbf{FIB} before any failure! \\ \tabhline
      \textbf{Link Protection} & $D_{\text{opt}}(N,D) < D_{\text{opt}}(N,S) + D_{\text{opt}}(S,D)$ $\Rightarrow$ $N$ will not loop traffic back through $S$. \\ \tabhline
      \textbf{Node-and-Link} & Must satisfy \textbf{BOTH} Link inequality AND $D_{\text{opt}}(N,D) < D_{\text{opt}}(N,E) + D_{\text{opt}}(E,D)$ (avoids faulty node $E$). \textbf{Takes precedence} over Link protection! \\ \tabhline
      \textbf{Block Backup} & \cmd{[IF] ospf frr block} excludes a critical/low-BW link from being selected as an FRR backup transit path. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{OSPF IP FRR + BFD Linkage VRP Playbook (Lab 1)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Huawei VRP Configuration \& Verification} \\
      \textbf{1. Enable FRR} & \cmd{[ospf-1] frr} $\to$ \cmd{loop-free-alternate} \\ \tabhline
      \textbf{2. Global BFD} & \cmd{[sys] bfd} $\to$ \cmd{[ospf-1] bfd all-interfaces enable}\\
      & \cmd{bfd all-interfaces min-tx-interval 500 min-rx-interval 500 detect-multiplier 4 frr-binding} \\ \tabhline
      \textbf{3. IF Override} & \cmd{[GE0/0/1] ospf bfd enable} (IF params override process params! \cmd{frr-binding} forces IF down on BFD down $\to$ instant FRR trigger). \\ \tabhline
      \textbf{4. Verify} & \cmd{display ospf routing 10.0.4.4 32} (shows \cmd{Backup Type: LFA LINK}) $\vert$ \cmd{display ospf bfd session all} $\vert$ \cmd{display ospf peer last-nbr-down} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [IGP2]: OSPF Route Control, LSA Filtering, Overflow, Stub-Router & FA
% ==============================================================================
\pageheader[03 OSPF Ctrl \& FA]{Advanced IGP Features II: OSPF Route Control, Overflow, Stub-Router \& FA}{ECMP Tie-Breakers, Default Route Matrix, Outgoing/Type-3 LSA Filtering, LSDB Overflow FSM, OSPF-BGP Sync \& Forwarding Address}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{OSPF Forwarding Address (FA) Path Fix \& LSDB Overflow FSM}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzOspfFaOverflow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{OSPF Default Route Advertisement Matrix Across Area Types}
  {%
    \hwTabStyle{7.1}{9.0}{1.32}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{1.35cm} M{1.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Area Type} & \hdrtext{By / LSA} & \hdrtext{Scope} & \hdrtext{Trigger Condition \& Exam Nuance} \\
      \textbf{Common Area} & ASBR / \textbf{T5} & Normal areas & \cmd{default-route-advertise [always | permit-calculate-other | route-policy P [match-any]]}. Without \cmd{always}, needs active non-OSPF default! \\ \tabhline
      \textbf{Stub / Tot-Stub} & ABR / \textbf{T3} & Local area & \textbf{Automatically generated} by ABR (Type 3 default beats T5/T7!). \\ \tabhline
      \textbf{NSSA} & ABR / \textbf{T7} & Local NSSA & ABR auto-generates T7 default (even without 0/0). ASBR needs \cmd{nssa default-route-advertise} (+ active 0/0). \textbf{T7 default is NEVER translated to T5!} \\ \tabhline
      \textbf{Totally NSSA} & ABR / \textbf{T3} & Local NSSA & ABR auto-generates T3 default; ASBR does not unless configured. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{6pt}
  \sectitle[ceeBlue]{OSPF Equal-Cost Tie-Breaks \& Outgoing / ABR LSA Filtering}
  {%
    \hwTabStyle{7.1}{9.0}{1.32}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Control Tool} & \hdrtext{Exact Rule \& Huawei VRP CLI} \\
      \textbf{ECMP Tie-Break} & \cmd{[ospf-1] maximum load-balancing <N>}. If ECMP count $> N$, pick by: \textbf{1.} Lowest weight (highest priority) $\to$ \textbf{2.} \textbf{Largest IF index} $\to$ \textbf{3.} \textbf{Largest Next-Hop IP}. \\ \tabhline
      \textbf{Interface LSA-Out} & \cmd{[IF] ospf filter-lsa-out \{all | summary/ase/nssa [acl]\}}. Filters ALL except Grace LSA; already-sent LSAs age out (3600\,s). \\ \tabhline
      \textbf{ABR Type 3 Filter} & \cmd{[area-1] filter ip-prefix P export|import} (filters T3 LSAs leaving/entering area; \textbf{cannot} filter intra-area T1/T2 LSAs!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{OSPF Multi-Process, BGP Sync (Stub-Router) \& Type 2 Control}
  {%
    \hwTabStyle{7.4}{9.5}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{Operational Purpose \& VRP CLI} \\
      \textbf{Multi-Process} & Independent OSPF processes on one router (1 IF belongs to ONLY 1 process). Typical PE-CE VPN isolation: \cmd{ospf 100 vpn-instance VPN1}. \\ \tabhline
      \textbf{OSPF-BGP Sync} & Prevents traffic blackhole on router reboot (IGP converges faster than BGP!). Sets transit link cost to \textbf{65535} so peers route around it during BGP convergence:\\
      & \cmd{[ospf-1] stub-router [on-startup [interval]]} (def \textbf{500\,s}; without \cmd{on-startup}, permanent stub!). \\ \tabhline
      \textbf{Egress Control} & Import external routes as \textbf{Type 2} (ignores internal IGP cost!) with Cost 100 on Border-1 vs Cost 200 on Border-2 $\to$ deterministic egress + internal cost tuning. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[withdrawnred]{Forwarding Address (FA) \& NSSA Type 7$\to$5 Translation}
  {%
    \hwTabStyle{7.4}{9.5}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{FA Condition} & \hdrtext{Exact RFC / Huawei OSPF Logic} \\
      \textbf{FA = 0.0.0.0} & Packets for external prefix are sent to the originating \textbf{ASBR}. \\ \tabhline
      \textbf{FA $\ne$ 0.0.0.0} & Packets are sent directly to the \textbf{FA IP} (avoids suboptimal extra hop on shared LANs \& NSSA multi-ABR topologies). Route to FA MUST be OSPF intra- or inter-area! \\ \tabhline
      \textbf{4 Mandatory Checks} & Non-zero FA is set ONLY if ALL 4 hold on ASBR's egress IF: (1) OSPF active; (2) NOT \cmd{silent-interface}; (3) Broadcast or NBMA; (4) IP covered by OSPF \cmd{network}. \\ \tabhline
      \textbf{NSSA P-Bit Rule} & Highest-RID ABR translates T7$\to$T5 ONLY when Options \textbf{P-bit = 1} AND \textbf{FA $\ne$ 0}. ABR-originated T7 LSAs have P-bit = 0. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 4 [IGP3]: Advanced IS-IS Features — I-SPF, Flash-Flood, ATT & LSP Ext
% ==============================================================================
\pageheader[04 IS-IS Advanced]{Advanced IGP Features III: Advanced IS-IS Convergence, Control \& LSP Extension}{Incremental SPF (I-SPF), LSP Fast Flooding, Equal-Cost Weights, ATT-Bit Control, Multi-Instance \& TLV 24 Fragment Extension}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{IS-IS LSP Fragment Extension (TLV 24): Mode-1 vs Mode-2}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzIsisLspExt}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IS-IS Fast Convergence Toolkit (I-SPF, PRC \& Flash-Flood)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{Mechanism, Defaults \& Huawei VRP CLI} \\
      \textbf{I-SPF + PRC} & \textbf{I-SPF} recalculates ONLY affected topology nodes (routers) on change, producing the identical SPT with minimal CPU. \textbf{PRC} then updates only changed leaves (prefixes). \\ \tabhline
      \textbf{LSP Fast Flooding} & Floods newly received LSPs \textbf{BEFORE} running SPF to accelerate domain-wide LSDB sync!\\
      & \cmd{[isis-1] flash-flood [<1-15> | max-timer-interval <ms> | level-1|2]} (Def: \textbf{5 LSPs}, \textbf{10\,ms}). \\ \tabhline
      \textbf{Auto FRR \& BFD} & Uses LFA algorithm identical to OSPF (\cmd{frr} $\to$ \cmd{loop-free-alternate}) + \cmd{bfd all-interfaces enable}. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{6pt}
  \sectitle[ceeGreen]{IS-IS Equal-Cost Routes \& Tie-Break Order (Exam Trap vs OSPF!)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{IS-IS ECMP Rule} & \hdrtext{Exact Selection Criteria \& VRP CLI} \\
      \textbf{CLI Controls} & \cmd{maximum load-balancing <N>} $\vert$ \cmd{nexthop <ip> weight <1-254>} (\textbf{smaller weight = higher preference}; disables ECMP for non-best weights!). \\ \tabhline
      \textbf{Tie-Break Order} & If ECMP paths $> N$: \textbf{1.} \textbf{Smallest weight} $\to$ \textbf{2.} \textbf{Smallest Next-Hop System ID} $\to$ \textbf{3.} \textbf{Smallest local outbound IF index} (\trap{OSPF picks LARGEST IF index!}). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{IS-IS Default Route Control (ATT-Bit vs \cmd{default-route-advertise})}
  {%
    \hwTabStyle{7.4}{9.5}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Control Method} & \hdrtext{Scope, Behavior \& VRP CLI (\cmd{[isis-1]})} \\
      \textbf{ATT-Bit (L1-2)} & Default: L1-2 sets ATT=1 in L1 LSPs if it reaches other areas via L2 $\to$ L1 routers auto-install default route to nearest L1-2.\\
      & Override: \cmd{attached-bit advertise \{always | never\}} (L1-2 only!). \\ \tabhline
      \textbf{L1 Ignore ATT} & \cmd{attached-bit avoid-learning} (on specific L1 router only: ignores ATT=1, installs no default). \\ \tabhline
      \textbf{Explicit Default} & \cmd{default-route-advertise [always | match default | route-policy P] [cost C] [level-1|1-2|2] [avoid-learning]}.\\
      & \textbf{Default level = Level-2} (on L1 router, floods L1 only). \cmd{avoid-learning} stops local process from learning peer defaults! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Multi-Process/Instance \& LSP Fragment Extension CLI}
  {%
    \hwTabStyle{7.4}{9.5}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Technical Limits \& Huawei VRP CLI} \\
      \textbf{Multi-Process vs Multi-Instance} & \textbf{Multi-Process}: multiple IS-IS processes share global RIB (isolated IF sets). \textbf{Multi-Instance}: each process binds a VRF (\cmd{isis 100 vpn-instance VPN1}). \\ \tabhline
      \textbf{256 LSP Limit} & 1-byte LSP Number (`0x00`--`0xFF`) caps 1 System ID at \textbf{256} fragments. Virtual systems add up to \textbf{50} extra IDs $\to$ \textbf{13,056} LSPs! \\ \tabhline
      \textbf{TLV 24 Alias} & Both Originating \& Virtual systems carry \textbf{TLV 24} (IS Alias ID = Normal System ID) in Fragment 0. \\ \tabhline
      \textbf{LSP Ext CLI} & \cmd{[isis-1] lsp-fragments-extend [level-1|2|1-2] [mode-1|mode-2]} (def: \textbf{mode-1, L1-2}) $\to$ \cmd{virtual-system <XXXX.XXXX.XXXX>} $\to$ \textbf{MUST run} \cmd{reset isis all}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_BGP_ADV = r"""% ==============================================================================
% sec_bgp_adv.tex — Pages 5-6 [BGP1-2]: Regex, Filters, ORF, Groups, GTSM & RR
% ==============================================================================

% ==============================================================================
% PAGE 5 [BGP1]: BGP Route Control, Regex Engine, Community & ORF
% ==============================================================================
\pageheader[05 BGP Policy \& ORF]{Advanced BGP Features I: Regex Engine, AS\_Path / Community Filters \& BGP ORF}{Regular Expression Special Characters (Types 1--3), Basic/Advanced Filters, Outbound Route Filtering, Active Adv \& 4-Byte ASN}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{BGP Outbound Route Filtering (ORF) — Prefix-Based Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzBgpOrfFilter}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{Huawei BGP Regular Expression Reference (Types 1, 2 \& 3)}
  {%
    \hwTabStyle{7.1}{9.1}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{K{1.15cm} M{2.55cm} M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Token} & \hdrtext{Meaning (Type 1--3)} & \hdrtext{Example Regex} & \hdrtext{Exact Strings Matched} \\
      \cmd{\^{}} / \cmd{\$} & Start / End of string (T1) & \cmd{\^{}\$} $\vert$ \cmd{\^{}100\$} & Local AS only (empty) $\vert$ Only \cmd{100} \\ \tabhline
      \cmd{\_} & Delimiter: space, \cmd{\^{}}, \cmd{\$}, \cmd{,}, \cmd{\{\}}, \cmd{()} & \cmd{\^{}100\_} $\vert$ \cmd{\_200\$} & Directly from AS 100 $\vert$ Originated in AS 200 \\ \tabhline
      \cmd{.} / \cmd{|} / \cmd{\textbackslash} & Any 1 char / OR / Escape (T1) & \cmd{100\$|400\$} & Ends in 100 or 400 (\cmd{\textbackslash(65000\textbackslash)} literal) \\ \tabhline
      \cmd{*} / \cmd{+} / \cmd{?} & 0+ / 1+ / 0 or 1 repeat (T2) & \cmd{abc*d} $\vert$ \cmd{a(bc)?d} & \cmd{abd, abcd, abccd} $\vert$ \cmd{ad, abcd} \\ \tabhline
      \cmd{[]} / \cmd{[\^{}]} & Char set / Negated set (T3) & \cmd{[0-9]} $\vert$ \cmd{[\^{}123]} & Any digit $\vert$ Any char except 1, 2, 3 \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{6pt}
  \sectitle[ceeGreen]{AS\_Path Filter \& Community Filter Rules (Implicit Deny!)}
  {%
    \hwTabStyle{7.1}{9.1}{1.33}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Filter Tool} & \hdrtext{ID Ranges, Matching Logic \& Traps} \\
      \textbf{AS\_Path Filter} & \cmd{ip as-path-filter <name|1-256> permit|deny <regex>}. Implicit \textbf{deny} at end! Always add \cmd{permit .*} if using as blacklist. \\ \tabhline
      \textbf{Community Filter} & \textbf{Basic (1--99)}: exact \cmd{AA:NN} or well-known (\cmd{no-export}); \textbf{same line = AND}, \textbf{different lines = OR}. \textbf{Advanced (100--199)}: regex. \textbf{MUST enable} \cmd{peer <ip> advertise-community}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{BGP ORF (Outbound Route Filtering) VRP CLI}
  {%
    \hwTabStyle{7.4}{9.5}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Role / Config} & \hdrtext{Huawei VRP Configuration (\cmd{[bgp-65100]})} \\
      \textbf{Receiver (R2)} & \cmd{ip ip-prefix P1 index 10 permit 10.1.0.0 16 ge 24 le 24}\\
      & \cmd{peer 10.0.12.1 ip-prefix P1 import}\\
      & \cmd{peer 10.0.12.1 capability-advertise orf ip-prefix send} \\ \tabhline
      \textbf{Sender (R1)} & \cmd{peer 10.0.12.2 capability-advertise orf ip-prefix receive} (or \cmd{both} for bidirectional ORF!) \\ \tabhline
      \textbf{Verify ORF} & \cmd{display bgp peer <ip> verbose} (check \cmd{ORF ip-prefix: advertised and received}) $\vert$ \cmd{display bgp peer <ip> orf ip-prefix} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeBlue]{Additional Advanced BGP Features (Active Adv \& 4-Byte ASN)}
  {%
    \hwTabStyle{7.4}{9.5}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{BGP Feature} & \hdrtext{Operational Behavior \& Huawei VRP CLI} \\
      \textbf{Active Route Adv} & By default, BGP advertises best BGP routes even if a better IGP/Static route won the IP RIB!\\
      & \cmd{[bgp-af] active-route-advertise} restricts BGP to advertise ONLY routes active in the \textbf{IP RIB} (prevents traffic blackholes/asymmetry). \\ \tabhline
      \textbf{4-Byte ASN} & Expands 16-bit (65,535) to 32-bit (4.29B; private \cmd{4200000000--4294967294}). Formats: \cmd{asplain} (def, e.g., \cmd{65536}) vs \cmd{asdot} (\cmd{1.0}).\\
      & Uses \textbf{AS\_TRANS = 23456} + optional transitive \textbf{AS4\_Path} / \textbf{AS4\_Aggregator} for 2-byte legacy peers! \\ \tabhline
      \textbf{Route Limit} & \cmd{peer <ip> route-limit <max> [pct] [alert-only | idle-forever | idle-timeout <min>]} prevents memory exhaustion from peer route leaks. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [BGP2]: BGP Peer Groups, Security (MD5/GTSM) & Hierarchical RR Design
% ==============================================================================
\pageheader[06 BGP Scale \& Sec]{Advanced BGP Features II: Peer Groups, Security (MD5 / GTSM) \& RR Networking}{IBGP/EBGP Peer Groups, MD5 vs Keychain, GTSM TTL Math, Multi-Cluster / Hierarchical / Backup RRs \& Lab 2 Policy Playbook}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Hierarchical RR, Same-Cluster Redundancy \& EBGP GTSM (Lab 2)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzBgpRrHierarchy}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{BGP Peer Group Architecture \& Configuration Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.34}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Peer Group Aspect} & \hdrtext{Operational Benefits \& VRP Rules} \\
      \textbf{Dual Benefit} & (1) Simplifies bulk config (apply \cmd{connect-interface}, \cmd{reflect-client}, \cmd{advertise-community} once); (2) \textbf{Packs Update messages once} for all members sharing identical export policy (huge CPU savings!). \\ \tabhline
      \textbf{Internal vs External} & \cmd{group IBGP internal} (same local AS; auto-inherits AS) vs \cmd{group EBGP external} (peers may have same or different remote ASs; set AS on group or per peer). \\ \tabhline
      \textbf{Override Rule} & Per-peer settings override group settings; remember to activate \cmd{peer IBGP enable} inside \cmd{ipv4-family unicast}! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{6pt}
  \sectitle[withdrawnred]{BGP Security: MD5 / Keychain Auth \& GTSM (RFC 5082)}
  {%
    \hwTabStyle{7.2}{9.2}{1.34}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Security Control} & \hdrtext{Protection Scope, Formula \& VRP CLI} \\
      \textbf{MD5 / Keychain} & Protects TCP 179 against spoofed RST/Update injection: \cmd{peer <ip> password cipher Huawei@123} (single static key) or \cmd{peer <ip> keychain <name>} (hitless key rollover!). \\ \tabhline
      \textbf{GTSM TTL Math} & Blocks remote CPU DoS by checking IP TTL on incoming BGP packets: valid range $= [255 - \text{hops} + 1,\; 255]$.\\
      & CLI: \cmd{peer <ip> valid-ttl-hops <1-255>}. \textbf{Default action = drop} if TTL fails! \trap{GTSM is mutually exclusive with \cmd{ebgp-max-hop}!} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{BGP Route Reflector (RR) Networking Topologies}
  {%
    \hwTabStyle{7.4}{9.5}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{RR Topology} & \hdrtext{Design Pattern \& Anti-Loop Rules} \\
      \textbf{Backup RR (Same Cluster)} & Two RRs serve the same clients with \textbf{identical \cmd{reflector cluster-id}} (e.g., \cmd{24.24.24.24}). When RR1 reflects to RR2, RR2 sees its own Cluster-ID in \cmd{Cluster\_List} $\to$ drops immediately (saves memory; needs client link redundancy!). \\ \tabhline
      \textbf{Backup RR (Diff Cluster)} & Distinct Cluster-IDs: RRs store each other's routes as backup paths (higher resilience if a client's single uplink fails, slightly higher RAM). \\ \tabhline
      \textbf{Hierarchical RR} & Backbone divided into \textbf{Level-1 RRs} (full-mesh IBGP at top) and \textbf{Level-2 RRs} (clients of L1 RRs, reflecting to edge routers) — scales to thousands of routers! \\ \tabhline
      \textbf{Single-Router Loops} & \textbf{Originator\_ID} (intra-cluster: originating client drops own ID); \textbf{Cluster\_List} (inter-cluster: RR drops own Cluster-ID). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Lab 2 Playbook: Hierarchical RR + OA/Finance Filtering}
  {%
    \hwTabStyle{7.2}{9.2}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Device / Role} & \hdrtext{Key VRP Configuration Block} \\
      \textbf{R2 / R4 (L2 RR)} & \cmd{group IBGP internal} $\vert$ \cmd{peer IBGP connect-interface LoopBack0}\\
      & \cmd{reflector cluster-id 24.24.24.24} $\vert$ \cmd{peer IBGP reflect-client}\\
      & \cmd{peer IBGP advertise-community} \\ \tabhline
      \textbf{R3 (L1 RR)} & \cmd{peer IBGP reflect-client} (members R2, R4) + \cmd{peer IBGP next-hop-local} \\ \tabhline
      \textbf{R1 Edge Policy} & Tag OA (\cmd{65002:1}) on S2; on R1 allow OA via Community FIRST, then deny Finance by AS\_Path (\cmd{65002\$}), then \cmd{permit node 100} for HQ! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 07-20) so 20-page build passes -----
MACROS_V6_ETH = "% macros_v6_eth.tex — Populated in Phase 2 (Pages 07-13)\n"
MACROS_MPLS_OPS = "% macros_mpls_ops.tex — Populated in Phase 3 (Pages 14-20)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_IPV6_RT = "\n\\clearpage\n\n".join([
    make_stub_page(7, "IPv6 Static \\& v3", "IPv6 Routing I: IPv6 Static Routing \\& OSPFv3 Architecture", "Phase 2 Pending"),
    make_stub_page(8, "OSPFv3 Deep Dive", "IPv6 Routing II: OSPFv3 Flooding Scopes, LSAs \\& VRP CLI", "Phase 2 Pending"),
    make_stub_page(9, "IS-IS IPv6 \\& MT", "IPv6 Routing III: IS-IS for IPv6 \\& Multi-Topology (MT)", "Phase 2 Pending"),
    make_stub_page(10, "BGP4+ Dual-Stack", "IPv6 Routing IV: BGP4+ (MP-BGP) \\& Dual-Stack Lab 3", "Phase 2 Pending"),
])

SEC_ETH_ADV = "\n\\clearpage\n\n".join([
    make_stub_page(11, "Adv VLAN \\& QinQ", "Advanced Ethernet I: Super-VLAN, MUX VLAN \\& QinQ", "Phase 2 Pending"),
    make_stub_page(12, "L2 Security I", "Advanced Ethernet II: Port Isolation, MAC/Port Security \\& MACsec", "Phase 2 Pending"),
    make_stub_page(13, "L2 Security II", "Advanced Ethernet III: Storm Control, DHCP Snooping, DAI \\& IPSG", "Phase 2 Pending"),
])

SEC_MPLS_VPN = "\n\\clearpage\n\n".join([
    make_stub_page(14, "MPLS Core \\& LSP", "MPLS Technology I: MPLS Fundamentals, Shim Header \\& Static LSP", "Phase 3 Pending"),
    make_stub_page(15, "MPLS LDP Engine", "MPLS Technology II: LDP Sessions, Label Modes \\& PHP", "Phase 3 Pending"),
    make_stub_page(16, "MPLS VPN Core", "MPLS Technology III: BGP/MPLS IP VPN Architecture \\& Forwarding", "Phase 3 Pending"),
    make_stub_page(17, "VPN Deploy/OSPF", "MPLS Technology IV: Intranet/Hub-Spoke \\& OSPF VPN Extensions", "Phase 3 Pending"),
])

SEC_OPS_MIG = "\n\\clearpage\n\n".join([
    make_stub_page(18, "Network O\\&M", "Network O\\&M: Routine Maintenance, Info-Center \\& Tools", "Phase 3 Pending"),
    make_stub_page(19, "Troubleshooting", "Network Troubleshooting: Structured Process \\& Fault Playbooks", "Phase 3 Pending"),
    make_stub_page(20, "Network Cutover", "Network Migration: Cutover Lifecycle, Verification \\& Rollback", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_igp_bgp.tex": MACROS_IGP_BGP,
    "macros_v6_eth.tex": MACROS_V6_ETH,
    "macros_mpls_ops.tex": MACROS_MPLS_OPS,
    "sec_igp_adv.tex": SEC_IGP_ADV,
    "sec_bgp_adv.tex": SEC_BGP_ADV,
    "sec_ipv6_rt.tex": SEC_IPV6_RT,
    "sec_eth_adv.tex": SEC_ETH_ADV,
    "sec_mpls_vpn.tex": SEC_MPLS_VPN,
    "sec_ops_mig.tex": SEC_OPS_MIG,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
