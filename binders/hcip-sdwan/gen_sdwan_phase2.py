#!/usr/bin/env python3
r"""
gen_sdwan_phase2.py — Fix Tab Width + Phase 2 Production Sheets (Pages 08-13)
1. Shortens edge tab 16/SDWCloud -> 16/Cloud in track_config.tex (eliminates all 19 overfull hbox warnings).
2. Populates Pages 08-13:
   - macros_ha_sdwcore.tex : 6 cached hw_tikz diagrams (HQoS/WRED, VRRP, BFD/SPR, SD-WAN Arch, ZTP, Overlay)
   - sec_qos_hqos.tex      : Replaces P08 [QoS2] stub with WRED + 3-Level Nested HQoS (Lab 3.4-3.5)
   - sec_ha_spr.tex        : P09 [HA1] VRRP, P10 [HA2] BFD/NQA/IF-Backup/SPR (Lab 4.1-4.5)
   - sec_sdwan_core.tex    : P11 [SDWArch], P12 [SDWDep], P13 [SDWNet] (Lab 5.1-5.4)

Usage:
    cd ~/Projects/huawei/binders/hcip-sdwan
    python3 gen_sdwan_phase2.py
    make verify && make png-audit
"""

from pathlib import Path
import re

ROOT = Path.cwd()

