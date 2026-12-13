#!/usr/bin/env python3
r"""
gen_hcie_dcn_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-07)
Huawei HCIE-Data Center Network V1.0 (H12-881 / H12-882)
20 Pages (10 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcie-dcn
    cd ~/Projects/huawei/binders/hcie-dcn
    python3 gen_hcie_dcn_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIE-Data Center Network V1.0 Expert Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIE-Data Center Network V1.0 Written \& Lab Reference}
\newcommand{\hwBinderRev}{HCIE-Data Center Network V1.0 Expert Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/Clos,3/MLAG,4/VXLAN,5/EVPN1,6/EVPN2,7/Border,8/Micro,9/SFC,10/Lossls,%
  11/Fab1,12/Fab2,13/CmpK8s,14/MDC1,15/MDC2,16/MCloud,17/Insght,18/DTwin,19/LabEx,20/Traps%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIE-Data Center Network V1.0
EXPECTED_PAGES := 20
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIE-Data Center Network V1.0 Expert Reference Binder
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

\input{macros_dcn_p1}
\input{macros_dcn_p2}
\input{macros_dcn_p3}

\begin{document}

\input{sec_index}        % Pg 01 [Idx] Clickable 20-sheet directory, MDC lab stack & Make
\clearpage
\input{sec_fabric_core}  % Pg 02-04 [Clos, MLAG, VXLAN] Spine-Leaf, M-LAG & VXLAN (Lab 1)
\clearpage
\input{sec_evpn_exp}     % Pg 05-07 [EVPN1-2, Border] EVPN Multi-Homing, Mobility & Border
\clearpage
\input{sec_sec_ai}       % Pg 08-10 [Micro, SFC, Lossls] Microseg, SFC & Lossless AI DCN
\clearpage
\input{sec_cloudfabric}  % Pg 11-13 [Fab1-2, CmpK8s] CloudFabric Solution & Compute (Lab 2)
\clearpage
\input{sec_mdc_cloud}    % Pg 14-16 [MDC1-2, MCloud] Multi-DC MDC & Multi-Cloud (Lab 3)
\clearpage
\input{sec_ops_exam}     % Pg 17-20 [Insght, DTwin, LabEx, Traps] O&M (Lab 4), Lab & Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 20-Sheet Directory & HCIE-DCN Stack
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIE-Data Center Network V1.0 Expert Reference Binder}{Clickable 20-Sheet Directory, 4-Lab CloudFabric \& MDC Stack (NCE-Fabric V100R023), Key Rules \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 20-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.8}{8.5}{1.44}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.42cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core HCIE-DCN V1.0 Topics, MDC Labs \& CE VRP CLI} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 20-sheet directory, 4-lab MDC stack, rules \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Clos Fabric} & 2/3-Stage Spine-Leaf Clos, Oversubscription, PoD \& ToR/MoR/EoR & \dombadge{ceeBlue}{ARCH} & \cmd{sec\_fabric\_core} \\ \dirhline
      \dirlink{3}{M-LAG Expert} & DFS Group, Peer-Link, DAD Split-Brain, V-STP \& Hitless ISSU & \dombadge{ceeBlue}{M-LAG} & \cmd{sec\_fabric\_core} \\ \dirhline
      \dirlink{4}{VXLAN Expert} & Anycast VTEP (\cmd{Loop0}), Unique RID (\cmd{Loop1}), Symmetric IRB & \dombadge{ceeViolet}{LAB 1} & \cmd{sec\_fabric\_core} \\ \grprule
      \dirlink{5}{EVPN Multi-H} & EVPN Type 1--5, 10B ESI All-Active, DF Election \& Aliasing & \dombadge{ceeViolet}{LAB 1} & \cmd{sec\_evpn\_exp} \\ \dirhline
      \dirlink{6}{VM Mobility} & ARP Broadcast Suppression, ND Proxy \& Live VM Migration Seq & \dombadge{ceeViolet}{LAB 1} & \cmd{sec\_evpn\_exp} \\ \dirhline
      \dirlink{7}{Border Egress} & Border Leaf External Routing, Inter-VPN Leak \& \cmd{service tunnel} & \dombadge{ceeViolet}{LAB 1} & \cmd{sec\_evpn\_exp} \\ \grprule
      \dirlink{8}{Microseg} & EPG Zero-Trust East-West Isolation (IP/MAC/VM) in Same Subnet & \dombadge{withdrawnred}{SEC} & \cmd{sec\_sec\_ai} \\ \dirhline
      \dirlink{9}{SFC \& VAS} & Service Function Chaining (PBR vs NSH), USG \cmd{vsys} \& SLB/GSLB & \dombadge{withdrawnred}{VAS} & \cmd{sec\_sec\_ai} \\ \dirhline
      \dirlink{10}{Lossless AI} & 5-Layer iLossless: PFC/Deadlock, AI ECN, NPCC, RoCEv2 \& iNoF & \dombadge{withdrawnred}{AI NET} & \cmd{sec\_sec\_ai} \\ \grprule
      \dirlink{11}{CloudFabric I} & NCE-Fabric V100R023, Manual vs Auto ZTP Underlay \& VPC Map & \dombadge{wireOrange}{LAB 2} & \cmd{sec\_cloudfabric} \\ \dirhline
      \dirlink{12}{CloudFabric II} & Rack Leasing, Multi-Tenant FW \cmd{vsys} \& Automated SFC Push & \dombadge{wireOrange}{LAB 2} & \cmd{sec\_cloudfabric} \\ \dirhline
      \dirlink{13}{Compute \& K8s} & FusionCompute VRM, OpenStack Neutron ML2 \& K8s Container CNI & \dombadge{wireOrange}{LAB 2} & \cmd{sec\_cloudfabric} \\ \grprule
      \dirlink{14}{MDC Arch} & iMaster NCE-Fabric \textbf{MDC} (DC1 + DC2 Unified Multi-DC Orch.) & \dombadge{fiberAqua}{LAB 3} & \cmd{sec\_mdc\_cloud} \\ \dirhline
      \dirlink{15}{Active-Active} & Dual-DC DCI: EVPN Option B/C, VXLAN/SRv6 \& Anti-Tromboning & \dombadge{fiberAqua}{LAB 3} & \cmd{sec\_mdc\_cloud} \\ \dirhline
      \dirlink{16}{Multi-Cloud} & Hybrid Public Cloud VPC Interworking (AWS/Azure/Huawei Cloud) & \dombadge{fiberAqua}{LAB 3} & \cmd{sec\_mdc\_cloud} \\ \grprule
      \dirlink{17}{FabricInsight} & Sub-Sec gRPC Telemetry, NetStream, Microburst \& 1-3-5 AI O\&M & \dombadge{wireBrown}{LAB 4} & \cmd{sec\_ops\_exam} \\ \dirhline
      \dirlink{18}{Digital Twin} & Pre-Change Formal Verification \& 4-Layer DCN Fault Trees & \dombadge{wireBrown}{LAB 4} & \cmd{sec\_ops\_exam} \\ \dirhline
      \dirlink{19}{HCIE-DCN Lab} & 8-Hour Lab Execution Plan, Verification Gates \& Save Habits & \dombadge{headerbg}{LAB EX} & \cmd{sec\_ops\_exam} \\ \dirhline
      \dirlink{20}{HCIE Traps} & Top 10 High-Frequency HCIE-Data Center Network Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_ops\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{HCIE-DCN V1.0 4-Lab CloudFabric \& MDC Stack}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.85cm} K{1.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Lab Module} & \hdrtext{Focus} & \hdrtext{Core Expert Deliverables} \\
      \textbf{Lab 1: VXLAN Tech} & CLI & M-LAG Anycast VTEP + EVPN Dist GW + Border \\ \tabhline
      \textbf{Lab 2: CloudFabric} & NCE & Underlay ZTP, Tenant VPC, FW \cmd{vsys} \& Compute \\ \tabhline
      \textbf{Lab 3: Multi-DC/Cloud} & \textbf{MDC} & \textbf{NCE-Fabric MDC} (DC1+DC2) + DCI + Cloud \\ \tabhline
      \textbf{Lab 4: DCN O\&M} & Insight & FabricInsight Telemetry, Digital Twin \& Faults \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{V1.0 Software Stack: \normalfont \textbf{iMaster NCE-Fabric (DC1, DC2, MDC) V100R023C00} + \textbf{FabricInsight} + 7$\times$ CloudEngine + 2$\times$ USG FW + AR Egress.}

  \vspace{6pt}
  \sectitle[wireOrange]{HCIE-DCN Expert Rules \& Hardware Benchmarks}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Technology / Metric} & \hdrtext{Expert Rule / Benchmark} \\
      \textbf{M-LAG + OSPF Hold} & \cmd{ospf peer hold-max-cost timer 300000} (240\,s Up + 60\,s sync!) \\ \tabhline
      \textbf{M-LAG Anycast VTEP} & Shared \cmd{LoopBack0} (VTEP) + Unique \cmd{LoopBack1} (RID / DFS) \\ \tabhline
      \textbf{EVPN Multi-Homing} & \textbf{Type 1} (Aliasing/Mass-Withdraw) + \textbf{Type 4} (ES / DF Election) \\ \tabhline
      \textbf{RoCEv2 Lossless} & 0.1\% loss cuts RDMA throughput by 50\% $\to$ \textbf{PFC + AI ECN!} \\ \tabhline
      \textbf{Multi-DC Anti-Tromb.} & Border advertises \textbf{EVPN /32 Host Routes} + \textbf{GSLB} optimal DC! \\ \tabhline
      \textbf{Oversubscription} & General Cloud DC = \textbf{3:1} $\vert$ AI / HPC / NVMe-oF = \textbf{1:1}! \\ \tabbottomrule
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

MACROS_DCN_P1 = r"""% ==============================================================================
% macros_dcn_p1.tex — Shared hw_tikz Diagrams for Pages 02-07 (Clos to Border)
% ==============================================================================

