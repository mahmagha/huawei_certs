#!/usr/bin/env python3
r"""
gen_wan_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-07)
Huawei HCIP-Datacom-WAN Planning and Deployment V1.0 (H12-871)
20 Pages (10 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-wan
    cd ~/Projects/huawei/binders/hcip-wan
    python3 gen_wan_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-WAN V1.0 (H12-871) Field \& Exam Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-WAN Planning and Deployment V1.0 (H12-871)}
\newcommand{\hwBinderRev}{HCIP-Datacom-WAN V1.0 (H12-871) Field \& Exam Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/WANArch,3/CldWAN,4/WANVPN,5/TNLM,6/MPLSTE1,7/MPLSTE2,8/SRM1,9/SRM2,10/SRMPol,%
  11/SRv6A,12/SRv6BE,13/SRv6Pol,14/QoS,15/Slice,16/NCEIP,17/OptCtrl,18/iFIT,19/WANOps,20/FinDes%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom-WAN V1.0 (H12-871)
EXPECTED_PAGES := 20
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom-WAN V1.0 (H12-871) Field & Exam Binder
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

\input{macros_wan_te}
\input{macros_sr_srv6}
\input{macros_qos_nce}

\begin{document}

\input{sec_index}       % Pg 01 [Idx] Clickable 20-sheet directory, H12-871 labs & defaults
\clearpage
\input{sec_wan_arch}    % Pg 02-03 [WANArch, CldWAN] Bearer WAN Arch & CloudWAN 3.0
\clearpage
\input{sec_wan_vpn}     % Pg 04-05 [WANVPN, TNLM] WAN L2/L3/EVPN & Tunnel Management
\clearpage
\input{sec_mpls_te}     % Pg 06-07 [MPLSTE1-2] MPLS TE Core, RSVP-TE, CSPF & Protection
\clearpage
\input{sec_sr_mpls}     % Pg 08-10 [SRM1-2, SRMPol] SR-MPLS BE, TE & Policy (Lab 1.1-1.3)
\clearpage
\input{sec_srv6}        % Pg 11-13 [SRv6A, SRv6BE, SRv6Pol] SRv6 Core, BE & Policy (Lab 2.1-2.2)
\clearpage
\input{sec_qos_slice}   % Pg 14-15 [QoS, Slice] DiffServ QoS & FlexE / Channelized Slicing
\clearpage
\input{sec_nce_ifit}    % Pg 16-18 [NCEIP, OptCtrl, iFIT] iMaster NCE-IP (Lab 3), Opt & iFIT
\clearpage
\input{sec_ops_design}  % Pg 19-20 [WANOps, FinDes] CloudWAN O&M, Tshoot & Financial Design

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 20-Sheet Directory & H12-871 Defaults
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-WAN V1.0 (H12-871) Field \& Exam Reference Binder}{Clickable 20-Sheet Directory, CloudWAN 3.0 \& SR/SRv6 Lab Stack (NE8000 M6), Key Defaults \& Monorepo Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 20-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.8}{8.5}{1.44}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.35cm} L K{1.36cm} M{2.20cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core H12-871 Topics, Protocols \& NE8000 VRP CLI} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 20-sheet directory, H12-871 lab stack, WAN defaults, Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Bearer WAN Arch} & 3 carrier links, Access/Agg/Core, Two-City 3-Center, MPLS$\to$SRv6 & \dombadge{ceeBlue}{ARCH} & \cmd{sec\_wan\_arch} \\ \dirhline
      \dirlink{3}{CloudWAN 3.0} & 4 pillars (SRv6, FlexE, Cloud-Map, iFIT), iMaster NCE-IP, NE8000 & \dombadge{ceeBlue}{CLDWAN} & \cmd{sec\_wan\_arch} \\ \grprule
      \dirlink{4}{WAN VPN Suite} & VPWS/VPLS (AC/VC/Tunnel), BGP/MPLS L3VPN, Unified EVPN L2/L3 & \dombadge{ceeViolet}{VPN} & \cmd{sec\_wan\_vpn} \\ \dirhline
      \dirlink{5}{Tunnel Mgmt} & TNLM \cmd{tunnel-policy}, \cmd{select-seq}, \cmd{binding}, SR Color diversion & \dombadge{ceeViolet}{TNLM} & \cmd{sec\_wan\_vpn} \\ \grprule
      \dirlink{6}{MPLS TE Core} & TEDB, IGP TE (Opaque/TLV 22), CSPF, RSVP-TE Path/Resv, Affinity & \dombadge{wireBrown}{MPLS TE} & \cmd{sec\_mpls\_te} \\ \dirhline
      \dirlink{7}{MPLS TE Prot} & Priority/Preemption, Auto-Bandwidth, Hot-Standby, TE FRR, CLI & \dombadge{wireBrown}{MPLS TE} & \cmd{sec\_mpls\_te} \\ \grprule
      \dirlink{8}{SR-MPLS Core} & Source routing, SRGB/SRLB, Prefix/Adj SID, L3VPNv4/SR-BE (Lab 1.1) & \dombadge{ceeGreen}{SR-MPLS} & \cmd{sec\_sr\_mpls} \\ \dirhline
      \dirlink{9}{SR-MPLS TE} & Explicit SID stacks, EVPN L3VPNv4 over SR-MPLS TE (Lab 1.2) & \dombadge{ceeGreen}{SR-MPLS} & \cmd{sec\_sr\_mpls} \\ \dirhline
      \dirlink{10}{SR-MPLS Policy} & \cmd{<Headend,Color,Endpoint>}, Candidate Paths, DSCP-Color (Lab 1.3) & \dombadge{ceeGreen}{SR-MPLS} & \cmd{sec\_sr\_mpls} \\ \grprule
      \dirlink{11}{SRv6 Header/SID} & SRH (Type 4, SL), 128b Locator:Func:Args, End/End.X/DT4/PSP & \dombadge{fiberAqua}{SRv6} & \cmd{sec\_srv6} \\ \dirhline
      \dirlink{12}{SRv6 BE VPN} & 1-SID L3VPNv4 over SRv6 BE, Locator adv, \cmd{End.DT4} (Lab 2.1) & \dombadge{fiberAqua}{SRv6} & \cmd{sec\_srv6} \\ \dirhline
      \dirlink{13}{SRv6 TE Policy} & Color ext-comm, Manual End/DT4 SIDs, SRH stack \& \cmd{p1} (Lab 2.2) & \dombadge{fiberAqua}{SRv6} & \cmd{sec\_srv6} \\ \grprule
      \dirlink{14}{WAN DiffServ} & PFE/TM pipeline, BA/MF, DSCP/EXP/802.1p map, CAR/Shaping/WRED & \dombadge{wireOrange}{QoS} & \cmd{sec\_qos\_slice} \\ \dirhline
      \dirlink{15}{WAN Slicing} & Hard vs Soft isolation: FlexE TDM vs Channelized Sub-IF vs HQoS & \dombadge{wireOrange}{SLICE} & \cmd{sec\_qos\_slice} \\ \grprule
      \dirlink{16}{NCE-IP Delivery} & BGP-LS + BGP SR Policy + NETCONF, Lab 3.1 (SR-MPLS) \& 3.2 (SRv6) & \dombadge{withdrawnred}{NCE-IP} & \cmd{sec\_nce\_ifit} \\ \dirhline
      \dirlink{17}{Traffic Opt} & TWAMP delay, Telemetry, Global path constraints, PCEP/Cloud-Map & \dombadge{withdrawnred}{OPT} & \cmd{sec\_nce\_ifit} \\ \dirhline
      \dirlink{18}{iFIT \& Telemetry} & RFC 8321 in-band coloring ($10^{-6}$ loss), Hop-by-hop SLA, gRPC & \dombadge{withdrawnred}{iFIT} & \cmd{sec\_nce\_ifit} \\ \grprule
      \dirlink{19}{CloudWAN O\&M} & SR-MPLS/SRv6/BGP-LS fault trees, \cmd{capture-packet} \& LSP Ping & \dombadge{headerbg}{O\&M} & \cmd{sec\_ops\_design} \\ \dirhline
      \dirlink{20}{Financial Design} & Two-City 3-Center dual-plane design practice \& H12-871 exam traps & \dombadge{headerbg}{DESIGN} & \cmd{sec\_ops\_design} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{H12-871 V1.0 Lab Architecture \& Device Stack}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} K{1.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Lab Module} & \hdrtext{Mode} & \hdrtext{Core Experimental Tasks} \\
      \textbf{Lab 1.1 SR-MPLS BE} & CLI & IS-IS SRGB (16000--17000) + L3VPNv4 \\ \tabhline
      \textbf{Lab 1.2 SR-MPLS TE} & CLI & Explicit Prefix/Adj SIDs + EVPN L3VPNv4 \\ \tabhline
      \textbf{Lab 1.3 SR Policy} & CLI & Candidate Paths + DSCP-to-Color Group \\ \tabhline
      \textbf{Lab 2.1 SRv6 BE} & CLI & Locator \cmd{/96}, auto \cmd{End.DT4}, 1-SID VPN \\ \tabhline
      \textbf{Lab 2.2 SRv6 Policy} & CLI & Static \cmd{End}/\cmd{End.DT4}, Color \cmd{0:100}, SRH \\ \tabhline
      \textbf{Lab 3.1/3.2 NCE-IP} & NCE+CLI & BGP-LS + BGP SR Policy controller push \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Lab Platform: \normalfont \textbf{NetEngine 8000 M6 (V800R012C10+)} — uses two-stage commit unless \cmd{system-view immediately} is entered; disable \cmd{undo dcn} on lab ports.}

  \vspace{6pt}
  \sectitle[wireOrange]{Bearer WAN High-Frequency Numbers \& Standards}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / Metric} & \hdrtext{Exact Value / Standard} \\
      \textbf{SR Policy 3-Tuple} & \textbf{\cmd{<Headend, Color, Endpoint>}} (RFC 9256) \\ \tabhline
      \textbf{SRv6 SRH Header} & IPv6 Next Header = \textbf{43}, Routing Type = \textbf{4} (RFC 8754) \\ \tabhline
      \textbf{iFIT Precision} & RFC 8321 in-band flow coloring; packet loss precision \textbf{$10^{-6}$} \\ \tabhline
      \textbf{Production SLAs} & Power relay: $<5$--$10$\,ms delay, $<3\,\mu$s clock; Train: 50\,ms failover \\ \tabhline
      \textbf{FlexE Hard Slicing} & TDM calendar slots (64B/66B blocks): \textbf{100\% hard BW isolation} \\ \tabhline
      \textbf{DSCP / EXP Map} & CS7/6 (56--63/48--55), EF (40--47, EXP 5), AF4--1, BE (0--7) \\ \tabbottomrule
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

MACROS_WAN_TE = r"""% ==============================================================================
% macros_wan_te.tex — Shared hw_tikz Diagrams for Pages 02-07 (WAN, VPN, TE)
% ==============================================================================