MACROS_HA_SDWCORE = r"""% ==============================================================================
% macros_ha_sdwcore.tex — Shared hw_tikz Diagrams for Pages 08-13 (HQoS/HA/SDW)
% ==============================================================================

% ---- P08: WRED Drop Curve & 3-Level Nested HQoS Tree (Lab 3.4 & 3.5) ---------
\newcommand{\tikzWredHqos}{%
  \cachetikz{sdw-wred-hqos}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: WRED Probabilistic Drop Curve
      \hwPane{0.00, 0.00}{6.65, 3.05}{wireOrange}{WRED Drop Probability Curve (Avoids TCP Global Sync)}

      % Axes
      \draw[hw arr, headerbg] (0.85, 0.88) -- (6.20, 0.88) node[hw lbl, below=2pt, pos=0.52, text=headerbg] {Average Queue Depth (\%)};
      \draw[hw arr, headerbg] (0.85, 0.88) -- (0.85, 2.52) node[hw lbl, right=2pt, text=headerbg] {Drop \%};

      % WRED Curves: AF31 (low 40, high 60, max 40%) vs AF43 (low 60, high 80, max 20%)
      \draw[withdrawnred, line width=0.95pt] (0.85, 0.88) -- (2.35, 0.88) -- (3.75, 1.82) -- (3.75, 2.38) -- (5.85, 2.38);
      \draw[ceeBlue, line width=0.95pt] (0.85, 0.88) -- (3.45, 0.88) -- (4.85, 1.56) -- (4.85, 2.38) -- (5.85, 2.38);
      \draw[rulegray, dashed] (2.35, 0.88) -- (2.35, 2.38);
      \draw[rulegray, dashed] (3.75, 0.88) -- (3.75, 1.82);

      \node[hw lbl, text=withdrawnred, align=left] at (2.55, 2.15) {AF31 (40--60\%)};
      \node[hw lbl, text=ceeBlue, align=left] at (5.35, 1.60) {AF43 (60--80\%)};
      \node[hw lbl, text=headerbg] at (4.90, 2.50) {100\% Tail Drop};

      \hwNoteStrip[hw orange]{3.32, 0.30}{6.15cm}{Below \cmd{low-limit}: 0\% drop $\vert$ Between: linear WRED $\vert$ Above \cmd{high-limit}: 100\%!}

      % Right Pane: 3-Level Nested HQoS Tree (Lab 3.5)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{3-Level Nested HQoS Scheduling Tree (Lab 3.5)}

      \node[hw box, hw dark, minimum width=2.25cm, minimum height=0.52cm] (l1) at (10.38, 2.32)
        {\textbf{L1: Port Queue}\hwSub{GE0/0/3 (\cmd{enterprise})}};
      \node[hw box, hw blue, minimum width=2.55cm, minimum height=0.52cm] (l2a) at (8.65, 1.52)
        {\textbf{L2: Subscriber A}\hwSub{VLAN 10 (GTS 20M)}};
      \node[hw box, hw green, minimum width=2.55cm, minimum height=0.52cm] (l2b) at (12.10, 1.52)
        {\textbf{L2: Subscriber B}\hwSub{VLAN 20 (GTS 30M)}};
      \node[hw box, hw orange, minimum width=2.75cm, minimum height=0.46cm] (l3a) at (8.65, 0.78)
        {\textbf{L3 Flows:} LLQ(15\%) EF(5\%) AF};
      \node[hw box, hw aqua, minimum width=2.75cm, minimum height=0.46cm] (l3b) at (12.10, 0.78)
        {\textbf{L3 Flows:} LLQ(15\%) EF(5\%) AF};

      \draw[hw arr, ceeBlue] (l2a.north) -- (l1.south west);
      \draw[hw arr, ceeGreen!80!black] (l2b.north) -- (l1.south east);
      \draw[hw arr, wireOrange] (l3a.north) -- (l2a.south);
      \draw[hw arr, fiberAqua!85!black] (l3b.north) -- (l2b.south);

      \hwNoteStrip[hw violet]{10.38, 0.26}{6.35cm}{Parent policy shapes per VLAN; child policy (\cmd{groupa-sub}) schedules flows!}
    \end{tikzpicture}%
  }%
}

% ---- P09: VRRP Multi-Group Load Balancing & Uplink Track (Lab 4.1) -----------
\newcommand{\tikzVrrpHa}{%
  \cachetikz{sdw-vrrp-ha}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{VRRP Dual-Group Load Balancing, Uplink Tracking (\cmd{reduced 30}) \& Preempt Delay (Lab 4.1)}

      \node[hw dev, hw violet, minimum width=2.35cm, minimum height=0.56cm] (r1) at (6.90, 2.34)
        {R1 (External GW)\hwSub{OSPF Area 0 $\vert$ 1.1.1.1/32}};
      \node[hw dev, hw blue, minimum width=2.85cm, minimum height=0.66cm] (r2) at (3.20, 1.48)
        {R2 (192.168.1.2)\hwSub{\textbf{VRID 1 Master} (Pri 120, Trk $-$30)}\hwSub{VRID 2 Backup (Pri 110)}};
      \node[hw dev, hw green, minimum width=2.85cm, minimum height=0.66cm] (r3) at (10.60, 1.48)
        {R3 (192.168.1.3)\hwSub{VRID 1 Backup (Pri 110)}\hwSub{\textbf{VRID 2 Master} (Pri 120, Trk $-$30)}};
      \node[hw box, hw orange, minimum width=2.55cm, minimum height=0.44cm] (h4) at (3.20, 0.62)
        {\textbf{Host R4} $\to$ GW \cmd{.1.1} (VRID 1)};
      \node[hw box, hw aqua, minimum width=2.55cm, minimum height=0.44cm] (h5) at (10.60, 0.62)
        {\textbf{Host R5} $\to$ GW \cmd{.1.254} (VRID 2)};

      \draw[hw link, ceeBlue] (r1.south west) -- node[hw lbl, left=2pt, text=withdrawnred] {Track GE0/0/0} (r2.north);
      \draw[hw link, ceeGreen!80!black] (r1.south east) -- node[hw lbl, right=2pt, text=withdrawnred] {Track GE0/0/0} (r3.north);
      \draw[hw biarr, ceeViolet, dashed] (r2.east) -- node[hw lbl, above=1pt, text=ceeViolet] {VRRP Adv (1\,s, 224.0.0.18)} node[hw lbl, below=1pt, text=headerbg] {VMAC: \cmd{0000-5e00-01XX}} (r3.west);
      \draw[hw arr, wireOrange] (h4.north) -- (r2.south);
      \draw[hw arr, fiberAqua!85!black] (h5.north) -- (r3.south);

      \hwNoteStrip[hw green]{6.90, 0.22}{13.20cm}{\textbf{Preempt Delay Trap:} Set \cmd{preempt-mode timer delay 10} on R2 so OSPF reconverges BEFORE R2 takes back Master!}
    \end{tikzpicture}%
  }%
}

% ---- P10: BFD + NQA + Interface Backup + SPR Decision Flow (Lab 4.2-4.5) -----
\newcommand{\tikzHaSprFlow}{%
  \cachetikz{sdw-ha-spr}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Traditional HA Failover Triad (BFD / NQA / Floating)
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeBlue}{Link Detection (BFD / NQA) $\to$ Failover Triad}

      \node[hw box, hw red, minimum width=2.25cm, minimum height=0.62cm] (bfd) at (1.38, 2.08)
        {\textbf{BFD (ms Speed)}\hwSub{UDP 3784 / 4784}\hwSub{Fast Down Detect}};
      \node[hw box, hw aqua, minimum width=2.25cm, minimum height=0.62cm] (nqa) at (1.38, 1.14)
        {\textbf{NQA (SLA Probe)}\hwSub{ICMP / TCP / HTTP}\hwSub{Delay / Loss / Jitter}};
      \node[hw box, hw green, minimum width=2.85cm, minimum height=1.55cm] (act) at (4.92, 1.61)
        {\textbf{Failover Actions}\hwSub{1. Floating Static Route}\hwSub{\quad (Higher Pref Backup)}\hwSub{2. Interface Backup}\hwSub{\quad (\cmd{standby interface})}\hwSub{3. VRRP / OSPF Switch}};

      \draw[hw arr, withdrawnred] (bfd.east) -- (act.west |- bfd.east);
      \draw[hw arr, fiberAqua!85!black] (nqa.east) -- (act.west |- nqa.east);

      \hwNoteStrip[hw blue]{3.32, 0.34}{6.15cm}{BFD detects physical/L2 blackholes in ms; NQA probes L3--L7 quality!}

      % Right Pane: Smart Policy Routing (SPR — Lab 4.5)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{SPR (Smart Policy Routing): SLA-Driven Dynamic Link Switching}

      \node[hw dev, hw violet, minimum width=1.85cm, minimum height=0.66cm] (spr) at (8.18, 1.64)
        {Branch AR\hwSub{SPR Engine}\hwSub{NQA Probes}};
      \node[hw box, hw green, minimum width=2.45cm, minimum height=0.52cm] (l1) at (11.95, 2.15)
        {\textbf{Master Link (MPLS)}\hwSub{Delay 15ms, Loss 0\%}};
      \node[hw box, hw orange, minimum width=2.45cm, minimum height=0.52cm] (l2) at (11.95, 1.12)
        {\textbf{Backup Link (Inet)}\hwSub{Auto-Switch if Violated}};

      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (spr.east) -- node[hw lbl, above=1pt, sloped, text=ceeGreen!80!black] {Meets SLA} (l1.west);
      \draw[hw dasharr, wireOrange, line width=0.85pt] (spr.east) -- node[hw lbl, below=1pt, sloped, text=wireOrange] {Delay/Loss $>$ Thr} (l2.west);

      \hwNoteStrip[hw violet]{10.38, 0.34}{6.35cm}{\textbf{SPR = Precursor to SD-WAN Steering:} Picks best link by Delay, Jitter, Loss, CMI!}
    \end{tikzpicture}%
  }%
}

% ---- P11: Huawei SD-WAN 4-Component & 3-Plane Architecture -------------------
\newcommand{\tikzSdwanPlanes}{%
  \cachetikz{sdw-planes-comp}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{Huawei SD-WAN Core Architecture: Management, Control \& Forwarding Planes}

      % Management Plane
      \node[hw box, hw blue, minimum width=5.45cm, minimum height=0.62cm] (nce) at (3.25, 2.26)
        {\textbf{Management Plane: iMaster NCE-WAN}\hwSub{Orchestration, ZTP, Policy, Visual O\&M (NETCONF/YANG)}};
      % Control Plane
      \node[hw box, hw violet, minimum width=5.45cm, minimum height=0.62cm] (rr) at (10.55, 2.26)
        {\textbf{Control Plane: RR / vRR (BGP EVPN + DTLS)}\hwSub{Reflects Overlay Routes, TNP Info \& IPsec Keys (Zero Data!)}};

      % Forwarding Plane Devices
      \node[hw dev, hw green, minimum width=2.35cm, minimum height=0.64cm] (cpe1) at (1.65, 1.08)
        {Branch CPE (AR)\hwSub{Hybrid MPLS/Inet/5G}\hwSub{Overlay IPsec/GRE}};
      \node[hw dev, hw aqua, minimum width=2.35cm, minimum height=0.64cm] (pop) at (5.15, 1.08)
        {PoP / Hub CPE\hwSub{Regional Aggregation}\hwSub{Multi-Tenant Spine}};
      \node[hw dev, hw orange, minimum width=2.35cm, minimum height=0.64cm] (iwg) at (8.65, 1.08)
        {SD-WAN GW (IWG)\hwSub{Bridges SD-WAN $\leftrightarrow$}\hwSub{Legacy MPLS Sites}};
      \node[hw dev, hw red, minimum width=2.35cm, minimum height=0.64cm] (vcpe) at (12.15, 1.08)
        {Cloud vCPE (NFV)\hwSub{Public Cloud VPC}\hwSub{AWS / Azure / Huawei}};

      \draw[hw biarr, ceeBlue] (nce.east) -- node[hw lbl, above=1pt, text=ceeBlue] {NETCONF} (rr.west);
      \draw[hw dasharr, ceeBlue] ([xshift=-1.60cm]nce.south) -- (cpe1.north);
      \draw[hw dasharr, ceeBlue] ([xshift=1.60cm]nce.south) -- (pop.north);
      \draw[hw dasharr, ceeViolet] ([xshift=-1.60cm]rr.south) -- (iwg.north);
      \draw[hw dasharr, ceeViolet] ([xshift=1.60cm]rr.south) -- (vcpe.north);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (cpe1.east) -- (pop.west);
      \draw[hw biarr, wireOrange, line width=0.90pt] (pop.east) -- (iwg.west);
      \draw[hw biarr, withdrawnred, line width=0.90pt] (iwg.east) -- (vcpe.west);

      \hwNoteStrip[hw aqua]{6.90, 0.28}{13.20cm}{\textbf{TNP (Transport Network Port):} Logical WAN uplink ID exchanged via BGP EVPN + DTLS to build full-mesh/hub-spoke IPsec tunnels automatically!}
    \end{tikzpicture}%
  }%
}

% ---- P12: SD-WAN Multi-Tenancy & 3-Mode ZTP Onboarding Flow (Lab 5.1-5.3) ----
\newcommand{\tikzSdwanZtp}{%
  \cachetikz{sdw-ztp-flow}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{iMaster NCE-WAN Zero-Touch Provisioning (ZTP) Onboarding Pipeline (Lab 5.1--5.3)}

      \node[hw step, hw violet, minimum width=2.35cm, minimum height=0.96cm] (z1) at (1.45, 1.76)
        {\textbf{1. Plan Tenancy}\hwSub{System $\to$ MSP $\to$}\hwSub{Tenant Admin}\hwSub{Import CPE ESNs}};
      \node[hw step, hw blue, minimum width=2.35cm, minimum height=0.96cm] (z2) at (4.18, 1.76)
        {\textbf{2. Site Design}\hwSub{WAN Links + LAN}\hwSub{Topologies + VNs}\hwSub{Generate ZTP File}};
      \node[hw step, hw orange, minimum width=2.45cm, minimum height=0.96cm] (z3) at (6.95, 1.76)
        {\textbf{3. Onsite ZTP}\hwSub{\textbf{Email:} Click URL}\hwSub{\textbf{USB:} Plug Flash}\hwSub{\textbf{DHCP:} Opt 148/RQC}};
      \node[hw step, hw aqua, minimum width=2.35cm, minimum height=0.96cm] (z4) at (9.72, 1.76)
        {\textbf{4. Auth \& Cert}\hwSub{ESN Verify + TLS}\hwSub{NETCONF Callhome}\hwSub{DTLS to RR}};
      \node[hw step, hw green, minimum width=2.30cm, minimum height=0.96cm] (z5) at (12.40, 1.76)
        {\textbf{5. Auto Service}\hwSub{Push Underlay/VPN}\hwSub{Auto IPsec Tunnels}\hwSub{Site Online!}};

      \draw[hw arr, ceeViolet] (z1.east) -- (z2.west);
      \draw[hw arr, ceeBlue] (z2.east) -- (z3.west);
      \draw[hw arr, wireOrange] (z3.east) -- (z4.west);
      \draw[hw arr, fiberAqua!85!black] (z4.east) -- (z5.west);

      \hwNoteStrip[hw blue]{6.90, 0.40}{13.20cm}{\textbf{ZTP Mode Selection:} \textbf{DHCP/RQC} = zero onsite skill (DHCP WAN); \textbf{Email} = static IP / PPPoE / LTE; \textbf{USB} = batch warehouse pre-staging!}
    \end{tikzpicture}%
  }%
}

% ---- P13: SD-WAN Overlay Topologies & Dual-CPE Interlink (Lab 5.4) -----------
\newcommand{\tikzSdwanOverlay}{%
  \cachetikz{sdw-overlay-topo}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Overlay Topologies (Hub-Spoke / Full-Mesh / Hierarchical)
      \hwPane{0.00, 0.00}{6.75, 3.05}{ceeViolet}{On-Demand Overlay Topologies (Per-VN Independent!)}

      \node[hw box, hw blue, minimum width=1.95cm, minimum height=1.28cm] (t1) at (1.18, 1.72)
        {\textbf{Hub-Spoke}\hwSub{Spokes $\to$ Hub}\hwSub{Central FW}\hwSub{Low Tunnel \#}};
      \node[hw box, hw green, minimum width=1.95cm, minimum height=1.28cm] (t2) at (3.38, 1.72)
        {\textbf{Full / Partial}\hwSub{Direct Spoke}\hwSub{Lowest Delay}\hwSub{Voice / Video}};
      \node[hw box, hw orange, minimum width=1.95cm, minimum height=1.28cm] (t3) at (5.58, 1.72)
        {\textbf{Hierarchical}\hwSub{Region Hubs}\hwSub{Multi-PoP}\hwSub{1000+ Sites!}};

      \hwNoteStrip[hw violet]{3.38, 0.36}{6.25cm}{VN1 (Voice) can be \textbf{Full-Mesh} while VN2 (POS) is \textbf{Hub-Spoke} on the same CPEs!}

      % Right Pane: Dual-CPE Site with Interlink (One Logical CPE)
      \hwPane{7.05, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Dual-CPE Site Redundancy \& Interlink (One Logical Gateway)}

      \node[hw dev, hw blue, minimum width=2.05cm, minimum height=0.58cm] (c1) at (8.45, 2.05) {CPE-1 (Site A)\hwSub{MPLS Link Only}};
      \node[hw dev, hw green, minimum width=2.05cm, minimum height=0.58cm] (c2) at (12.40, 2.05) {CPE-2 (Site A)\hwSub{Internet Link Only}};
      \node[hw box, hw aqua, minimum width=4.45cm, minimum height=0.46cm] (lan) at (10.42, 1.02) {\textbf{Site LAN Switch (VRRP / OSPF / BGP)} — Dual-Homed};

      \draw[hw biarr, withdrawnred, line width=0.95pt] (c1.east) --
        node[hw lbl, above=1pt, text=withdrawnred] {\textbf{Interlink}}
        node[hw lbl, below=1pt, text=headerbg] {Cross-WAN Sharing} (c2.west);
      \draw[hw link, ceeBlue] (c1.south) -- (lan.north west);
      \draw[hw link, ceeGreen!80!black] (c2.south) -- (lan.north east);

      \hwNoteStrip[hw green]{10.42, 0.34}{6.25cm}{\textbf{Interlink Benefit:} Traffic arriving at CPE-1 can steer across Interlink onto CPE-2's Internet uplink (zero wasted links)!}
    \end{tikzpicture}%
  }%
}
"""