% ---- P02: 2-Stage & 3-Stage Spine-Leaf Clos Fabric Architecture --------------
\newcommand{\tikzHcieDcnClos}{%
  \cachetikz{hciedcn-clos-arch}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Multi-Stage Spine-Leaf Clos Architecture: 2-Stage PoD vs 3-Stage Super-Spine Scaling}

      % Left: 2-Stage PoD
      \node[hw dev, hw blue, minimum width=1.85cm, minimum height=0.50cm] (s1) at (2.15, 2.28) {Spine-1 (CE16800)\hwSub{L3 ECMP + RR}};
      \node[hw dev, hw blue, minimum width=1.85cm, minimum height=0.50cm] (s2) at (4.95, 2.28) {Spine-2 (CE16800)\hwSub{L3 ECMP + RR}};
      \node[hw dev, hw green, minimum width=1.85cm, minimum height=0.54cm] (l1) at (1.35, 1.16) {Server Leaf\hwSub{M-LAG ToR}};
      \node[hw dev, hw violet, minimum width=1.85cm, minimum height=0.54cm] (l2) at (3.55, 1.16) {Service Leaf\hwSub{USG / SLB}};
      \node[hw dev, hw orange, minimum width=1.85cm, minimum height=0.54cm] (l3) at (5.75, 1.16) {Border Leaf\hwSub{DCI / WAN}};
      \foreach \s in {s1,s2} {\foreach \l in {l1,l2,l3} {\draw[hw link, ceeBlue!75] (\s.south) -- (\l.north);}}

      % Right: 3-Stage Super-Spine
      \node[hw box, hw dark, minimum width=5.65cm, minimum height=0.46cm] (ss) at (10.55, 2.34)
        {\textbf{Super-Spine Tier (Inter-PoD Non-Blocking Core)}};
      \node[hw box, hw blue, minimum width=2.65cm, minimum height=0.54cm] (p1) at (9.08, 1.52) {\textbf{PoD 1 (Cloud)}\hwSub{3:1 Oversub (25G/100G)}};
      \node[hw box, hw red, minimum width=2.65cm, minimum height=0.54cm] (p2) at (12.02, 1.52) {\textbf{PoD 2 (AI/HPC)}\hwSub{1:1 Non-Blocking (400G)}};
      \node[hw box, hw aqua, minimum width=5.65cm, minimum height=0.42cm] (ob) at (10.55, 0.80) {\textbf{Dedicated OOB BMC Mgmt Network} (\cmd{MEth0/0/0} Isolated)};

      \draw[hw biarr, headerbg] (ss.south) -- (p1.north);
      \draw[hw biarr, headerbg] (ss.south) -- (p2.north);

      \hwNoteStrip[hw blue]{6.90, 0.28}{13.20cm}{\textbf{Clos Scaling:} Max Spines $\le$ Leaf uplink ports; 3-stage Super-Spine scales seamlessly to 100,000+ servers with fixed hop latency!}
    \end{tikzpicture}%
  }%
}

