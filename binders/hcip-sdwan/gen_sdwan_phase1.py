#!/usr/bin/env python3
r"""
gen_sdwan_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-07)
Huawei HCIP-Datacom-SD-WAN Planning and Deployment V1.0 (H12-851)
20 Pages (10 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-sdwan
    cd ~/Projects/huawei/binders/hcip-sdwan
    python3 gen_sdwan_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-SD-WAN V1.0 (H12-851) Field \& Exam Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-SD-WAN Planning and Deployment V1.0 (H12-851)}
\newcommand{\hwBinderRev}{HCIP-Datacom-SD-WAN V1.0 (H12-851) Field \& Exam Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/WANScen,3/SDWAN1,4/GRE,5/IPsec1,6/IPsec2,7/QoS1,8/QoS2,9/HA1,10/HA2,%
  11/SDWArch,12/SDWDep,13/SDWNet,14/SDWApp,15/SDWOpt,16/SDWCloud,17/SDWSec,18/SDWOM,19/SDWPlan,20/SDWPrac%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom-SD-WAN V1.0 (H12-851)
EXPECTED_PAGES := 20
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom-SD-WAN V1.0 (H12-851) Field & Exam Binder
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

\input{macros_wan_vpn_qos}
\input{macros_ha_sdwcore}
\input{macros_sdwexp_ops}

\begin{document}

\input{sec_index}         % Pg 01 [Idx] Clickable 20-sheet directory, 5-Lab stack & defaults
\clearpage
\input{sec_wan_sdwan}     % Pg 02-03 [WANScen, SDWAN1] WAN Scenarios & Huawei SD-WAN Overview
\clearpage
\input{sec_gre_ipsec}     % Pg 04-06 [GRE, IPsec1-2] GRE, IPsec & GRE over IPsec (Labs 1-2)
\clearpage
\input{sec_qos_hqos}      % Pg 07-08 [QoS1-2] MQC, Policing, Shaping, WRED & HQoS (Lab 3)
\clearpage
\input{sec_ha_spr}        % Pg 09-10 [HA1-2] VRRP, BFD, NQA, IF Backup & SPR (Lab 4)
\clearpage
\input{sec_sdwan_core}    % Pg 11-13 [SDWArch, SDWDep, SDWNet] NCE-WAN, ZTP & Overlay (Lab 5)
\clearpage
\input{sec_sdwan_exp}     % Pg 14-16 [SDWApp, SDWOpt, SDWCloud] App-ID, Steering, A-FEC & Cloud
\clearpage
\input{sec_sdwan_ops}     % Pg 17-20 [SDWSec, SDWOM, SDWPlan, SDWPrac] Sec, O&M, Plan & Practice

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 20-Sheet Directory & H12-851 Defaults
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-SD-WAN V1.0 (H12-851) Field \& Exam Reference Binder}{Clickable 20-Sheet Directory, 5-Lab Hardware Stack (AR6120 / S5731), SD-WAN Defaults \& Monorepo Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 20-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.8}{8.5}{1.44}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.25cm} L K{1.34cm} M{2.35cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core H12-851 Topics, Protocols \& AR6120 VRP CLI} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 20-sheet directory, 5-lab map, SD-WAN defaults \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{WAN Scenarios} & Bare Fiber/SDH/MSTP/MPLS vs Access (L2TP), Intranet \& SSL VPN & \dombadge{ceeBlue}{WAN} & \cmd{sec\_wan\_sdwan} \\ \dirhline
      \dirlink{3}{SD-WAN Overview} & SDN 3 layers, Core Values, CPU+NP, Enterprise/MSP/Carrier models & \dombadge{ceeBlue}{SD-WAN} & \cmd{sec\_wan\_sdwan} \\ \grprule
      \dirlink{4}{GRE Technology} & Proto 47 encap, Keepalive (5s/3), GRE Key \& Checksum (Lab 1) & \dombadge{ceeViolet}{GRE} & \cmd{sec\_gre\_ipsec} \\ \dirhline
      \dirlink{5}{IPsec VPN Core} & AH vs ESP, Transport/Tunnel, IKEv1/v2, NAT-T 4500 (Lab 2.1) & \dombadge{ceeViolet}{IPSEC} & \cmd{sec\_gre\_ipsec} \\ \dirhline
      \dirlink{6}{GRE over IPsec} & \cmd{ipsec profile} on Tunnel IF, ACL vs Tunnel, DSVPN (Lab 2.2) & \dombadge{ceeViolet}{IPSEC} & \cmd{sec\_gre\_ipsec} \\ \grprule
      \dirlink{7}{QoS MQC/CAR/GTS} & 802.1p$\to$DSCP remark, GTS shaping, CAR policing (Lab 3.1--3.3) & \dombadge{wireOrange}{QoS} & \cmd{sec\_qos\_hqos} \\ \dirhline
      \dirlink{8}{WRED \& HQoS} & WRED DSCP drop profiles, PQ/WFQ, 3-level nested HQoS (Lab 3.4--5) & \dombadge{wireOrange}{HQoS} & \cmd{sec\_qos\_hqos} \\ \grprule
      \dirlink{9}{HA I: VRRP} & Priority, Uplink Track, Preempt Delay, Dual-Group LB (Lab 4.1) & \dombadge{ceeGreen}{HA} & \cmd{sec\_ha\_spr} \\ \dirhline
      \dirlink{10}{HA II: BFD/NQA/SPR} & BFD, NQA, IF Backup, Floating Routes \& Smart Policy Routing (4.2--5) & \dombadge{ceeGreen}{HA/SPR} & \cmd{sec\_ha\_spr} \\ \grprule
      \dirlink{11}{SD-WAN Arch} & NCE-WAN, RR/vRR, CPE/vCPE, IWG, PoP \& Control/Data Planes & \dombadge{fiberAqua}{ARCH} & \cmd{sec\_sdwan\_core} \\ \dirhline
      \dirlink{12}{ZTP \& Tenancy} & Email/USB/DHCP/ESN ZTP, MSP/Tenant planning, Cluster (Lab 5.1--3) & \dombadge{fiberAqua}{ZTP} & \cmd{sec\_sdwan\_core} \\ \dirhline
      \dirlink{13}{Overlay Net} & Hub-Spoke, Full/Partial Mesh, Multi-PoP, Dual-CPE Interlink (Lab 5.4) & \dombadge{fiberAqua}{NET} & \cmd{sec\_sdwan\_core} \\ \grprule
      \dirlink{14}{App-ID \& Steer} & SA 6000+/FPI/Custom, SLA/BW (80\%--50\%) steering (Lab 5.5) & \dombadge{wireBrown}{EXP} & \cmd{sec\_sdwan\_exp} \\ \dirhline
      \dirlink{15}{WAN Opt \& A-FEC} & Adaptive FEC (20\% loss recovery), Packet Duplication, SD-WAN HQoS & \dombadge{wireBrown}{OPT} & \cmd{sec\_sdwan\_exp} \\ \dirhline
      \dirlink{16}{Cloud Interconn} & Public Cloud IaaS vCPE/VPC \& SaaS Local Breakout / Acceleration & \dombadge{wireBrown}{CLOUD} & \cmd{sec\_sdwan\_exp} \\ \grprule
      \dirlink{17}{SD-WAN Security} & Control DTLS/NETCONF, Data IPsec, Branch FW/IPS/URL/AV, VAS Chain & \dombadge{withdrawnred}{SEC} & \cmd{sec\_sdwan\_ops} \\ \dirhline
      \dirlink{18}{Intelligent O\&M} & NCE-WAN 45+ views, Site/Link/App dashboards, Fault tools (Lab 5.6) & \dombadge{withdrawnred}{O\&M} & \cmd{sec\_sdwan\_ops} \\ \dirhline
      \dirlink{19}{SD-WAN Planning} & Site sizing, CPE/RR/IWG placement, Underlay/Overlay/HA planning & \dombadge{headerbg}{PLAN} & \cmd{sec\_sdwan\_ops} \\ \dirhline
      \dirlink{20}{Practice \& Traps} & End-to-End Multi-Branch SD-WAN Practice \& Top H12-851 Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_sdwan\_ops} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{H12-851 V1.0 5-Lab Curriculum \& Hardware Stack}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.80cm} K{1.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Lab Module} & \hdrtext{Focus} & \hdrtext{Key Experimental Tasks} \\
      \textbf{Lab 1: GRE} & CLI & Basic GRE, Keepalive, Key \& Checksum \\ \tabhline
      \textbf{Lab 2: IPsec} & CLI & IKEv1 Main Mode, ACL Policy, GRE/IPsec \\ \tabhline
      \textbf{Lab 3: QoS/HQoS} & CLI & MQC Remark, GTS, CAR, WRED, Nested HQoS \\ \tabhline
      \textbf{Lab 4: HA \& SPR} & CLI & VRRP, BFD, NQA, IF Backup, Floating, SPR \\ \tabhline
      \textbf{Lab 5: NCE-WAN} & GUI & Tenancy, Design, ZTP, Site, Policy \& O\&M \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{V1.0 Lab Stack: \normalfont \textbf{NetEngine AR6120 (V300R019C10+)} + \textbf{CloudEngine S5731-H48T4XC (V200R019C00+)} + \textbf{iMaster NCE-WAN}.}

  \vspace{6pt}
  \sectitle[wireOrange]{SD-WAN High-Frequency Numbers \& Defaults}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / Feature} & \hdrtext{Default Value / Key Benchmark} \\
      \textbf{GRE Keepalive} & Period = \textbf{5\,s}, Retry = \textbf{3} (IP Proto \textbf{47}; Key = digits only!) \\ \tabhline
      \textbf{IPsec / IKE Ports} & IKE = \textbf{UDP 500}; NAT-T = \textbf{UDP 4500}; ESP = \textbf{50}; AH = \textbf{51} \\ \tabhline
      \textbf{App Identification} & \textbf{6,000+} apps (SA + FPI + Custom 5-tuple/URL/DSCP) \\ \tabhline
      \textbf{BW Steering Gate} & Switchover at \textbf{$>80\%$} primary BW $\vert$ Switchback at \textbf{$<50\%$}! \\ \tabhline
      \textbf{Huawei A-FEC} & Recovers up to \textbf{20\% video packet loss} (no frame freezing!) \\ \tabhline
      \textbf{5G CPE Uplink} & Up to \textbf{230\,Mbps UL / 2\,Gbps DL}; NSA/SA dual-mode \\ \tabbottomrule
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

MACROS_WAN_VPN_QOS = r"""% ==============================================================================
% macros_wan_vpn_qos.tex — Shared hw_tikz Diagrams for Pages 02-07 (WAN/VPN/QoS)
% ==============================================================================