% ---- P02: Bearer WAN 3-Layer & Two-City Three-Center Architecture ------------
\newcommand{\tikzWanArch}{%
  \cachetikz{wan-arch-topo}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Two-City Three-Center Bearer WAN Topology
      \hwPane{0.00, 0.00}{7.15, 3.05}{ceeBlue}{Enterprise Bearer WAN: Two-City Three-Center Architecture}

      \node[hw dev, hw blue, minimum width=1.45cm, minimum height=0.54cm] (dcp1) at (1.35, 2.28) {DC-P (City A)\hwSub{WDM / Fiber}};
      \node[hw dev, hw blue, minimum width=1.45cm, minimum height=0.54cm] (dcp2) at (5.80, 2.28) {DC-P (City B)\hwSub{Remote DR DC}};
      \node[hw dev, hw violet, minimum width=1.22cm, minimum height=0.52cm] (rr) at (3.58, 2.28) {RR\hwSub{VPN / SR}};
      \node[hw dev, hw green, minimum width=1.50cm, minimum height=0.54cm] (wp1) at (2.15, 1.24) {WAN-P (Plane A)\hwSub{Dual-Plane Core}};
      \node[hw dev, hw green, minimum width=1.50cm, minimum height=0.54cm] (wp2) at (5.00, 1.24) {WAN-P (Plane B)\hwSub{Agg Branches}};
      \node[hw box, hw orange, minimum width=2.40cm, minimum height=0.40cm] (br1) at (1.55, 0.36) {\textbf{BR-PE / BR-CE} (Branches)};
      \node[hw box, hw aqua, minimum width=2.40cm, minimum height=0.40cm] (dc1) at (5.60, 0.36) {\textbf{DC-PE / DC-CE} (3 DCs)};

      \draw[hw link, ceeBlue, line width=0.85pt] (dcp1.east) -- (rr.west);
      \draw[hw link, ceeBlue, line width=0.85pt] (rr.east) -- (dcp2.west);
      \draw[hw link, ceeGreen!80!black] (dcp1.south) -- (wp1.north);
      \draw[hw link, ceeGreen!80!black] (dcp2.south) -- (wp2.north);
      \draw[hw link, ceeGreen!80!black] (wp1.east) -- (wp2.west);
      \draw[hw link, wireOrange] (wp1.south) -- (br1.north);
      \draw[hw link, fiberAqua!85!black] (wp2.south) -- (dc1.north);

      % Right Pane: Control & Forwarding Plane Evolution (MPLS -> SR-MPLS -> SRv6)
      \hwPane{7.45, 0.00}{13.80, 3.05}{ceeViolet}{WAN Technology Evolution: MPLS $\to$ SR-MPLS $\to$ SRv6}

      \node[hw box, hw muted, minimum width=1.78cm, minimum height=1.50cm] (e1) at (8.52, 1.66)
        {\textbf{MPLS}\hwSub{BGP VPN}\hwSub{LDP + RSVP-TE}\hwSub{BGP-LU + IGP}\hwSub{\textbf{MPLS Labels}}};
      \node[hw box, hw blue, minimum width=1.82cm, minimum height=1.50cm] (e2) at (10.62, 1.66)
        {\textbf{SR-MPLS}\hwSub{BGP VPN/EVPN}\hwSub{IGP + SR Ext}\hwSub{(No LDP/RSVP!)}\hwSub{\textbf{MPLS Labels}}};
      \node[hw box, hw green, minimum width=1.82cm, minimum height=1.50cm] (e3) at (12.72, 1.66)
        {\textbf{SRv6}\hwSub{BGP VPN/EVPN}\hwSub{IGP + SRv6 Ext}\hwSub{(Native IPv6!)}\hwSub{\textbf{IPv6 + SRH}}};

      \draw[hw arr, ceeBlue] (e1.east) -- (e2.west);
      \draw[hw arr, ceeGreen!80!black] (e2.east) -- (e3.west);

      \hwNoteStrip[hw violet]{10.62, 0.36}{5.85cm}{\textbf{Trend:} Continuous control-plane simplification into \textbf{IPv6+}.}
    \end{tikzpicture}%
  }%
}