% ---- P03: M-LAG Expert Architecture (DFS / Peer-Link / DAD / ISSU) -----------
\newcommand{\tikzHcieDcnMlag}{%
  \cachetikz{hciedcn-mlag-exp}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{M-LAG Expert Architecture: DFS Sync, Peer-Link Isolation, DAD Split-Brain Guard \& Hitless Upgrade}

      \node[hw dev, hw blue, minimum width=2.35cm, minimum height=0.68cm] (la) at (2.10, 2.02)
        {Leaf1A (Master)\hwSub{DFS Pri 150 $\vert$ V-STP}\hwSub{Unique \cmd{LoopBack1}}};
      \node[hw dev, hw aqua, minimum width=2.35cm, minimum height=0.68cm] (lb) at (6.30, 2.02)
        {Leaf1B (Backup)\hwSub{DFS Pri 100 $\vert$ Sync}\hwSub{Unique \cmd{LoopBack1}}};
      \node[hw dev, hw orange, minimum width=3.15cm, minimum height=0.50cm] (sv) at (4.20, 0.90)
        {Dual-Homed Server / FW\hwSub{LACP Bond (Active-Active)}};

      \node[hw box, hw red, minimum width=4.85cm, minimum height=1.55cm, align=left] (rl) at (11.05, 1.66)
        {\textbf{3 Critical M-LAG Safeguards:}\\
         1. \textbf{Unidirectional Isolation:}\\
         \quad Peer-Link Rx $\not\to$ M-LAG Tx (No Loops!)\\
         2. \textbf{Peer-Link Down + DAD OK:}\\
         \quad Backup $\to$ \cmd{Error-Down} (Stops Split-Brain)\\
         3. \textbf{Monitor-Link + OSPF Hold 300s:}\\
         \quad Zero blackhole on uplink fail/recover!};

      \draw[hw biarr, ceeBlue, line width=0.95pt] ([yshift=0.14cm]la.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Peer-Link} ([yshift=0.14cm]lb.west);
      \draw[hw biarr, withdrawnred, dashed] ([yshift=-0.16cm]la.east) -- node[hw lbl, below=1pt, text=withdrawnred] {DAD (L3)} ([yshift=-0.16cm]lb.west);
      \draw[hw link, ceeGreen!80!black] (la.south) -- (sv.north west);
      \draw[hw link, ceeGreen!80!black] (lb.south) -- (sv.north east);

      \hwNoteStrip[hw blue]{6.90, 0.26}{13.20cm}{\textbf{Hitless Upgrade (ISSU):} Independent control planes allow upgrading Backup first, shifting traffic, then upgrading Master (0 outage)!}
    \end{tikzpicture}%
  }%
}

