#!/usr/bin/env python3
r"""
gen_hcie_carrier_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-07)
Huawei HCIE-Datacom-Carrier V1.0
20 Pages (10 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcie-carrier
    cd ~/Projects/huawei/binders/hcie-carrier
    python3 gen_hcie_carrier_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIE-Datacom-Carrier V1.0 Expert Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIE-Datacom-Carrier V1.0 Written \& Lab Reference}
\newcommand{\hwBinderRev}{HCIE-Datacom-Carrier V1.0 Expert Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/CarArc,3/5GBack,4/BNG,5/RtgSc,6/IntAS,7/EVPN,8/SRM,9/SRv6,10/HAFRR,%
  11/FlexE,12/Clock,13/MCast,14/ADN,15/NCEIP,16/iFIT,17/NetAu,18/SecOM,19/Desgn,20/Traps%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIE-Datacom-Carrier V1.0
EXPECTED_PAGES := 20
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIE-Datacom-Carrier V1.0 Expert Reference Binder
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

\input{macros_car_p1}
\input{macros_car_p2}
\input{macros_car_p3}

\begin{document}

\input{sec_index}         % Pg 01 [Idx] Clickable 20-sheet directory, Carrier stack & Make
\clearpage
\input{sec_carrier_arch}  % Pg 02-04 [CarArc, 5GBack, BNG] Carrier Arch, 5G Backhaul & vBRAS
\clearpage
\input{sec_carrier_vpn}   % Pg 05-07 [RtgSc, IntAS, EVPN] Carrier Routing, Inter-AS & EVPN
\clearpage
\input{sec_sr_ha}         % Pg 08-10 [SRM, SRv6, HAFRR] SR-MPLS, SRv6/G-SRv6 & Carrier HA
\clearpage
\input{sec_slice_clock}   % Pg 11-13 [FlexE, Clock, MCast] FlexE Slicing, 1588v2 & BIERv6
\clearpage
\input{sec_adn_nce}       % Pg 14-16 [ADN, NCEIP, iFIT] ADN/LEAN, iMaster NCE-IP & iFIT
\clearpage
\input{sec_ops_exam}      % Pg 17-20 [NetAu, SecOM, Desgn, Traps] Auto, Sec, Design & Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 20-Sheet Directory & Carrier Defaults
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIE-Datacom-Carrier V1.0 Expert Reference Binder}{Clickable 20-Sheet Directory, Carrier IP / 5G Transport / ADN Stack, Key Benchmarks \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 20-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.8}{8.5}{1.44}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.42cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core HCIE-Datacom-Carrier V1.0 Topics \& Solutions} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 20-sheet directory, Carrier stack, SLAs \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Carrier Arch} & Core/Metro/Backhaul/Access panorama, NE9000/8000/ATN & \dombadge{ceeBlue}{ARCH} & \cmd{sec\_carrier\_arch} \\ \dirhline
      \dirlink{3}{5G Transport} & Fronthaul/Midhaul/Backhaul, L3-to-Edge, X2/Xn \& Slicing & \dombadge{ceeBlue}{5G IP} & \cmd{sec\_carrier\_arch} \\ \dirhline
      \dirlink{4}{BNG \& vBRAS} & PPPoE/IPoE broadband access, RADIUS/COA \& vBRAS CUPS & \dombadge{ceeBlue}{BNG} & \cmd{sec\_carrier\_arch} \\ \grprule
      \dirlink{5}{Carrier Rtg} & IS-IS MT, BGP RR/ORR/Add-Path/PIC, RPKI \& FlowSpec & \dombadge{ceeViolet}{RTG} & \cmd{sec\_carrier\_vpn} \\ \dirhline
      \dirlink{6}{Inter-AS VPN} & Option A/B/C (1 \& 2), HoVPN \& Carrier's Carrier (CSC) & \dombadge{ceeViolet}{VPN} & \cmd{sec\_carrier\_vpn} \\ \dirhline
      \dirlink{7}{Carrier EVPN} & EVPN VPWS/ELAN/L3VPN, Multi-Homing ESI \& Seamless MPLS & \dombadge{ceeViolet}{EVPN} & \cmd{sec\_carrier\_vpn} \\ \grprule
      \dirlink{8}{SR-MPLS Exp} & SRGB/SRLB, SR-MPLS Policy, BSID \& Flex-Algo (FAD) & \dombadge{ceeGreen}{SR-MPLS} & \cmd{sec\_sr\_ha} \\ \dirhline
      \dirlink{9}{SRv6 \& G-SRv6} & SRH, 128b SIDs, G-SRv6 32b Compression, PSP/USD & \dombadge{ceeGreen}{SRv6} & \cmd{sec\_sr\_ha} \\ \dirhline
      \dirlink{10}{Carrier HA} & TI-LFA (100\%), S-BFD, VPN/BGP PIC FRR, GR \& NSR & \dombadge{ceeGreen}{HA} & \cmd{sec\_sr\_ha} \\ \grprule
      \dirlink{11}{FlexE Slicing} & FlexE 2.0/2.1 L1.5 TDM 5G Slots, Sub-IF \& Slice-ID & \dombadge{wireOrange}{SLICE} & \cmd{sec\_slice\_clock} \\ \dirhline
      \dirlink{12}{Clock Sync} & SyncE (Freq) + IEEE 1588v2 PTP (Phase/Time, $<1.5\,\mu$s) & \dombadge{wireOrange}{CLOCK} & \cmd{sec\_slice\_clock} \\ \dirhline
      \dirlink{13}{Carrier MCast} & NG-MVPN (mLDP/P2MP TE), BIER / BIERv6 \& IPTV & \dombadge{wireOrange}{MCAST} & \cmd{sec\_slice\_clock} \\ \grprule
      \dirlink{14}{ADN \& LEAN} & Autonomous Driving Network (L0--L5), LEAN \& Full-Stack AI & \dombadge{fiberAqua}{ADN} & \cmd{sec\_adn\_nce} \\ \dirhline
      \dirlink{15}{NCE-IP Ctrl} & iMaster NCE-IP: BGP-LS, PCEP, BGP SR Policy \& Opt & \dombadge{fiberAqua}{NCE-IP} & \cmd{sec\_adn\_nce} \\ \dirhline
      \dirlink{16}{iFIT \& Telem} & iFIT (RFC 8321 $10^{-6}$ Coloring) \& gRPC/GPB Telemetry & \dombadge{fiberAqua}{iFIT} & \cmd{sec\_adn\_nce} \\ \grprule
      \dirlink{17}{Carrier Auto} & NETCONF/YANG, OpenConfig, Huawei AOC (SSP/SND) & \dombadge{withdrawnred}{AUTO} & \cmd{sec\_ops\_exam} \\ \dirhline
      \dirlink{18}{Sec \& O\&M} & BGP FlowSpec, Anti-DDoS, GTSM \& Carrier Fault Trees & \dombadge{withdrawnred}{SEC/OM} & \cmd{sec\_ops\_exam} \\ \dirhline
      \dirlink{19}{Carrier Design} & End-to-End 5G / FBB / Cloud-Era Carrier IP Blueprint & \dombadge{headerbg}{DESIGN} & \cmd{sec\_ops\_exam} \\ \dirhline
      \dirlink{20}{HCIE Traps} & Top 10 High-Frequency HCIE-Datacom-Carrier Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_ops\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{Carrier IP Network Core Pillars}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Carrier Pillar} & \hdrtext{Key Technologies \& Huawei Platforms} \\
      \textbf{IPv6+ Transport} & SRv6 + G-SRv6 + EVPN + TI-LFA + Flex-Algo \\ \tabhline
      \textbf{5G Bearer} & FlexE Hard Slicing + SyncE/1588v2 + L3-to-Edge \\ \tabhline
      \textbf{Fixed Broadband} & BNG / vBRAS CUPS (CP/UP Separation) + IPoE/PPPoE \\ \tabhline
      \textbf{ADN Autonomy} & iMaster NCE-IP + iFIT ($10^{-6}$) + LEAN + Full-Stack AI \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Carrier Portfolio: \normalfont \textbf{NetEngine 9000 / 5000E} (Core) $\vert$ \textbf{NetEngine 8000 / 40E} (Metro/BNG) $\vert$ \textbf{ATN 900} (Cell-Site) $\vert$ \textbf{iMaster NCE-IP}.}

  \vspace{6pt}
  \sectitle[wireOrange]{Carrier-Grade SLA \& Synchronization Benchmarks}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Metric / Standard} & \hdrtext{Carrier Target Value} \\
      \textbf{5G Time Sync (1588v2)} & Phase accuracy \textbf{$\le \pm 1.5\,\mu$s} (E2E) / $\pm 130$\,ns (CoMP)! \\ \tabhline
      \textbf{Carrier Failover} & \textbf{$<50$\,ms} (TI-LFA + VPN FRR + S-BFD) \\ \tabhline
      \textbf{iFIT Loss Precision} & \textbf{$10^{-6}$} real-flow packet loss (RFC 8321) \\ \tabhline
      \textbf{FlexE Slot Size} & \textbf{5\,Gbit/s} TDM calendar slots (64B/66B blocks) \\ \tabhline
      \textbf{G-SRv6 Compression} & Compresses 128-bit SIDs $\to$ \textbf{32-bit C-SIDs} (75\% less OH!) \\ \tabbottomrule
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

MACROS_CAR_P1 = r"""% ==============================================================================
% macros_car_p1.tex — Shared hw_tikz Diagrams for Pages 02-07 (Arch/BNG/VPN)
% ==============================================================================