% ---- P03: Huawei CloudWAN 3.0 Architecture & 4 Core Pillars ------------------
\newcommand{\tikzCloudWan}{%
  \cachetikz{wan-cloudwan-arch}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Huawei CloudWAN 3.0: iMaster NCE-IP (Manage + Control + Analyze) \& 4 Solution Pillars}

      % Top: iMaster NCE-IP 3-in-1 Engine
      \node[hw box, hw blue, minimum width=3.95cm, minimum height=0.66cm] (m1) at (2.25, 2.24)
        {\textbf{Management (ex-U2000)}\hwSub{NE Topology, Alarm, Config \& VPN}};
      \node[hw box, hw violet, minimum width=4.15cm, minimum height=0.66cm] (m2) at (6.90, 2.24)
        {\textbf{Control (SDN Controller)}\hwSub{Global Path Comp (Cost/Delay/BW) + SR}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=0.66cm] (m3) at (11.55, 2.24)
        {\textbf{Analysis (ex-uTraffic)}\hwSub{iFIT SLA, Traffic Visual \& AI Prediction}};

      \draw[hw biarr, ceeBlue] (m1.east) -- (m2.west);
      \draw[hw biarr, ceeViolet] (m2.east) -- (m3.west);

      % Bottom: 4 CloudWAN 3.0 Pillars
      \node[hw box, hw aqua, minimum width=3.05cm, minimum height=0.80cm] (p1) at (1.82, 1.10)
        {\textbf{1. One-Hop Cloud}\hwSub{E2E SRv6 Provisioning}\hwSub{Minutes vs Weeks}};
      \node[hw box, hw orange, minimum width=3.05cm, minimum height=0.80cm] (p2) at (5.20, 1.10)
        {\textbf{2. One-Fiber Multi}\hwSub{FlexE Hard Slicing}\hwSub{Deterministic SLA}};
      \node[hw box, hw violet, minimum width=3.05cm, minimum height=0.80cm] (p3) at (8.60, 1.10)
        {\textbf{3. One-Click Sched}\hwSub{Cloud-Map Algorithm}\hwSub{Cloud + Net Synergy}};
      \node[hw box, hw red, minimum width=3.05cm, minimum height=0.80cm] (p4) at (11.98, 1.10)
        {\textbf{4. One-Net Visual}\hwSub{iFIT ($10^{-6}$) + Telemetry}\hwSub{Hop-by-Hop Demarc.}};

      \draw[hw dasharr, headerbg] (m2.south) -- (p1.north);
      \draw[hw dasharr, headerbg] (m2.south) -- (p2.north);
      \draw[hw dasharr, headerbg] (m2.south) -- (p3.north);
      \draw[hw dasharr, headerbg] (m3.south) -- (p4.north);

      \hwNoteStrip[hw blue]{6.90, 0.28}{13.20cm}{\textbf{Router Portfolio:} NetEngine 8000 (M1A/M6/M8/F1A) + NetEngine 40E (X8A/X16A) + NetEngine 9000 Backbone.}
    \end{tikzpicture}%
  }%
}

% ---- P04: WAN VPN Unification (Traditional L2/L3VPN vs Unified EVPN) ---------
\newcommand{\tikzWanVpn}{%
  \cachetikz{wan-vpn-unify}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Traditional L2VPN (AC + VC + Tunnel)
      \hwPane{0.00, 0.00}{6.65, 3.05}{wireBrown}{Traditional MPLS L2VPN Architecture (VPWS / VPLS)}

      \node[hw dev, hw orange, minimum width=1.18cm, minimum height=0.56cm] (cea) at (0.85, 1.65) {CE-A\hwSub{Site 1}};
      \node[hw dev, hw blue, minimum width=1.30cm, minimum height=0.58cm] (pea) at (2.42, 1.65) {PE-A\hwSub{LDP/BGP}};
      \node[hw dev, hw blue, minimum width=1.30cm, minimum height=0.58cm] (peb) at (4.25, 1.65) {PE-B\hwSub{LDP/BGP}};
      \node[hw dev, hw orange, minimum width=1.18cm, minimum height=0.56cm] (ceb) at (5.82, 1.65) {CE-B\hwSub{Site 2}};

      \draw[hw link, wireOrange] (cea.east) -- node[hw lbl, above=1pt, text=wireOrange] {AC} (pea.west);
      \draw[hw link, wireOrange] (peb.east) -- node[hw lbl, above=1pt, text=wireOrange] {AC} (ceb.west);
      \draw[hw biarr, ceeBlue, line width=0.90pt] ([yshift=0.14cm]pea.east) -- node[hw lbl, above=1pt, text=ceeBlue] {VC / PW} ([yshift=0.14cm]peb.west);
      \draw[hw biarr, ceeGreen!80!black, dashed, line width=0.80pt] ([yshift=-0.14cm]pea.east) -- node[hw lbl, below=1pt, text=ceeGreen!80!black] {MPLS Tunnel} ([yshift=-0.14cm]peb.west);

      \hwNoteStrip[hw yellow]{3.32, 0.44}{6.15cm}{\textbf{VPWS} = P2P L2 wire $\vert$ \textbf{VPLS} = P2MP emulated LAN (data-plane MAC learn).}

      % Right Pane: Unified EVPN Control Plane Over All WAN Tunnels
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{Unified WAN EVPN Control Plane (\cmd{l2vpn-family evpn})}

      \node[hw box, hw violet, minimum width=6.25cm, minimum height=0.52cm] (ev) at (10.38, 2.28)
        {\textbf{Single Control Plane: MP-BGP EVPN}\hwSub{EVPN VPWS (RFC 8214) $\vert$ EVPN VPLS (RFC 7432) $\vert$ EVPN L3VPNv4/v6}};
      \node[hw box, hw blue, minimum width=1.42cm, minimum height=0.66cm] (t1) at (7.92, 1.18) {\textbf{MPLS}\hwSub{LDP}};
      \node[hw box, hw aqua, minimum width=1.42cm, minimum height=0.66cm] (t2) at (9.56, 1.18) {\textbf{MPLS}\hwSub{RSVP-TE}};
      \node[hw box, hw green, minimum width=1.42cm, minimum height=0.66cm] (t3) at (11.20, 1.18) {\textbf{SR-MPLS}\hwSub{BE / Policy}};
      \node[hw box, hw orange, minimum width=1.42cm, minimum height=0.66cm] (t4) at (12.84, 1.18) {\textbf{SRv6}\hwSub{BE / Policy}};

      \draw[hw arr, ceeViolet] (ev.south) -- (t1.north);
      \draw[hw arr, ceeViolet] (ev.south) -- (t2.north);
      \draw[hw arr, ceeViolet] (ev.south) -- (t3.north);
      \draw[hw arr, ceeViolet] (ev.south) -- (t4.north);

      \hwNoteStrip[hw violet]{10.38, 0.34}{6.35cm}{\textbf{Benefit:} Replaces separate LDP-PW, BGP-AD, and VPNv4/v6 with ONE family!}
    \end{tikzpicture}%
  }%
}