% ---- P04: VXLAN Distributed GW + M-LAG Anycast VTEP (Lab 1) ------------------
\newcommand{\tikzHcieDcnVxlan}{%
  \cachetikz{hciedcn-vxlan-gw}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{VXLAN Distributed Gateway Over M-LAG: Shared Anycast VTEP (\cmd{LoopBack0}) \& Symmetric IRB (Lab 1)}

      \node[hw box, hw blue, minimum width=3.25cm, minimum height=1.24cm] (l1) at (2.00, 1.72)
        {\textbf{Leaf1A/B (M-LAG Pair)}\hwSub{Shared \cmd{Loop0}: \cmd{10.5.140.2}}\hwSub{Shared \cmd{Nve1} MAC + \cmd{Vbdif}}\hwSub{Unique \cmd{Loop1} \& Unique RD}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (sp) at (6.90, 1.72)
        {\textbf{Spine1/2 (OSPF + EVPN RRs)}\hwSub{Pure IPv4 Underlay ECMP}\hwSub{\cmd{undo policy vpn-target}}\hwSub{Reflects Type 2/3/5 + IRB}};
      \node[hw box, hw green, minimum width=3.25cm, minimum height=1.24cm] (l2) at (11.80, 1.72)
        {\textbf{Leaf2A/B (M-LAG Pair)}\hwSub{Shared \cmd{Loop0}: \cmd{10.5.140.4}}\hwSub{L2 VNI (BD) + L3 VNI (VRF)}\hwSub{Symmetric IRB Routing}};

      \draw[hw biarr, ceeBlue, line width=0.90pt] (l1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {VXLAN} (sp.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (sp.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {UDP 4789} (l2.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{CloudEngine CLI Key:} Must enable \cmd{evpn-overlay enable} globally + \cmd{vlan reserved for main-interface} before L3 main-IFs!}
    \end{tikzpicture}%
  }%
}

% ---- P05: EVPN Multi-Homing (ESI All-Active) vs M-LAG ------------------------
\newcommand{\tikzHcieDcnEvpnMh}{%
  \cachetikz{hciedcn-evpn-mh}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{EVPN Active-Active Multi-Homing (10-Byte ESI, Type 1 Aliasing/Mass-Withdraw \& Type 4 DF Election)}

      \node[hw dev, hw blue, minimum width=2.35cm, minimum height=0.64cm] (pe1) at (2.10, 2.08) {Leaf1 (DF — Active)\hwSub{ESI: \cmd{0001.0001...}}\hwSub{Forwards BUM to Host}};
      \node[hw dev, hw aqua, minimum width=2.35cm, minimum height=0.64cm] (pe2) at (2.10, 1.04) {Leaf2 (Non-DF — Active)\hwSub{Same ESI (No Peer-Link!)}\hwSub{Drops BUM to Host}};
      \node[hw dev, hw orange, minimum width=1.65cm, minimum height=0.78cm] (sv) at (5.45, 1.56) {Server\hwSub{LACP Bond}};

      \node[hw box, hw green, minimum width=6.15cm, minimum height=1.50cm, align=left] (tb) at (10.35, 1.62)
        {\textbf{EVPN Multi-Homing vs M-LAG:}\\
         $\bullet$ \textbf{No Peer-Link Needed:} Scales to 3+ Leafs (N-way)!\\
         $\bullet$ \textbf{Type 4 (ES):} Auto-discovers ESI peers $\to$ \textbf{DF Election}\\
         $\bullet$ \textbf{Type 1 (Per-EVI):} \textbf{Aliasing} (Remote Leaf ECMPs!)\\
         $\bullet$ \textbf{Type 1 (Per-ES):} \textbf{Mass-Withdraw} on link fail!};

      \draw[hw link, ceeBlue] (pe1.east) -- (sv.north west);
      \draw[hw link, fiberAqua!85!black] (pe2.east) -- (sv.south west);
      \draw[hw biarr, ceeViolet, dashed] (pe1.south) -- node[hw lbl, left=1pt, text=ceeViolet] {Type 4} (pe2.north);

      \hwNoteStrip[hw violet]{6.90, 0.26}{13.20cm}{\textbf{When to Choose:} Use \textbf{M-LAG} for standard 2-Leaf CloudEngine ToRs; use \textbf{EVPN Multi-Homing} for multi-vendor or $>$2-Leaf homing!}
    \end{tikzpicture}%
  }%
}

% ---- P06: ARP Broadcast Suppression & Live VM Migration Sequence -------------
\newcommand{\tikzHcieDcnVmMob}{%
  \cachetikz{hciedcn-vm-mob}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Live VM Migration (EVPN MAC Mobility Sequence Number) \& ARP Broadcast Suppression}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (v1) at (1.72, 1.74)
        {\textbf{1. VM1 on Leaf1}\hwSub{Type 2 MAC/IP}\hwSub{Seq = \textbf{0}}\hwSub{Cached on All Leafs}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (v2) at (5.16, 1.74)
        {\textbf{2. Live Migrate}\hwSub{VM1 Moves $\to$ Leaf2}\hwSub{Sends Gratuitous ARP}\hwSub{(Same IP \& MAC!)}};
      \node[hw step, hw violet, minimum width=2.85cm, minimum height=1.18cm] (v3) at (8.60, 1.74)
        {\textbf{3. Seq Increment}\hwSub{Leaf2 Advertises T2}\hwSub{MAC Mobility \textbf{Seq = 1}}\hwSub{Higher Seq Wins!}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (v4) at (12.04, 1.74)
        {\textbf{4. Withdraw Old}\hwSub{Leaf1 Sees Seq 1 $>$ 0}\hwSub{Deletes Stale Entry}\hwSub{Zero Traffic Drop!}};

      \draw[hw arr, ceeBlue] (v1.east) -- (v2.west);
      \draw[hw arr, wireOrange] (v2.east) -- (v3.west);
      \draw[hw arr, ceeViolet] (v3.east) -- (v4.west);

      \hwNoteStrip[hw green]{6.90, 0.36}{13.20cm}{\textbf{ARP Suppression:} \cmd{[bd] arp broadcast-suppress enable} intercepts ARP Requests locally using Type 2 cache (unicast reply, zero VXLAN flood)!}
    \end{tikzpicture}%
  }%
}

% ---- P07: Border Leaf Egress, Inter-VPN Leak & Best-Effort Route (Lab 1) -----
\newcommand{\tikzHcieDcnBorder}{%
  \cachetikz{hciedcn-border-egr}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Border Leaf Egress Architecture: EVPN Type 5 Default Route, Inter-VPN Leak \& Best-Effort Backup}

      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.66cm] (sl) at (1.60, 1.72) {Server Leaf1/2\hwSub{VRF \cmd{vpn1}}\hwSub{Learns \cmd{0/0} via T5}};
      \node[hw dev, hw orange, minimum width=3.35cm, minimum height=0.68cm] (bl) at (6.50, 1.72) {Border Leaf3A/B (M-LAG)\hwSub{VRF \cmd{vpn1} $\leftrightarrow$ Public GRT}\hwSub{\cmd{Eth-Trunk10 service tunnel}}};
      \node[hw dev, hw red, minimum width=2.55cm, minimum height=0.66cm] (ar) at (11.85, 1.72) {ISP\_AR / WAN PE\hwSub{Vlanif1499 / EBGP}\hwSub{External Internet}};

      \draw[hw biarr, ceeGreen!80!black, line width=0.95pt] (sl.east) -- node[hw lbl, above=1pt, text=ceeViolet] {EVPN T5 (\cmd{0/0})} node[hw lbl, below=1pt, text=ceeGreen!80!black] {L3 VNI 10000} (bl.west);
      \draw[hw biarr, withdrawnred, line width=0.95pt] (bl.east) -- node[hw lbl, above=1pt, text=withdrawnred] {M-LAG 1 (V1499)} (ar.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{Border HA:} Deploy a floating \textbf{Best-Effort Route} (\cmd{preference 150}) over dedicated inter-Border \cmd{Vlanif1000} in case one Border uplink dies!}
    \end{tikzpicture}%
  }%
}
"""

SEC_FABRIC_CORE = r"""% ==============================================================================
% sec_fabric_core.tex — Pages 2-4 [Clos, MLAG, VXLAN]: Fabric Core (Lab 1)
% ==============================================================================

