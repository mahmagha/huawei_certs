#!/usr/bin/env python3
r"""
gen_hcie_carrier_phase3.py — Phase 2 Hotfix + Phase 3 Final Production Sheets (Pages 14-20)
1. Escapes '&' on line 61 of sec_sr_ha.tex.
2. Populates final 7 sheets (Pages 14-20):
   - macros_car_p3.tex : 6 cached hw_tikz diagrams (ADN/LEAN, NCE-IP, iFIT, Auto/AOC, Sec/O&M, Design)
   - sec_adn_nce.tex   : P14 [ADN], P15 [NCEIP], P16 [iFIT]
   - sec_ops_exam.tex  : P17 [NetAu], P18 [SecOM], P19 [Desgn], P20 [Traps]

Usage:
    cd ~/Projects/huawei/binders/hcie-carrier
    python3 gen_hcie_carrier_phase3.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_CAR_P3 = r"""% ==============================================================================
% macros_car_p3.tex — Shared hw_tikz Diagrams for Pages 14-19 (ADN / Ops / Des)
% ==============================================================================

% ---- P14: ADN (Autonomous Driving Network L0-L5), LEAN & Full-Stack AI -------
\newcommand{\tikzCarAdnLean}{%
  \cachetikz{car-adn-lean}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{Autonomous Driving Network (ADN L0--L5): LEAN Principles \& 3-Tier Full-Stack AI}

      \node[hw box, hw dark, minimum width=3.95cm, minimum height=1.24cm] (ai1) at (2.25, 1.72)
        {\textbf{1. Cloud AI (Training)}\hwSub{AI Dev Platform}\hwSub{Model Training-as-Service}\hwSub{Global Knowledge Base}};
      \node[hw box, hw blue, minimum width=4.05cm, minimum height=1.24cm] (ai2) at (6.90, 1.72)
        {\textbf{2. Network AI (NCE-IP)}\hwSub{Online Inference Engine}\hwSub{Single-Domain Autonomy}\hwSub{Cross-Domain Coord.}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (ai3) at (11.55, 1.72)
        {\textbf{3. Device AI (NE Chip)}\hwSub{Built-In NE AI Chip}\hwSub{Real-Time Data Sensing}\hwSub{Local ms Inference}};

      \draw[hw biarr, ceeBlue] (ai1.east) -- (ai2.west);
      \draw[hw biarr, ceeGreen!80!black] (ai2.east) -- (ai3.west);

      \hwNoteStrip[hw aqua]{6.90, 0.34}{13.20cm}{\textbf{LEAN Network:} \textbf{L}ightweight, \textbf{E}lastic, \textbf{A}utomatic, \textbf{N}ormalized $\to$ drives carrier evolution from L2 (Partial) to L4/L5 Autonomy!}
    \end{tikzpicture}%
  }%
}

% ---- P15: iMaster NCE-IP Carrier Controller (BGP-LS, PCEP & Global Opt) ------
\newcommand{\tikzCarNceIp}{%
  \cachetikz{car-nce-ip}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{iMaster NCE-IP Carrier Controller: BGP-LS Topology $\to$ PCE Global Path Opt $\to$ BGP SR Policy}

      \node[hw box, hw violet, minimum width=3.15cm, minimum height=1.24cm] (oss) at (1.92, 1.72)
        {\textbf{Carrier OSS / BSS}\hwSub{Service Work Orders}\hwSub{Northbound RESTful}\hwSub{YANG / Open APIs}};
      \node[hw box, hw blue, minimum width=4.15cm, minimum height=1.24cm] (nce) at (6.90, 1.72)
        {\textbf{iMaster NCE-IP (4-in-1)}\hwSub{Manage + Control + Analyze + AI}\hwSub{Centralized PCE Path Engine}\hwSub{Bandwidth / Delay / Disjoint}};
      \node[hw dev, hw green, minimum width=3.15cm, minimum height=1.24cm] (net) at (11.88, 1.72)
        {Carrier IP / SRv6\hwSub{RR Exports \textbf{BGP-LS}}\hwSub{PCEP / \textbf{BGP SR Policy}}\hwSub{NETCONF + gRPC}};

      \draw[hw biarr, ceeViolet, line width=0.90pt] (oss.east) -- node[hw lbl, above=1pt, text=ceeViolet] {REST} (nce.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (nce.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {BGP-LS/PCEP} (net.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Global Optimization:} Re-optimizes congested backbone trunks automatically when link utilization or TWAMP delay breaches SLA!}
    \end{tikzpicture}%
  }%
}