% ---- P05: TNLM Tunnel Policy vs SR Policy Color-Based Traffic Diversion ------
\newcommand{\tikzWanTnlm}{%
  \cachetikz{wan-tnlm-color}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Traditional TNLM Tunnel Policy
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeBlue}{Huawei TNLM Tunnel Policy (MPLS Era Decoupling)}

      \node[hw box, hw blue, minimum width=1.45cm, minimum height=0.58cm] (v1) at (1.02, 2.02) {\textbf{VPN 1}\hwSub{Voice/Crit}};
      \node[hw box, hw muted, minimum width=1.45cm, minimum height=0.58cm] (v2) at (1.02, 1.14) {\textbf{VPN 2}\hwSub{Bulk Data}};
      \node[hw box, hw violet, minimum width=1.82cm, minimum height=1.35cm] (tp) at (3.32, 1.58)
        {\textbf{TNLM Policy}\hwSub{\cmd{select-seq}}\hwSub{CR-LSP $\to$ LSP}\hwSub{ECMP = N}};
      \node[hw box, hw green, minimum width=1.48cm, minimum height=0.54cm] (tn1) at (5.60, 2.02) {\textbf{CR-LSP}\hwSub{MPLS TE}};
      \node[hw box, hw orange, minimum width=1.48cm, minimum height=0.54cm] (tn2) at (5.60, 1.14) {\textbf{LSP}\hwSub{MPLS LDP}};

      \draw[hw arr, ceeBlue] (v1.east) -- (tp.west |- v1.east);
      \draw[hw arr, shellline] (v2.east) -- (tp.west |- v2.east);
      \draw[hw arr, ceeGreen!80!black] (tp.east |- tn1.west) -- (tn1.west);
      \draw[hw arr, wireOrange] (tp.east |- tn2.west) -- (tn2.west);

      \hwNoteStrip[hw blue]{3.32, 0.34}{6.15cm}{Default VPN recurses to \textbf{1 LDP LSP} unless \cmd{tnl-policy} is bound.}

      % Right Pane: SR Policy Color-Based Steering
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeGreen!85!black}{SR Policy Color-Based Traffic Steering (Integrated Intent)}

      \node[hw dev, hw blue, minimum width=1.82cm, minimum height=0.68cm] (h1) at (8.18, 1.65)
        {PE1 (Headend)\hwSub{VPN Route carries}\hwSub{Color Ext-Comm}};
      \node[hw dev, hw green, minimum width=1.62cm, minimum height=0.68cm] (h2) at (12.68, 1.65)
        {PE4 (Endpoint)\hwSub{Sets Color via}\hwSub{\cmd{route-policy}}};

      \draw[hw arr, ceeBlue, line width=1.0pt] ([yshift=0.22cm]h1.east) --
        node[hw lbl, above=1pt, text=ceeBlue] {\cmd{<PE1, Color 100 (Low Delay), PE4>}} ([yshift=0.22cm]h2.west);
      \draw[hw arr, ceeGreen!80!black, line width=1.0pt] ([yshift=-0.22cm]h1.east) --
        node[hw lbl, below=1pt, text=ceeGreen!80!black] {\cmd{<PE1, Color 200 (High BW), PE4>}} ([yshift=-0.22cm]h2.west);

      \hwNoteStrip[hw green]{10.38, 0.34}{6.35cm}{\textbf{3 Diversion Modes:} Color (default), Binding SID (BSID), or DSCP Group!}
    \end{tikzpicture}%
  }%
}

% ---- P06: MPLS TE 4-Component Pipeline (IGP TE -> TEDB -> CSPF -> RSVP-TE) ---
\newcommand{\tikzMplsTeCore}{%
  \cachetikz{wan-mplste-core}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{MPLS Traffic Engineering (MPLS TE) 4-Stage CR-LSP Establishment Architecture}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.22cm] (c1) at (1.72, 1.74)
        {\textbf{1. Info Release}\hwSub{OSPF Opaque LSA (T10)}\hwSub{IS-IS TLV 22 / 135}\hwSub{BW, Affinity, TE Metric}};
      \node[hw step, hw aqua, minimum width=2.85cm, minimum height=1.22cm] (c2) at (5.16, 1.74)
        {\textbf{2. TEDB + CSPF}\hwSub{Prunes links failing}\hwSub{BW / Affinity / Hop}\hwSub{Computes Explicit Path}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.22cm] (c3) at (8.60, 1.74)
        {\textbf{3. RSVP-TE Signalling}\hwSub{\cmd{Path} (Ing$\to$Egr: ERO)}\hwSub{\cmd{Resv} (Egr$\to$Ing: Label)}\hwSub{Soft-State Refresh}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.22cm] (c4) at (12.04, 1.74)
        {\textbf{4. Traffic Steering}\hwSub{Static / Auto-Route}\hwSub{\cmd{Tunnel} IF + \cmd{tnl-policy}}\hwSub{Forwards on CR-LSP}};

      \draw[hw arr, ceeBlue] (c1.east) -- (c2.west);
      \draw[hw arr, fiberAqua!85!black] (c2.east) -- (c3.west);
      \draw[hw arr, wireOrange] (c3.east) -- (c4.west);

      \hwNoteStrip[hw yellow]{6.90, 0.36}{13.20cm}{\textbf{RSVP-TE Limitation:} Soft-state periodic refresh on EVERY transit LSR $\to$ poor scaling \& no native ECMP (solved by SR-MPLS/SRv6)!}
    \end{tikzpicture}%
  }%
}