% ==============================================================================
% PAGE 2 [Clos]: Multi-Stage Spine-Leaf Clos Fabric Architecture
% ==============================================================================
\pageheader[02 Clos Fabric]{Data Center Clos Fabric: 2-Stage / 3-Stage Scaling, PoDs \& Cabling}{Non-Blocking Clos Principles, Spine-Leaf Roles, Oversubscription Math (3:1 vs 1:1), ToR/MoR/EoR \& Dedicated OOB BMC}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{2-Stage PoD vs 3-Stage Super-Spine Clos Scaling}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnClos}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Clos Fabric Design Parameters \& Scaling Math}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Clos Parameter} & \hdrtext{Expert Engineering Rule} \\
      \textbf{Oversubscription} & $\text{Ratio} = \frac{\text{Downlink Server BW}}{\text{Uplink Spine BW}}$. General Cloud = \textbf{3:1}; Storage/Database = \textbf{2:1}; AI/HPC = \textbf{1:1} (non-blocking)! \\ \tabhline
      \textbf{Spine Capacity} & Number of Spines is bounded by Leaf uplink count (typically 2, 4, or 8 Spines); Spine failure reduces fabric capacity by only $1/N$! \\ \tabhline
      \textbf{3-Stage Super-Spine} & Interconnects multiple PoDs (each PoD = independent Spine-Leaf pod) with uniform East-West latency and fault containment! \\ \tabhline
      \textbf{Underlay Routing} & \textbf{OSPF Area 0 (P2P)} for single-PoD simplicity OR \textbf{EBGP Underlay} (unique ASN per Leaf, shared ASN on Spines) for hyperscale multi-PoD! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Physical Cabling (ToR / MoR / EoR) \& CloudEngine Portfolio}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Choice} & \hdrtext{Enterprise Cloud DC Standard} \\
      \textbf{ToR vs MoR vs EoR} & \textbf{ToR} (42U rack top): shortest server cables, easiest horizontal scaling (Cloud DC default!). \textbf{EoR}: legacy centralized row-end cabling. \\ \tabhline
      \textbf{CloudEngine HW} & \textbf{CE16800 / CE12800} (modular Spine/Core); \textbf{CE9800 / 8800 / 6800} (fixed 100G/400G Spine \& 25G/100G Leaf ToR)! \\ \tabhline
      \textbf{OOB BMC Network} & Always isolate switch \cmd{MEth0/0/0} + server iBMC on a separate L3 management switch from the in-band VXLAN fabric! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [MLAG]: M-LAG Expert Architecture, Split-Brain & Hitless Upgrade