% ---- P02: Enterprise WAN Interconnection Modes (Private Line vs VPN Matrix) --
\newcommand{\tikzWanCompare}{%
  \cachetikz{sdw-wan-compare}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Hybrid Enterprise WAN Links
      \hwPane{0.00, 0.00}{6.75, 3.05}{ceeBlue}{Enterprise WAN Interconnection Modes (Private Line vs Internet)}

      \node[hw dev, hw blue, minimum width=1.45cm, minimum height=0.62cm] (hq) at (1.02, 1.66) {HQ / DC\hwSub{Core Apps}};
      \node[hw box, hw orange, minimum width=2.25cm, minimum height=0.46cm] (pl) at (3.42, 2.28) {\textbf{Transmission Private Line}\hwSub{Bare Fiber / SDH / MSTP / WDM}};
      \node[hw box, hw violet, minimum width=2.25cm, minimum height=0.46cm] (mp) at (3.42, 1.66) {\textbf{Carrier MPLS VPN}\hwSub{L2VPN / L3VPN (Primary)}};
      \node[hw box, hw green, minimum width=2.25cm, minimum height=0.46cm] (in) at (3.42, 1.04) {\textbf{Internet + 4G/5G}\hwSub{IPsec / GRE / DSVPN / SSL}};
      \node[hw dev, hw aqua, minimum width=1.42cm, minimum height=0.62cm] (br) at (5.80, 1.66) {Branches\hwSub{Mobile / Sites}};

      \draw[hw link, wireOrange] (hq.east) -- (pl.west);
      \draw[hw link, wireOrange] (pl.east) -- (br.west);
      \draw[hw link, ceeViolet] (hq.east) -- (mp.west);
      \draw[hw link, ceeViolet] (mp.east) -- (br.west);
      \draw[hw link, ceeGreen!80!black] (hq.east) -- (in.west);
      \draw[hw link, ceeGreen!80!black] (in.east) -- (br.west);

      \hwNoteStrip[hw blue]{3.38, 0.34}{6.25cm}{\textbf{Cost vs SLA:} Bare Fiber $>$ SDH/MSTP $>$ MPLS VPN $>$ Internet + VPN.}

      % Right Pane: 3 Enterprise VPN Categories by Usage
      \hwPane{7.05, 0.00}{13.80, 3.05}{ceeViolet}{Enterprise Internet VPN Classification by Service Usage}

      \node[hw box, hw blue, minimum width=1.95cm, minimum height=1.35cm] (v1) at (8.22, 1.68)
        {\textbf{1. Access VPN}\hwSub{(VPDN / Dial-Up)}\hwSub{L2TP over IPsec}\hwSub{PPTP / L2F (Old)}};
      \node[hw box, hw green, minimum width=1.95cm, minimum height=1.35cm] (v2) at (10.42, 1.68)
        {\textbf{2. Intranet VPN}\hwSub{(Site-to-Site GW)}\hwSub{GRE / IPsec}\hwSub{DSVPN / A2A}};
      \node[hw box, hw orange, minimum width=1.95cm, minimum height=1.35cm] (v3) at (12.62, 1.68)
        {\textbf{3. Extranet VPN}\hwSub{(Partners/Mobile)}\hwSub{SSL VPN (TCP 443)}\hwSub{Clientless Web}};

      \hwNoteStrip[hw violet]{10.42, 0.34}{6.25cm}{\textbf{SSL VPN Modes:} Web Proxy $\vert$ File Sharing $\vert$ Port Forward $\vert$ Net Extension.}
    \end{tikzpicture}%
  }%
}