% ---- P07: MPLS TE Protection (Hot-Standby vs TE FRR Link/Node) ---------------
\newcommand{\tikzMplsTeProt}{%
  \cachetikz{wan-mplste-prot}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: CR-LSP Hot-Standby (E2E)
      \hwPane{0.00, 0.00}{6.70, 3.05}{ceeBlue}{End-to-End CR-LSP Hot-Standby (Ingress Switchover)}

      \node[hw dev, hw blue, minimum width=1.18cm, minimum height=0.52cm] (i1) at (0.88, 1.66) {Ingress\hwSub{R1}};
      \node[hw dev, hw red, minimum width=1.18cm, minimum height=0.48cm] (p1) at (3.35, 2.24) {Primary\hwSub{R2 ($\times$)}};
      \node[hw dev, hw green, minimum width=1.18cm, minimum height=0.48cm] (b1) at (3.35, 1.08) {Hot-Stby\hwSub{R3 (Pre-Up)}};
      \node[hw dev, hw blue, minimum width=1.18cm, minimum height=0.52cm] (e1) at (5.82, 1.66) {Egress\hwSub{R4}};

      \draw[hw dasharr, withdrawnred] (i1.east) -- (p1.west);
      \draw[hw dasharr, withdrawnred] (p1.east) -- (e1.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (i1.east) -- (b1.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (b1.east) -- (e1.west);

      \hwNoteStrip[hw blue]{3.35, 0.34}{6.20cm}{Backup CR-LSP pre-established E2E (disjoint path); switchover at Ingress.}

      % Right Pane: MPLS TE FRR (Local PLR -> MP <50ms)
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{MPLS TE FRR (Local Protection: PLR $\to$ MP in $<$50 ms)}

      \node[hw dev, hw orange, minimum width=1.36cm, minimum height=0.54cm] (plr) at (8.05, 1.88) {PLR (R2)\hwSub{Repair Node}};
      \node[hw dev, hw red, minimum width=1.22cm, minimum height=0.50cm] (flt) at (10.40, 2.26) {Fault\hwSub{Link/Node}};
      \node[hw dev, hw green, minimum width=1.36cm, minimum height=0.54cm] (mp) at (12.75, 1.88) {MP (R4)\hwSub{Merge Point}};
      \node[hw box, hw violet, minimum width=2.40cm, minimum height=0.44cm] (byp) at (10.40, 1.06) {\textbf{Bypass Tunnel} (Push Outer)};

      \draw[hw dasharr, withdrawnred] (plr.east) -- (flt.west);
      \draw[hw dasharr, withdrawnred] (flt.east) -- (mp.west);
      \draw[hw arr, ceeViolet, line width=0.95pt] (plr.south) |- (byp.west);
      \draw[hw arr, ceeViolet, line width=0.95pt] (byp.east) -| (mp.south);

      \hwNoteStrip[hw green]{10.40, 0.34}{6.28cm}{\textbf{Facility (N:1)} shares 1 Bypass tunnel $\vert$ \textbf{1-to-1 Detour} = per-LSP backup.}
    \end{tikzpicture}%
  }%
}
"""

SEC_WAN_ARCH = r"""% ==============================================================================
% sec_wan_arch.tex — Pages 2-3 [WANArch, CldWAN]: Bearer WAN Arch & CloudWAN 3.0
% ==============================================================================

% ==============================================================================
% PAGE 2 [WANArch]: Enterprise Bearer WAN Architecture & Evolution
% ==============================================================================
\pageheader[02 Bearer WAN Arch]{Enterprise Bearer WAN Architecture, Carrier Links \& Evolution to SRv6}{3 Carrier WAN Connections, 3-Layer Access/Agg/Core Design, Two-City Three-Center Roles \& MPLS $\to$ SR-MPLS $\to$ SRv6 Evolution}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Two-City Three-Center Bearer WAN \& Technology Evolution}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzWanArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Three Types of Carrier WAN Connections for Enterprises}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Carrier Connection} & \hdrtext{Typical Technologies} & \hdrtext{Enterprise Use Case \& Trade-Offs} \\
      \textbf{Internet Access} & xDSL, xPON, Eth, BGP & Lowest cost; best-effort SLA; used for Internet + encrypted IPsec/SD-WAN overlays. \\ \tabhline
      \textbf{MPLS Private Line} & MPLS L3VPN / L2VPN & Managed carrier VPN with QoS SLA; enterprise does not manage core P routers. \\ \tabhline
      \textbf{Transmission Line} & SDH, MSTP, WDM/OTN, Bare Fiber & High BW (10G--400G), deterministic latency; large enterprises build \textbf{self-built IP bearer WANs}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{3-Layer Logical Architecture \& Two-City 3-Center Node Roles}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Layer / Role} & \hdrtext{Responsibility in Enterprise Bearer WAN} \\
      \textbf{Access (CE--PE)} & Connects DCs, provincial branches, and external services across cities to WAN edge (\textbf{DC-CE/PE}, \textbf{BR-CE/PE}). \\ \tabhline
      \textbf{Aggregation (PE--P)} & Aggregates regional/provincial PE uplinks by geographic tier (\textbf{WAN-P}; recommend \textbf{dual-plane} deployment!). \\ \tabhline
      \textbf{Core (P--P)} & High-speed inter-region backbone using \textbf{Full-Mesh + Dual-Plane} (\textbf{DC-P} intra-city via WDM/fiber, remote via MSTP/OTN). \\ \tabhline
      \textbf{Route Reflector} & Dedicated \textbf{RR} reflects regional MP-BGP VPNv4/v6, EVPN, and SR Policy routes (eliminates full-mesh IBGP!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Cloud-Era WAN Drivers \& Deterministic Production SLAs}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Driver / Challenge} & \hdrtext{Concrete Target Metrics (CloudWAN V1.0)} \\
      \textbf{Multi-Cloud Agility} & Cut cross-domain service deployment from \textbf{dozens of days $\to$ $<1$ hour} across hybrid/industry clouds. \\ \tabhline
      \textbf{Power Relay Prot.} & Delay \textbf{$<5$--$10$\,ms}, two-way jitter \textbf{$<200\,\mu$s}, clock precision \textbf{$<3\,\mu$s} (replaces siloed TDM lines!). \\ \tabhline
      \textbf{Train Control} & \textbf{10\,ms} one-way delay, \textbf{50\,ms} failover, 0 frame freezing, 24/7 online. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [CldWAN]: Huawei CloudWAN 3.0 Solution & iMaster NCE-IP Platform