% ==============================================================================
\pageheader[03 M-LAG Expert]{M-LAG Expert: DFS Sync, DAD Split-Brain Guard, V-STP \& Hitless ISSU}{Independent Control Planes vs iStack, Unidirectional Peer-Link Isolation, Monitor-Link, OSPF Hold-Max-Cost \& Consistency Checks}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{M-LAG Architecture, Split-Brain Safeguards \& Hitless Upgrade}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnMlag}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{M-LAG Failure Scenarios \& Automated Recovery Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Failure Event} & \hdrtext{Exact CloudEngine M-LAG Behavior} \\
      \textbf{Access Link Down} & Server LACP shifts traffic to surviving Leaf; peer Leaf routes return traffic across Peer-Link (\cmd{Eth-Trunk0}) with 0\% loss! \\ \tabhline
      \textbf{Uplink Down} & \textbf{Monitor-Link} shuts down server downlinks on isolated Leaf $\to$ server shifts cleanly to healthy Leaf; holds \cmd{recover-time 60} on recovery! \\ \tabhline
      \textbf{Peer-Link Down (DAD OK)} & Backup Leaf puts all service ports into \cmd{Error-Down} (except Peer-Link, Mgmt \& DAD) so Master carries 100\% traffic without split-brain! \\ \tabhline
      \textbf{Leaf Reboot Recovery} & Spine-Leaf P2P links run \cmd{ospf peer hold-max-cost timer 300000} (240\,s M-LAG Up + 60\,s MAC/ARP sync) to prevent recovery blackholes! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{M-LAG Verification \& Consistency Check Reference}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Command / Code} & \hdrtext{Diagnostic Meaning} \\
      \cmd{display dfs-group 1 m-lag} & Verify DFS Master/Backup election \& \cmd{Heart beat state : OK}. \\ \tabhline
      \cmd{display dfs-group node 1 m-lag brief} & Verify \cmd{active(*)-active} \& \cmd{Consistency-check : success}. \\ \tabhline
      \textbf{Error Codes 1--6} & 1=VLAN mismatch, 2/3=STP/Pri mismatch, 4=LACP mode, 5=M-LAG cfg, 6=member count mismatch! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 4 [VXLAN]: VXLAN Expert — Distributed GW & M-LAG Anycast VTEP (Lab 1)
