#!/usr/bin/env python3
"""
gen_campus_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-06)
Huawei HCIP-Datacom-Campus Network Planning and Deployment V1.5 (H12-841)
20 Pages (10 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-campus
    cd ~/Projects/huawei/binders/hcip-campus
    python3 gen_campus_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-Campus V1.5 (H12-841) Field \& Exam Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-Campus Network Planning and Deployment V1.5 (H12-841)}
\newcommand{\hwBinderRev}{HCIP-Datacom-Campus V1.5 (H12-841) Field \& Exam Binder \textbullet\ Rev 1.5}
\newcommand{\hwTabItems}{%
  1/Idx,2/Arch,3/Trad,4/NAC1,5/NAC2,6/FreeMob,7/VXLAN1,8/VXLAN2,9/EVPN1,10/EVPN2,%
  11/Virt1,12/Virt2,13/LMCamp,14/SMCamp,15/Branch,16/WLAN+,17/NCEOM,18/Insght,19/Fault,20/Design%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom-Campus V1.5 (H12-841)
EXPECTED_PAGES := 20
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom-Campus V1.5 (H12-841) Field & Exam Binder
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

\input{macros_campus_nac}
\input{macros_vxlan_virt}
\input{macros_branch_ops}

\begin{document}

\input{sec_index}           % Pg 01 [Idx] Clickable 20-sheet directory, V1.5 scope & defaults
\clearpage
\input{sec_campus_core}     % Pg 02-03 [Arch, Trad] Campus Arch, CloudCampus & Trad Tech
\clearpage
\input{sec_nac_mob}         % Pg 04-06 [NAC1, NAC2, FreeMob] 802.1X, MAC/Portal/Hybrid & Free Mobility
\clearpage
\input{sec_vxlan_evpn}      % Pg 07-10 [VXLAN1-2, EVPN1-2] VXLAN Gateways & BGP EVPN
\clearpage
\input{sec_virt_campus}     % Pg 11-13 [Virt1-2, LMCamp] Campus Virtualization & Large/Mid Lab 4
\clearpage
\input{sec_sm_branch_wlan}  % Pg 14-16 [SMCamp, Branch, WLAN+] Cloud Campus Lab 5, Multi-Branch & WLAN
\clearpage
\input{sec_om_design}       % Pg 17-20 [NCEOM, Insght, Fault, Design] NCE O&M, CampusInsight & Design

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 20-Sheet Directory & H12-841 Defaults
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-Campus V1.5 (H12-841) Field \& Exam Reference Binder}{Clickable 20-Sheet Directory, CloudCampus V1.5 Architecture Scope, Key Ports/Defaults \& Monorepo Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 20-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.8}{8.5}{1.44}{3.2pt}
    \begin{tabularx}{\linewidth}{M{3.35cm} L K{1.34cm} M{2.25cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core H12-841 V1.5 Topics, Solutions \& VRP CLI} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 20-sheet directory, exam domains, CloudCampus ports \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Campus Arch} & Small/Mid/Large tiers, 5-layer physical arch, CloudCampus 3 pillars & \dombadge{ceeBlue}{ARCH} & \cmd{sec\_campus\_core} \\ \dirhline
      \dirlink{3}{Traditional Tech} & Voice VLAN (OUI/LLDP), 6 WLAN archs, MSTP+VRRP, NQA, Opt 43/148 & \dombadge{ceeBlue}{TRAD} & \cmd{sec\_campus\_core} \\ \grprule
      \dirlink{4}{NAC \& 802.1X} & EAPoL, EAP Relay vs Term, RADIUS 1812/1813/CoA, VLAN/ACL attrs & \dombadge{withdrawnred}{NAC} & \cmd{sec\_nac\_mob} \\ \dirhline
      \dirlink{5}{MAC/Portal/Hyb} & MAC auth format, Portal 2.0 (UDP 2000) vs HACA, \cmd{dot1x-mac-bypass} & \dombadge{withdrawnred}{NAC} & \cmd{sec\_nac\_mob} \\ \dirhline
      \dirlink{6}{Free Mobility} & Security Groups (UCL), IP-Group subscribe, Policy Matrix \& PEP modes & \dombadge{withdrawnred}{MOBIL} & \cmd{sec\_nac\_mob} \\ \grprule
      \dirlink{7}{VXLAN Basics} & RFC 7348 +50B encap, 24b VNI, BD/NVE, L2 sub-IFs \& Static Tunnel & \dombadge{ceeViolet}{VXLAN} & \cmd{sec\_vxlan\_evpn} \\ \dirhline
      \dirlink{8}{VXLAN Gateways} & Centralized vs Distributed GW, \cmd{Vbdif}, Anycast MAC, L2VNI vs L3VNI & \dombadge{ceeViolet}{VXLAN} & \cmd{sec\_vxlan\_evpn} \\ \dirhline
      \dirlink{9}{BGP EVPN Ctrl} & EVPN Type 2 (MAC/IRB), Type 3 (IMET), Type 5 (IP), RD/RT binding & \dombadge{ceeViolet}{EVPN} & \cmd{sec\_vxlan\_evpn} \\ \dirhline
      \dirlink{10}{EVPN Forward} & Intra/Inter-subnet Symmetric IRB flows, ARP suppression, Lab 2.3 CLI & \dombadge{ceeViolet}{EVPN} & \cmd{sec\_vxlan\_evpn} \\ \grprule
      \dirlink{11}{Virt Campus Arch} & Underlay/Fabric/Overlay, VNs, Border/Edge/Transparent/Extended roles & \dombadge{ceeGreen}{VIRT} & \cmd{sec\_virt\_campus} \\ \dirhline
      \dirlink{12}{Auto Deploy} & Option 148/RQC PnP, Auto-Underlay, VN \& External Network interwork & \dombadge{ceeGreen}{VIRT} & \cmd{sec\_virt\_campus} \\ \dirhline
      \dirlink{13}{Large/Mid Lab 4} & End-to-End VXLAN Campus Deployment: Site $\to$ Fabric $\to$ VN $\to$ WLAN & \dombadge{ceeGreen}{LAB 4} & \cmd{sec\_virt\_campus} \\ \grprule
      \dirlink{14}{Small/Mid Lab 5} & Cloud-Managed Campus: ZTP onboarding, MSP multi-tenancy, Templates & \dombadge{wireOrange}{CLOUD} & \cmd{sec\_sm\_branch\_wlan} \\ \dirhline
      \dirlink{15}{Multi-Branch} & Lab 3: GRE, IPsec, DSVPN/NHRP Hub-Spoke \& Direct Spoke Shortcuts & \dombadge{wireOrange}{WAN} & \cmd{sec\_sm\_branch\_wlan} \\ \dirhline
      \dirlink{16}{Campus WLAN+} & Native AC vs Indep AC, WLAN Planner, 802.11k/v/r roaming, Smart RF & \dombadge{fiberAqua}{WLAN} & \cmd{sec\_sm\_branch\_wlan} \\ \grprule
      \dirlink{17}{NCE-Campus O\&M} & NETCONF/gRPC/SNMP/REST, Upgrades, Config consistency \& Alarms & \dombadge{wireBrown}{O\&M} & \cmd{sec\_om\_design} \\ \dirhline
      \dirlink{18}{CampusInsight} & Telemetry/eMDI collection, 7-dim AI scoring, User journey playback & \dombadge{wireBrown}{AI O\&M} & \cmd{sec\_om\_design} \\ \dirhline
      \dirlink{19}{AI Fault Locating} & Proactive root-cause trees (Auth/DHCP/Roaming/RF), Predictive RF & \dombadge{wireBrown}{FAULT} & \cmd{sec\_om\_design} \\ \dirhline
      \dirlink{20}{Campus Design} & Small/Mid/Large selection matrix, GW/Auth placement \& Exam Traps & \dombadge{headerbg}{DESIGN} & \cmd{sec\_om\_design} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{H12-841 V1.5 Lab \& Technology Pillars}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.05cm} K{1.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Core Module} & \hdrtext{Lab Map} & \hdrtext{Primary Exam \& Field Focus} \\
      \textbf{Campus Arch \& Trad} & Foundation & Scale tiers, CloudCampus, Voice VLAN, NQA \\ \tabhline
      \textbf{NAC \& Free Mobility} & \textbf{Lab 1} & 802.1X/MAC/Portal/Bypass, RADIUS attrs, SGs \\ \tabhline
      \textbf{VXLAN \& BGP EVPN} & \textbf{Lab 2.1--3} & Static/Cent/Dist GW, Type 2/3/5, IRB/RT \\ \tabhline
      \textbf{Multi-Branch WAN} & \textbf{Lab 3} & GRE, IPsec, DSVPN/NHRP dynamic tunnels \\ \tabhline
      \textbf{Virtualized Campus} & \textbf{Lab 4} & NCE-Campus Fabric, Underlay/VN/WLAN auto \\ \tabhline
      \textbf{Cloud SM Campus} & \textbf{Lab 5} & Plug-and-play ZTP, MSP tenancy, Cloud AP \\ \tabhline
      \textbf{Intelligent O\&M} & Ops / AI & NCE-Campus O\&M + CampusInsight Telemetry \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{V1.5 Lab Stack: \normalfont \textbf{iMaster NCE-Campus V300R022C00} $\vert$ CloudEngine S5731-H (V200R022) $\vert$ AirEngine 5760-51 $\vert$ NetEngine AR6120 (V300R022).}

  \vspace{6pt}
  \sectitle[wireOrange]{CloudCampus V1.5 Key Ports, Options \& Defaults}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / Feature} & \hdrtext{Port / Value / Exam Trap} \\
      \textbf{RADIUS Auth / Acct / CoA} & UDP \textbf{1812} (Auth) $\vert$ UDP \textbf{1813} (Acct) $\vert$ UDP \textbf{3799} (CoA) \\ \tabhline
      \textbf{Portal 2.0 vs HACA} & Portal 2.0 = \textbf{UDP 2000} (needs NAT map!) $\vert$ HACA = TCP/HTTPS \\ \tabhline
      \textbf{DHCP PnP Options} & \textbf{Option 43} (Fit AP $\to$ AC) $\vert$ \textbf{Option 148} (Device $\to$ NCE-Campus) \\ \tabhline
      \textbf{RADIUS VLAN Attrs} & \cmd{Tunnel-Type=13} + \cmd{Tunnel-Medium-Type=6} + \cmd{Tunnel-Private-Group-ID} \\ \tabhline
      \textbf{VXLAN / NETCONF / gRPC} & VXLAN \textbf{UDP 4789} $\vert$ NETCONF \textbf{TCP 830} (or 10020) $\vert$ gRPC Telemetry \\ \tabhline
      \textbf{Campus Scale Tiers} & Small: $<200$ users/$<25$ NEs $\vert$ Mid: $200$--$2000$ $\vert$ Large: $>2000$ \\ \tabbottomrule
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

MACROS_CAMPUS_NAC = r"""% ==============================================================================
% macros_campus_nac.tex — Shared hw_tikz Diagrams for Pages 02-06 (Arch & NAC)
% ==============================================================================