% ---- P02: End-to-End Carrier IP Network Panorama -----------------------------
\newcommand{\tikzCarArch}{%
  \cachetikz{car-e2e-arch}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{End-to-End Carrier IP Network Architecture: Access $\to$ Metro / Backhaul $\to$ Backbone $\to$ Core DC}

      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.22cm] (ac) at (1.72, 1.72)
        {\textbf{1. Access / Cell-Site}\hwSub{FBB: OLT / GPON}\hwSub{MBB: gNodeB / ATN}\hwSub{Enterprise CPE}};
      \node[hw box, hw green, minimum width=2.85cm, minimum height=1.22cm] (mt) at (5.16, 1.72)
        {\textbf{2. Metro / Backhaul}\hwSub{BNG / vBRAS (FBB)}\hwSub{Agg / Core PE (NE8000)}\hwSub{Edge DC (MEC)}};
      \node[hw box, hw blue, minimum width=2.85cm, minimum height=1.22cm] (bb) at (8.60, 1.72)
        {\textbf{3. IP Backbone}\hwSub{Dual-Plane P (NE9000)}\hwSub{SRv6 / MPLS / FlexE}\hwSub{ASBR Peering}};
      \node[hw box, hw violet, minimum width=2.85cm, minimum height=1.22cm] (dc) at (12.04, 1.72)
        {\textbf{4. Core / Region DC}\hwSub{5GC (UPF/AMF/SMF)}\hwSub{IMS / Cloud Apps}\hwSub{iMaster NCE-IP}};

      \draw[hw biarr, wireOrange, line width=0.90pt] (ac.east) -- (mt.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (mt.east) -- (bb.west);
      \draw[hw biarr, ceeBlue, line width=0.90pt] (bb.east) -- (dc.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{FMC Convergence:} Unified IPv6+ / SRv6 / EVPN metro-backbone carries \textbf{MBB} (5G), \textbf{FBB} (FTTH), and \textbf{B2B} private lines on one network!}
    \end{tikzpicture}%
  }%
}