% ==============================================================================
\pageheader[03 CloudWAN 3.0]{Huawei CloudWAN 3.0 Solution Architecture \& iMaster NCE-IP Platform}{4 CloudWAN Core Pillars, iMaster NCE-IP (Manage/Control/Analyze), Intelligent Cloud-Map, FlexE Slicing \& Industry Scenarios}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{CloudWAN 3.0: iMaster NCE-IP 3-in-1 Engine \& 4 Solution Pillars}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCloudWan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Four Core CloudWAN 3.0 Capabilities (Exam High-Yield)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CloudWAN Pillar} & \hdrtext{Enabling Technology \& Operational Value} \\
      \textbf{1. One-Hop Cloud Access} & \textbf{SRv6 + IGP/BGP} eliminates LDP/RSVP-TE/BGP-LU silos; builds E2E cross-AS tunnels natively over IPv6 in minutes! \\ \tabhline
      \textbf{2. One-Fiber Multipurpose} & \textbf{Hierarchical FlexE Slicing} replaces 10+ physical private networks with $N$ hard-isolated slices (\textbf{100\% guaranteed bandwidth!}). \\ \tabhline
      \textbf{3. One-Click Scheduling} & \textbf{SDN + Intelligent Cloud-Map} combines \textbf{cloud factors} (compute, storage) + \textbf{network factors} (BW, delay, cost, reliability) to pick optimal DC! \\ \tabhline
      \textbf{4. One-Network Visual} & \textbf{iFIT (RFC 8321) + gRPC Telemetry}: hop-by-hop real-flow SLA visualization ($10^{-6}$ packet-loss precision), minute-level fault locating! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{iMaster NCE-IP Platform & Huawei Router Portfolio}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Component} & \hdrtext{Role in CloudWAN 3.0} \\
      \textbf{iMaster NCE-IP} & Unifies legacy \textbf{U2000} (Management) + \textbf{Agile Controller} (Control) + \textbf{uTraffic} (Analysis) on one platform using NETCONF/YANG, BGP-LS, PCEP/BGP SR Policy, Telemetry! \\ \tabhline
      \textbf{NetEngine 8000} & Intelligent cloud-era universal service routers (\textbf{M1A/M1C, M6, M8, F1A}) supporting native SRv6, FlexE slicing, and iFIT (Lab uses \textbf{NE8000 M6}!). \\ \tabhline
      \textbf{NE40E / NE9000} & \textbf{NE40E (X8A/X16A)} metro/aggregation routers; \textbf{NE9000-20} ultra-high-capacity core backbone routers. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Typical Industry Deployment Cases (Training Deck)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Industry Case} & \hdrtext{CloudWAN Problem Solved} \\
      \textbf{e-Government Extranet} & Replaces siloed health/policing/HRSS networks with SDN + SRv6 multi-cloud access (cuts cloudification from weeks $\to$ hours!). \\ \tabhline
      \textbf{Enterprise WAN Opt} & Replaces manual hop-by-hop PBR with auto SRv6 Policy traffic steering (lifts private-line utilization from 25\% $\to$ 60\%+ during night DC sync!). \\ \tabhline
      \textbf{Electric Power Grid} & \textbf{FlexE hard slices} carry relay protection, WAMS, dispatch, surveillance \& office on one physical optical backbone! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_WAN_VPN = r"""% ==============================================================================
% sec_wan_vpn.tex — Pages 4-5 [WANVPN, TNLM]: WAN VPNs & Tunnel Management
% ==============================================================================

% ==============================================================================
% PAGE 4 [WANVPN]: WAN VPN Suite — VPWS, VPLS, L3VPN & Unified EVPN
% ==============================================================================
\pageheader[04 WAN VPN Suite]{WAN VPN Technologies: Traditional L2VPN (VPWS / VPLS), L3VPN \& Unified EVPN}{VPN Taxonomy, AC/VC/Tunnel Architecture, BGP/MPLS L3VPN Recap, Unified WAN EVPN Control Plane \& NE8000 EVPN L3VPN CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{Traditional MPLS L2VPN (AC/VC/Tunnel) vs Unified WAN EVPN}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzWanVpn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{WAN VPN Technology Matrix (L2VPN vs L3VPN vs EVPN)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{VPN Type} & \hdrtext{Control Plane} & \hdrtext{Topology, Forwarding \& Bearer WAN Role} \\
      \textbf{VPWS} (P2P L2) & LDP / BGP-AD & Emulates point-to-point L2 leased lines (\textbf{AC + VC/PW + Tunnel}); no MAC learning needed! \\ \tabhline
      \textbf{VPLS} (P2MP L2) & LDP / BGP-AD & Emulates multipoint LAN across WAN; data-plane MAC flood-and-learn (poor active-active multi-homing). \\ \tabhline
      \textbf{BGP/MPLS L3VPN} & MP-BGP \cmd{vpnv4/v6} & VRF + RD + RT; 2-label forwarding (outer tunnel + inner VPN label); standard enterprise L3 WAN isolation. \\ \tabhline
      \textbf{Unified EVPN} & MP-BGP \cmd{l2vpn evpn} & \textbf{Single control plane} for EVPN VPWS (RFC 8214), EVPN VPLS (RFC 7432), and \textbf{EVPN L3VPNv4/v6} (Type 5)! Works over LDP, TE, SR-MPLS \& SRv6! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{EVPN L3VPN vs Traditional BGP/MPLS L3VPN (Lab 1.2)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{EVPN L3VPN Aspect} & \hdrtext{Exact Huawei NE8000 Behavior} \\
      \textbf{Route Type Used} & Uses \textbf{EVPN Type 5 (IP Prefix Route)} to carry IPv4/IPv6 customer subnets across the WAN backbone (instead of VPNv4/v6!). \\ \tabhline
      \textbf{VPN-Instance RT} & Configure \cmd{vpn-target 100:1020 evpn} + \cmd{evpn mpls routing-enable} inside \cmd{ip vpn-instance} \cmd{ipv4-family}! \\ \tabhline
      \textbf{BGP Export Step} & Inside \cmd{ipv4-family vpn-instance vpna}, you \textbf{MUST run} \cmd{advertise l2vpn evpn} to export VRF routes into EVPN! \\ \tabhline
      \textbf{RR RT Check} & Just like VPNv4, an EVPN Route Reflector (P2) \textbf{MUST disable} RT filtering: \cmd{[bgp-af-evpn] undo policy vpn-target}! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{NE8000 EVPN L3VPNv4 Core Configuration Snippet (Lab 1.2)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Block} & \hdrtext{Huawei VRPv8 / NE8000 Commands (PE2)} \\
      \textbf{1. VRF EVPN} & \cmd{ip vpn-instance vpna} $\to$ \cmd{ipv4-family}\newline
        \cmd{route-distinguisher 100:20} $\vert$ \cmd{vpn-target 100:1020 evpn}\newline
        \cmd{evpn mpls routing-enable} \\ \tabhline
      \textbf{2. EVPN Peer} & \cmd{bgp 65001} $\to$ \cmd{l2vpn-family evpn} $\to$ \cmd{peer 1.0.0.6 enable} \\ \tabhline
      \textbf{3. Export VRF} & \cmd{ipv4-family vpn-instance vpna} $\to$ \cmd{import-route direct}\newline
        \cmd{advertise l2vpn evpn} \\ \tabhline
      \textbf{4. Verify} & \cmd{display bgp evpn all routing-table prefix-route} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 5 [TNLM]: Tunnel Management (TNLM), Tunnel Policies & SR Color Steering
% ==============================================================================
\pageheader[05 Tunnel Mgmt]{WAN Tunnel Management (TNLM), Tunnel Policies \& SR Policy Color Steering}{Decoupling VPNs from Tunnels, \cmd{select-seq} vs \cmd{binding} Modes, EVPN Tunnel Policy Syntax \& Color-Based SR Steering}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{TNLM Tunnel Policy Decoupling vs SR Policy Color Steering}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzWanTnlm}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{Huawei TNLM Tunnel Policy Modes \& Selection Rules}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.50cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{TNLM Mode / Rule} & \hdrtext{Exact Behavior \& Huawei NE8000 CLI} \\
      \textbf{Default Recursion} & Without a tunnel policy, L3VPN recurses to \textbf{1 LDP LSP} (or SR-MPLS BE LSP if SR is active; no ECMP across tunnels!). \\ \tabhline
      \textbf{1. Select-Sequence} & Picks tunnels in priority order + sets ECMP count:\\
        & \cmd{tunnel-policy p1} $\to$ \cmd{tunnel select-seq cr-lsp lsp load-balance-number 2}\newline
        Supported types: \cmd{lsp}, \cmd{cr-lsp}, \cmd{gre}, \cmd{sr-te}, \cmd{sr-lsp}, \cmd{ipv6 srv6-te-policy}. \\ \tabhline
      \textbf{2. Tunnel Binding} & Explicitly pins a destination PE Next-Hop to a specific TE tunnel or SR-TE Policy Group (Lab 1.3!):\\
        & \cmd{tunnel binding destination 1.0.0.4 te Tunnel10} (or \cmd{sr-te-policy group 1}). \\ \tabhline
      \textbf{Apply to VPN} & L3VPNv4: \cmd{[vpn-af-ipv4] tnl-policy p1} $\vert$ \textbf{EVPN L3VPN}: \textbf{MUST add} \cmd{evpn}: \cmd{tnl-policy p1 evpn}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{SR Policy Traffic Steering (Color, BSID \& DSCP Group)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Steering Method} & \hdrtext{How VPN Traffic Maps Into an SR Policy} \\
      \textbf{1. Color (Default)} & Egress PE tags BGP VPN/EVPN routes with \textbf{Color Extended Community} (\cmd{apply extcommunity color 0:100}). Ingress PE matches \cmd{Next-Hop == Endpoint} AND \cmd{Route Color == Policy Color} $\to$ auto-steers! \\ \tabhline
      \textbf{2. DSCP Policy Group} & Maps different QoS DSCP markings inside the \textbf{SAME VPN} to different Colors/SR Policies (\cmd{sr-te-policy group 1} $\to$ \cmd{color 100 match dscp ipv4 41}) — Lab 1.3! \\ \tabhline
      \textbf{3. Binding SID} & Assigns a local \textbf{BSID} label/IPv6 SID to an SR Policy so upstream domains/services steer traffic by pushing just 1 SID! \\ \tabhline
      \textbf{Exclusivity Rule} & \trap{SR Policies cannot be mixed with legacy LSP/TE tunnels in the same \cmd{select-seq} list} (fallback to BE via \cmd{best-effort} flag!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Key Tunnel Verification Commands (NE8000 VRPv8)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{3.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NE8000 Command} & \hdrtext{What It Confirms} \\
      \cmd{display tunnel-info all} & Lists TunnelID, Type (\cmd{srbe-lsp}, \cmd{sr-te}, \cmd{srv6tepolicy}), Dest \& State \\ \tabhline
      \cmd{display ip routing-table vpn-instance <v> <p> verbose} & Shows exact \cmd{TunnelID}, \cmd{Label}, and resolved tunnel interface! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_MPLS_TE = r"""% ==============================================================================