% ---- P02: Physical 5-Layer Campus vs CloudCampus Autonomous Architecture -----
\newcommand{\tikzCampusArch}{%
  \cachetikz{camp-arch-cloud}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Typical 5-Layer Physical Campus Architecture
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeBlue}{Typical Physical Campus Architecture (5 Layers + Side Zones)}

      \node[hw box, hw red, minimum width=2.85cm, minimum height=0.40cm] (egr) at (2.10, 2.42) {\textbf{Egress Area} (FW / AR $\to$ WAN)};
      \node[hw box, hw blue, minimum width=2.85cm, minimum height=0.40cm] (cor) at (2.10, 1.90) {\textbf{Core Layer} (CSS / High-Speed)};
      \node[hw box, hw green, minimum width=2.85cm, minimum height=0.40cm] (agg) at (2.10, 1.38) {\textbf{Aggregation} (VRRP / Policy / VTEP)};
      \node[hw box, hw orange, minimum width=2.85cm, minimum height=0.40cm] (acc) at (2.10, 0.86) {\textbf{Access Layer} (iStack / PoE / AP)};
      \node[hw box, hw muted, minimum width=2.85cm, minimum height=0.34cm] (trm) at (2.10, 0.36) {\textbf{Terminals} (PC, Phone, IoT, Cam)};

      \node[hw box, hw violet, minimum width=2.15cm, minimum height=0.58cm] (dc) at (5.38, 2.15) {\textbf{Data Center}\hwSub{App \& DB Servers}};
      \node[hw box, hw aqua, minimum width=2.15cm, minimum height=0.58cm] (om) at (5.38, 1.25) {\textbf{O\&M Area}\hwSub{NCE / Auth / NMS}};

      \draw[hw link, headerbg] (egr.south) -- (cor.north);
      \draw[hw link, headerbg] (cor.south) -- (agg.north);
      \draw[hw link, headerbg] (agg.south) -- (acc.north);
      \draw[hw link, headerbg] (acc.south) -- (trm.north);
      \draw[hw link, ceeViolet] (cor.east) -- (dc.west);
      \draw[hw link, fiberAqua!85!black] (cor.east) -- (om.west);

      % Right Pane: Huawei CloudCampus Autonomous Driving Architecture
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Huawei CloudCampus Autonomous Driving Architecture}

      \node[hw box, hw violet, minimum width=6.25cm, minimum height=0.48cm] (app) at (10.38, 2.38) {\textbf{Analysis \& Apps (CampusInsight + Open APIs)}\hwSub{AI Experience Visibility $\vert$ Fault Demarcation $\vert$ Predictive RF}};
      \node[hw box, hw blue, minimum width=6.25cm, minimum height=0.54cm] (ctl) at (10.38, 1.64) {\textbf{One-Stop Management \& Control (iMaster NCE-Campus)}\hwSub{Design (Day 0) $\vert$ Auto-Deploy (Day 1--2) $\vert$ Policy / NAC / Free Mobility}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=0.52cm] (lan) at (8.72, 0.88) {\textbf{Multi-Purpose LAN}\hwSub{VXLAN VNs + Wi-Fi + IoT}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=0.52cm] (wan) at (12.04, 0.88) {\textbf{Converged WAN}\hwSub{SD-WAN / IPsec / EVPN}};

      \draw[hw biarr, ceeViolet] (app.south) -- (ctl.north);
      \draw[hw biarr, ceeBlue] ([xshift=-1.65cm]ctl.south) -- node[hw lbl, left=1pt, text=ceeBlue] {NETCONF/gRPC} (lan.north);
      \draw[hw biarr, wireOrange] ([xshift=1.65cm]ctl.south) -- node[hw lbl, right=1pt, text=wireOrange] {NETCONF/EVPN} (wan.north);

      \hwNoteStrip[hw green]{10.38, 0.30}{6.35cm}{\textbf{3 Pillars:} Full Scenarios $\vert$ Full Lifecycle (Day 0--N) $\vert$ Full LAN-WAN Convergence.}
    \end{tikzpicture}%
  }%
}