% ---- P03: 5G Transport Architecture (Fronthaul / Midhaul / Backhaul) ---------
\newcommand{\tikzFiveGBackhaul}{%
  \cachetikz{car-5g-transport}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{5G Transport Network Architecture: Fronthaul (AAU--DU), Midhaul (DU--CU) \& Backhaul (CU--5GC)}

      \node[hw dev, hw orange, minimum width=1.85cm, minimum height=0.64cm] (aau) at (1.30, 1.72) {AAU / RRU\hwSub{RF Antenna}};
      \node[hw dev, hw blue, minimum width=1.95cm, minimum height=0.64cm] (du) at (4.55, 1.72) {DU (CSG)\hwSub{Real-Time L1/L2}};
      \node[hw dev, hw green, minimum width=2.05cm, minimum height=0.64cm] (cu) at (8.15, 1.72) {CU (ASG)\hwSub{Non-RT L3/PDCP}};
      \node[hw dev, hw violet, minimum width=2.35cm, minimum height=0.64cm] (gc) at (12.10, 1.72) {5GC (UPF / AMF)\hwSub{Edge / Core DC}};

      \draw[hw biarr, wireOrange, line width=0.90pt] (aau.east) -- node[hw lbl, above=1pt, text=wireOrange] {Fronthaul} node[hw lbl, below=1pt, text=headerbg] {eCPRI / WDM} (du.west);
      \draw[hw biarr, ceeBlue, line width=0.90pt] (du.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Midhaul (F1)} node[hw lbl, below=1pt, text=headerbg] {IP / FlexE} (cu.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (cu.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Backhaul (N2/N3/Xn)} node[hw lbl, below=1pt, text=ceeViolet] {SRv6 + EVPN + Slice} (gc.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{3 5G Service Slices:} \textbf{eMBB} (High BW) $\vert$ \textbf{uRLLC} ($<$1--10ms, FlexE Hard Slice) $\vert$ \textbf{mMTC} (Massive IoT)!}
    \end{tikzpicture}%
  }%
}