% ==============================================================================
\pageheader[04 VXLAN Expert]{VXLAN Expert: Distributed Gateway, Anycast VTEP \& Symmetric IRB (Lab 1)}{Shared LoopBack0 Anycast VTEP vs Unique LoopBack1 RID, Shared NVE/VBDIF MACs, Unique RDs per Leaf \& CloudEngine Lab 1 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{VXLAN Distributed Gateway Over M-LAG (Shared VTEP + Unique RID)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnVxlan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Four Mandatory M-LAG + VXLAN Design Rules (Lab 1)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Rule} & \hdrtext{Exact CloudEngine Implementation} \\
      \textbf{1. Shared \cmd{LoopBack0}} & Both M-LAG Leafs share identical \cmd{LoopBack0 /32} as \cmd{[Nve1] source} $\to$ remote VTEPs ECMP active-active across both Leafs! \\ \tabhline
      \textbf{2. Unique \cmd{LoopBack1}} & Each Leaf keeps unique \cmd{LoopBack1 /32} for OSPF RID, DFS source, and IBGP EVPN peering to Spine RRs! \\ \tabhline
      \textbf{3. Shared MACs} & Identical \cmd{[Nve1] mac-address} per M-LAG pair (IRB Router-MAC) + identical \cmd{[Vbdif] mac-address} across ALL Server Leafs (Anycast GW)! \\ \tabhline
      \textbf{4. Unique RDs} & Assign \textbf{unique RDs} to LeafA vs LeafB (\cmd{3:100} vs \cmd{4:100}) so Spine RRs reflect BOTH Leafs' paths without hiding one! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{CloudEngine VXLAN Distributed GW Core CLI (Lab 1)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Block} & \hdrtext{Exact CloudEngine Commands (Leaf1A)} \\
      \textbf{1. Global} & \cmd{evpn-overlay enable} $\vert$ \cmd{vlan reserved for main-interface 3800 to 3999} \\ \tabhline
      \textbf{2. BD + EVPN} & \cmd{bridge-domain 100} $\to$ \cmd{vxlan vni 100} $\to$ \cmd{evpn}\newline
        \cmd{route-distinguisher 3:100} $\vert$ \cmd{vpn-target 100:1}\newline
        \cmd{vpn-target 1000:1 export-extcommunity} \\ \tabhline
      \textbf{3. VRF + VBDIF} & \cmd{ip vpn-instance vpn1} $\to$ \cmd{vxlan vni 10000} $\vert$ \cmd{vpn-target 1000:1 evpn}\newline
        \cmd{int Vbdif100} $\to$ \cmd{ip binding vpn-instance vpn1} $\vert$ \cmd{mac-address ...}\newline
        \cmd{arp collect host enable} $\vert$ \cmd{arp distribute-gateway enable} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_EVPN_EXP = r"""% ==============================================================================
% sec_evpn_exp.tex — Pages 5-7 [EVPN1, EVPN2, Border]: EVPN Expert & Border
% ==============================================================================

% ==============================================================================
% PAGE 5 [EVPN1]: EVPN Multi-Homing (ESI All-Active) vs M-LAG
% ==============================================================================
\pageheader[05 EVPN Multi-H]{EVPN Expert I: Route Types 1--5, ESI Multi-Homing \& DF Election (Lab 1)}{RFC 7432 Control Plane, 10-Byte ESI, Type 1 Aliasing \& Mass-Withdraw, Type 4 DF Election \& EVPN Multi-Homing vs M-LAG}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{EVPN Active-Active Multi-Homing (ESI, Type 1 \& Type 4)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnEvpnMh}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Complete EVPN Route Types 1--5 in Data Center Fabrics}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{K{0.95cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Type} & \hdrtext{Route Name} & \hdrtext{Exact DCN Control-Plane Function} \\
      \textbf{Type 1} & \textbf{Ethernet A-D} & Per-ES: Split-Horizon + \textbf{Mass-Withdraw}; Per-EVI: \textbf{Aliasing} (ECMP)! \\ \tabhline
      \textbf{Type 2} & \textbf{MAC / IP Adv} & Host MAC (L2) + Host IP /32 (IRB L3) + ARP Suppression + Mobility Seq! \\ \tabhline
      \textbf{Type 3} & \textbf{IMET} & Auto-discovers VTEPs \& builds Ingress Replication BUM lists! \\ \tabhline
      \textbf{Type 4} & \textbf{Ethernet Segment} & Auto-discovers Leafs sharing 10-byte ESI $\to$ runs \textbf{DF Election}! \\ \tabhline
      \textbf{Type 5} & \textbf{IP Prefix Route} & External / WAN subnets (\cmd{0/0}) advertised by Border Leafs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{EVPN Multi-Homing vs M-LAG Selection Matrix}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{M-LAG (Peer-Link)} & \hdrtext{EVPN Multi-Homing (ESI)} \\
      \textbf{Leaf Count} & Strictly 2 Leafs & \textbf{2, 3, or 4+ Leafs (N-way)!} \\ \tabhline
      \textbf{Peer-Link} & Mandatory dedicated trunk & \textbf{Not required!} (Saves ports) \\ \tabhline
      \textbf{Interoperability} & Single vendor (Huawei DFS) & \textbf{Standard RFC 7432} (multi-vendor) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [EVPN2]: Live VM Migration, ARP Suppression & ND Proxy
% ==============================================================================
\pageheader[06 VM Mobility]{EVPN Expert II: Live VM Migration, ARP Suppression \& ND Proxy (Lab 1)}{MAC Mobility Extended Community Sequence Numbers, Duplicate MAC Detection, ARP Broadcast Suppression \& IPv6 ND Proxy}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Live VM Migration (EVPN MAC Mobility Seq) \& ARP Suppression}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnVmMob}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{BUM Traffic Optimization Mechanisms in Large DCNs}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Optimization} & \hdrtext{How It Eliminates Broadcast Storms Across VXLAN} \\
      \textbf{ARP Suppression} & Local Leaf caches remote IP$\leftrightarrow$MAC from EVPN Type 2 routes and replies directly to local ARP Requests (zero VXLAN BUM flood!). \\ \tabhline
      \textbf{IPv6 ND Proxy} & Same concept for IPv6 Neighbor Solicitation (NS): Leaf intercepts NS and replies with NA from EVPN Type 2 IPv6 cache! \\ \tabhline
      \textbf{Duplicate MAC Detect} & If a MAC bounces between Leafs $>5$ times in 180\,s (L2 loop or spoof!), EVPN freezes the MAC and raises an alarm to protect the control plane! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{VM Migration Verification Commands (CloudEngine)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{3.85cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CloudEngine Command} & \hdrtext{What It Confirms} \\
      \cmd{display bgp evpn all routing-table mac-route} & Check updated \cmd{NextHop} VTEP \& Mobility Seq \\ \tabhline
      \cmd{display arp broadcast-suppress table} & Verify cached remote IP$\leftrightarrow$MAC entries \\ \tabhline
      \cmd{display mac-address bridge-domain 100} & Confirm local sub-IF vs remote VTEP MACs \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [Border]: Border Leaf Egress, Inter-VPN Leak & External Routing (Lab 1)
% ==============================================================================
\pageheader[07 Border Egress]{EVPN Expert III: Border Leaf Egress, Inter-VPN Leak \& Best-Effort HA (Lab 1)}{Border Leaf External Connectivity (Static/OSPF/EBGP), EVPN Type 5 Default Route, \cmd{service type tunnel} \& Best-Effort Backup}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Border Leaf Egress: EVPN Type 5, Inter-VPN Leak \& Best-Effort HA}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnBorder}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Border Leaf Egress Design Models (Multi-Tenant DC)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Egress Model} & \hdrtext{Routing Architecture \& Trade-Offs} \\
      \textbf{VRF-Lite (Per-VPC)} & Dedicated sub-IF / VLANIF per tenant VRF between Border Leaf and WAN PE / FW (strictest isolation!). \\ \tabhline
      \textbf{Inter-VPN Leak (Lab 1)} & Leaks tenant VRF \cmd{0/0} $\leftrightarrow$ Public GRT on Border Leaf; requires internal loopback trunk (\cmd{Eth-Trunk10 service type tunnel})! \\ \tabhline
      \textbf{Best-Effort Backup} & Dedicated \cmd{Vlanif1000} between Border Leaf3A \& 3B with floating \cmd{preference 150} route so traffic detours if one Border uplink fails! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Border Leaf Core Egress CLI (Lab 1 — Leaf3A)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact CloudEngine Border Commands} \\
      \textbf{1. Tunnel Trunk} & \cmd{int Eth-Trunk10} $\to$ \cmd{trunkport 100GE 1/0/1} $\vert$ \cmd{service type tunnel} \\ \tabhline
      \textbf{2. Static Leak} & \cmd{ip route-static vpn-instance vpn1 0.0.0.0 0 public pref 120}\newline
        \cmd{ip route-static 192.168.20.0 24 vpn-instance vpn1 pref 120} \\ \tabhline
      \textbf{3. EVPN T5 Adv} & \cmd{bgp 100} $\to$ \cmd{ipv4-family vpn-instance vpn1}\newline
        \cmd{default-route imported} $\vert$ \cmd{import-route static} $\vert$ \cmd{advertise l2vpn evpn} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 08-20) so 20-page build passes -----
MACROS_DCN_P2 = "% macros_dcn_p2.tex — Populated in Phase 2 (Pages 08-13)\n"
MACROS_DCN_P3 = "% macros_dcn_p3.tex — Populated in Phase 3 (Pages 14-20)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_SEC_AI = "\n\\clearpage\n\n".join([
    make_stub_page(8, "Microseg", "DCN Security I: EPG Microsegmentation \\& Zero-Trust East-West Control", "Phase 2 Pending"),
    make_stub_page(9, "SFC \\& VAS", "DCN Security II: Service Function Chaining (PBR/NSH), USG vsys \\& SLB/GSLB", "Phase 2 Pending"),
    make_stub_page(10, "Lossless AI", "Intelligent Lossless AI/HPC Fabric: 5-Layer iLossless, PFC, AI ECN \\& iNoF", "Phase 2 Pending"),
])

SEC_CLOUDFABRIC = "\n\\clearpage\n\n".join([
    make_stub_page(11, "CloudFabric I", "CloudFabric Solution I: NCE-Fabric V100R023, Underlay ZTP \\& VPCs (Lab 2)", "Phase 2 Pending"),
    make_stub_page(12, "CloudFabric II", "CloudFabric Solution II: Rack Leasing, FW vsys \\& Automated SFC (Lab 2)", "Phase 2 Pending"),
    make_stub_page(13, "Compute \\& K8s", "CloudFabric Solution III: FusionCompute VRM, OpenStack ML2 \\& K8s CNI (Lab 2)", "Phase 2 Pending"),
])

SEC_MDC_CLOUD = "\n\\clearpage\n\n".join([
    make_stub_page(14, "MDC Arch", "Multi-DC Solution I: iMaster NCE-Fabric MDC Architecture (Lab 3)", "Phase 3 Pending"),
    make_stub_page(15, "Active-Active", "Multi-DC Solution II: Active-Active Dual-DC DCI \\& Anti-Tromboning (Lab 3)", "Phase 3 Pending"),
    make_stub_page(16, "Multi-Cloud", "Multi-Cloud Solution: Hybrid Public Cloud VPC Interworking (Lab 3)", "Phase 3 Pending"),
])

SEC_OPS_EXAM = "\n\\clearpage\n\n".join([
    make_stub_page(17, "FabricInsight", "CloudFabric O\\&M I: FabricInsight Telemetry, NetStream \\& 1-3-5 AI (Lab 4)", "Phase 3 Pending"),
    make_stub_page(18, "Digital Twin", "CloudFabric O\\&M II: Digital Twin Verification \\& DCN Fault Trees (Lab 4)", "Phase 3 Pending"),
    make_stub_page(19, "HCIE-DCN Lab", "HCIE-DCN 8-Hour Lab Exam Strategy, Verification Gates \\& Time Plan", "Phase 3 Pending"),
    make_stub_page(20, "HCIE Traps", "Top 10 High-Frequency HCIE-Data Center Network Written \\& Lab Traps", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_dcn_p1.tex": MACROS_DCN_P1,
    "macros_dcn_p2.tex": MACROS_DCN_P2,
    "macros_dcn_p3.tex": MACROS_DCN_P3,
    "sec_fabric_core.tex": SEC_FABRIC_CORE,
    "sec_evpn_exp.tex": SEC_EVPN_EXP,
    "sec_sec_ai.tex": SEC_SEC_AI,
    "sec_cloudfabric.tex": SEC_CLOUDFABRIC,
    "sec_mdc_cloud.tex": SEC_MDC_CLOUD,
    "sec_ops_exam.tex": SEC_OPS_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-07)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