% ---- P03: Voice VLAN + MSTP/VRRP + NQA/Telemetry Closed Loop -----------------
\newcommand{\tikzTradCampusTech}{%
  \cachetikz{camp-trad-tech}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Voice VLAN + MSTP/VRRP Convergence
      \hwPane{0.00, 0.00}{6.70, 3.05}{wireOrange}{Voice VLAN Identification \& MSTP + VRRP Gateway Redundancy}

      \node[hw dev, hw blue, minimum width=1.45cm, minimum height=0.58cm] (ag1) at (1.55, 2.26) {AGG-1\hwSub{V11--20 Master}\hwSub{MSTI 10 Root}};
      \node[hw dev, hw green, minimum width=1.45cm, minimum height=0.58cm] (ag2) at (5.15, 2.26) {AGG-2\hwSub{V21--30 Master}\hwSub{MSTI 20 Root}};
      \node[hw dev, hw orange, minimum width=1.65cm, minimum height=0.52cm] (acc) at (3.35, 1.32) {Access SW\hwSub{Voice VLAN + LLDP}};
      \node[hw box, hw muted, minimum width=2.75cm, minimum height=0.40cm] (phn) at (3.35, 0.62) {\textbf{IP Phone} (Voice Tag) $\leftrightarrow$ \textbf{PC} (PVID)};

      \draw[hw biarr, ceeBlue] (ag1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {VRRP + BFD} (ag2.west);
      \draw[hw link, ceeBlue] (ag1.south) -- (acc.north west);
      \draw[hw link, ceeGreen!80!black] (ag2.south) -- (acc.north east);
      \draw[hw link, wireOrange] (acc.south) -- (phn.north);

      \hwNoteStrip[hw orange]{3.35, 0.22}{6.20cm}{OUI Mode = Untagged/VLAN 0 Voice $\vert$ VLAN-ID Mode = Tagged Voice via LLDP.}

      % Right Pane: NQA Association & Telemetry + NETCONF Loop
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeBlue}{NQA Track Association \& Telemetry-Driven Closed-Loop O\&M}

      \node[hw box, hw aqua, minimum width=1.62cm, minimum height=0.64cm] (mon) at (8.05, 2.15) {\textbf{NQA Monitor}\hwSub{ICMP/TCP/HTTP}\hwSub{Delay/Jitter/Loss}};
      \node[hw box, hw orange, minimum width=1.42cm, minimum height=0.64cm] (trk) at (10.12, 2.15) {\textbf{Track}\hwSub{Status Change}\hwSub{Trigger}};
      \node[hw box, hw green, minimum width=2.12cm, minimum height=0.64cm] (app) at (12.48, 2.15) {\textbf{Client Modules}\hwSub{VRRP / Static / PBR}\hwSub{IF-Backup / DNS}};

      \draw[hw arr, fiberAqua!85!black] (mon.east) -- (trk.west);
      \draw[hw arr, wireOrange] (trk.east) -- (app.west);

      % Bottom loop: Device -> Telemetry -> Analyzer -> Controller -> NETCONF -> Device
      \node[hw box, hw muted, minimum width=1.80cm, minimum height=0.58cm] (dev) at (8.20, 1.02) {\textbf{Campus NE}\hwSub{Opt 148 + LLDP}};
      \node[hw box, hw violet, minimum width=2.00cm, minimum height=0.58cm] (col) at (10.50, 1.02) {\textbf{Analyzer}\hwSub{Collector + AI}};
      \node[hw box, hw blue, minimum width=1.85cm, minimum height=0.58cm] (ctl) at (12.68, 1.02) {\textbf{Controller}\hwSub{iMaster NCE}};

      \draw[hw arr, ceeViolet] (dev.east) -- node[hw lbl, above=1pt, text=ceeViolet] {gRPC} (col.west);
      \draw[hw arr, ceeBlue] (col.east) -- (ctl.west);
      \draw[hw dasharr, ceeGreen!80!black] (ctl.south) -- (12.68, 0.56) -- (8.20, 0.56) -- (dev.south);
      \node[hw lbl, text=ceeGreen!80!black] at (10.44, 0.36) {NETCONF Config Push (Closed-Loop Optimization)};
    \end{tikzpicture}%
  }%
}