PAGE8_QOS2 = r"""% ==============================================================================
% PAGE 8 [QoS2]: Congestion Management, WRED & 3-Level Nested HQoS (Lab 3.4-3.5)
% ==============================================================================
\pageheader[08 WRED \& HQoS]{QoS Technology II: Congestion Management, WRED \& 3-Level HQoS (Labs 3.4--3.5)}{PQ vs WFQ Queue Scheduling, DSCP-Based WRED Drop Profiles, 3-Level HQoS Tree (Flow/Subscriber/Port) \& AR6120 VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{WRED Drop Probability Curve \& 3-Level Nested HQoS Tree}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzWredHqos}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Congestion Avoidance (WRED) \& 3-Level HQoS Architecture}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Operational Behavior \& Huawei VRP Rules} \\
      \textbf{Tail Drop vs WRED} & \textbf{Tail Drop} discards all packets when full $\to$ triggers \textbf{TCP Global Synchronization} (oscillating link utilization). \textbf{WRED} drops lower-DSCP packets early between \cmd{low-limit} \& \cmd{high-limit}! \\ \tabhline
      \textbf{PQ vs WFQ (Lab 3.4)} & \textbf{PQ (Strict Priority)}: drains voice/control (Q5--Q7) first (minimum jitter). \textbf{WFQ}: shares remaining BW proportionally across video/data queues (Q0--Q4). \\ \tabhline
      \textbf{Why HQoS? (Lab 3.5)} & Flat QoS cannot separate \textbf{Tenant/VLAN BW} AND \textbf{per-app priorities} simultaneously! HQoS builds a 3-level tree: \textbf{L3 Flow Queue} (leaf) $\to$ \textbf{L2 Subscriber/VLAN Queue} (GTS) $\to$ \textbf{L1 Port Queue} (root)! \\ \tabhline
      \textbf{Nesting Rule (Quiz)} & Each traffic behavior in a parent policy binds to \textbf{at most ONE} child policy; different parent behaviors can bind to different child policies! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{WRED Drop Profile \& Queue Profile CLI (Lab 3.4 — R1)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei AR6120 Commands} \\
      \textbf{1. Trust DSCP} & \cmd{[GE0/0/1] trust dscp} (maps DSCP $\to$ internal queues!) \\ \tabhline
      \textbf{2. WRED Drop} & \cmd{drop-profile data} $\to$ \cmd{wred dscp}\newline
        \cmd{dscp af31 low-limit 40 high-limit 60 discard-percentage 40}\newline
        \cmd{dscp af32 low-limit 50 high-limit 70 discard-percentage 30} \\ \tabhline
      \textbf{3. Queue Profile} & \cmd{qos queue-profile qp1} $\to$ \cmd{schedule pq 5 wfq 3 to 4}\newline
        \cmd{queue 3 drop-profile data} $\vert$ \cmd{queue 4 drop-profile video}\newline
        \cmd{[GE0/0/3] qos queue-profile qp1} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{3-Level Nested HQoS Playbook (Lab 3.5 — Parent/Child)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Level} & \hdrtext{Exact Huawei AR6120 Commands} \\
      \textbf{1. Child (L3 Flow)} & Match \cmd{dscp ef / cs6 / af21 / af11} $\to$ behaviors:\newline
        \cmd{queue llq bandwidth pct 15} (Voice) $\vert$ \cmd{queue ef bandwidth pct 5} (Ctrl)\newline
        \cmd{queue af bandwidth pct 30} + \cmd{drop-profile video} $\to$ \cmd{traffic policy groupa-sub} \\ \tabhline
      \textbf{2. Parent (L2 VLAN)} & Match \cmd{vlan-id 10} $\to$ \cmd{traffic behavior groupa}:\newline
        \cmd{gts cir 20000 cbs 500000 queue-length 50} $\vert$ \cmd{traffic-policy groupa-sub} \\ \tabhline
      \textbf{3. Apply (L1 Port)} & \cmd{[GE0/0/3] traffic-policy enterprise outbound}\newline
        Verify: \cmd{display traffic-policy applied-record enterprise} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_HA_SPR = r"""% ==============================================================================