% ---- P03: SDN 3-Layer Architecture & Huawei SD-WAN Hybrid Overlay ------------
\newcommand{\tikzSdwanArch}{%
  \cachetikz{sdw-overview-arch}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: ONF 3-Layer SDN Architecture
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeBlue}{ONF 3-Layer SDN Architecture \& Huawei SD-WAN Mapping}

      \node[hw box, hw violet, minimum width=5.95cm, minimum height=0.52cm] (l3) at (3.32, 2.30)
        {\textbf{Service / Application Layer:} OSS/BSS, Self-Service Portal, VAS Store};
      \node[hw box, hw blue, minimum width=5.95cm, minimum height=0.56cm] (l2) at (3.32, 1.54)
        {\textbf{Control Layer (iMaster NCE-WAN + RR):} Centralized Orchestration};
      \node[hw box, hw green, minimum width=5.95cm, minimum height=0.52cm] (l1) at (3.32, 0.78)
        {\textbf{Infrastructure Layer:} AR CPE (CPU+NP), vCPE, SD-WAN Gateway (IWG)};

      \draw[hw biarr, ceeViolet] (l3.south) -- node[hw lbl, right=2pt, text=ceeViolet] {Northbound: RESTful API} (l2.north);
      \draw[hw biarr, ceeGreen!80!black] (l2.south) -- node[hw lbl, right=2pt, text=ceeGreen!80!black] {Southbound: NETCONF / BGP / DTLS / HTTP2} (l1.north);

      \hwNoteStrip[hw blue]{3.32, 0.24}{6.15cm}{Decouples Control \& Forwarding $\to$ intent-driven, zero-touch branch rollout!}

      % Right Pane: Hybrid WAN Underlay vs Multi-VN IP Overlay
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Hybrid WAN Underlay + Flexible Multi-VN IP Overlay}

      \node[hw box, hw violet, minimum width=6.15cm, minimum height=0.46cm] (ov1) at (10.38, 2.32)
        {\textbf{Overlay VN 1 (Production / Voice)} + \textbf{Overlay VN 2 (OA / Guest)}};
      \node[hw dev, hw blue, minimum width=1.60cm, minimum height=0.62cm] (c1) at (7.98, 1.24) {Branch CPE\hwSub{Hybrid Links}};
      \node[hw box, hw orange, minimum width=2.25cm, minimum height=0.92cm] (ul) at (10.38, 1.24)
        {\textbf{Hybrid Underlay}\hwSub{MPLS Private Line}\hwSub{Internet Broadband}\hwSub{4G / 5G LTE}};
      \node[hw dev, hw green, minimum width=1.60cm, minimum height=0.62cm] (c2) at (12.78, 1.24) {HQ / Cloud\hwSub{Hub / vCPE}};

      \draw[hw biarr, wireOrange] (c1.east) -- (ul.west);
      \draw[hw biarr, wireOrange] (ul.east) -- (c2.west);
      \draw[hw dasharr, ceeViolet, line width=0.85pt] (c1.north) |- (ov1.west);
      \draw[hw dasharr, ceeViolet, line width=0.85pt] (ov1.east) -| (c2.north);

      \hwNoteStrip[hw green]{10.38, 0.30}{6.35cm}{\textbf{4 Core Values:} Powerful Interconnect $\vert$ Optimal Experience $\vert$ High Perf $\vert$ Easy O\&M.}
    \end{tikzpicture}%
  }%
}

% ---- P04: GRE Encapsulation Header (Proto 47) & Keepalive/Key Flow (Lab 1) ---
\newcommand{\tikzGreEncap}{%
  \cachetikz{sdw-gre-encap}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{GRE (Generic Routing Encapsulation — IP Protocol 47) Frame Anatomy \& Keepalive/Key Check (Lab 1)}

      % Top Strip: GRE Encapsulation Packet
      \node[hw seg, hw muted, minimum width=1.55cm] (g1) at (1.00, 2.26) {L2 Header\hwSub{Eth / PPP}};
      \node[hw seg, hw blue, minimum width=2.45cm] (g2) at (3.00, 2.26) {Outer Delivery IP (20B)\hwSub{Src/Dst Tun $\vert$ \textbf{Proto 47}}};
      \node[hw seg, hw violet, minimum width=3.15cm] (g3) at (5.80, 2.26) {GRE Header (4--12 B)\hwSub{\cmd{C} $\vert$ \cmd{K} $\vert$ Proto Type $\vert$ [Cksum] $\vert$ [Key]}};
      \node[hw seg, hw green, minimum width=2.55cm] (g4) at (8.65, 2.26) {Inner Passenger IP\hwSub{IPv4 / IPv6 / Multicast}};
      \node[hw seg, hw orange, minimum width=2.55cm] (g5) at (11.20, 2.26) {Payload Data\hwSub{TCP/UDP/OSPF/RIP}};
      \node[hw lbl, text=withdrawnred, anchor=west] at (12.55, 2.26) {+24B};

      % Bottom: Lab 1 Spoke <-> Hub GRE Tunnel
      \node[hw dev, hw orange, minimum width=2.35cm, minimum height=0.58cm] (sp) at (2.10, 1.15)
        {Spoke (AR)\hwSub{GE0/0/0: 20.1.1.1}\hwSub{Tun0/0/1: 40.1.1.1/24}};
      \node[hw dev, hw blue, minimum width=2.35cm, minimum height=0.58cm] (hb) at (11.70, 1.15)
        {Hub (AR)\hwSub{GE0/0/0: 20.1.1.2}\hwSub{Tun0/0/1: 40.1.1.2/24}};

      \draw[hw biarr, ceeViolet, line width=0.95pt] (sp.east) --
        node[hw lbl, above=1.5pt, text=ceeViolet] {GRE Tunnel (\cmd{gre key 123} + \cmd{gre checksum})}
        node[hw lbl, below=1.5pt, text=ceeGreen!80!black] {Keepalive: Period 5\,s $\times$ Retry 3 (Detects Peer Unreachable!)} (hb.west);

      \hwNoteStrip[hw violet]{6.90, 0.28}{13.20cm}{\textbf{GRE Caveat:} Carries multicast/OSPF/IPv6 transparently, but provides \textbf{NO encryption} (Key is only a numeric ID check — pair with IPsec!).}
    \end{tikzpicture}%
  }%
}