% ---- P04: Carrier BNG & vBRAS CUPS (Control / User Plane Separation) ---------
\newcommand{\tikzBngCups}{%
  \cachetikz{car-bng-cups}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Carrier Broadband Access: BNG / vBRAS CUPS (Control Plane / User Plane Separation)}

      % Top: Centralized Control Plane (vBRAS-CP)
      \node[hw box, hw violet, minimum width=6.65cm, minimum height=0.60cm] (cp) at (6.90, 2.28)
        {\textbf{vBRAS-CP (Cloud Control Plane — Centralized)}\hwSub{PPPoE / IPoE Auth (RADIUS) $\vert$ IP Address Pool Mgmt $\vert$ User Policy}};

      % Bottom: Distributed User Planes (vBRAS-UP)
      \node[hw dev, hw orange, minimum width=2.25cm, minimum height=0.62cm] (olt) at (1.52, 1.08) {OLT / ONT\hwSub{QinQ VLAN}\hwSub{FTTH Users}};
      \node[hw dev, hw blue, minimum width=2.85cm, minimum height=0.62cm] (up1) at (5.15, 1.08) {vBRAS-UP 1 (NE8000)\hwSub{High-Speed Forwarding}\hwSub{QoS / NAT / Accounting}};
      \node[hw dev, hw green, minimum width=2.85cm, minimum height=0.62cm] (up2) at (9.05, 1.08) {vBRAS-UP 2 (NE8000)\hwSub{Pool-Based HA Backup}\hwSub{1:N Redundancy}};
      \node[hw dev, hw red, minimum width=1.85cm, minimum height=0.62cm] (cr) at (12.60, 1.08) {Core CR\hwSub{Internet /}\hwSub{IPTV}};

      \draw[hw biarr, wireOrange] (olt.east) -- (up1.west);
      \draw[hw biarr, ceeGreen!80!black] (up1.east) -- (up2.west);
      \draw[hw biarr, withdrawnred] (up2.east) -- (cr.west);
      \draw[hw dasharr, ceeViolet] (cp.south) -- node[hw lbl, left=3pt, text=ceeViolet] {NETCONF / CUSP / VXLAN} (up1.north);
      \draw[hw dasharr, ceeViolet] (cp.south) -- (up2.north);

      \hwNoteStrip[hw violet]{6.90, 0.28}{13.20cm}{\textbf{CUPS Win:} Centralizes IP address pools (lifts utilization from 40\% $\to$ 80\%+) and scales CP \& UP independently!}
    \end{tikzpicture}%
  }%
}

% ---- P05: Carrier-Scale Routing (ORR, Add-Path, BGP PIC & RPKI/FlowSpec) -----
\newcommand{\tikzCarRtgScale}{%
  \cachetikz{car-rtg-scale}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Carrier-Scale BGP \& IGP Architecture: ORR, Add-Path, BGP PIC Edge/Core \& Security}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (r1) at (2.25, 1.72)
        {\textbf{1. Scale \& Optimal}\hwSub{Hierarchical RRs + \textbf{ORR}}\hwSub{\textbf{Add-Path} (Multi-Path ECMP)}\hwSub{IS-IS Multi-Topology (MT)}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (r2) at (6.90, 1.72)
        {\textbf{2. Sub-Sec BGP PIC}\hwSub{Hierarchical FIB (Prefix$\to$NH)}\hwSub{\textbf{PIC Core:} IGP NH Fail}\hwSub{\textbf{PIC Edge:} Egress PE Fail}};
      \node[hw box, hw red, minimum width=3.95cm, minimum height=1.24cm] (r3) at (11.55, 1.72)
        {\textbf{3. Carrier Hardening}\hwSub{\textbf{RPKI ROA} (Anti-Hijack)}\hwSub{\textbf{BGP FlowSpec} (DDoS Drop)}\hwSub{\textbf{BMP} + GTSM + Keychain}};

      \draw[hw biarr, ceeBlue] (r1.east) -- (r2.west);
      \draw[hw biarr, ceeGreen!80!black] (r2.east) -- (r3.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{BGP PIC (Prefix-Independent Convergence):} Updates 1 shared Next-Hop pointer in FIB $\to$ converges 1M+ prefixes in \textbf{$<$50\,ms}!}
    \end{tikzpicture}%
  }%
}