% ---- P16: iFIT (RFC 8321) In-Band Flow Telemetry & gRPC Push -----------------
\newcommand{\tikzCarIfit}{%
  \cachetikz{car-ifit-telem}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{iFIT (In-Situ Flow Information Telemetry — RFC 8321): Real-Flow Coloring ($10^{-6}$) \& Hop-by-Hop Pinpoint}

      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.66cm] (in) at (1.50, 1.66) {Ingress PE\hwSub{Colors Real Pkts}\hwSub{Marks Loss/Delay}};
      \node[hw dev, hw violet, minimum width=2.45cm, minimum height=0.66cm] (p1) at (5.10, 1.66) {Transit P1\hwSub{Counts Color Block}\hwSub{Zero Drop (0)}};
      \node[hw dev, hw red, minimum width=2.45cm, minimum height=0.66cm] (p2) at (8.70, 1.66) {Transit P2 ($\times$)\hwSub{Detects Drop!}\hwSub{Reports via gRPC}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.66cm] (eg) at (12.30, 1.66) {Egress PE\hwSub{Strips iFIT Hdr}\hwSub{E2E SLA Report}};

      \draw[hw arr, ceeBlue, line width=0.90pt] (in.east) -- (p1.west);
      \draw[hw arr, withdrawnred, line width=0.90pt] (p1.east) -- node[hw lbl, above=1pt, text=withdrawnred] {Loss} (p2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (p2.east) -- (eg.west);

      \node[hw box, hw orange, minimum width=7.25cm, minimum height=0.44cm] (col) at (6.90, 2.42)
        {\textbf{iMaster NCE-IP Analyzer (gRPC / GPB):} Isolates Exact Faulty Link (P1--P2) in Seconds!};
      \draw[hw dasharr, wireOrange] (p2.north) -- (col.south);

      \hwNoteStrip[hw aqua]{6.90, 0.34}{13.20cm}{\textbf{Why iFIT Beats TWAMP/NQA:} Measures \textbf{100\% real customer packets} (zero synthetic probe overhead) at \textbf{$10^{-6}$} loss precision!}
    \end{tikzpicture}%
  }%
}

% ---- P17: Carrier Automation (NETCONF/YANG, OpenConfig & Huawei AOC) ---------
\newcommand{\tikzCarAutoAoc}{%
  \cachetikz{car-auto-aoc}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Carrier Network Programmability: OpenConfig / Native YANG $\to$ Huawei AOC (SSP + SND) $\to$ Multi-Vendor}

      \node[hw box, hw blue, minimum width=3.15cm, minimum height=1.24cm] (ssp) at (1.92, 1.72)
        {\textbf{SSP Service Package}\hwSub{L3VPN / EVPN / SRv6}\hwSub{Service YANG + Jinja2}\hwSub{Intent-to-Device Map}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (aoc) at (6.90, 1.72)
        {\textbf{Huawei AOC Platform}\hwSub{Dry-Run Diff Preview}\hwSub{2-Phase Multi-NE Commit}\hwSub{Sync-From / 1-Click Rollback}};
      \node[hw box, hw green, minimum width=3.15cm, minimum height=1.24cm] (snd) at (11.88, 1.72)
        {\textbf{SND + OpenConfig}\hwSub{Huawei NE8000 / 9000}\hwSub{3rd-Party Vendors}\hwSub{NETCONF (830) / CLI}};

      \draw[hw arr, ceeBlue] (ssp.east) -- (aoc.west);
      \draw[hw arr, ceeGreen!80!black] (aoc.east) -- (snd.west);

      \hwNoteStrip[hw red]{6.90, 0.34}{13.20cm}{\textbf{Carrier Scale:} AOC eliminates manual CLI scripts across multi-vendor backbones with atomic all-or-nothing transactions!}
    \end{tikzpicture}%
  }%
}