% ---- P04: 802.1X Architecture (EAP Relay vs Termination + RADIUS Attrs) ------
\newcommand{\tikzNacDotOneX}{%
  \cachetikz{camp-nac-dot1x}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{IEEE 802.1X Architecture: EAPoL $\to$ EAP Relay (EAPoR) vs EAP Termination \& RADIUS Authorization}

      \hwActor[hw orange]{sup}{1.75}{2.36}{0.66}{Supplicant (Client)\hwSub{802.1X NIC / PC}}
      \hwActor[hw blue]{nas}{6.65}{2.36}{0.66}{Authenticator (NAS)\hwSub{Switch / AR / AC}}
      \hwActor[hw green]{rad}{11.95}{2.36}{0.66}{Auth Server (RADIUS)\hwSub{iMaster NCE (1812/1813)}}

      \draw[hw biarr, wireOrange, line width=0.80pt] (1.75, 1.88) --
        node[hw lbl, above=1.2pt, text=wireOrange] {1. EAPoL-Start / Identity (L2: \cmd{01-80-C2-00-00-03})} (6.65, 1.88);
      \draw[hw arr, ceeBlue, line width=0.80pt] (6.65, 1.50) --
        node[hw lbl, above=1.2pt, text=ceeBlue] {2. Access-Request (Relay: EAPoR $\vert$ Term: PAP/CHAP)} (11.95, 1.50);
      \draw[hw arr, ceeGreen!80!black, line width=0.85pt] (11.95, 1.12) --
        node[hw lbl, above=1.2pt, text=ceeGreen!80!black] {3. Access-Accept: \cmd{Filter-Id (ACL)} + \cmd{Tunnel-Type=13 / Med=6 / VLAN}} (6.65, 1.12);
      \draw[hw arr, ceeViolet, line width=0.85pt] (6.65, 0.78) --
        node[hw lbl, above=1.2pt, text=ceeViolet] {4. EAP-Success $\to$ Port Authorized (Controlled Port Open!)} (1.75, 0.78);

      \hwNoteStrip[hw red]{6.90, 0.28}{13.20cm}{\textbf{CoA (UDP 3799):} RADIUS server pushes dynamic re-auth / disconnect / ACL update to online users on NAS!}
    \end{tikzpicture}%
  }%
}

% ---- P05: Portal Auth (2.0 vs HACA) & Hybrid 802.1X + MAC Bypass Flow --------
\newcommand{\tikzNacPortalBypass}{%
  \cachetikz{camp-nac-portal-hyb}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Portal Auth Flow (Portal 2.0 vs HACA)
      \hwPane{0.00, 0.00}{6.70, 3.05}{ceeBlue}{Portal Authentication (Web Auth: Portal 2.0 vs HACA)}

      \node[hw dev, hw orange, minimum width=1.42cm, minimum height=0.56cm] (pc) at (0.98, 1.85) {Guest PC\hwSub{HTTP Req}};
      \node[hw dev, hw blue, minimum width=1.62cm, minimum height=0.56cm] (gw) at (3.35, 1.85) {NAS (GW)\hwSub{HTTP Redirect}};
      \node[hw dev, hw green, minimum width=1.55cm, minimum height=0.56cm] (ps) at (5.72, 1.85) {Portal / NCE\hwSub{Login Page}};

      \draw[hw biarr, wireOrange] (pc.east) -- node[hw lbl, above=1pt, text=wireOrange] {1. HTTP} node[hw lbl, below=1pt, text=ceeBlue] {2. 302 Redir} (gw.west);
      \draw[hw biarr, ceeGreen!80!black] (gw.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Portal 2.0} node[hw lbl, below=1pt, text=ceeViolet] {(UDP 2000)} (ps.west);
      \draw[hw dasharr, ceeViolet] (pc.north) -- (0.98, 2.50) -- (5.72, 2.50) -- (ps.north);
      \node[hw lbl, text=ceeViolet] at (3.35, 2.64) {3. HTTPS Credentials Submit to Portal Server};

      \hwNoteStrip[hw blue]{3.35, 0.56}{6.20cm}{\textbf{Portal 2.0 Trap:} Needs UDP 2000 NAT mapping for server challenge!\\\textbf{HACA (Huawei):} Device-initiated HTTPS — NAT-friendly!}

      % Right Pane: Hybrid Auth (dot1x-mac-bypass) Decision Flow
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeViolet}{Hybrid Auth: \cmd{authentication dot1x-mac-bypass} (Lab 1)}

      \node[hw box, hw muted, minimum width=1.48cm, minimum height=0.56cm] (trm) at (7.95, 1.98) {\textbf{Terminal}\hwSub{Link Up}};
      \node[hw dec, minimum width=1.95cm, minimum height=0.62cm] (d1x) at (10.18, 1.98) {1. Try 802.1X\hwSub{EAP Reply?}};
      \node[hw box, hw green, minimum width=1.82cm, minimum height=0.56cm] (ok1) at (12.68, 2.26) {\textbf{802.1X Auth}\hwSub{PC / Employee}};
      \node[hw box, hw aqua, minimum width=2.25cm, minimum height=0.56cm] (mac) at (12.46, 1.18) {\textbf{2. Fallback MAC Auth}\hwSub{Printer / IP Phone / IoT}};

      \draw[hw arr] (trm.east) -- (d1x.west);
      \draw[hw arr, ceeGreen!80!black] (d1x.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Yes} (ok1.west);
      \draw[hw arr, fiberAqua!85!black] (d1x.south) |- node[hw lbl, pos=0.72, above=1pt, text=fiberAqua!85!black] {Timeout (No)} (mac.west);

      \hwNoteStrip[hw violet]{10.40, 0.36}{6.28cm}{\textbf{Auth States:} Pre-Auth (DNS/DHCP/Portal) $\to$ Auth (Full) $\vert$ Escape (Server Down).}
    \end{tikzpicture}%
  }%
}