% ---- P06: Inter-AS VPN (Option A/B/C), HoVPN & Carrier's Carrier (CSC) -------
\newcommand{\tikzCarInterAs}{%
  \cachetikz{car-interas-csc}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Carrier Multi-Domain VPNs: Inter-AS Option C, HoVPN (UPE--SPE) \& Carrier's Carrier (CSC)}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (c1) at (2.25, 1.72)
        {\textbf{Inter-AS Option C}\hwSub{ASBRs: \textbf{ZERO VPNv4!}}\hwSub{BGP-LU for PE /32}\hwSub{RR--RR Multi-Hop VPNv4}};
      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (c2) at (6.90, 1.72)
        {\textbf{HoVPN (UPE $\to$ SPE)}\hwSub{\textbf{UPE} (Access): Default Only}\hwSub{\textbf{SPE} (Core): Full VPNv4 RIB}\hwSub{Scales to 100k+ Cell Sites!}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (c3) at (11.55, 1.72)
        {\textbf{Carrier's Carrier (CSC)}\hwSub{Level-1 Backbone Carrier}\hwSub{Carries Level-2 ISP Traffic}\hwSub{L1 PEs hold \textbf{ZERO} L2 End Routes!}};

      \draw[hw biarr, ceeBlue] (c1.east) -- (c2.west);
      \draw[hw biarr, wireOrange] (c2.east) -- (c3.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{CSC Label Stack:} Uses \textbf{BGP-LU / LDP} between L2-CE and L1-PE so L1 backbone only learns L2-ISP PE Loopbacks (3-label stack)!}
    \end{tikzpicture}%
  }%
}

% ---- P07: Carrier EVPN & Seamless MPLS End-to-End Architecture ---------------
\newcommand{\tikzCarEvpnSeamless}{%
  \cachetikz{car-evpn-seamless}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Carrier Unified EVPN (VPWS / ELAN / L3VPN) Over Seamless MPLS / SRv6 End-to-End}

      \node[hw dev, hw orange, minimum width=2.25cm, minimum height=0.64cm] (an) at (1.50, 1.72) {Access (CSG)\hwSub{IGP Area 1}\hwSub{EVPN Edge}};
      \node[hw dev, hw blue, minimum width=2.55cm, minimum height=0.64cm] (ab1) at (4.95, 1.72) {Agg ABR (ASG)\hwSub{BGP-LU / SRv6}\hwSub{Stitches Domains}};
      \node[hw dev, hw blue, minimum width=2.55cm, minimum height=0.64cm] (ab2) at (8.85, 1.72) {Core ABR (MASG)\hwSub{IGP Core Area}\hwSub{No VPN State!}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.64cm] (pe) at (12.30, 1.72) {DCGW / PE\hwSub{EVPN L3VPN /}\hwSub{VPWS / ELAN}};

      \draw[hw biarr, wireOrange] (an.east) -- (ab1.west);
      \draw[hw biarr, ceeBlue] (ab1.east) -- (ab2.west);
      \draw[hw biarr, ceeGreen!80!black] (ab2.east) -- (pe.west);

      \draw[hw dasharr, ceeViolet, line width=0.90pt] (an.north) -- (1.50, 2.46) -- (12.30, 2.46) -- (pe.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (6.90, 2.46) {End-to-End MP-BGP EVPN Service Plane (VPWS / ELAN / L3VPN)};

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Seamless MPLS:} Splits giant 100k-node carrier into small IGP domains stitched by \textbf{BGP-LU} (or replaced natively by \textbf{SRv6})!}
    \end{tikzpicture}%
  }%
}
"""

SEC_CARRIER_ARCH = r"""% ==============================================================================
% sec_carrier_arch.tex — Pages 2-4 [CarArc, 5GBack, BNG]: Carrier Arch & BNG
% ==============================================================================

% ==============================================================================
% PAGE 2 [CarArc]: End-to-End Carrier IP Network Architecture
% ==============================================================================
\pageheader[02 Carrier Arch]{End-to-End Carrier IP Network Architecture \& FMC Convergence}{4-Tier Carrier Hierarchy (Access/Metro/Backbone/DC), Fixed-Mobile Convergence (FMC), Hardware Portfolio \& IPv6+ Evolution}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{End-to-End Carrier IP Network Panorama (MBB + FBB + B2B)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Carrier Network Tiers \& Huawei Hardware Mapping}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Carrier Tier} & \hdrtext{Huawei Hardware} & \hdrtext{Primary Responsibilities} \\
      \textbf{Cell-Site / Access} & ATN 900 / NetEngine 8000 M & Base station (gNodeB) & B2B private line access, 1588v2 clock, FlexE! \\ \tabhline
      \textbf{Metro / BNG} & NetEngine 8000 / 40E & Broadband subscriber termination (PPPoE/IPoE), mobile aggregation, Edge DC! \\ \tabhline
      \textbf{IP Backbone} & NetEngine 9000 / 5000E & Dual-plane ultra-high-capacity inter-city P/ASBR forwarding (400G/800G)! \\ \tabhline
      \textbf{Control \& AI} & \textbf{iMaster NCE-IP} & Unified SDN control, BGP-LS/PCE path optimization, iFIT \& ADN autonomy! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Key Carrier Transformation Drivers (5G + Cloud Era)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Carrier Driver} & \hdrtext{Architectural Shift} \\
      \textbf{FMC (1 Network)} & Converges Mobile Backhaul (5G), Fixed Broadband (FTTH), and B2B Leased Lines onto one SRv6 + EVPN fabric! \\ \tabhline
      \textbf{CO to Edge DC} & Traditional Central Offices (COs) evolve into Edge DCs hosting vBRAS-UP, MEC, and 5G UPF closer to users! \\ \tabhline
      \textbf{IPv6+ Evolution} & Simplifies legacy LDP/RSVP-TE/MPLS silos into SRv6 + FlexE Slicing + iFIT + AI! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [5GBack]: 5G Transport & Mobile Backhaul Architecture