% ---- P18: Carrier Security (FlowSpec / Anti-DDoS / RPKI) & O&M Fault Trees ---
\newcommand{\tikzCarSecOm}{%
  \cachetikz{car-sec-om}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Carrier Security Defense Pipeline (RPKI + BGP FlowSpec + Anti-DDoS Scrubbing) \& Fault Demarcation}

      \node[hw step, hw red, minimum width=2.85cm, minimum height=1.18cm] (s1) at (1.72, 1.74)
        {\textbf{1. Detect (NetStream)}\hwSub{Anti-DDoS Detector}\hwSub{Flags Volumetric}\hwSub{SYN / UDP Flood}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (s2) at (5.16, 1.74)
        {\textbf{2. Divert (FlowSpec)}\hwSub{BGP FlowSpec / RTBH}\hwSub{Redirects Attack Flow}\hwSub{to Scrubbing Center}};
      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (s3) at (8.60, 1.74)
        {\textbf{3. Scrub \& Reinject}\hwSub{AntiDDoS Cleaner}\hwSub{Drops Malicious Pkts}\hwSub{Reinjects Clean Flow}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (s4) at (12.04, 1.74)
        {\textbf{4. Control Harden}\hwSub{\textbf{RPKI ROA} Origin Val}\hwSub{GTSM (TTL=255)}\hwSub{CoPP / Local-URPF}};

      \draw[hw arr, withdrawnred] (s1.east) -- (s2.west);
      \draw[hw arr, wireOrange] (s2.east) -- (s3.west);
      \draw[hw arr, ceeBlue] (s3.east) -- (s4.west);

      \hwNoteStrip[hw red]{6.90, 0.36}{13.20cm}{\textbf{FlowSpec vs RTBH:} RTBH blackholes ALL traffic to victim IP; \textbf{BGP FlowSpec} filters surgical L3/L4 tuples without collateral outage!}
    \end{tikzpicture}%
  }%
}