% ---- P06: Free Mobility Architecture (Security Groups + IP-Group + PEP) ------
\newcommand{\tikzFreeMobility}{%
  \cachetikz{camp-free-mobility}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Huawei Free Mobility: Identity-Based Policy Matrix (Consistent Rights Regardless of IP / Location)}

      % Top Controller Box
      \node[hw box, hw blue, minimum width=7.55cm, minimum height=0.62cm] (nce) at (6.90, 2.24)
        {\textbf{iMaster NCE-Campus (Policy Controller \& Auth Server)}\hwSub{1. Auth maps User $\to$ \textbf{Security Group (SG)} \quad $\vert$ \quad 2. Global \textbf{SG-to-SG Policy Matrix} (Permit/Deny/QoS)}};

      % Bottom Devices
      \node[hw dev, hw orange, minimum width=1.55cm, minimum height=0.58cm] (u1) at (1.02, 1.14) {R\&D User\hwSub{SG: R\&D (Any IP)}};
      \node[hw dev, hw green, minimum width=2.15cm, minimum height=0.62cm] (p1) at (4.15, 1.14) {Auth Point / PEP\hwSub{Receives SG via RADIUS}\hwSub{Enforces Src$\to$Dst Matrix}};
      \node[hw dev, hw aqua, minimum width=2.15cm, minimum height=0.62cm] (p2) at (9.65, 1.14) {Remote PEP / Border\hwSub{Subscribes IP-Group Map}\hwSub{Consistent Enforcement}};
      \node[hw dev, hw violet, minimum width=1.65cm, minimum height=0.58cm] (u2) at (12.75, 1.14) {Server / Guest\hwSub{SG: DC / Guest}};

      \draw[hw arr, wireOrange] (u1.east) -- (p1.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (p1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Campus Fabric (VXLAN / L3)} (p2.west);
      \draw[hw arr, ceeViolet] (p2.east) -- (u2.west);

      \draw[hw dasharr, ceeBlue] ([xshift=-2.75cm]nce.south) -- node[hw lbl, left=1pt, text=ceeBlue] {Push Policy + IP-Group} (p1.north);
      \draw[hw dasharr, ceeBlue] ([xshift=2.75cm]nce.south) -- node[hw lbl, right=1pt, text=ceeBlue] {Subscribe IP-Group Table} (p2.north);

      \hwNoteStrip[hw green]{6.90, 0.30}{13.20cm}{\textbf{Key Innovation:} Decouples policy from IP/VLAN! When R\&D user roams from HQ to Branch Wi-Fi, identical SG permissions follow automatically!}
    \end{tikzpicture}%
  }%
}
"""

SEC_CAMPUS_CORE = r"""% ==============================================================================
% sec_campus_core.tex — Pages 2-3 [Arch, Trad]: Campus Arch & Traditional Tech
% ==============================================================================

% ==============================================================================
% PAGE 2 [Arch]: Campus Network Architecture & Huawei CloudCampus Solution
% ==============================================================================
\pageheader[02 Campus Arch]{Campus Network Architecture, Classification \& Huawei CloudCampus Solution}{Small/Mid/Large Scale Tiers, Closed vs Open Campuses, 5-Layer Physical Design \& CloudCampus 3-Pillar Architecture}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Physical 5-Layer Campus vs CloudCampus Autonomous Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCampusArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Campus Network Classification Matrix (Scale, Access \& Service)}
  {%
    \hwTabStyle{7.1}{9.1}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.85cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Categories / Thresholds} & \hdrtext{Characteristics \& Design Pain Points} \\
      \textbf{Scale (Users / NEs)} & \textbf{Small}: $<200$ / $<25$ NEs\\
      & \textbf{Midsize}: $200$--$2000$ / $25$--$100$\\
      & \textbf{Large}: $>2000$ / $>100$ NEs & Small/Mid: dispersed sites, no onsite IT, need fast ZTP \& unified policy. Large: multi-service convergence, automation, AI O\&M. \\ \tabhline
      \textbf{Served Objects} & \textbf{Closed} vs \textbf{Open} & Closed (internal staff): strict NAC + perimeter defense. Open (public/guests): identity auth, Portal, behavior \& threat control. \\ \tabhline
      \textbf{Service Scope} & \textbf{Single} vs \textbf{Multi-Service} & Multi-service campuses carry office, IoT, voice, and guest traffic $\to$ require \textbf{network virtualization (VXLAN VNs)} for isolation. \\ \tabhline
      \textbf{Access Mode} & \textbf{Wired} + \textbf{Wireless (Wi-Fi)} & Modern campuses converge wired + Wi-Fi 6/7 + IoT; RF interference demands continuous AI calibration. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Huawei CloudCampus Solution — 3 Core Characteristics}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CloudCampus Pillar} & \hdrtext{Key Capabilities (Exam Multiple-Choice Favorite!)} \\
      \textbf{1. Full Scenarios} & Covers ALL 3 campus types on one platform: \textbf{Simple-Service} (chain stores, hotels, K-12), \textbf{Multi-Service} (higher ed, gov, large enterprise), and \textbf{Multi-Branch Interconnection} (hybrid WAN). \\ \tabhline
      \textbf{2. Full Lifecycle} & \textbf{Day 0 (Planning)}: WLAN Planner, site/resource planning; \textbf{Day 1--2 (Deploy)}: PnP physical + virtual network + policy automation; \textbf{Day N (O\&M \& Opt)}: experience visibility, fault demarcation, AI radio opt. \\ \tabhline
      \textbf{3. Full Convergence} & \textbf{One Controller (iMaster NCE-Campus)} manages BOTH \textbf{LAN} (wired + wireless + EVPN) AND \textbf{WAN} (IPsec / SD-WAN / EVPN) with unified forwarding-control separation! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Campus Evolution (4 Generations) \& Logical Layers}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Generation / Layer} & \hdrtext{Defining Milestone / Role} \\
      \textbf{Gen 1 $\to$ Gen 4} & \textbf{Gen 1} (late 80s): Hub $\to$ L2 Switch $\vert$ \textbf{Gen 2} (90s): L3 Routed Switch $\vert$ \textbf{Gen 3} (mid-2000s): Wi-Fi + Early SDN $\vert$ \textbf{Gen 4} (Now): \textbf{AI Autonomous Driving} + Intelligent Ultra-Broadband. \\ \tabhline
      \textbf{4 Logical Layers} & \textbf{1. Access Terminals} $\to$ \textbf{2. Campus Data Network} $\to$ \textbf{3. NMS + Security Platform} (APT isolation) $\to$ \textbf{4. Service Application Platform} (LBS, IoT, Big Data). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [Trad]: Traditional Campus Technologies — VLAN, WLAN, HA & O&M