% ==============================================================================
\pageheader[03 5G Transport]{5G Transport \& Mobile Backhaul Architecture (eMBB / uRLLC / mMTC)}{Fronthaul/Midhaul/Backhaul Split (AAU/DU/CU/5GC), L3-to-Edge Evolution, Xn East-West Traffic \& 5G Transport Slicing}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{5G Transport Architecture: Fronthaul, Midhaul \& Backhaul}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzFiveGBackhaul}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{5G Transport Demands vs Legacy 4G LTE Backhaul}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.85cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{4G LTE Backhaul} & \hdrtext{5G Transport (IPv6+ / SRv6)} \\
      \textbf{Bandwidth} & GE access / 10GE agg & \textbf{10GE/25GE access} $\to$ \textbf{100GE/400GE core}! \\ \tabhline
      \textbf{L3 Boundary} & L2 to CSG, L3 at ASG & \textbf{L3-to-Edge (CSG)} for flexible Xn East-West & MEC! \\ \tabhline
      \textbf{Latency / SLA} & Best-effort QoS & \textbf{uRLLC ($<$1--10ms)} via \textbf{FlexE Hard Slicing}! \\ \tabhline
      \textbf{Clock Sync} & $\pm 1.5\,\mu$s (TDD) & $\pm 1.5\,\mu$s basic; \textbf{$\pm 130$\,ns} for CoMP / CA! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{5G Interfaces \& Bearer VPN Mapping}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{5G Interface} & \hdrtext{Bearer Network Transport Role} \\
      \textbf{N3 (User Plane)} & gNodeB $\leftrightarrow$ UPF (Edge/Core DC): highest bandwidth; carried over EVPN L3VPN / SRv6! \\ \tabhline
      \textbf{N2 (Control Plane)} & gNodeB $\leftrightarrow$ AMF: low BW, ultra-high reliability ($<50$\,ms TI-LFA + VPN FRR)! \\ \tabhline
      \textbf{Xn (Inter-gNodeB)} & Horizontal East-West handover between adjacent 5G cells $\to$ requires \textbf{L3-to-Edge} optimal routing! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 4 [BNG]: Carrier BNG / BRAS & vBRAS CUPS Architecture