% ---- P05: IPsec IKEv1/v2 Two-Phase SA Setup & ESP Encapsulation (Lab 2.1) ----
\newcommand{\tikzIpsecMode}{%
  \cachetikz{sdw-ipsec-mode}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: IKE Two-Phase Negotiation
      \hwPane{0.00, 0.00}{6.70, 3.05}{ceeBlue}{IPsec IKE Two-Phase SA Establishment (UDP 500 / 4500)}

      \hwActor[hw blue]{ra}{1.25}{2.30}{0.72}{RouterA\hwSub{202.38.163.1}}
      \hwActor[hw green]{rb}{5.45}{2.30}{0.72}{RouterB\hwSub{202.38.163.2}}

      \draw[hw biarr, ceeBlue, line width=0.80pt] (1.25, 1.76) --
        node[hw lbl, above=1pt, text=ceeBlue] {Phase 1: IKE SA (Main 6 / Aggr 3)} (5.45, 1.76);
      \draw[hw biarr, ceeViolet, line width=0.80pt] (1.25, 1.32) --
        node[hw lbl, above=1pt, text=ceeViolet] {Phase 2: IPsec SA (Quick Mode: 3)} (5.45, 1.32);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (1.25, 0.88) --
        node[hw lbl, above=1pt, text=ceeGreen!80!black] {Encrypted ESP Data (2 Unidir SAs)} (5.45, 0.88);

      \hwNoteStrip[hw blue]{3.35, 0.32}{6.20cm}{\textbf{IKEv2:} Cuts total setup to \textbf{4 msgs} (2 exchanges); built-in NAT-T \& DPD!}

      % Right Pane: ESP Tunnel vs Transport Mode
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{IPsec ESP Encapsulation: Tunnel Mode vs Transport Mode}

      \node[hw lbl, text=ceeBlue, anchor=west] at (7.12, 2.20) {Tunnel (GW):};
      \node[hw seg, hw blue, minimum width=1.18cm] (tn1) at (9.15, 2.20) {New IP};
      \node[hw seg, hw violet, minimum width=0.95cm] (tn2) at (10.22, 2.20) {ESP};
      \node[hw seg, hw green, minimum width=1.80cm] (tn3) at (11.60, 2.20) {Orig IP + Data};
      \node[hw seg, hw orange, minimum width=1.08cm] (tn4) at (13.05, 2.20) {Trl+Auth};

      \node[hw lbl, text=wireOrange, anchor=west] at (7.12, 1.24) {Transport:};
      \node[hw seg, hw muted, minimum width=1.18cm] (tr1) at (9.15, 1.24) {Orig IP};
      \node[hw seg, hw violet, minimum width=0.95cm] (tr2) at (10.22, 1.24) {ESP};
      \node[hw seg, hw green, minimum width=1.80cm] (tr3) at (11.60, 1.24) {TCP/GRE+Data};
      \node[hw seg, hw orange, minimum width=1.08cm] (tr4) at (13.05, 1.24) {Trl+Auth};

      \hwNoteStrip[hw green]{10.40, 0.36}{6.28cm}{\textbf{ESP} = Encryption + Auth; \textbf{AH (51)} = Auth ONLY (breaks behind NAT!).}
    \end{tikzpicture}%
  }%
}

% ---- P06: GRE over IPsec Encapsulation & Profile Binding (Lab 2.2) -----------
\newcommand{\tikzGreOverIpsec}{%
  \cachetikz{sdw-gre-over-ipsec}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{GRE over IPsec: Multicast / Routing Inside GRE $\to$ Encrypted by IPsec Profile (Lab 2.2)}

      % Top: Encapsulation Pipeline
      \node[hw box, hw orange, minimum width=2.25cm, minimum height=0.82cm] (p1) at (1.42, 1.88)
        {\textbf{1. Original Packet}\hwSub{IPv4 / IPv6 / OSPF}\hwSub{Multicast / Unicast}};
      \node[hw box, hw blue, minimum width=2.75cm, minimum height=0.82cm] (p2) at (4.65, 1.88)
        {\textbf{2. GRE Encap (Tun0/0/1)}\hwSub{Adds GRE IP + GRE Hdr}\hwSub{Now a Unicast IP Pkt!}};
      \node[hw box, hw green, minimum width=3.15cm, minimum height=0.82cm] (p3) at (8.35, 1.88)
        {\textbf{3. IPsec Profile (\cmd{test1})}\hwSub{Encrypts Entire GRE Pkt}\hwSub{Tunnel or Transport Mode}};
      \node[hw box, hw dark, minimum width=2.55cm, minimum height=0.82cm] (p4) at (12.05, 1.88)
        {\textbf{4. Internet Transit}\hwSub{Encrypted ESP (50)}\hwSub{Zero Plaintext Leak!}};

      \draw[hw arr, wireOrange] (p1.east) -- (p2.west);
      \draw[hw arr, ceeBlue] (p2.east) -- (p3.west);
      \draw[hw arr, ceeGreen!80!black] (p3.east) -- (p4.west);

      % Bottom Strip: Final Wire Frame
      \node[hw seg, hw blue, minimum width=1.80cm] (w1) at (1.55, 0.92) {Outer IPsec IP};
      \node[hw seg, hw violet, minimum width=1.40cm] (w2) at (3.15, 0.92) {ESP Hdr};
      \node[hw seg, hw aqua, minimum width=1.95cm] (w3) at (4.82, 0.92) {GRE Delivery IP};
      \node[hw seg, hw green, minimum width=1.45cm] (w4) at (6.52, 0.92) {GRE Hdr};
      \node[hw seg, hw orange, minimum width=2.70cm] (w5) at (8.60, 0.92) {Orig IP + Multicast Data};
      \node[hw seg, hw violet, minimum width=2.35cm] (w6) at (11.12, 0.92) {ESP Trl + Auth};

      \hwNoteStrip[hw violet]{6.90, 0.28}{13.20cm}{\textbf{Lab 2.2 Rule:} Apply \cmd{ipsec profile} on the \textbf{Tunnel interface} (NOT physical IF); eliminates complex mirror ACLs \& supports OSPF!}
    \end{tikzpicture}%
  }%
}