% sec_mpls_te.tex — Pages 6-7 [MPLSTE1-2]: MPLS TE Core & Protection
% ==============================================================================

% ==============================================================================
% PAGE 6 [MPLSTE1]: MPLS TE Fundamentals — IGP TE, TEDB, CSPF & RSVP-TE
% ==============================================================================
\pageheader[06 MPLS TE Core]{MPLS TE Fundamentals I: Info Release, TEDB, CSPF \& RSVP-TE Signaling}{IGP TE Extensions (OSPF Opaque Type 10 / IS-IS TLV 22), CSPF Constraints (Bandwidth/Affinity/Hop), RSVP-TE Path/Resv \& Soft-State Limits}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{MPLS TE 4-Stage CR-LSP Establishment Pipeline}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMplsTeCore}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IGP TE Extensions \& CSPF Constraint Computation}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{MPLS TE Module} & \hdrtext{Technical Mechanism \& Standards} \\
      \textbf{OSPF TE (RFC 3630)} & Uses \textbf{Type 10 Opaque LSA} (area-local scope) to flood link max BW, max reservable BW, unreserved BW (8 priority levels), TE metric, and admin group (affinity). \\ \tabhline
      \textbf{IS-IS TE (RFC 5305)} & Uses \textbf{TLV 22} (Extended IS Reachability, sub-TLVs) + \textbf{TLV 135}; requires \cmd{cost-style wide}! \\ \tabhline
      \textbf{TEDB} & Traffic Engineering Database built on Ingress LER from IGP TE floods (separate from standard LSDB!). \\ \tabhline
      \textbf{CSPF Algorithm} & Prunes all TEDB links violating tunnel constraints (BW, Affinity \cmd{include-all/any/exclude}, explicit hops, hop limit) $\to$ runs SPF on remaining graph $\to$ outputs \textbf{ERO} (Explicit Route Object)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{RSVP-TE Signaling Messages \& Reservation Styles}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{RSVP-TE Element} & \hdrtext{Direction, Role \& Key Objects} \\
      \textbf{\cmd{Path} Message} & \textbf{Ingress $\to$ Egress}: carries \textbf{ERO} (hop list), \textbf{LABEL\_REQUEST}, \textbf{SENDER\_TSPEC} (BW), and \textbf{SESSION\_ATTRIBUTE} (setup/hold priority, FRR flags). \\ \tabhline
      \textbf{\cmd{Resv} Message} & \textbf{Egress $\to$ Ingress}: follows exact reverse Path state; reserves link bandwidth hop-by-hop and distributes upstream \textbf{LABEL} + \textbf{RRO} (Record Route)! \\ \tabhline
      \textbf{Teardown / Error} & \cmd{PathTear}/\cmd{ResvTear} release state immediately; \cmd{PathErr}/\cmd{ResvErr} report admission failure. \\ \tabhline
      \textbf{SE vs FF Style} & \textbf{SE (Shared Explicit, Default)}: backup/modified LSP shares BW with primary on common links (essential for \textbf{Make-Before-Break}!). \textbf{FF (Fixed Filter)}: separate BW per LSP. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{RSVP-TE Priority, Preemption \& Make-Before-Break (MBB)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Exact Rule (0 = Highest, 7 = Lowest!)} \\
      \textbf{Setup vs Holding} & \textbf{Setup Priority} (def 7) vs \textbf{Holding Priority} (def 7). Tunnel A preempts Tunnel B ONLY if $\text{Setup}_A < \text{Holding}_B$. Rule: $\text{Setup} \ge \text{Holding}$ (prevents preemption loops!). \\ \tabhline
      \textbf{MBB (Hitless)} & Builds new modified CR-LSP first using \textbf{SE style} (no double BW count!), switches traffic, then tears down old CR-LSP! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [MPLSTE2]: MPLS TE Protection (Hot-Standby, FRR), Steering & VRP CLI