% ==============================================================================
\pageheader[04 BNG \& vBRAS]{Carrier Broadband Access: BNG / BRAS \& vBRAS CUPS Architecture}{PPPoE vs IPoE Subscriber Access, QinQ VLAN Identification, RADIUS/CoA Integration \& vBRAS Control/User Plane Separation}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{vBRAS CUPS (Control Plane / User Plane Separation) Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzBngCups}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{PPPoE vs IPoE Broadband Subscriber Access Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{PPPoE (Legacy Broadband)} & \hdrtext{IPoE (Modern FTTH / IPTV)} \\
      \textbf{Encapsulation} & PPP over Ethernet (+8B overhead, MTU 1492) & Native Ethernet/IP (zero PPP overhead, MTU 1500!) \\ \tabhline
      \textbf{Auth Trigger} & PADI/PADO/PADR/PADS + CHAP/PAP & \textbf{DHCP Option 82} (Port/VLAN ID) or Web Portal! \\ \tabhline
      \textbf{Multicast / IPTV} & Poor (point-to-point session) & \textbf{Native IGMP / Multicast} (ideal for 4K IPTV!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{vBRAS CUPS Three Standardized Interfaces}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CUPS Interface} & \hdrtext{Protocol \& Exact Function} \\
      \textbf{Mgmt Interface} & \textbf{NETCONF / YANG}: vBRAS-CP pushes static configuration & resource templates to vBRAS-UP. \\ \tabhline
      \textbf{Control Interface} & \textbf{CUSP} (Control/User Plane Separation Protocol): pushes dynamic user session tables, QoS \& routes! \\ \tabhline
      \textbf{Service Interface} & \textbf{VXLAN}: punts subscriber auth packets (PPPoE/DHCP) from UP to CP for centralized processing! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_CARRIER_VPN = r"""% ==============================================================================
% sec_carrier_vpn.tex — Pages 5-7 [RtgSc, IntAS, EVPN]: Carrier Routing & VPNs
% ==============================================================================

% ==============================================================================
% PAGE 5 [RtgSc]: Carrier-Scale Routing — ORR, Add-Path, BGP PIC & Security
% ==============================================================================
\pageheader[05 Carrier Rtg]{Carrier-Scale Routing: ORR, Add-Path, BGP PIC, RPKI \& FlowSpec}{Optimal Route Reflection (ORR), Add-Path ECMP, Prefix-Independent Convergence (PIC Core/Edge), RPKI ROA \& BGP FlowSpec}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Carrier-Scale BGP Architecture: ORR, Add-Path, PIC \& Hardening}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarRtgScale}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{BGP PIC Core vs BGP PIC Edge (Sub-50\,ms Million-Route Failover)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{3.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{PIC Mode} & \hdrtext{Failure Protected} & \hdrtext{Hierarchical FIB Mechanism} \\
      \textbf{BGP PIC Core} & Core link / P-router failure & Decouples BGP prefixes from IGP Next-Hop; IGP FRR updates 1 shared NH pointer for all 1M prefixes! \\ \tabhline
      \textbf{BGP PIC Edge} & Egress PE or PE--CE link failure & Pre-installs backup PE path (via Add-Path / unique RD) in FIB for instant $<50$\,ms switchover! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Carrier BGP Security: RPKI ROA \& BGP FlowSpec}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Security Tech} & \hdrtext{Carrier Protection Function} \\
      \textbf{RPKI (RFC 6811)} & Validates BGP Origin AS against cryptographic \textbf{ROA} records (\cmd{Valid} / \cmd{Not-Found} / \cmd{Invalid} $\to$ drop!) to stop prefix hijacks! \\ \tabhline
      \textbf{BGP FlowSpec} & Uses MP-BGP (RFC 5575) to push L3/L4 DDoS filter rules (drop / rate-limit / redirect to scrubbing center) across all ASBRs in seconds! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [IntAS]: Inter-AS VPN (Option A/B/C), HoVPN & Carrier's Carrier (CSC)
% ==============================================================================
\pageheader[06 Inter-AS VPN]{Carrier Multi-Domain VPNs: Inter-AS Option A/B/C, HoVPN \& CSC}{Inter-AS Scaling Trade-Offs, HoVPN (UPE--SPE) Access Scaling, Carrier's Carrier (Level-1 / Level-2) \& Label Stacks}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Inter-AS Option C, HoVPN (UPE--SPE) \& Carrier's Carrier (CSC)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarInterAs}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Multi-Domain Carrier VPN Comparison Matrix}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.55cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Architecture} & \hdrtext{Edge / ASBR State} & \hdrtext{Label Stack} & \hdrtext{Primary Carrier Use Case} \\
      \textbf{Inter-AS Opt A/B} & VRF (A) / VPNv4 (B) & 2 Labels & Small/mid peering with strict border policy \\ \tabhline
      \textbf{Inter-AS Opt C} & \textbf{ZERO VPNv4} on ASBR & 3 (C1) / 2 (C2) & Ultra-large multi-AS carrier backbones \\ \tabhline
      \textbf{HoVPN} & UPE = default; SPE = full & 2 Labels & 100k+ low-end cell-site / metro UPEs \\ \tabhline
      \textbf{CSC (L1/L2)} & L1 holds L2 PEs only & \textbf{3 Labels} & Wholesale L1 carrier transporting L2 ISP \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Carrier's Carrier (CSC) Control Plane Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CSC Layer} & \hdrtext{Exact Routing \& Label Exchange} \\
      \textbf{L2-CE $\leftrightarrow$ L1-PE} & Exchanges L2-ISP internal PE Loopbacks via \textbf{BGP-LU} (or IGP + LDP) — NEVER customer end routes! \\ \tabhline
      \textbf{L2-PE $\leftrightarrow$ L2-PE} & Runs direct multi-hop MP-BGP VPNv4 transparently across L1 backbone! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [EVPN]: Carrier EVPN & Seamless MPLS End-to-End
% ==============================================================================
\pageheader[07 Carrier EVPN]{Carrier Unified EVPN (VPWS / ELAN / L3VPN) \& Seamless MPLS}{Unified EVPN Control Plane Replacing LDP-PW/VPLS/VPNv4, Multi-Homing ESI (All-Active/DF) \& Seamless MPLS BGP-LU Stitching}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Unified Carrier EVPN Over End-to-End Seamless MPLS / SRv6}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarEvpnSeamless}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Carrier EVPN Service Suite (RFC 7432 / 8214 / 9136)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{EVPN Service} & \hdrtext{Replaces Legacy} & \hdrtext{Key Carrier Advantage} \\
      \textbf{EVPN VPWS} & LDP / BGP PWE3 & Uses Type 1 only; native \textbf{All-Active} dual-homing! \\ \tabhline
      \textbf{EVPN ELAN} & VPLS & Control-plane MAC learning (Type 2) + DF Election (Type 4)! \\ \tabhline
      \textbf{EVPN L3VPN} & BGP/MPLS VPNv4 & Type 5 IP Prefix routes; unifies L2 & L3 in ONE family! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Seamless MPLS vs SRv6 End-to-End Evolution}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Architecture} & \hdrtext{How It Scales to 100,000+ Carrier Nodes} \\
      \textbf{Seamless MPLS} & Isolates Access, Agg \& Core into separate small IGP areas; ABRs stitch end-to-end LSPs using \textbf{BGP-LU} (\cmd{next-hop-local})! \\ \tabhline
      \textbf{SRv6 Replacement} & Eliminates BGP-LU stitching completely — summarizes \cmd{Locator} prefixes natively across domains via IPv6 LPM! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 08-20) so 20-page build passes -----
MACROS_CAR_P2 = "% macros_car_p2.tex — Populated in Phase 2 (Pages 08-13)\n"
MACROS_CAR_P3 = "% macros_car_p3.tex — Populated in Phase 3 (Pages 14-20)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_SR_HA = "\n\\clearpage\n\n".join([
    make_stub_page(8, "SR-MPLS Exp", "Carrier SR-MPLS: SR Policy, BSID \\& Flex-Algo (FAD)", "Phase 2 Pending"),
    make_stub_page(9, "SRv6 \\& G-SRv6", "Carrier SRv6 Network Programming \\& G-SRv6 32-Bit Compression", "Phase 2 Pending"),
    make_stub_page(10, "Carrier HA", "Carrier High Availability: TI-LFA (100\\%), S-BFD, GR \\& NSR", "Phase 2 Pending"),
])

SEC_SLICE_CLOCK = "\n\\clearpage\n\n".join([
    make_stub_page(11, "FlexE Slicing", "Carrier Network Slicing: FlexE 2.0/2.1 TDM 5G Slots \\& Slice-ID", "Phase 2 Pending"),
    make_stub_page(12, "Clock Sync", "Carrier Clock Synchronization: SyncE \\& IEEE 1588v2 PTP ($<$1.5us)", "Phase 2 Pending"),
    make_stub_page(13, "Carrier MCast", "Carrier Multicast: NG-MVPN, BIER / BIERv6 \\& 4K IPTV Transport", "Phase 2 Pending"),
])

SEC_ADN_NCE = "\n\\clearpage\n\n".join([
    make_stub_page(14, "ADN \\& LEAN", "Autonomous Driving Network (ADN L0--L5), LEAN \\& Full-Stack AI", "Phase 3 Pending"),
    make_stub_page(15, "NCE-IP Ctrl", "iMaster NCE-IP Carrier Controller: BGP-LS, PCEP \\& Global Opt", "Phase 3 Pending"),
    make_stub_page(16, "iFIT \\& Telem", "iFIT (RFC 8321) In-Band Flow Telemetry ($10^{-6}$) \\& gRPC Push", "Phase 3 Pending"),
])

SEC_OPS_EXAM = "\n\\clearpage\n\n".join([
    make_stub_page(17, "Carrier Auto", "Carrier Network Automation: NETCONF/YANG, OpenConfig \\& Huawei AOC", "Phase 3 Pending"),
    make_stub_page(18, "Sec \\& O\\&M", "Carrier Security (FlowSpec / Anti-DDoS / RPKI) \\& Fault Trees", "Phase 3 Pending"),
    make_stub_page(19, "Carrier Design", "End-to-End 5G / FBB / Cloud-Era Carrier IP Design Blueprint", "Phase 3 Pending"),
    make_stub_page(20, "HCIE Traps", "Top 10 High-Frequency HCIE-Datacom-Carrier Exam Traps", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_car_p1.tex": MACROS_CAR_P1,
    "macros_car_p2.tex": MACROS_CAR_P2,
    "macros_car_p3.tex": MACROS_CAR_P3,
    "sec_carrier_arch.tex": SEC_CARRIER_ARCH,
    "sec_carrier_vpn.tex": SEC_CARRIER_VPN,
    "sec_sr_ha.tex": SEC_SR_HA,
    "sec_slice_clock.tex": SEC_SLICE_CLOCK,
    "sec_adn_nce.tex": SEC_ADN_NCE,
    "sec_ops_exam.tex": SEC_OPS_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-07)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