% ---- P07: MQC Traffic Classification, CAR Policing vs GTS Shaping (Lab 3.1-3)
\newcommand{\tikzQosPolShape}{%
  \cachetikz{sdw-qos-car-gts}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: MQC 3-Stage Architecture (Lab 3.1 / 3.3)
      \hwPane{0.00, 0.00}{6.65, 3.05}{wireOrange}{MQC Modular QoS: Classifier $\to$ Behavior $\to$ Policy}

      \node[hw box, hw blue, minimum width=1.82cm, minimum height=1.28cm] (c) at (1.16, 1.72)
        {\textbf{1. Classifier}\hwSub{\cmd{if-match 8021p}}\hwSub{\cmd{if-match vlan-id}}\hwSub{\cmd{if-match dscp}}};
      \node[hw box, hw violet, minimum width=1.88cm, minimum height=1.28cm] (b) at (3.32, 1.72)
        {\textbf{2. Behavior}\hwSub{\cmd{remark dscp}}\hwSub{\cmd{car cir 4000}}\hwSub{\cmd{queue af/llq}}};
      \node[hw box, hw green, minimum width=1.82cm, minimum height=1.28cm] (p) at (5.48, 1.72)
        {\textbf{3. Policy}\hwSub{Bind C $\to$ B}\hwSub{Apply IF}\hwSub{In / Out}};

      \draw[hw arr, ceeBlue] (c.east) -- (b.west);
      \draw[hw arr, ceeViolet] (b.east) -- (p.west);

      \hwNoteStrip[hw orange]{3.32, 0.36}{6.15cm}{Operator: \cmd{and} (all rules match) vs \cmd{or} (any rule matches — def).}

      % Right Pane: Traffic Policing (CAR) vs Traffic Shaping (GTS)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeBlue}{Token Bucket Rate Control: CAR (Policing) vs GTS (Shaping)}

      \node[hw box, hw red, minimum width=2.95cm, minimum height=1.26cm] (car) at (8.62, 1.72)
        {\textbf{Traffic Policing (CAR)}\hwSub{Inbound \& Outbound}\hwSub{Exceed $\to$ \textbf{Drop / Re-mark}}\hwSub{Zero extra delay (Bursty!)}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.26cm] (gts) at (12.12, 1.72)
        {\textbf{Traffic Shaping (GTS)}\hwSub{\textbf{Outbound ONLY}}\hwSub{Exceed $\to$ \textbf{Buffer in Queue}}\hwSub{Smooth rate (Adds delay)}};

      \draw[hw biarr, headerbg] (car.east) -- node[hw lbl, above=1pt, text=headerbg] {vs} (gts.west);

      \hwNoteStrip[hw blue]{10.38, 0.36}{6.35cm}{\textbf{Token Bucket:} CIR (Committed Rate), CBS (Burst Size), PIR/PBS $\to$ Green/Yellow/Red!}
    \end{tikzpicture}%
  }%
}
"""

SEC_WAN_SDWAN = r"""% ==============================================================================
% sec_wan_sdwan.tex — Pages 2-3 [WANScen, SDWAN1]: WAN Scenarios & SD-WAN Intro
% ==============================================================================

% ==============================================================================
% PAGE 2 [WANScen]: Enterprise WAN Interconnection Scenarios & Technologies
% ==============================================================================
\pageheader[02 WAN Scenarios]{Enterprise WAN Interconnection: Private Lines vs VPNs \& Typical Scenarios}{Carrier Private Lines (Bare Fiber/SDH/MSTP/WDM/MPLS), Access/Intranet/Extranet VPN Taxonomy \& Cost-Reliability Trade-Offs}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Enterprise WAN Link Options \& Internet VPN Categories}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzWanCompare}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Carrier Private Line Technologies Comparison}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Private Line Type} & \hdrtext{Pipe / Distance} & \hdrtext{Cost, Performance \& Typical Use Case} \\
      \textbf{Bare Optical Fiber} & Dedicated dark fiber ($\le 300$\,km/hop) & Highest cost (charged by distance); capacity set by enterprise optics; ideal for intra-city HQ--Branch campus links! \\ \tabhline
      \textbf{SDH / MSTP / WDM} & Hard TDM / Optical pipes (up to 8\,Tbps) & High reliability \& deterministic SLA (exclusive tenant BW); cheaper than bare fiber; standard for financial branches! \\ \tabhline
      \textbf{MPLS VPN Line} & Shared IP/MPLS (no hard pipe) & Cheapest private line; balances cost \& QoS; Inter-AS uses Option A (small), Option B (mid/large), Option C (ultra-large). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Private Line vs Internet VPN Trade-Off Matrix}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.75cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Private Line} & \hdrtext{Internet + VPN} \\
      \textbf{Security} & High (relies on ISP) & \textbf{Very High} (user-controlled encryption!) \\ \tabhline
      \textbf{Reliability} & \textbf{High} (ISP SLA) & Medium (depends on public Internet) \\ \tabhline
      \textbf{OPEX / BW} & High monthly fee, low BW & \textbf{Low OPEX, high cheap BW} \\ \tabhline
      \textbf{Mobile Users} & Not supported & \textbf{Supported} (L2TP / SSL VPN anywhere!) \\ \tabhline
      \textbf{Scalability} & Slow (ISP provisioning) & \textbf{Fast} (any IP-reachable link!) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Traditional WAN Pain Points Driving SD-WAN Adoption}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Cloud-Era Challenge} & \hdrtext{Operational Bottleneck on Legacy WANs} \\
      \textbf{Cost vs Quality} & Cloud traffic soars; cross-region private lines are costly while Internet links lack SLA; backup links sit idle! \\ \tabhline
      \textbf{No App Visibility} & SNMP sees only interface usage—cannot detect 600+ enterprise/SaaS apps or prevent video freeze during peak bursts ($3$--$5\times$ avg)! \\ \tabhline
      \textbf{Slow Rollout \& O\&M} & Provisioning a new branch takes \textbf{weeks} (site survey + onsite CLI); SaaS hairpins through HQ adding high delay! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [SDWAN1]: SDN Foundations & Huawei SD-WAN Solution Overview