% sec_ha_spr.tex — Pages 9-10 [HA1-2]: VRRP, BFD, NQA, IF Backup & SPR (Lab 4)
% ==============================================================================

% ==============================================================================
% PAGE 9 [HA1]: High Availability I — VRRP Architecture & Load Balancing (Lab 4.1)
% ==============================================================================
\pageheader[09 HA I: VRRP]{HA Technology I: VRRP Election, Uplink Tracking \& Multi-Group LB (Lab 4.1)}{VRRP Virtual MAC/IP, Priority \& Preemption Delay, Uplink Interface Tracking, Dual-Group Load Balancing \& AR6120 VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{VRRP Dual-Group Load Balancing \& Uplink Tracking (Lab 4.1)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzVrrpHa}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{VRRP Operational Mechanics, Timers \& Election Rules}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{VRRP Parameter} & \hdrtext{Default Value \& Exact Behavior (IP Proto 112)} \\
      \textbf{Multicast \& VMAC} & Sends VRRP Advertisements to \cmd{224.0.0.18} (TTL=255). Virtual MAC = \cmd{0000-5e00-01XX} (\cmd{XX} = hex VRID 1--255). \\ \tabhline
      \textbf{Priority (0--255)} & Default = \textbf{100}. Highest priority wins Master (tie-break: highest interface IP!). \textbf{255} = IP Address Owner; \textbf{0} = Master voluntarily resigning! \\ \tabhline
      \textbf{Failover Timers} & \cmd{Adver\_Interval} = \textbf{1\,s}. Master Down Timer $= 3 \times \text{Adver} + \text{Skew}$ ($\approx 3.6$\,s; reduce to milliseconds via BFD tracking!). \\ \tabhline
      \textbf{Preemption Delay} & Preemption is \textbf{ON by default (0\,s delay)}. Always configure \cmd{preempt-mode timer delay 10} (greater than IGP convergence!) to avoid blackholing traffic on uplink recovery! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{VRRP Uplink Tracking \& Dual-Group Load Balancing CLI (Lab 4.1)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Node / Task} & \hdrtext{Exact Huawei AR6120 Commands (\cmd{[GE0/0/1]})} \\
      \textbf{R2 (VRID 1 Master)} & \cmd{vrrp vrid 1 virtual-ip 192.168.1.1}\newline
        \cmd{vrrp vrid 1 priority 120}\newline
        \cmd{vrrp vrid 1 track interface GE0/0/0 reduced 30}\newline
        \cmd{vrrp vrid 1 preempt-mode timer delay 10} \\ \tabhline
      \textbf{R2 (VRID 2 Backup)} & \cmd{vrrp vrid 2 virtual-ip 192.168.1.254}\newline
        \cmd{vrrp vrid 2 priority 110} \\ \tabhline
      \textbf{R3 (Mirror Pair)} & \cmd{vrrp vrid 1 virtual-ip 192.168.1.1} $\vert$ \cmd{priority 110}\newline
        \cmd{vrrp vrid 2 virtual-ip 192.168.1.254} $\vert$ \cmd{priority 120}\newline
        \cmd{vrrp vrid 2 track interface GE0/0/0 reduced 30} \\ \tabhline
      \textbf{Verify} & \cmd{display vrrp [brief]} (check \cmd{PriorityRun}, \cmd{Track IF}, \cmd{Delay Time}) $\vert$ \cmd{tracert 1.1.1.1} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{VRRP Tracking Penalty Math (Exam Favorite!)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Rule} & \hdrtext{Calculation Requirement} \\
      \textbf{Ensure Switchover} & $\text{Master Pri} - \text{Reduced Value} < \text{Backup Pri}$! E.g., $120 - 30 = 90 < 110$ $\Rightarrow$ R3 preempts immediately when R2's GE0/0/0 fails! \\ \tabhline
      \textbf{OSPF Silent-IF} & Set \cmd{silent-interface GE0/0/1} on LAN facing hosts so OSPF advertises \cmd{192.168.1.0/24} without sending Hellos to PCs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [HA2]: BFD, NQA, Interface Backup, Floating Routes & SPR (Lab 4.2-4.5)
% ==============================================================================
\pageheader[10 HA II: BFD/NQA/SPR]{HA Technology II: BFD, NQA, Interface Backup, Floating Routes \& SPR (Labs 4.2--4.5)}{Static/Dynamic BFD Linkage, NQA SLA Probing, Active/Standby Interface Backup, Floating Static Routes \& Smart Policy Routing (SPR)}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Link Detection (BFD / NQA) Failover Triad \& SPR Dynamic Steering}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHaSprFlow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Branch WAN Redundancy Mechanisms Comparison (Labs 4.2--4.5)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{HA Mechanism} & \hdrtext{Trigger Signal} & \hdrtext{Strengths \& Typical WAN Branch Role} \\
      \textbf{BFD (Lab 4.2)} & UDP 3784/4784 (ms) & Fastest fault detection (10--50\,ms); binds to Static Routes, VRRP, OSPF, BGP! Requires BFD on peer (except One-Arm Echo). \\ \tabhline
      \textbf{NQA (Lab 4.3)} & ICMP / TCP / HTTP & Works against \textbf{ANY IP / server} (no peer config needed!); measures Delay, Jitter \& Loss; binds to Static Routes / VRRP / SPR! \\ \tabhline
      \textbf{IF Backup (Lab 4.4)} & Primary IF Down & Simple physical active/standby failover (\cmd{standby interface}); backup IF stays Down until primary fails (e.g., LTE backup!). \\ \tabhline
      \textbf{Floating Route (4.4)} & Tracked Primary Down & Backup static route with worse \cmd{preference} (e.g., \cmd{80} vs def \cmd{60}); activates automatically when primary BFD/NQA fails! \\ \tabhline
      \textbf{SPR (Lab 4.5)} & NQA SLA Thresholds & \textbf{Smart Policy Routing}: dynamically switches app flows between multiple live WAN links based on Delay, Jitter, Loss & CMI! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{BFD, NQA, Floating Route \& IF Backup VRP CLI (Labs 4.2--4.4)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{Exact Huawei AR6120 Commands} \\
      \textbf{Static BFD (4.2)} & \cmd{bfd} $\to$ \cmd{bfd s1 bind peer-ip 10.1.12.2 interface GE0/0/0}\newline
        \cmd{discriminator local 10} $\vert$ \cmd{discriminator remote 20} $\vert$ \cmd{commit}\newline
        \cmd{ip route-static 10.2.0.0 24 10.1.12.2 track bfd-session s1} \\ \tabhline
      \textbf{NQA + Float (4.3--4)} & \cmd{nqa test-instance admin icmp1} $\to$ \cmd{test-type icmp}\newline
        \cmd{destination-address ipv4 10.1.12.2} $\vert$ \cmd{frequency 10} $\vert$ \cmd{start now}\newline
        \cmd{ip route-static 0.0.0.0 0 10.1.12.2 track nqa admin icmp1}\newline
        \cmd{ip route-static 0.0.0.0 0 10.1.13.3 preference 80} \\ \tabhline
      \textbf{IF Backup (4.4)} & \cmd{[GE0/0/0] standby interface GE0/0/1}\newline
        \cmd{standby timer delay 5 10} (switchover 5\,s / switchback 10\,s) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Smart Policy Routing (SPR) Core CLI (Lab 4.5)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SPR Block} & \hdrtext{Exact Huawei AR6120 Commands} \\
      \textbf{1. Link Group} & \cmd{link-group lg1} $\to$ \cmd{link-interface GE0/0/0} (binds NQA probe!) \\ \tabhline
      \textbf{2. Policy Node} & \cmd{smart-policy-route} $\to$ \cmd{service-map sm1} (ACL match)\newline
        \cmd{threshold delay 100 loss 5} $\vert$ \cmd{link-group lg1 master} $\vert$ \cmd{lg2 backup} \\ \tabhline
      \textbf{3. Verify} & \cmd{display smart-policy-route link-group} $\vert$ \cmd{display nqa results} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SDWAN_CORE = r"""% ==============================================================================
% sec_sdwan_core.tex — Pages 11-13 [SDWArch, SDWDep, SDWNet]: SD-WAN Core
% ==============================================================================

% ==============================================================================
% PAGE 11 [SDWArch]: SD-WAN Architecture, Components & Control/Data Planes
% ==============================================================================
\pageheader[11 SD-WAN Arch]{SD-WAN Architecture: iMaster NCE-WAN, RR / vRR, CPE, IWG \& Planes}{Management/Control/Forwarding Plane Separation, Core SD-WAN Components, TNP Abstraction, BGP EVPN Control \& Overlay IPsec Data Plane}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{Huawei SD-WAN 3-Plane Architecture \& Core Components}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanPlanes}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core Huawei SD-WAN Component Roles Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Component} & \hdrtext{Role, Plane \& Deployment Flexibility} \\
      \textbf{iMaster NCE-WAN} & \textbf{Management + Orchestration Plane}: centralized GUI, multi-tenant portal, ZTP engine, intent-to-config translator (NETCONF/YANG), and visualized O\&M! \\ \tabhline
      \textbf{RR / vRR} & \textbf{Distributed Control Plane}: dedicated AR router or virtual \textbf{vRR} (co-deployed on Hub or standalone); exchanges \textbf{TNP}, VPN routes, and IPsec SA keys via \textbf{BGP EVPN + DTLS} (does NOT forward user data!). \\ \tabhline
      \textbf{CPE / vCPE / uCPE} & \textbf{Forwarding Plane Edge}: physical AR6000/AR6120 (CPU+NP), cloud \textbf{vCPE} (NFV on AWS/Azure/Huawei Cloud), or \textbf{uCPE} (x86 hosting 3rd-party VNF firewalls/WOC!). \\ \tabhline
      \textbf{SD-WAN GW (IWG)} & \textbf{Interworking Gateway}: bridges SD-WAN overlay sites seamlessly to traditional non-SD-WAN MPLS / legacy enterprise sites! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Control Plane vs Data Plane Protocols in Huawei SD-WAN}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Plane / Channel} & \hdrtext{Protocols \& Exact Security / Function} \\
      \textbf{Mgmt Channel} & \textbf{CPE $\leftrightarrow$ NCE-WAN}: \textbf{NETCONF over SSH / TLS} for config push, \textbf{HTTP/2 / Telemetry} for real-time KPIs & alarms. \\ \tabhline
      \textbf{Control Channel} & \textbf{CPE $\leftrightarrow$ RR}: \textbf{BGP EVPN} inside \textbf{DTLS-encrypted} channel! Distributes: (1) TNP underlay IPs/NAT ports, (2) IPsec encryption keys (zero per-pair IKE storms!), (3) tenant VPN routes! \\ \tabhline
      \textbf{Data Channel} & \textbf{CPE $\leftrightarrow$ CPE}: \textbf{EVPN Overlay Tunnels} (GRE/UDP + \textbf{IPsec ESP} encryption) built automatically between matching Transport Networks (TNs: MPLS$\leftrightarrow$MPLS, Inet$\leftrightarrow$Inet)! \\ \tabhline
      \textbf{TNP \& TN} & \textbf{TN} = Transport Network (e.g., \cmd{MPLS}, \cmd{Internet1}, \cmd{LTE}). \textbf{TNP} = WAN interface binding to a TN (auto-discovers public NAT IP via STUN/RR!). \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Control-Forwarding Separation Win: \normalfont Even if \textbf{iMaster NCE-WAN} goes completely offline, existing SD-WAN tunnels, RR route exchange, and branch data forwarding continue running uninterrupted!}
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [SDWDep]: SD-WAN Deployment — Tenancy, ZTP & Controller HA (Lab 5.1-3)
% ==============================================================================
\pageheader[12 ZTP \& Tenancy]{SD-WAN Deployment: Multi-Tenancy, ZTP Onboarding \& HA (Labs 5.1--5.3)}{System/MSP/Tenant Hierarchy, Email/USB/DHCP/ESN ZTP Modes, Controller Cluster Redundancy \& Lab 5.1--5.3 Workflow}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{iMaster NCE-WAN Zero-Touch Provisioning (ZTP) Pipeline (Lab 5.1--5.3)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanZtp}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Comparison of Huawei SD-WAN ZTP Onboarding Modes}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{ZTP Mode} & \hdrtext{WAN Access Type} & \hdrtext{Operational Procedure \& Best Fit} \\
      \textbf{Email-Based} & Static IP / PPPoE / DHCP / LTE & NCE emails a deployment URL to onsite staff $\to$ plug laptop into CPE mgmt port \& click URL $\to$ CPE downloads config \& registers! \\ \tabhline
      \textbf{USB-Based} & Any WAN access & Export encrypted config files from NCE to USB flash drive (batch staging in warehouse!) $\to$ plug USB into CPE \& power on! \\ \tabhline
      \textbf{DHCP / RQC} & DHCP-assigned WAN & Zero onsite interaction! CPE boots $\to$ gets IP + \textbf{Option 148} (or queries Huawei \textbf{RQC} by ESN) $\to$ auto-connects to NCE! \\ \tabhline
      \textbf{CLI Bootstrap} & Lab / Manual fallback & Manually set WAN IP, default route, and NETCONF callhome NCE IP/port (used when ZTP channel is unavailable). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{3-Tier Multi-Tenancy Planning (Lab 5.1 — NCE-WAN)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Admin Role} & \hdrtext{Permissions \& Responsibilities} \\
      \textbf{System Admin} & Platform install, license management, south/northbound certificates, DR cluster HA, and creating MSP accounts. \\ \tabhline
      \textbf{MSP Admin} & Manages global resources (Transport Networks, shared RRs, PoP gateways, IWG pools) and creates isolated \textbf{Tenant} accounts! \\ \tabhline
      \textbf{Tenant Admin} & Owns enterprise sites, CPE ESNs, overlay VNs/topologies, traffic steering/security policies, and branch O\&M dashboards! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Lab 5.1--5.3 Controller Deployment Checklist}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.70cm} M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Lab 5 Task} & \hdrtext{Key NCE-WAN GUI Operations} \\
      \textbf{5.1} & \textbf{Tenancy Plan} & Create MSP $\to$ allocate RR \& WAN resources $\to$ create Enterprise Tenant. \\ \tabhline
      \textbf{5.2} & \textbf{Network Design} & Define global \textbf{Transport Networks (MPLS / Internet)}, Underlay/Overlay IP pools, and RR sites! \\ \tabhline
      \textbf{5.3} & \textbf{Device Deploy} & Create sites (Hub + Spokes), bind AR6120 ESNs, configure WAN links/TNPs, trigger ZTP \& verify \textbf{Normal (Online)}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [SDWNet]: SD-WAN Overlay Networking, Routing & Interlink (Lab 5.4)
% ==============================================================================
\pageheader[13 Overlay Net]{SD-WAN Networking: Overlay Topologies, Routing \& Dual-CPE Interlink (Lab 5.4)}{Hub-Spoke / Full-Mesh / Partial-Mesh / Hierarchical / Multi-PoP Models, Per-VN Topologies, Underlay vs Overlay Routing \& Dual-CPE Interlink}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Per-VN Overlay Topologies \& Dual-CPE Interlink Gateway}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanOverlay}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SD-WAN Overlay Topology Models (20+ Orchestrated Patterns)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Topology Model} & \hdrtext{Tunnel Scaling} & \hdrtext{Traffic Path \& Ideal Enterprise Fit} \\
      \textbf{Hub-Spoke} & $O(N)$ (Minimal) & All spoke-to-spoke traffic traverses HQ/Hub (central firewall/audit; best for retail/banking POS!). \\ \tabhline
      \textbf{Full-Mesh} & $O(N^2)$ (High) & Direct CPE-to-CPE tunnels between all sites; lowest latency (ideal for VoIP/video in small-to-mid networks!). \\ \tabhline
      \textbf{Partial-Mesh} & Custom subset & Selected key sites form direct tunnels while small branches stay Hub-Spoke (balances latency \& CPE memory!). \\ \tabhline
      \textbf{Hierarchical / Multi-PoP} & Regional tiers & Spokes connect to regional Hubs / nearest MSP PoPs; Hubs/PoPs interconnect in full-mesh (scales to \textbf{1,000+ sites!}). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Underlay vs Overlay Routing \& Dual-CPE Interlink Design}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Routing Domain} & \hdrtext{Protocol Choices \& Lab 5.4 Rules} \\
      \textbf{WAN Underlay} & Static default / DHCP / PPPoE / EBGP to ISP PE — goal is ONLY reachability to NCE-WAN, RR, and peer TNP IPs! \\ \tabhline
      \textbf{LAN-Side (Site)} & Static, OSPF, or BGP between CPE and branch L3 switch (imported into tenant VN VRF!). \\ \tabhline
      \textbf{Overlay (CPE--RR)} & \textbf{BGP EVPN} advertises LAN prefixes per VN + Site ID + Color/Link info; RR filters/reflects strictly according to VN topology (Hub-Spoke vs Mesh)! \\ \tabhline
      \textbf{Dual-CPE Interlink} & Dedicated physical/logical link between CPE-1 \& CPE-2 at one site: merges them into \textbf{one logical CPE} so both share each other's WAN uplinks! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Legacy MPLS Interworking (IWG) \& Site-to-Site Migration}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Migration Mode} & \hdrtext{How SD-WAN Interworks with Legacy Sites} \\
      \textbf{Hub as IWG} & Existing HQ Hub CPE peers with legacy MPLS CE/PE via OSPF/BGP and redistributes routes into SD-WAN overlay! \\ \tabhline
      \textbf{Dedicated IWG} & Carrier/MSP deploys high-capacity \textbf{SD-WAN Gateways} bridging multi-tenant SD-WAN overlays to legacy carrier MPLS L3VPNs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase1_and_qos() -> None:
    # 1. Fix 16/SDWCloud -> 16/Cloud in track_config.tex (zeros all 19 overfull hboxes!)
    tc = ROOT / "track_config.tex"
    if tc.exists():
        txt = tc.read_text(encoding="utf-8")
        if "16/SDWCloud" in txt:
            tc.write_text(txt.replace("16/SDWCloud", "16/Cloud", 1), encoding="utf-8", newline="\n")
            print(" [OK] Shortened 16/SDWCloud -> 16/Cloud in track_config.tex")
        else:
            print(" [SKIP] track_config.tex already updated")

    # 2. Replace Page 8 stub in sec_qos_hqos.tex with production Page 8
    qp = ROOT / "sec_qos_hqos.tex"
    if qp.exists():
        qtxt = qp.read_text(encoding="utf-8")
        pat = re.compile(r"\\pageheader\[08 WRED \\& HQoS\].*\Z", re.S)
        if pat.search(qtxt):
            qtxt = pat.sub(lambda _: PAGE8_QOS2.lstrip("\n"), qtxt, count=1)
            qp.write_text(qtxt, encoding="utf-8", newline="\n")
            print(" [OK] Updated Page 08 [QoS2] in sec_qos_hqos.tex")


def main() -> None:
    patch_phase1_and_qos()
    files = {
        "macros_ha_sdwcore.tex": MACROS_HA_SDWCORE,
        "sec_ha_spr.tex": SEC_HA_SPR,
        "sec_sdwan_core.tex": SEC_SDWAN_CORE,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 08-13)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