% ---- P19: End-to-End 5G / FBB / Cloud-Era Carrier IP Design Blueprint --------
\newcommand{\tikzCarDesign}{%
  \cachetikz{car-e2e-design}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{End-to-End 5G / FBB / Cloud-Era Carrier IP Target Design Blueprint (HCIE-Carrier)}

      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (d1) at (1.82, 1.72)
        {\textbf{1. Access (L3-Edge)}\hwSub{ATN / OLT $\to$ CSG}\hwSub{SyncE + 1588v2}\hwSub{10G/25G + FlexE}};
      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (d2) at (5.20, 1.72)
        {\textbf{2. Metro (FMC)}\hwSub{vBRAS CUPS (FBB)}\hwSub{SRv6 / G-SRv6}\hwSub{EVPN Unified VPN}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (d3) at (8.60, 1.72)
        {\textbf{3. Core Backbone}\hwSub{Dual-Plane NE9000}\hwSub{TI-LFA + S-BFD + NSR}\hwSub{Flex-Algo + BIERv6}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (d4) at (11.98, 1.72)
        {\textbf{4. ADN Brain}\hwSub{iMaster NCE-IP}\hwSub{iFIT ($10^{-6}$) + gRPC}\hwSub{AOC + FlowSpec}};

      \draw[hw biarr, headerbg, line width=0.90pt] (d1.east) -- (d2.west);
      \draw[hw biarr, headerbg, line width=0.90pt] (d2.east) -- (d3.west);
      \draw[hw biarr, headerbg, line width=0.90pt] (d3.east) -- (d4.west);

      \hwNoteStrip[hw muted]{6.90, 0.34}{13.20cm}{\textbf{Design Goal:} One converged IPv6+ / SRv6 / EVPN network delivering 5G uRLLC, 4K IPTV, and B2B cloud private lines with L4 autonomy!}
    \end{tikzpicture}%
  }%
}
"""

SEC_ADN_NCE = r"""% ==============================================================================
% sec_adn_nce.tex — Pages 14-16 [ADN, NCEIP, iFIT]: ADN, NCE-IP & iFIT
% ==============================================================================

% ==============================================================================
% PAGE 14 [ADN]: Autonomous Driving Network (ADN L0-L5), LEAN & Full-Stack AI
% ==============================================================================
\pageheader[14 ADN \& LEAN]{Autonomous Driving Network (ADN L0--L5), LEAN \& Full-Stack AI}{TM Forum Autonomy Levels L0--L5, LEAN Network Principles, 3-Tier Full-Stack AI (Device/Network/Cloud) \& Closed-Loop O\&M}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{ADN 3-Tier Full-Stack AI \& LEAN Target Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarAdnLean}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Autonomous Driving Network Levels (L0--L5 Evolution)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{1.15cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Level} & \hdrtext{Autonomy Tier} & \hdrtext{Operational Characteristics} \\
      \textbf{L0 / L1} & Manual / Assisted & Human executes all O\&M; basic CLI scripts \& static NMS alarms. \\ \tabhline
      \textbf{L2} & Partial Autonomous & Automated workflows for specific tasks; human handles complex fault locating. \\ \tabhline
      \textbf{L3} & Conditional Auto & \textbf{Real-time perception} (iFIT/Telemetry) + self-healing in defined domains! \\ \tabhline
      \textbf{L4 / L5} & High / Full Auto & \textbf{Intent-driven} predictive self-optimization across cross-domain networks! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Two Core ADN Architectural Innovations}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{ADN Innovation} & \hdrtext{Carrier Value} \\
      \textbf{1. Full-Stack AI} & Device AI (ms sensing) + Network AI (online inference) + Cloud AI (model training-as-a-service)! \\ \tabhline
      \textbf{2. Domain Autonomy} & Single-domain closed-loop autonomy (IP, Optical, Wireless) + cross-domain BSS/OSS orchestration! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [NCEIP]: iMaster NCE-IP Carrier Controller & Global Path Optimization
% ==============================================================================
\pageheader[15 NCE-IP Ctrl]{iMaster NCE-IP Carrier Controller: BGP-LS, PCEP \& Global Optimization}{BGP-LS Topology/Delay Collection, PCEP vs BGP SR Policy Delivery, Multi-Constraint PCE Engine \& Automated Re-Optimization}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{iMaster NCE-IP Carrier Control \& Optimization Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarNceIp}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{NCE-IP Southbound Control Protocols Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol} & \hdrtext{Exact Role Between NCE-IP and Carrier Routers} \\
      \textbf{BGP-LS (RFC 7752)} & Collects live IGP topology, SR/SRv6 SIDs, FlexE slices, and TWAMP link delay from RRs! \\ \tabhline
      \textbf{BGP SR Policy} & Standard scalable delivery of SR-MPLS / SRv6 Policies to headend PEs via RRs (preferred for large carriers!). \\ \tabhline
      \textbf{PCEP (Stateful)} & Direct TCP 4189 session to headend PE for real-time bandwidth-constrained path delegation! \\ \tabhline
      \textbf{NETCONF / gRPC} & NETCONF (XML/YANG) pushes service configs; gRPC Telemetry streams sub-second KPIs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Carrier PCE Optimization Triggers}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Trigger} & \hdrtext{Automated NCE-IP Action} \\
      \textbf{Congestion Threshold} & When trunk load exceeds threshold (e.g., 70\%), PCE shifts selected SR Policies to under-utilized paths! \\ \tabhline
      \textbf{SLA Deterioration} & When iFIT/TWAMP reports delay or loss breach, PCE computes a compliant backup path and pushes it instantly! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [iFIT]: iFIT (RFC 8321) In-Band Flow Telemetry & gRPC Push