% ==============================================================================
\pageheader[03 SD-WAN Overview]{SDN Foundations \& Huawei SD-WAN Solution Overview}{ONF 3-Layer SDN Model, SD-WAN Core Characteristics (Hybrid/ZTP/CPU+NP/A-FEC), 4 Core Values \& 3 Deployment Scenarios}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{ONF 3-Layer SDN Model \& Hybrid WAN Multi-VN IP Overlay}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Three SD-WAN Deployment Scenarios (Exam Classification)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Scenario} & \hdrtext{Who Operates NCE} & \hdrtext{Key Architecture \& Target Customers} \\
      \textbf{Enterprise-Built} & Enterprise HQ IT & Self-deployed iMaster NCE-WAN + RR + CPE + IWG (interworks with legacy sites); ideal for banks, retail chains, gas stations! \\ \tabhline
      \textbf{MSP-Built} & Managed Service Provider & Multi-tenant NCE-WAN + \textbf{MSP Multi-PoP Backbone}; enterprises lease nearest-PoP access with strict tenant isolation! \\ \tabhline
      \textbf{Carrier-Built} & Telecom Carrier & Carrier DC hosts NCE-WAN + RRs + \textbf{SD-WAN Gateways} bridging SD-WAN overlays to legacy carrier MPLS backbones! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Huawei SD-WAN Solution Key Technical Highlights}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Highlight} & \hdrtext{Huawei Technical Implementation} \\
      \textbf{CPU + NP Hardware} & Traditional routers drop $\sim 80\%$ throughput when L3--L7 SD-WAN turns on! Huawei AR CPEs combine \textbf{multi-core CPU + NP chips} (hardware IPsec, HQoS, App-ID) for zero congestion! \\ \tabhline
      \textbf{5G + Hybrid Links} & Full CPE portfolio supports 5G (230\,Mbps UL / 2\,Gbps DL, NSA/SA) + MPLS + Internet + xDSL! \\ \tabhline
      \textbf{Full ZTP Automation} & Email-based, USB-based, and DHCP-based plug-and-play + automated IaaS vCPE \& VAS service-chain orchestration! \\ \tabhline
      \textbf{App Experience \& A-FEC} & 3 App-ID engines (6,000+ apps) + SLA/BW steering ($>80\%$ switchover, $<50\%$ switchback) + \textbf{Adaptive FEC (20\% packet loss, zero video freeze!)} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{4-Level End-to-End High Availability in Huawei SD-WAN}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{HA Level} & \hdrtext{Redundancy Mechanism} \\
      \textbf{CPE \& Link HA} & Dual-CPE at site (VRRP / Interlink / Route switchover) + Multi-link underlay (MPLS + Internet + 5G)! \\ \tabhline
      \textbf{Hub \& Controller} & Dual-CPE single Hub / Dual-Hub site failover + Active/Standby NCE-WAN cluster with remote DR! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_GRE_IPSEC = r"""% ==============================================================================
% sec_gre_ipsec.tex — Pages 4-6 [GRE, IPsec1, IPsec2]: GRE & IPsec (Labs 1-2)
% ==============================================================================

% ==============================================================================
% PAGE 4 [GRE]: GRE Technology, Keepalive, Key & Checksum (Lab 1.1 & 1.2)
% ==============================================================================
\pageheader[04 GRE Technology]{GRE Technology: Encapsulation, Keepalive, Key \& Checksum (Lab 1)}{Layer 3 IP Protocol 47 Tunneling, Passenger/Encap/Transport Layers, Keepalive Detection, Key/Checksum Security \& Lab 1 VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{GRE Frame Anatomy (Protocol 47) \& Lab 1 Spoke--Hub Tunnel}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzGreEncap}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{GRE Operational Mechanics \& Security Enhancements}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{GRE Feature} & \hdrtext{Exact Behavior \& Huawei AR6120 Rules} \\
      \textbf{Encapsulation (+24B)} & Adds 20\,B Delivery IP Header (\textbf{Protocol 47}) + 4\,B Base GRE Header (up to 12\,B with Checksum + Key). Supports IPv4, IPv6, OSPF/RIP multicast! \\ \tabhline
      \textbf{GRE Keepalive} & By default, a GRE \cmd{Tunnel} stays \textbf{Up} even if the remote peer dies (stateless!) $\to$ enable \cmd{keepalive [period 5] [retry-times 3]} to tear down Tunnel after 3 missed replies ($15$\,s)! \\ \tabhline
      \textbf{GRE Key (Lab 1.2)} & \cmd{gre key <digits>} inserts a 32-bit key in GRE header (\cmd{K=1}); both ends \textbf{MUST match identically} or packets are silently dropped! \\ \tabhline
      \textbf{GRE Checksum} & \cmd{gre checksum} (\cmd{C=1}) computes end-to-end integrity checksum over GRE header + payload (must match on both ends!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{GRE Tunnel Configuration \& Verification Playbook (Lab 1)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei VRP Commands (Spoke)} \\
      \textbf{1. Tunnel IF} & \cmd{interface Tunnel 0/0/1} $\to$ \cmd{ip address 40.1.1.1 24}\newline
        \cmd{tunnel-protocol gre}\newline
        \cmd{source 20.1.1.1} $\vert$ \cmd{destination 20.1.1.2} \\ \tabhline
      \textbf{2. Keepalive / Sec} & \cmd{keepalive} (def: \cmd{period 5 retry-times 3})\newline
        \cmd{gre checksum} $\vert$ \cmd{gre key 123} \\ \tabhline
      \textbf{3. Static Route} & \cmd{ip route-static 10.2.1.0 24 Tunnel 0/0/1} (routes branch traffic into GRE tunnel!) \\ \tabhline
      \textbf{4. Verify} & \cmd{display interface Tunnel 0/0/1} (check \cmd{UP/UP}, \cmd{key 123}, \cmd{keepalive enable}) $\vert$ \cmd{ping 40.1.1.1} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[withdrawnred]{GRE Tunnel Failure Troubleshooting Checklist (Lab 1 Quiz)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Common Root Cause When GRE Tunnel Fails} \\
      \textbf{1} & \textbf{No Underlay Route:} Tunnel source/destination public IPs are not mutually reachable across intermediate routers! \\ \tabhline
      \textbf{2} & \textbf{Recursive Routing Loop:} Static/IGP route to the Tunnel \textbf{destination IP} accidentally points INTO \cmd{Tunnel0/0/1} itself! \\ \tabhline
      \textbf{3} & \textbf{GRE Key / Checksum Mismatch:} One end has \cmd{gre key 123} while the other has no key or a different key (tunnel stays Up, data drops!). \\ \tabhline
      \textbf{4} & \textbf{ACL / FW Block:} Intermediate firewall blocks IP Protocol \textbf{47} (GRE). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 5 [IPsec1]: IPsec VPN Core, IKEv1/v2 & ACL-Based Policy (Lab 2.1)
% ==============================================================================
\pageheader[05 IPsec VPN Core]{IPsec VPN I: AH vs ESP, Tunnel vs Transport, IKEv1 / IKEv2 \& ACL Policy (Lab 2.1)}{IPsec Security Framework, SA 3-Tuple, IKEv1 Main vs Aggressive Mode, IKEv2, NAT-T (UDP 4500) \& Lab 2.1 VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{IKE Two-Phase SA Setup \& ESP Tunnel vs Transport Encapsulation}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzIpsecMode}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{IPsec Core Security Architecture \& Protocol Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{IPsec Element} & \hdrtext{Exact Specification \& Exam Distinctions} \\
      \textbf{AH (51) vs ESP (50)} & \textbf{AH}: Integrity + Auth + Anti-Replay (NO encryption; authenticates outer IP $\to$ \textbf{breaks behind NAT!}). \textbf{ESP}: Encryption (AES/3DES/DES) + Auth (SHA1/SHA2) + Anti-Replay (\textbf{NAT-T compatible!}). \\ \tabhline
      \textbf{SA 3-Tuple} & Uniquely identified by \textbf{\cmd{<SPI, Dest IP, Security Protocol (AH/ESP)>}}. IPsec SAs are \textbf{unidirectional} (need 1 pair for bidirectional traffic!). \\ \tabhline
      \textbf{IKEv1 Modes} & \textbf{Main Mode (6 msgs)}: encrypts peer identity (msgs 5--6), requires static peer IP for PSK. \textbf{Aggressive Mode (3 msgs)}: faster, supports dynamic peer IP (NAT/FQDN), sends ID in cleartext! \\ \tabhline
      \textbf{NAT Traversal} & Wraps ESP inside \textbf{UDP 4500} when NAT is detected in Phase 1 (allows IPsec through PAT gateways!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{ACL-Based IPsec Policy Configuration Playbook (Lab 2.1 — RouterA)}
  {%
    \hwTabStyle{7.0}{8.9}{1.31}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact Huawei VRP Commands} \\
      \textbf{1. IKE Proposal} & \cmd{ike proposal 1} $\to$ \cmd{encryption-algorithm aes-cbc-128}\newline
        \cmd{authentication-algorithm md5} (must match both ends!) \\ \tabhline
      \textbf{2. IKE Peer} & \cmd{ike local-name huawei} $\vert$ \cmd{ike peer a v1}\newline
        \cmd{exchange-mode main} $\vert$ \cmd{ike-proposal 1} $\vert$ \cmd{local-id-type name}\newline
        \cmd{remote-name huawei2} $\vert$ \cmd{remote-address 202.38.163.2}\newline
        \cmd{pre-shared-key simple hello} $\vert$ \cmd{local-address 202.38.163.1} \\ \tabhline
      \textbf{3. Traffic ACL} & \cmd{acl 3000} $\to$ \cmd{rule permit ip source 10.1.1.0 0.0.0.255 destination 10.1.2.0 0.0.0.255} (mirror on RouterB!) \\ \tabhline
      \textbf{4. IPsec Prop} & \cmd{ipsec proposal xy} $\to$ \cmd{encapsulation-mode tunnel}\newline
        \cmd{transform esp} $\vert$ \cmd{esp authentication-algorithm sha1} $\vert$ \cmd{esp encryption-algorithm des} \\ \tabhline
      \textbf{5. Policy \& IF} & \cmd{ipsec policy test 1 isakmp} $\to$ \cmd{security acl 3000} $\vert$ \cmd{proposal xy} $\vert$ \cmd{ike-peer a}\newline
        \cmd{[GE0/0/1] ipsec policy test} (1 policy group per IF!) \\ \tabhline
      \textbf{6. Verify} & \cmd{display ike sa} (\cmd{RD|ST} Phase 1 \& 2) $\vert$ \cmd{display ipsec sa} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [IPsec2]: GRE over IPsec, Tunnel Profiles & DSVPN (Lab 2.2)
% ==============================================================================
\pageheader[06 GRE over IPsec]{IPsec VPN II: GRE over IPsec, IPsec Profiles \& ACL vs Tunnel Comparison (Lab 2.2)}{Combining GRE Multicast with IPsec Encryption, \cmd{ipsec profile} on Tunnel Interfaces, ACL vs Tunnel Trade-Offs \& Lab 2.2 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{GRE over IPsec Encapsulation Flow \& Wire Frame (Lab 2.2)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzGreOverIpsec}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{ACL-Based IPsec Policy vs Tunnel Interface (\cmd{ipsec profile}) (Lab 2.2 Quiz)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{3.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{ACL-Based (\cmd{ipsec policy})} & \hdrtext{Tunnel IF (\cmd{ipsec profile})} \\
      \textbf{Traffic Scope} & Unicast IPv4 matching ACL only (NO multicast / OSPF!) & \textbf{All routed traffic} via Tunnel IF (GRE carries OSPF/multicast/IPv6!) \\ \tabhline
      \textbf{Routing Support} & Static policy matching; hard to run dynamic routing & \textbf{Native dynamic routing} (OSPF / IS-IS / BGP over GRE/IPsec!) \\ \tabhline
      \textbf{Config Scaling} & Must maintain symmetric mirror ACLs on both gateways & \textbf{Simple routing}: just point routes to \cmd{Tunnel0/0/1} (no mirror ACLs!) \\ \tabhline
      \textbf{Bind Target} & Physical egress interface (\cmd{[GE0/0/1] ipsec policy}) & \textbf{Tunnel IF ONLY} (\cmd{gre}, \cmd{mgre}, or \cmd{ipsec}; 1 profile per Tunnel!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{GRE over IPsec Configuration Playbook (Lab 2.2 — RouterA)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact Huawei VRP Commands} \\
      \textbf{1. IKE + Prop} & Reuse \cmd{ike proposal 1}, \cmd{ike peer a v1} (note: \cmd{remote-address} optional when bound via GRE!), and \cmd{ipsec proposal xy}. \\ \tabhline
      \textbf{2. IPsec Profile} & \cmd{ipsec profile test1}\newline
        \cmd{ike-peer a} $\vert$ \cmd{proposal xy} (no security ACL needed!) \\ \tabhline
      \textbf{3. GRE Tunnel} & \cmd{interface Tunnel 0/0/1} $\to$ \cmd{ip address 192.168.1.1 24}\newline
        \cmd{tunnel-protocol gre} $\vert$ \cmd{source 202.38.163.1} $\vert$ \cmd{destination 202.38.163.2}\newline
        \cmd{ipsec profile test1} \\ \tabhline
      \textbf{4. Route \& Check} & \cmd{ip route-static 10.1.2.0 24 Tunnel0/0/1}\newline
        \cmd{display ipsec sa} (verify \cmd{Interface: Tunnel0/0/1}, \cmd{Mode: PROF-ISAKMP}) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{MTU / MSS Optimization \& DSVPN Scaling Note}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Field Best Practice} & \hdrtext{Why It Matters on Live WANs} \\
      \textbf{TCP MSS Clamp} & GRE (+24B) + ESP Tunnel (+50--60B) shrinks effective MTU $\to$ set \cmd{[Tun] tcp adjust-mss 1360} to avoid fragmentation! \\ \tabhline
      \textbf{Transport Mode} & Using \cmd{encapsulation-mode transport} for GRE-over-IPsec saves 20\,B by reusing GRE's outer IP header! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_QOS_HQOS = r"""% ==============================================================================