% ==============================================================================
\pageheader[03 Traditional Tech]{Traditional Campus Technologies: Voice VLAN, WLAN Archs, HA, NQA \& Telemetry}{VLAN Assignment, OUI vs LLDP Voice VLAN, 6 WLAN Architectures, MSTP+VRRP, NQA Tracking, DHCP Opt 43/148 \& Telemetry}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Voice VLAN, MSTP+VRRP Convergence \& NQA/Telemetry Loops}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzTradCampusTech}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{WLAN Network Architectures (6 Huawei Campus Modes)}
  {%
    \hwTabStyle{7.1}{9.0}{1.32}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{WLAN Mode} & \hdrtext{Target Scenario} & \hdrtext{Management \& Key Characteristics} \\
      \textbf{Fat AP} & Home / Mini-store & Standalone per-AP config; basic features, low cost. \\ \tabhline
      \textbf{AC + Fit AP} & Mid / Large Enterprise & Unified AC control via CAPWAP; requires skilled O\&M staff. \\ \tabhline
      \textbf{Cloud AP} & Small / Mid Enterprise & Managed by \textbf{iMaster NCE-Campus}; zero-touch PnP, low IT skill needed. \\ \tabhline
      \textbf{Native AC} & Large CloudCampus & AC integrated inside Core/Agg switch (wired+wireless convergence!). \\ \tabhline
      \textbf{Leader AP} & Small / Micro Office & One AP manages a small group of APs with basic roaming (no AC!). \\ \tabhline
      \textbf{Agile Distributed} & Hotels / Dorms / Wards & \textbf{Central AP + Remote Units (RUs)}; dense room coverage, works in Fat/Fit/Cloud! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{VLAN Assignment (5 Methods) \& Voice VLAN Modes}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Technology} & \hdrtext{Selection Criteria \& Identification Logic} \\
      \textbf{5 VLAN Assignments} & \textbf{Interface} (fixed devices) $\vert$ \textbf{MAC} (small mobile NICs) $\vert$ \textbf{IP Subnet} (high mobility, low sec) $\vert$ \textbf{Protocol} (multi-suite) $\vert$ \textbf{Policy} (MAC+IP+IF combos). \\ \tabhline
      \textbf{Voice VLAN (OUI)} & For \textbf{untagged / VLAN-0} IP phones: switch ANDs Src MAC with OUI mask (\cmd{voice-vlan mac-address}) $\to$ tags Voice VLAN + raises QoS priority! \\ \tabhline
      \textbf{Voice VLAN (VID)} & For \textbf{tagged} IP phones: phone discovers Voice VLAN ID via \textbf{LLDP} $\to$ sends tagged frames; PC stays untagged on PVID! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Campus Reliability (NQA/VRRP/Stack) \& Management Protocols}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / Tool} & \hdrtext{Role in Campus & CloudCampus Integration} \\
      \textbf{HA Triad} & \textbf{MSTP + VRRP} (per-VLAN root/master load-balancing) + \textbf{Eth-Trunk} (link HA) + \textbf{iStack} (fixed) / \textbf{CSS} (modular chassis HA). \\ \tabhline
      \textbf{NQA + Track} & Built-in active probe (ICMP/TCP/UDP/HTTP/DNS/DHCP/LSP jitter, delay, loss) linked via \textbf{Track} to VRRP, Static Routes, PBR, IF Backup. \\ \tabhline
      \textbf{DHCP Opt 43 / 148} & \textbf{Option 43}: tells Fit APs AC IP. \textbf{Option 148}: tells switches/ARs/APs \textbf{iMaster NCE-Campus IP/port \& NETCONF status} for PnP! \\ \tabhline
      \textbf{LLDP / NETCONF / Telemetry} & \textbf{LLDP (802.1ab)}: reports L2 neighbors to NCE for topology restore. \textbf{NETCONF}: config delivery. \textbf{Telemetry}: sub-second streaming push! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_NAC_MOB = r"""% ==============================================================================
% sec_nac_mob.tex — Pages 4-6 [NAC1, NAC2, FreeMob]: NAC & Free Mobility
% ==============================================================================

% ==============================================================================
% PAGE 4 [NAC1]: Network Admission Control (NAC) & 802.1X Deep Dive
% ==============================================================================
\pageheader[04 NAC \& 802.1X]{Network Admission Control I: NAC Architecture, 802.1X \& RADIUS Attributes}{3-Role NAC Model, EAPoL Mechanics, EAP Relay vs EAP Termination, RADIUS 1812/1813/CoA \& Huawei Authorization Attributes}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{IEEE 802.1X Authentication \& RADIUS Authorization Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNacDotOneX}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{EAP Relay vs EAP Termination (802.1X Server Interaction)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{4.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{EAP Relay (Default / Recommended)} & \hdrtext{EAP Termination} \\
      \textbf{Encapsulation} & NAS encapsulates EAP directly into RADIUS (\textbf{EAPoR}) transparently & NAS terminates EAP locally and sends standard \textbf{PAP / CHAP} to RADIUS \\ \tabhline
      \textbf{Supported Methods} & \textbf{ALL EAP types}: EAP-MD5, \textbf{PEAP}, \textbf{EAP-TLS}, EAP-TTLS & Limited to \textbf{PAP / CHAP} only (NO PEAP or certificate EAP-TLS!) \\ \tabhline
      \textbf{NAS Load \& Sec} & Lower NAS parsing; end-to-end TLS tunnel between Client \& RADIUS & Higher NAS work; RADIUS server does not need EAP support \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{802.1X Port Model: \normalfont Logical port splits into \textbf{Uncontrolled Port} (always open for EAPoL only) and \textbf{Controlled Port} (opens for user data ONLY after Access-Accept!).}
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Mandatory RADIUS Authorization Attributes (Lab 1 Exam Trap!)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{RADIUS Attribute} & \hdrtext{Exact Value \& Huawei NAS Enforcement} \\
      \textbf{\cmd{Filter-Id}} & Delivers \textbf{Dynamic ACL ID} (e.g., \cmd{3005}) OR \textbf{UCL User Group}! \trap{If ACL ID does not exist locally, AR treats it as a user group; if neither exists, auth FAILS!} \\ \tabhline
      \textbf{\cmd{Tunnel-Type}} & \textbf{MUST = \cmd{13}} (\cmd{VLAN}) — required for dynamic VLAN! \\ \tabhline
      \textbf{\cmd{Tunnel-Medium-Type}} & \textbf{MUST = \cmd{6}} (\cmd{802}) — required for dynamic VLAN! \\ \tabhline
      \textbf{\cmd{Tunnel-Private-Group-ID}} & Dynamic \textbf{VLAN ID} (e.g., \cmd{300}) or VLAN description. \trap{VLAN 300 \& ACL 3005 MUST be pre-created on NAS!} \\ \tabhline
      \textbf{\cmd{HW-Domain-Name}} & Huawei VSA carrying user's AAA authentication domain (\cmd{auth}). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Huawei VRP 802.1X \& RADIUS Template CLI (Lab 1)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact VRP Configuration Block} \\
      \textbf{1. RADIUS Tpl} & \cmd{radius-server template t1} $\to$ \cmd{radius-server shared-key cipher Huawei@123}\\
      & \cmd{radius-server authentication 172.21.4.253 1812 source ip-address 67.0.0.2}\\
      & \cmd{radius-server accounting 172.21.4.253 1813 source ip-address 67.0.0.2} \\ \tabhline
      \textbf{2. AAA Domain} & \cmd{aaa} $\to$ \cmd{authentication-scheme s2} (\cmd{radius}) + \cmd{accounting-scheme s2} (\cmd{realtime 5})\\
      & \cmd{domain auth} $\to$ bind schemes + \cmd{radius-server t1} \\ \tabhline
      \textbf{3. 802.1X Prof} & \cmd{dot1x-access-profile name d1} $\vert$ \cmd{authentication-profile name p1}\\
      & \cmd{dot1x-access-profile d1} $\vert$ \cmd{access-domain auth force} $\vert$ \cmd{[IF] authentication-profile p1} \\ \tabhline
      \textbf{4. Test \& Debug} & \cmd{test-aaa dot1x Huawei@123 radius-template t1 chap} $\vert$ \cmd{display access-user detail} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 5 [NAC2]: MAC Auth, Portal Auth, Hybrid Bypass & Escape Domains
% ==============================================================================
\pageheader[05 MAC/Portal/Hyb]{Network Admission Control II: MAC Auth, Portal, Hybrid Bypass \& Domains}{MAC Auth Username Formats, Portal 2.0 vs HACA, 802.1X+MAC Bypass Sequence, Pre/Post-Auth/Escape Domains \& Lab 1 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Portal Authentication (2.0 vs HACA) \& Hybrid 802.1X+MAC Bypass}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNacPortalBypass}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{NAC 3-Mode Comparison Matrix (Exam Scenario Selection)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} M{2.55cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{802.1X Auth} & \hdrtext{MAC Auth} & \hdrtext{Portal (Web) Auth} \\
      \textbf{Client Software} & Needs 802.1X supplicant & \textbf{None (Dumb terminals!)} & Browser only (Zero install) \\ \tabhline
      \textbf{Security Level} & \textbf{Highest} (L2 block + EAP) & Medium (MAC spoofable) & Medium-High (L3 HTTP/HTTPS) \\ \tabhline
      \textbf{Best Scenario} & Corporate PCs / laptops & \textbf{Printers, IP phones, cameras, IoT} & \textbf{Guests, BYOD, visitors} \\ \tabhline
      \textbf{Auth Trigger} & EAPoL packet (L2) & 1st DHCP / ARP / IP packet & 1st HTTP/HTTPS request (L3) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Access Control Domains \& Bypass / Escape Resilience}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Domain / Mode} & \hdrtext{Exact Rights \& Failover Behavior} \\
      \textbf{Pre-Auth Domain} & Minimal rights BEFORE login: permits only \textbf{DHCP, DNS, Portal server, and remediation/patch server} (via Free-Rule / Pre-Auth ACL). \\ \tabhline
      \textbf{Auth Domain} & Normal service access after RADIUS Access-Accept (dynamic VLAN, ACL, Security Group / UCL). \\ \tabhline
      \textbf{Auth-Fail Domain} & Restricted isolation/guest VLAN assigned if credentials fail (optional). \\ \tabhline
      \textbf{Escape (Server Down)} & \cmd{authentication event server-dead action authorize}: grants temporary fallback VLAN/ACL when RADIUS is unreachable; re-auths when server recovers! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{MAC Auth \& Hybrid Bypass VRP CLI (Lab 1 Reference)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mode} & \hdrtext{Huawei VRP Commands} \\
      \textbf{MAC Format} & Default MAC username = \textbf{NO hyphens} (\cmd{286ed48a1345})! Match NCE hyphen format via:\\
      & \cmd{mac-access-profile name m1} $\to$ \cmd{mac-authen username macaddress format with-hyphen} \\ \tabhline
      \textbf{Hybrid Bypass} & \cmd{authentication-profile name p3} $\to$ \cmd{dot1x-access-profile d1}\\
      & \cmd{mac-access-profile m1} $\vert$ \cmd{access-domain auth force}\\
      & \cmd{authentication dot1x-mac-bypass} (Tries 802.1X FIRST $\to$ falls back to MAC!) \\ \tabhline
      \textbf{Force Cut User} & \cmd{[aaa] cut access-user user-id 1096} $\vert$ \cmd{display access-user} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [FreeMob]: Free Mobility (Security Groups, Policy Matrix & PEP Modes)
% ==============================================================================
\pageheader[06 Free Mobility]{Free Mobility: Identity-Based Security Groups, Policy Matrix \& PEP Design}{Decoupling Policy from IP/VLAN, Security Group (UCL) Mapping, IP-Group Subscriptions, PEP Deployment Modes \& Enforcement Rules}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Huawei Free Mobility Architecture (Security Groups + IP-Group + PEP)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzFreeMobility}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core Free Mobility Concepts \& Policy Execution Logic}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Free Mobility Term} & \hdrtext{Exact Function in Huawei CloudCampus} \\
      \textbf{Security Group (SG)} & Logical identity group (e.g., \cmd{R\&D}, \cmd{Finance}, \cmd{Guest}, \cmd{Server}) replacing rigid IP-based ACLs. Assigned dynamically on login (802.1X/MAC/Portal) or statically (for servers via IP/subnet). \\ \tabhline
      \textbf{Policy Control Matrix} & 2D grid on iMaster NCE-Campus defining \textbf{Source SG $\to$ Destination SG} permissions (\cmd{Permit} / \cmd{Deny} / \cmd{QoS / CAR}) once for the entire campus! \\ \tabhline
      \textbf{IP-Group Entry} & Dynamic binding table (\cmd{User IP $\leftrightarrow$ Security Group}) maintained on iMaster NCE-Campus and pushed to subscribing PEPs via NETCONF/HTTP2. \\ \tabhline
      \textbf{Auth vs Policy Point} & \textbf{Authentication Point}: where NAC runs (Access/Edge/AC). \textbf{Policy Enforcement Point (PEP)}: where SG-to-SG UCL rules execute (can be co-located or separated!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{PEP Deployment Modes (Where Policy Enforces)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{PEP Placement} & \hdrtext{Behavior, Subscription Scope \& Best Fit} \\
      \textbf{Source (Ingress) PEP} & Enforces policy closest to source user (blocks unauthorized traffic immediately before crossing fabric!). Must subscribe to \textbf{Destination SG IP-Group} entries. \\ \tabhline
      \textbf{Destination (Egress) PEP} & Enforces near target servers/egress (e.g., Border/DC switch); must subscribe to \textbf{Source SG IP-Group} entries (e.g., when access switches lack UCL hardware!). \\ \tabhline
      \textbf{Centralized PEP} & Single Core / Border / Firewall enforces all inter-VN or North-South SG policies (simplifies subscription, but east-west traffic must hairpin through core). \\ \tabhline
      \textbf{Static vs Dynamic SG} & \textbf{Dynamic}: users authenticated via NAC (auto-updated on roam/logout). \textbf{Static}: DC servers / printers mapped by static IP/subnet on NCE-Campus. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Free Mobility Deployment Workflow (iMaster NCE-Campus)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Configuration Sequence (Lab 4.2.7)} \\
      \textbf{1. Create SGs} & Define Security Groups (e.g., \cmd{Employee}, \cmd{Guest}, \cmd{Server\_DC}) + static IP-Group bindings for non-auth servers. \\ \tabhline
      \textbf{2. Bind Auth} & In Authorization Result, attach target \textbf{Security Group} (delivered via RADIUS on login!). \\ \tabhline
      \textbf{3. Matrix \& PEP} & Configure Src SG $\to$ Dst SG rules in Policy Control Matrix $\to$ select Enforcement Devices (Edge / Border / Core) $\to$ \textbf{Deploy}! \\ \tabhline
      \textbf{4. Verify CLI} & \cmd{display ucl-group all} $\vert$ \cmd{display security-group ip-group} $\vert$ \cmd{display traffic-policy applied-record} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 07-20) so 20-page build passes -----
MACROS_VXLAN_VIRT = "% macros_vxlan_virt.tex — Populated in Phase 2 (Pages 07-13)\n"
MACROS_BRANCH_OPS = "% macros_branch_ops.tex — Populated in Phase 3 (Pages 14-20)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_VXLAN_EVPN = "\n\\clearpage\n\n".join([
    make_stub_page(7, "VXLAN Basics", "VXLAN Technology I: Encapsulation, BD/VNI, NVE \\& Static Tunnel (Lab 2.1)", "Phase 2 Pending"),
    make_stub_page(8, "VXLAN Gateways", "VXLAN Technology II: Centralized vs Distributed Gateways (Lab 2.2)", "Phase 2 Pending"),
    make_stub_page(9, "BGP EVPN Ctrl", "BGP EVPN I: Control Plane, Route Types 2/3/5 \\& RD/RT Planning", "Phase 2 Pending"),
    make_stub_page(10, "EVPN Forward", "BGP EVPN II: Symmetric IRB Forwarding, ARP Suppression \\& Lab 2.3 CLI", "Phase 2 Pending"),
])

SEC_VIRT_CAMPUS = "\n\\clearpage\n\n".join([
    make_stub_page(11, "Virt Campus Arch", "Campus Virtualization I: Underlay, Fabric, Overlay VNs \\& Device Roles", "Phase 2 Pending"),
    make_stub_page(12, "Auto Deploy", "Campus Virtualization II: Option 148 PnP, Auto-Underlay \\& VN Interworking", "Phase 2 Pending"),
    make_stub_page(13, "Large/Mid Lab 4", "Large \\& Medium Virtualized Campus Deployment Playbook (Lab 4)", "Phase 2 Pending"),
])

SEC_SM_BRANCH_WLAN = "\n\\clearpage\n\n".join([
    make_stub_page(14, "Small/Mid Lab 5", "Small \\& Medium Cloud-Managed Campus Deployment (Lab 5)", "Phase 3 Pending"),
    make_stub_page(15, "Multi-Branch", "Campus Multi-Branch Interconnection: GRE, IPsec \\& DSVPN/NHRP (Lab 3)", "Phase 3 Pending"),
    make_stub_page(16, "Campus WLAN+", "Campus WLAN Planning, Native AC, 802.11k/v/r Roaming \\& Smart RF", "Phase 3 Pending"),
])

SEC_OM_DESIGN = "\n\\clearpage\n\n".join([
    make_stub_page(17, "NCE-Campus O\\&M", "iMaster NCE-Campus O\\&M: APIs, Upgrades, Alarms \\& Config Consistency", "Phase 3 Pending"),
    make_stub_page(18, "CampusInsight", "CampusInsight Intelligent O\\&M: Telemetry, 7-Dim AI Scoring \\& Playback", "Phase 3 Pending"),
    make_stub_page(19, "AI Fault Locating", "CampusInsight Fault Demarcation Trees \\& Predictive RF Optimization", "Phase 3 Pending"),
    make_stub_page(20, "Campus Design", "End-to-End Campus Network Design Matrix \\& H12-841 Exam Playbook", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_campus_nac.tex": MACROS_CAMPUS_NAC,
    "macros_vxlan_virt.tex": MACROS_VXLAN_VIRT,
    "macros_branch_ops.tex": MACROS_BRANCH_OPS,
    "sec_campus_core.tex": SEC_CAMPUS_CORE,
    "sec_nac_mob.tex": SEC_NAC_MOB,
    "sec_vxlan_evpn.tex": SEC_VXLAN_EVPN,
    "sec_virt_campus.tex": SEC_VIRT_CAMPUS,
    "sec_sm_branch_wlan.tex": SEC_SM_BRANCH_WLAN,
    "sec_om_design.tex": SEC_OM_DESIGN,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