% ==============================================================================
\pageheader[07 MPLS TE Prot]{MPLS TE Fundamentals II: Protection (Hot-Standby / FRR), Steering \& CLI}{CR-LSP Hot-Standby vs Ordinary Backup, MPLS TE FRR (PLR/MP, Bypass vs Detour), Traffic Steering Modes \& VRP Configuration}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{End-to-End CR-LSP Hot-Standby vs Local MPLS TE FRR ($<50$\,ms)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMplsTeProt}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{MPLS TE Protection Hierarchy (Comparison Matrix)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protection Mode} & \hdrtext{Scope / Speed} & \hdrtext{Behavior \& Best Practice} \\
      \textbf{Ordinary Backup} & E2E / Slow (sec) & Backup CR-LSP is signaled ONLY AFTER primary fails (saves BW, slow switchover). \\ \tabhline
      \textbf{Hot-Standby} & E2E / Fast & Disjoint backup CR-LSP is \textbf{pre-established} and kept Up; Ingress switches traffic upon primary failure! \\ \tabhline
      \textbf{TE FRR (Facility)} & Local / \textbf{$<50$\,ms} & \textbf{N:1 Bypass Tunnel} protects link or node between \textbf{PLR} and \textbf{MP} by pushing a 2nd bypass label! \\ \tabhline
      \textbf{Best-Practice Combo} & Local + E2E & Deploy \textbf{TE FRR} (immediate $<50$\,ms local patch) + \textbf{Hot-Standby} (optimal E2E reroute once Ingress learns fault!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Four Ways to Steer IP / VPN Traffic Into MPLS TE Tunnels}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Steering Method} & \hdrtext{Mechanism \& Configuration} \\
      \textbf{1. Static Route} & \cmd{ip route-static <dst> <mask> Tunnel10} (simple, non-dynamic). \\ \tabhline
      \textbf{2. PBR} & Matches ACL/DSCP via traffic-policy $\to$ \cmd{redirect interface Tunnel10}. \\ \tabhline
      \textbf{3. Auto-Route} & \textbf{IGP Shortcut} (\cmd{mpls te igp shortcut}): local router uses TE in SPF (not advertised to peers). \textbf{Forwarding Adjacency} (\cmd{advertise}): floods TE as IGP link to ALL peers! \\ \tabhline
      \textbf{4. VPN Tunnel Policy} & Binds L3VPN / L2VPN / EVPN to TE via \cmd{tnl-policy} (\cmd{select-seq cr-lsp} or \cmd{tunnel binding}) — most common on Bearer WAN! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Classic MPLS RSVP-TE Configuration Playbook (VRP)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Huawei VRP Commands} \\
      \textbf{1. Global/IF} & \cmd{mpls} $\to$ \cmd{mpls te} $\vert$ \cmd{mpls rsvp-te} $\vert$ \cmd{mpls te cspf}\newline
        \cmd{[GE0/0/1] mpls} $\vert$ \cmd{mpls te} $\vert$ \cmd{mpls rsvp-te} $\vert$ \cmd{mpls te bandwidth max-reservable-bandwidth 100000} \\ \tabhline
      \textbf{2. IGP TE} & \cmd{[ospf-1] opaque-capability enable} + \cmd{[area-0] mpls-te enable} (IS-IS: \cmd{traffic-eng level-2}) \\ \tabhline
      \textbf{3. TE Tunnel} & \cmd{int Tunnel10} $\to$ \cmd{ip address unnumbered interface LoopBack0}\newline
        \cmd{tunnel-protocol mpls te} $\vert$ \cmd{destination 1.0.0.4} $\vert$ \cmd{mpls te tunnel-id 10}\newline
        \cmd{mpls te bandwidth ct0 50000} $\vert$ \cmd{mpls te backup hot-standby} $\vert$ \cmd{mpls te fast-reroute} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 08-20) so 20-page build passes -----
MACROS_SR_SRV6 = "% macros_sr_srv6.tex — Populated in Phase 2 (Pages 08-13)\n"
MACROS_QOS_NCE = "% macros_qos_nce.tex — Populated in Phase 3 (Pages 14-20)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_SR_MPLS = "\n\\clearpage\n\n".join([
    make_stub_page(8, "SR-MPLS Core", "SR-MPLS I: Source Routing, SRGB/SIDs \\& SR-MPLS BE (Lab 1.1)", "Phase 2 Pending"),
    make_stub_page(9, "SR-MPLS TE", "SR-MPLS II: Explicit SID Paths \\& EVPN L3VPNv4 over SR-TE (Lab 1.2)", "Phase 2 Pending"),
    make_stub_page(10, "SR-MPLS Policy", "SR-MPLS III: SR Policy, Candidate Paths \\& DSCP-Color Groups (Lab 1.3)", "Phase 2 Pending"),
])

SEC_SRV6 = "\n\\clearpage\n\n".join([
    make_stub_page(11, "SRv6 Header/SID", "SRv6 I: SRH Extension Header, 128-Bit SID Anatomy \\& Behaviors (PSP/USP)", "Phase 2 Pending"),
    make_stub_page(12, "SRv6 BE VPN", "SRv6 II: L3VPNv4 over SRv6 BE, Locator Adv \\& End.DT4 (Lab 2.1)", "Phase 2 Pending"),
    make_stub_page(13, "SRv6 TE Policy", "SRv6 III: SRv6 TE Policy, Color Steering \\& SRH Packet Flow (Lab 2.2)", "Phase 2 Pending"),
])

SEC_QOS_SLICE = "\n\\clearpage\n\n".join([
    make_stub_page(14, "WAN DiffServ", "Bearer WAN SLA I: DiffServ QoS, PFE/TM Pipeline, DSCP/EXP \\& WRED", "Phase 3 Pending"),
    make_stub_page(15, "WAN Slicing", "Bearer WAN SLA II: FlexE Hard Slicing vs Channelized Sub-IF vs HQoS", "Phase 3 Pending"),
])

SEC_NCE_IFIT = "\n\\clearpage\n\n".join([
    make_stub_page(16, "NCE-IP Delivery", "iMaster NCE-IP I: BGP-LS, BGP SR Policy \\& Controller Delivery (Lab 3.1/3.2)", "Phase 3 Pending"),
    make_stub_page(17, "Traffic Opt", "iMaster NCE-IP II: Global Traffic Optimization, TWAMP, PCEP \\& Cloud-Map", "Phase 3 Pending"),
    make_stub_page(18, "iFIT \\& Telemetry", "iMaster NCE-IP III: iFIT (RFC 8321) In-Band SLA Measurement \\& Telemetry", "Phase 3 Pending"),
])

SEC_OPS_DESIGN = "\n\\clearpage\n\n".join([
    make_stub_page(19, "CloudWAN O\\&M", "CloudWAN O\\&M \\& Troubleshooting: SR-MPLS, SRv6 \\& NCE-IP Fault Trees", "Phase 3 Pending"),
    make_stub_page(20, "Financial Design", "CloudWAN Design Practice: Financial Two-City 3-Center WAN \\& Exam Traps", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_wan_te.tex": MACROS_WAN_TE,
    "macros_sr_srv6.tex": MACROS_SR_SRV6,
    "macros_qos_nce.tex": MACROS_QOS_NCE,
    "sec_wan_arch.tex": SEC_WAN_ARCH,
    "sec_wan_vpn.tex": SEC_WAN_VPN,
    "sec_mpls_te.tex": SEC_MPLS_TE,
    "sec_sr_mpls.tex": SEC_SR_MPLS,
    "sec_srv6.tex": SEC_SRV6,
    "sec_qos_slice.tex": SEC_QOS_SLICE,
    "sec_nce_ifit.tex": SEC_NCE_IFIT,
    "sec_ops_design.tex": SEC_OPS_DESIGN,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-07)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