% ==============================================================================
\pageheader[16 iFIT \& Telem]{iFIT (RFC 8321) In-Band Flow Telemetry ($10^{-6}$) \& gRPC Push}{Alternate-Marking Real-Flow Coloring, E2E vs Hop-by-Hop Measurement, Auto-Learning Flows \& gRPC/GPB Telemetry Pipeline}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{iFIT Alternate-Marking Coloring \& Hop-by-Hop Fault Isolation}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarIfit}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{iFIT vs Traditional Active OAM (TWAMP / NQA / Y.1731)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{TWAMP / NQA (Active)} & \hdrtext{iFIT (In-Band — RFC 8321)} \\
      \textbf{Measured Traffic} & Synthetic probe packets (can miss ECMP hash!) & \textbf{100\% real customer service packets!} \\ \tabhline
      \textbf{Loss Precision} & Coarse ($10^{-3}$--$10^{-4}$) & \textbf{Ultra-high ($10^{-6}$)} per-flow precision! \\ \tabhline
      \textbf{Fault Pinpoint} & E2E only (cannot locate transit drop hop) & \textbf{Hop-by-hop} demarcation in seconds! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{iFIT Deployment Modes on SR-MPLS \& SRv6}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{iFIT Mode} & \hdrtext{Operational Scope} \\
      \textbf{Static / Dynamic} & \textbf{Static}: configured per VPN/5-tuple; \textbf{Dynamic}: ingress PE auto-learns active flows and signals transit/egress! \\ \tabhline
      \textbf{SRv6 iFIT Header} & Inserts iFIT Flow-ID + L/D coloring bits inside IPv6 \textbf{Hop-by-Hop / Destination Options} header! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_OPS_EXAM = r"""% ==============================================================================
% sec_ops_exam.tex — Pages 17-20 [NetAu, SecOM, Desgn, Traps]: Auto/Sec/Design
% ==============================================================================

% ==============================================================================
% PAGE 17 [NetAu]: Carrier Network Automation — NETCONF, OpenConfig & AOC
% ==============================================================================
\pageheader[17 Carrier Auto]{Carrier Network Automation: NETCONF / YANG, OpenConfig \& Huawei AOC}{Multi-Vendor Carrier Automation, OpenConfig vs Native YANG, Huawei AOC (SSP/SND), Dry-Run Diff \& Atomic 2-Phase Commit}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Huawei AOC Multi-Vendor Carrier Orchestration (SSP + SND)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarAutoAoc}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Carrier Automation Standards \& Tool Roles}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Standard / Tool} & \hdrtext{Carrier Production Role} \\
      \textbf{OpenConfig YANG} & Operator-driven vendor-neutral YANG models (BGP, Interfaces, Telemetry) for multi-vendor carrier parity! \\ \tabhline
      \textbf{NETCONF + Candidate} & Stateful SSH 830 XML config with \cmd{<lock>}, \cmd{<validate>}, \cmd{<confirmed-commit>} \& rollback! \\ \tabhline
      \textbf{Huawei AOC} & Decouples business service (\textbf{SSP}) from vendor NE driver (\textbf{SND}); guarantees Dry-Run preview \& all-or-nothing multi-NE commit! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Carrier CI/CD Change Safety Checklist}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Safety Gate} & \hdrtext{Preventing Carrier-Scale Outages} \\
      \textbf{1. Dry-Run Diff} & Inspect exact XML/CLI diff across all target PEs before touching production! \\ \tabhline
      \textbf{2. Confirmed-Commit} & Auto-reverts router config if controller loses management reachability! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 18 [SecOM]: Carrier Security (FlowSpec / Anti-DDoS / RPKI) & O&M
% ==============================================================================
\pageheader[18 Sec \& O\&M]{Carrier Security (FlowSpec / Anti-DDoS / RPKI) \& Fault Trees}{Volumetric DDoS Scrubbing Pipeline, BGP FlowSpec vs RTBH, RPKI Origin Validation, CoPP/GTSM \& Carrier Fault Trees}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Carrier Anti-DDoS Scrubbing Pipeline (NetStream $\to$ FlowSpec $\to$ Clean)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarSecOm}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{High-Yield Carrier IP Fault Trees}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Carrier Symptom} & \hdrtext{Top Root Causes to Verify First} \\
      \textbf{SRv6 Policy Down} & Missing \cmd{cost-style wide}, Locator \cmd{/96} unreachable in IS-ISv6 MT, S-BFD reflector down, or MSD exceeded! \\ \tabhline
      \textbf{1588v2 Sync Fail} & Asymmetric Tx/Rx fiber length, intermediate switch missing BC/TC hardware timestamping, or BMCA priority conflict! \\ \tabhline
      \textbf{EVPN Traffic Loop} & Mismatched 10-byte ESI on dual-homed PEs, Type 4 DF election split, or missing Split-Horizon ESI label! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Control-Plane Protection (CoPP \& GTSM)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Defense} & \hdrtext{Protects Router MPU Against} \\
      \textbf{CPCAR / CoPP} & Rate-limits punted control packets (BGP/OSPF/ICMP/ARP) to protect router CPU during DDoS! \\ \tabhline
      \textbf{GTSM + Keychain} & Rejects spoofed off-link EBGP packets (TTL$<$255) \& rotates TCP auth keys without tearing down BGP! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 19 [Desgn]: End-to-End 5G / FBB / Cloud-Era Carrier IP Design
% ==============================================================================
\pageheader[19 Carrier Design]{End-to-End 5G / FBB / Cloud-Era Carrier IP Design Blueprint}{Converged FMC Target Architecture, Dual-Plane Core Design, L3-to-Edge 5G Rules, vBRAS CUPS Pool Sizing \& Migration Path}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{End-to-End 5G / FBB / Cloud-Era Carrier IP Target Blueprint}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarDesign}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Carrier Target Architecture Design Standards}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Domain} & \hdrtext{HCIE-Carrier Recommended Standard} \\
      \textbf{Backbone Topology} & Dual-Plane full-mesh / ring-to-mesh core (NE9000) with disjoint optical ducts \& $<50$\,ms TI-LFA + NSR! \\ \tabhline
      \textbf{Protocol Simplification} & Replace LDP + RSVP-TE + PIM + PWE3/VPLS with \textbf{IS-IS + SRv6/G-SRv6 + EVPN + BIERv6}! \\ \tabhline
      \textbf{SLA Differentiation} & Combine \textbf{FlexE Hard Slicing} (uRLLC/Finance) + \textbf{Flex-Algo} (Low-Delay) + \textbf{iFIT} ($10^{-6}$ SLA audit)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Phased MPLS-to-SRv6 Carrier Migration Path}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Zero-Disruption Evolution Steps} \\
      \textbf{1} & Enable Dual-Stack IPv6 + IS-ISv6 MT across metro/backbone while keeping legacy MPLS services live. \\ \tabhline
      \textbf{2} & Deploy SRv6 / G-SRv6 on upgraded PEs (legacy P routers forward SRv6 packets natively via IPv6 LPM!). \\ \tabhline
      \textbf{3} & Cut over EVPN L3VPN / 5G slices to SRv6 + iFIT under iMaster NCE-IP and retire LDP/RSVP-TE! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 20 [Traps]: Top 10 High-Frequency HCIE-Datacom-Carrier Exam Traps
% ==============================================================================
\pageheader[20 HCIE Traps]{Top 10 High-Frequency HCIE-Datacom-Carrier Written \& Lab Traps}{Rapid-Fire Expert Distinctions Across 5G Transport, vBRAS CUPS, BGP PIC, Inter-AS/CSC, G-SRv6, FlexE, 1588v2, BIERv6 \& iFIT}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[withdrawnred]{Traps 1--5: 5G, BNG, Routing, VPN \& SRv6}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Carrier Distinction} \\
      \textbf{1} & \textbf{vBRAS CUPS Interfaces:} Mgmt = \textbf{NETCONF}; Control = \textbf{CUSP}; Service (auth punt) = \textbf{VXLAN}! \\ \tabhline
      \textbf{2} & \textbf{BGP PIC Core vs Edge:} PIC Core protects \textbf{IGP Next-Hop} failure; PIC Edge protects \textbf{Egress PE / PE--CE} failure ($<50$\,ms)! \\ \tabhline
      \textbf{3} & \textbf{CSC Label Stack:} Carrier's Carrier uses \textbf{3 labels}; Level-1 backbone holds \textbf{ZERO} Level-2 customer end routes! \\ \tabhline
      \textbf{4} & \textbf{G-SRv6 Compression:} Packs \textbf{4 $\times$ 32-bit C-SIDs} per 128-bit slot (cuts SRH overhead up to 75\%) while staying RFC 8754 compatible! \\ \tabhline
      \textbf{5} & \textbf{GR vs NSR:} \textbf{GR} requires peer Helper support; \textbf{NSR} syncs state to standby MPU with \textbf{zero peer dependency}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeBlue]{Traps 6--10: Slicing, Clock, Multicast, iFIT \& Security}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Carrier Distinction} \\
      \textbf{6} & \textbf{FlexE Slot Size:} FlexE L1.5 TDM shim carves 100GE into \textbf{20 $\times$ 5\,Gbit/s} hard-isolated calendar slots (64B/66B)! \\ \tabhline
      \textbf{7} & \textbf{SyncE vs 1588v2:} \textbf{SyncE} syncs \textbf{Frequency ONLY} (L1); \textbf{1588v2 PTP} syncs \textbf{Phase + Time} ($\le \pm 1.5\,\mu$s for 5G TDD)! \\ \tabhline
      \textbf{8} & \textbf{BIER / BIERv6:} Eliminates per-flow $(S,G)$ state on transit BFRs using a \textbf{BitString} + BIFT bitwise AND! \\ \tabhline
      \textbf{9} & \textbf{iFIT vs TWAMP:} \textbf{iFIT} colors \textbf{100\% real customer packets} ($10^{-6}$ loss, hop-by-hop) vs synthetic TWAMP probes! \\ \tabhline
      \textbf{10} & \textbf{FlowSpec vs RTBH:} RTBH drops ALL traffic to victim IP; \textbf{BGP FlowSpec} filters surgical L3/L4 tuples! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase2() -> None:
    p = ROOT / "sec_sr_ha.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    old = r"\sectitle[ceeBlue]{SRv6 vs G-SRv6 Overhead & Hardware Efficiency}"
    new = r"\sectitle[ceeBlue]{SRv6 vs G-SRv6 Overhead \& Hardware Efficiency}"
    if old in txt:
        p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
        print(" [OK] Patched unescaped '&' in sec_sr_ha.tex")
    else:
        print(" [SKIP] sec_sr_ha.tex already patched")


def main() -> None:
    patch_phase2()
    files = {
        "macros_car_p3.tex": MACROS_CAR_P3,
        "sec_adn_nce.tex": SEC_ADN_NCE,
        "sec_ops_exam.tex": SEC_OPS_EXAM,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 20 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