% sec_qos_hqos.tex — Pages 7-8 [QoS1-2]: MQC, Policing, Shaping, WRED & HQoS
% ==============================================================================

% ==============================================================================
% PAGE 7 [QoS1]: MQC Classification, Re-Marking, Policing (CAR) & Shaping (GTS)
% ==============================================================================
\pageheader[07 QoS MQC/CAR/GTS]{QoS Technology I: MQC Classification, Re-Marking, Policing (CAR) \& Shaping (GTS)}{MQC 3-Element Framework, 802.1p-to-DSCP Mapping, Token Bucket CIR/CBS/PIR, Interface/Queue GTS \& CAR CLI (Labs 3.1--3.3)}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{MQC 3-Stage Architecture \& Token Bucket Policing vs Shaping}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzQosPolShape}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Traffic Policing (CAR) vs Traffic Shaping (GTS) Matrix (Labs 3.2--3.3)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{Traffic Policing (CAR)} & \hdrtext{Traffic Shaping (GTS)} \\
      \textbf{Direction} & Inbound \& Outbound (PFE) & \textbf{Outbound ONLY} (TM buffer!) \\ \tabhline
      \textbf{Exceed Action} & Immediately \textbf{drops} (default) or lowers priority & \textbf{Buffers} excess packets in queue \& transmits evenly! \\ \tabhline
      \textbf{Latency / Loss} & Zero queuing delay; causes TCP retransmits & Adds queuing delay; minimizes packet loss (drops only if queue full!) \\ \tabhline
      \textbf{CLI Modes} & Flow-based (\cmd{[behavior] car cir}) OR IF-based (\cmd{qos car inbound cir}) & Interface-based (\cmd{qos gts cir}) OR Queue-based (\cmd{queue 6 gts cir}) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{MQC Re-Marking \& Flow/IF Policing CLI (Labs 3.1 \& 3.3)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Lab Task} & \hdrtext{Exact Huawei AR6120 VRP Commands} \\
      \textbf{1. Classify \& Remark (3.1)} & \cmd{traffic classifier c1} $\to$ \cmd{if-match 8021p 2}\newline
        \cmd{traffic behavior b1} $\to$ \cmd{remark dscp 15}\newline
        \cmd{traffic policy p1} $\to$ \cmd{classifier c1 behavior b1}\newline
        \cmd{[GE0/0/1] traffic-policy p1 inbound} \\ \tabhline
      \textbf{2. Flow CAR (3.3)} & \cmd{traffic classifier c2} $\to$ \cmd{if-match vlan-id 20}\newline
        \cmd{traffic behavior b2} $\to$ \cmd{car cir 4000} $\vert$ \cmd{statistic enable}\newline
        \cmd{[GE0/0/1] traffic-policy p1 inbound} \\ \tabhline
      \textbf{3. IF CAR (3.3)} & \cmd{[GE0/0/1] qos car inbound cir 10000} (caps total user ingress!) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Interface \& Queue Traffic Shaping CLI (Lab 3.2)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact Huawei AR6120 VRP Commands} \\
      \textbf{1. Trust 802.1p} & \cmd{[GE0/0/1] trust 8021p} (maps L2 802.1p $\to$ internal queues!) \\ \tabhline
      \textbf{2. Queue GTS} & \cmd{qos queue-profile qp1} $\to$ \cmd{schedule pq 6 to 7 wfq 0 to 5}\newline
        \cmd{queue 6 gts cir 256 cbs 6400} (Voice) $\vert$ \cmd{queue 5 gts cir 4000 cbs 100000} \\ \tabhline
      \textbf{3. Apply Egress} & \cmd{[GE0/0/2] qos gts cir 8000} $\vert$ \cmd{qos queue-profile qp1} \\ \tabhline
      \textbf{4. Verify} & \cmd{display qos queue-profile qp1} $\vert$ \cmd{display traffic policy statistics interface GE0/0/1 inbound} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

\pageheader[08 WRED \& HQoS]{QoS Technology II: Congestion Management, WRED \& 3-Level HQoS (Lab 3.4--3.5)}{Phase 2 Pending}
\notebox[hybridbg]{ceeBlue}{Phase 2 Placeholder — Page 08: \normalfont Content and \cmd{hw\_tikz} vector diagrams will be populated in Phase 2.}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 09-20) so 20-page build passes -----
MACROS_HA_SDWCORE = "% macros_ha_sdwcore.tex — Populated in Phase 2 (Pages 08-13)\n"
MACROS_SDWEXP_OPS = "% macros_sdwexp_ops.tex — Populated in Phase 3 (Pages 14-20)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_HA_SPR = "\n\\clearpage\n\n".join([
    make_stub_page(9, "HA I: VRRP", "HA Technology I: VRRP, Uplink Tracking, Preempt Delay \\& Dual-Group LB (Lab 4.1)", "Phase 2 Pending"),
    make_stub_page(10, "HA II: BFD/NQA/SPR", "HA Technology II: BFD, NQA, Interface Backup, Floating Routes \\& SPR (Lab 4.2--4.5)", "Phase 2 Pending"),
])

SEC_SDWAN_CORE = "\n\\clearpage\n\n".join([
    make_stub_page(11, "SD-WAN Arch", "SD-WAN Architecture: iMaster NCE-WAN, RR/vRR, CPE, IWG \\& Control/Data Planes", "Phase 2 Pending"),
    make_stub_page(12, "ZTP \\& Tenancy", "SD-WAN Deployment: ZTP (Email/USB/DHCP/ESN), Multi-Tenancy \\& Cluster (Lab 5.1--5.3)", "Phase 2 Pending"),
    make_stub_page(13, "Overlay Net", "SD-WAN Networking: Hub-Spoke, Mesh, Multi-PoP, Routing \\& Dual-CPE Interlink (Lab 5.4)", "Phase 2 Pending"),
])

SEC_SDWAN_EXP = "\n\\clearpage\n\n".join([
    make_stub_page(14, "App-ID \\& Steer", "SD-WAN Experience I: 3 App-ID Engines \\& Intelligent Traffic Steering (Lab 5.5)", "Phase 3 Pending"),
    make_stub_page(15, "WAN Opt \\& A-FEC", "SD-WAN Experience II: Adaptive FEC (20\\% Loss), Packet Duplication \\& HQoS", "Phase 3 Pending"),
    make_stub_page(16, "Cloud Interconn", "SD-WAN Cloud Interconnection: Public Cloud IaaS vCPE \\& SaaS Breakout/Accel", "Phase 3 Pending"),
])

SEC_SDWAN_OPS = "\n\\clearpage\n\n".join([
    make_stub_page(17, "SD-WAN Security", "SD-WAN Security: Control/Data Encryption, Branch FW/IPS/AV \\& VAS Service Chain", "Phase 3 Pending"),
    make_stub_page(18, "Intelligent O\\&M", "SD-WAN Intelligent O\\&M: 45+ Visual Views, Fault Locating \\& Lab 5.6 Routine Ops", "Phase 3 Pending"),
    make_stub_page(19, "SD-WAN Planning", "SD-WAN Planning \\& Design: Sizing, CPE/RR/IWG Placement \\& Reliability Engineering", "Phase 3 Pending"),
    make_stub_page(20, "Practice \\& Traps", "Enterprise SD-WAN End-to-End Practice Blueprint \\& Top H12-851 Exam Traps", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_wan_vpn_qos.tex": MACROS_WAN_VPN_QOS,
    "macros_ha_sdwcore.tex": MACROS_HA_SDWCORE,
    "macros_sdwexp_ops.tex": MACROS_SDWEXP_OPS,
    "sec_wan_sdwan.tex": SEC_WAN_SDWAN,
    "sec_gre_ipsec.tex": SEC_GRE_IPSEC,
    "sec_qos_hqos.tex": SEC_QOS_HQOS,
    "sec_ha_spr.tex": SEC_HA_SPR,
    "sec_sdwan_core.tex": SEC_SDWAN_CORE,
    "sec_sdwan_exp.tex": SEC_SDWAN_EXP,
    "sec_sdwan_ops.tex": SEC_SDWAN_OPS,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-07)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
