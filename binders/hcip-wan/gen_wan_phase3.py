#!/usr/bin/env python3
r"""
gen_wan_phase3.py — Phase 3 Final Production Sheets (Pages 14-20)
Populates:
  - macros_qos_nce.tex : 7 cached hw_tikz diagrams (QoS, FlexE, NCE-IP, Opt, iFIT, Tshoot, FinDesign)
  - sec_qos_slice.tex  : P14 [QoS], P15 [Slice]
  - sec_nce_ifit.tex   : P16 [NCEIP], P17 [OptCtrl], P18 [iFIT]
  - sec_ops_design.tex : P19 [WANOps], P20 [FinDes]

Usage:
    cd ~/Projects/huawei/binders/hcip-wan
    python3 gen_wan_phase3.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_QOS_NCE = r"""% ==============================================================================
% macros_qos_nce.tex — Shared hw_tikz Diagrams for Pages 14-20 (QoS, NCE & Ops)
% ==============================================================================

% ---- P14: Huawei Router DiffServ QoS Processing Pipeline (PFE + TM + SFU) ----
\newcommand{\tikzWanQosPipeline}{%
  \cachetikz{wan-qos-pipe}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Huawei NetEngine Router DiffServ QoS Processing Pipeline (Uplink LPU $\to$ SFU $\to$ Downlink LPU)}

      % Uplink Board
      \hwZone{ceeBlue}{0.20, 0.68}{5.85, 2.66}{Uplink Interface Board (Ingress PFE + TM)}
      \node[hw box, hw blue, minimum width=1.62cm, minimum height=0.95cm] (u1) at (1.18, 1.56)
        {\textbf{1. Classify}\hwSub{BA (DSCP/EXP)}\hwSub{+ MF (5-Tuple)}};
      \node[hw box, hw orange, minimum width=1.52cm, minimum height=0.95cm] (u2) at (3.02, 1.56)
        {\textbf{2. Policing}\hwSub{Ingress CAR}\hwSub{Token Bucket}};
      \node[hw box, hw aqua, minimum width=1.62cm, minimum height=0.95cm] (u3) at (4.86, 1.56)
        {\textbf{3. Ingress TM}\hwSub{WRED Drop}\hwSub{SP / WFQ}};

      % SFU
      \node[hw box, hw dark, minimum width=1.22cm, minimum height=1.20cm] (sfu) at (6.90, 1.56)
        {\textbf{SFU}\hwSub{Switch}\hwSub{Fabric}};

      % Downlink Board
      \hwZone{ceeGreen}{7.95, 0.68}{13.60, 2.66}{Downlink Interface Board (Egress PFE + TM)}
      \node[hw box, hw green, minimum width=1.62cm, minimum height=0.95cm] (d1) at (8.94, 1.56)
        {\textbf{4. Egress PFE}\hwSub{MF + Egr CAR}\hwSub{BA Re-Mark}};
      \node[hw box, hw violet, minimum width=1.62cm, minimum height=0.95cm] (d2) at (10.78, 1.56)
        {\textbf{5. Egress TM}\hwSub{WRED Avoid}\hwSub{Queue Sched}};
      \node[hw box, hw orange, minimum width=1.55cm, minimum height=0.95cm] (d3) at (12.62, 1.56)
        {\textbf{6. Shaping}\hwSub{Smooth Rate}\hwSub{Tx Signal}};

      \draw[hw arr, ceeBlue] (u1.east) -- (u2.west);
      \draw[hw arr, wireOrange] (u2.east) -- (u3.west);
      \draw[hw arr, headerbg] (u3.east) -- (sfu.west);
      \draw[hw arr, ceeGreen!80!black] (sfu.east) -- (d1.west);
      \draw[hw arr, ceeViolet] (d1.east) -- (d2.west);
      \draw[hw arr, wireOrange] (d2.east) -- (d3.west);

      \hwNoteStrip[hw orange]{6.90, 0.30}{13.20cm}{\textbf{Internal Mapping:} Ingress BA maps DSCP/EXP/802.1p $\to$ internal \textbf{Service Class + Color (Green/Yellow/Red)}; Egress maps back!}
    \end{tikzpicture}%
  }%
}

% ---- P15: FlexE Hard TDM Slicing vs Channelized Sub-IF vs Soft HQoS ----------
\newcommand{\tikzFlexeSlicing}{%
  \cachetikz{wan-flexe-slice}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Hierarchical WAN Slicing: FlexE L1.5 Hard TDM Calendar Slots vs Soft Statistical Multiplexing}

      % Left: Multi-Service Inputs
      \node[hw box, hw red, minimum width=2.45cm, minimum height=0.50cm] (sv1) at (1.55, 2.26) {\textbf{Relay Prot. / Train}\hwSub{$<$5ms Delay, 0 Loss}};
      \node[hw box, hw blue, minimum width=2.45cm, minimum height=0.50cm] (sv2) at (1.55, 1.56) {\textbf{Video / Dispatch}\hwSub{Guaranteed 50M Slice}};
      \node[hw box, hw muted, minimum width=2.45cm, minimum height=0.50cm] (sv3) at (1.55, 0.86) {\textbf{Office / Bulk}\hwSub{Best-Effort Shared}};

      % Middle: FlexE Shim Calendar (100GE PHY)
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=1.88cm] (sh) at (6.05, 1.56)
        {\textbf{FlexE Shim (L1.5 TDM Calendar)}\hwSub{Divides 100GE PHY into 20 $\times$ 5G Slots}\hwSub{(64B/66B Block Granularity)}\hwSub{Slice 1: Slots 0--3 (Hard 20G)}\hwSub{Slice 2: Slots 4--7 (Hard 20G)}\hwSub{Non-Slice: Shared Best-Effort}};

      % Right: E2E Slice Outcomes
      \node[hw box, hw green, minimum width=4.35cm, minimum height=0.52cm] (o1) at (11.30, 2.26) {\textbf{Hard Pipe 1 (FlexE)} $\to$ 100\% Isolated BW};
      \node[hw box, hw aqua, minimum width=4.35cm, minimum height=0.52cm] (o2) at (11.30, 1.56) {\textbf{Hard Pipe 2 (Chan Sub-IF)} $\to$ Dedicated Queue};
      \node[hw box, hw violet, minimum width=4.35cm, minimum height=0.52cm] (o3) at (11.30, 0.86) {\textbf{Soft Pipe (HQoS)} $\to$ Statistical Sharing};

      \draw[hw arr, withdrawnred] (sv1.east) -- (sh.west |- sv1.east);
      \draw[hw arr, ceeBlue] (sv2.east) -- (sh.west |- sv2.east);
      \draw[hw arr, shellline] (sv3.east) -- (sh.west |- sv3.east);
      \draw[hw arr, ceeGreen!80!black] (sh.east |- o1.west) -- (o1.west);
      \draw[hw arr, fiberAqua!85!black] (sh.east |- o2.west) -- (o2.west);
      \draw[hw arr, ceeViolet] (sh.east |- o3.west) -- (o3.west);

      \hwNoteStrip[hw yellow]{6.90, 0.28}{13.20cm}{\textbf{Exam Key:} Only \textbf{FlexE} provides true L1.5 TDM physical-slot isolation (zero burst interference between production \& office slices)!}
    \end{tikzpicture}%
  }%
}

% ---- P16: iMaster NCE-IP Controller Architecture & Lab 3.1/3.2 Bus -----------
\newcommand{\tikzNceIpLab}{%
  \cachetikz{wan-nceip-lab}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{iMaster NCE-IP Controller Delivery Architecture: BGP-LS, BGP SR Policy \& NETCONF (Lab 3.1 / 3.2)}

      % Top: iMaster NCE-IP
      \node[hw box, hw red, minimum width=5.65cm, minimum height=0.64cm] (nce) at (6.90, 2.26)
        {\textbf{iMaster NCE-IP Controller (PCE + NMS + Analyzer)}\hwSub{1. Collects IGP/TE Topology via \textbf{BGP-LS} \quad $\vert$ \quad 2. Pushes \textbf{SR-MPLS / SRv6 Policies} via BGP}};

      % Bottom: Lab 3 Topology
      \node[hw dev, hw blue, minimum width=1.85cm, minimum height=0.58cm] (pe1) at (1.35, 1.08) {PE1 / PE2\hwSub{1.0.0.1 / .2}\hwSub{VPN + SR Head}};
      \node[hw dev, hw violet, minimum width=2.45cm, minimum height=0.60cm] (rr) at (5.30, 1.08) {P1 / P2 (Dual RRs)\hwSub{BGP-LS + SR Policy}\hwSub{VPNv4 Reflectors}};
      \node[hw dev, hw green, minimum width=1.85cm, minimum height=0.58cm] (pe3) at (9.25, 1.08) {PE3 / PE4\hwSub{1.0.0.3 / .4}\hwSub{VPN + SR End}};
      \node[hw box, hw aqua, minimum width=2.45cm, minimum height=0.72cm] (mgmt) at (12.25, 1.08) {\textbf{Mgmt Plane}\hwSub{GE0/0/0 (172.21.17.x)}\hwSub{NETCONF + SNMP + SSH}};

      \draw[hw biarr, ceeBlue] (pe1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {IBGP} (rr.west);
      \draw[hw biarr, ceeGreen!80!black] (rr.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {IBGP} (pe3.west);
      \draw[hw arr, ceeViolet, line width=0.85pt] ([xshift=-0.45cm]rr.north) -- node[hw lbl, left=2pt, text=ceeViolet] {BGP-LS} ([xshift=-2.05cm]nce.south);
      \draw[hw arr, withdrawnred, line width=0.85pt] ([xshift=-1.15cm]nce.south) -- node[hw lbl, right=2pt, text=withdrawnred] {BGP SR Policy} ([xshift=0.45cm]rr.north);
      \draw[hw dasharr, fiberAqua!85!black] ([xshift=2.10cm]nce.south) -- (mgmt.north);

      \hwNoteStrip[hw red]{6.90, 0.28}{13.20cm}{\textbf{Lab 3 Pre-Req:} Disable \cmd{undo dcn} on NE8000, unbind \cmd{\_\_LOCAL\_OAM\_VPN\_\_} on GE0/0/0, enable IS-IS \cmd{bgp-ls enable} on RRs!}
    \end{tikzpicture}%
  }%
}

% ---- P17: Global Traffic Optimization & Intelligent Cloud-Map Loop -----------
\newcommand{\tikzWanTrafficOpt}{%
  \cachetikz{wan-traffic-opt}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{CloudWAN 3-Phase Global Traffic Optimization \& Intelligent Cloud-Map Scheduling}

      \node[hw step, hw aqua, minimum width=3.55cm, minimum height=1.22cm] (s1) at (2.05, 1.72)
        {\textbf{1. Global Collection}\hwSub{\textbf{BGP-LS:} IGP + TE BW Topo}\hwSub{\textbf{TWAMP:} Real-Time Delay}\hwSub{\textbf{Telemetry/SNMP:} Traffic}};
      \node[hw step, hw violet, minimum width=3.95cm, minimum height=1.22cm] (s2) at (6.90, 1.72)
        {\textbf{2. Multi-Constraint Comp.}\hwSub{Constraints: BW, Delay, Hop/MSD,}\hwSub{Affinity, Priority, Explicit Path}\hwSub{\textbf{Cloud-Map:} Net + Compute/Store}};
      \node[hw step, hw green, minimum width=3.55cm, minimum height=1.22cm] (s3) at (11.75, 1.72)
        {\textbf{3. Path Result Delivery}\hwSub{\textbf{BGP SR Policy} (SRv6/SR-MPLS)}\hwSub{\textbf{PCEP} (RSVP-TE / SR-TE)}\hwSub{\textbf{NETCONF/YANG} (Config)}};

      \draw[hw arr, fiberAqua!85!black] (s1.east) -- (s2.west);
      \draw[hw arr, ceeViolet] (s2.east) -- (s3.west);
      \draw[hw dasharr, ceeBlue] (s3.south) -- (11.75, 0.80) -- (2.05, 0.80) -- (s1.south);
      \node[hw lbl, text=ceeBlue] at (6.90, 0.64) {Closed-Loop Trigger: Time Range $\vert$ Link Utilization Threshold $\vert$ Traffic Burst / Congestion};

      \hwNoteStrip[hw blue]{6.90, 0.24}{13.20cm}{\textbf{Global vs Distributed:} Eliminates local SPF congestion \& tunnel-order blocking by computing all paths globally on NCE-IP!}
    \end{tikzpicture}%
  }%
}

% ---- P18: iFIT (RFC 8321) In-Band Flow Coloring & Hop-by-Hop Telemetry -------
\newcommand{\tikzIfitFlow}{%
  \cachetikz{wan-ifit-flow}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{iFIT (In-Situ Flow Information Telemetry — RFC 8321): Real-Service Hop-by-Hop SLA ($10^{-6}$ Loss Precision)}

      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.66cm] (ing) at (1.52, 1.32)
        {Ingress PE1\hwSub{1. Identify Service}\hwSub{2. Set Color Bits (L/D)}};
      \node[hw dev, hw orange, minimum width=2.25cm, minimum height=0.66cm] (tr1) at (5.10, 1.32)
        {Transit P1\hwSub{Count Colored Pkts}\hwSub{Stamp Rx/Tx Time}};
      \node[hw dev, hw orange, minimum width=2.25cm, minimum height=0.66cm] (tr2) at (8.70, 1.32)
        {Transit P2\hwSub{Count Colored Pkts}\hwSub{Stamp Rx/Tx Time}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.66cm] (egr) at (12.28, 1.32)
        {Egress PE4\hwSub{Final Count/Stamp}\hwSub{Clear Color Bits}};

      \node[hw box, hw violet, minimum width=7.25cm, minimum height=0.58cm] (an) at (6.90, 2.34)
        {\textbf{iMaster NCE-IP Analyzer (Second-Level gRPC Telemetry)}\hwSub{Computes E2E \& Per-Hop Delay, Jitter, Packet Loss ($10^{-6}$) $\to$ Auto Path Demarcation!}};

      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (ing.east) -- node[hw lbl, below=1pt, text=ceeBlue] {Colored Flow} (tr1.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (tr1.east) -- node[hw lbl, below=1pt, text=ceeBlue] {Colored Flow} (tr2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (tr2.east) -- node[hw lbl, below=1pt, text=ceeBlue] {Colored Flow} (egr.west);

      \draw[hw dasharr, ceeViolet] (ing.north) -- ([xshift=-2.80cm]an.south);
      \draw[hw dasharr, ceeViolet] (tr1.north) -- ([xshift=-1.00cm]an.south);
      \draw[hw dasharr, ceeViolet] (tr2.north) -- ([xshift=1.00cm]an.south);
      \draw[hw dasharr, ceeViolet] (egr.north) -- ([xshift=2.80cm]an.south);

      \hwNoteStrip[hw green]{6.90, 0.30}{13.20cm}{\textbf{Key Edge:} Measures \textbf{actual customer packets} (zero synthetic probe distortion); full config needed ONLY on Ingress \& Egress!}
    \end{tikzpicture}%
  }%
}

% ---- P19: CloudWAN Layered Fault Demarcation & TI-LFA / VPN FRR --------------
\newcommand{\tikzWanTshoot}{%
  \cachetikz{wan-tshoot-layers}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{CloudWAN 4-Layer Fault Demarcation Stack (Underlay $\to$ SR/SRv6 Tunnel $\to$ VPN $\to$ NCE-IP Controller)}

      \node[hw step, hw blue, minimum width=2.95cm, minimum height=1.22cm] (l1) at (1.78, 1.72)
        {\textbf{L1: IGP Underlay}\hwSub{IS-IS Wide / IPv6 MT}\hwSub{LoopBack0 /32 or /128}\hwSub{MTU + \cmd{undo dcn}}};
      \node[hw step, hw green, minimum width=2.95cm, minimum height=1.22cm] (l2) at (5.20, 1.72)
        {\textbf{L2: SR / SRv6 Tunnel}\hwSub{SRGB / Node / Adj SID}\hwSub{SRv6 Locator / End}\hwSub{\cmd{display tunnel-info}}};
      \node[hw step, hw violet, minimum width=2.95cm, minimum height=1.22cm] (l3) at (8.62, 1.72)
        {\textbf{L3: VPN \& Recursion}\hwSub{VRF RD / RT + Color}\hwSub{\cmd{tnl-policy} / \cmd{prefix-sid}}\hwSub{RR \cmd{undo policy vpn-t}}};
      \node[hw step, hw red, minimum width=2.95cm, minimum height=1.22cm] (l4) at (12.04, 1.72)
        {\textbf{L4: NCE-IP Control}\hwSub{NETCONF / SNMP}\hwSub{BGP-LS Topo Sync}\hwSub{BGP SR Policy Push}};

      \draw[hw arr, ceeBlue] (l1.east) -- (l2.west);
      \draw[hw arr, ceeGreen!80!black] (l2.east) -- (l3.west);
      \draw[hw arr, ceeViolet] (l3.east) -- (l4.west);

      \hwNoteStrip[hw muted]{6.90, 0.36}{13.20cm}{\textbf{Fastest Verification:} Always check \cmd{display tunnel-info all} + \cmd{display ip routing-table vpn-instance <v> <p> verbose} first!}
    \end{tikzpicture}%
  }%
}

% ---- P20: Financial Two-City Three-Center Dual-Plane CloudWAN Design ---------
\newcommand{\tikzFinWanDesign}{%
  \cachetikz{wan-fin-design}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Financial Bearer WAN Practice: Two-City Three-Center Dual-Plane SRv6 + FlexE + iFIT Blueprint}

      % Dual Planes
      \node[hw box, hw blue, minimum width=4.65cm, minimum height=0.58cm] (pa) at (3.65, 2.26)
        {\textbf{Plane A (Primary Production — FlexE Slice 1)}\hwSub{Core Banking / Settlement $\vert$ SRv6 Policy (Low Delay)}};
      \node[hw box, hw green, minimum width=4.65cm, minimum height=0.58cm] (pb) at (10.15, 2.26)
        {\textbf{Plane B (Backup / Office — FlexE Slice 2)}\hwSub{OA / Video / DR Sync $\vert$ SRv6 Policy (High BW / WCMP)}};

      % Three Centers & Branches
      \node[hw dev, hw violet, minimum width=2.55cm, minimum height=0.62cm] (dc1) at (1.72, 1.15)
        {City A: Primary DC\hwSub{DC-PE1/2 + TI-LFA}\hwSub{WDM to Intra-City DR}};
      \node[hw dev, hw aqua, minimum width=2.55cm, minimum height=0.62cm] (dc2) at (5.18, 1.15)
        {City A: Intra-City DR\hwSub{Active-Active Sync}\hwSub{$<$2ms Fiber Ring}};
      \node[hw dev, hw orange, minimum width=2.55cm, minimum height=0.62cm] (dc3) at (8.64, 1.15)
        {City B: Remote DR\hwSub{MSTP / OTN Dual Link}\hwSub{Async Replication}};
      \node[hw dev, hw red, minimum width=2.55cm, minimum height=0.62cm] (br) at (12.10, 1.15)
        {Provincial Branches\hwSub{Dual-Homed BR-PE}\hwSub{VPN FRR + BFD}};

      \draw[hw link, ceeBlue] (dc1.north) -- (pa.south west);
      \draw[hw link, ceeBlue] (dc2.north) -- (pa.south east);
      \draw[hw link, ceeGreen!80!black] (dc3.north) -- (pb.south west);
      \draw[hw link, ceeGreen!80!black] (br.north) -- (pb.south east);
      \draw[hw biarr, ceeViolet] (dc1.east) -- (dc2.west);
      \draw[hw biarr, wireOrange] (dc2.east) -- (dc3.west);
      \draw[hw biarr, withdrawnred] (dc3.east) -- (br.west);

      \hwNoteStrip[hw blue]{6.90, 0.28}{13.20cm}{\textbf{End-to-End HA:} Dual-Plane Backbone + TI-LFA ($<$50ms) + EVPN/VPN FRR + Dual RRs + 3-Node NCE-IP + iFIT Real-Time SLA!}
    \end{tikzpicture}%
  }%
}
"""

SEC_QOS_SLICE = r"""% ==============================================================================
% sec_qos_slice.tex — Pages 14-15 [QoS, Slice]: WAN DiffServ QoS & Slicing
% ==============================================================================

% ==============================================================================
% PAGE 14 [QoS]: Bearer WAN DiffServ QoS, PFE/TM Pipeline & DSCP/EXP Mapping
% ==============================================================================
\pageheader[14 WAN DiffServ]{Bearer WAN SLA I: DiffServ QoS, PFE / TM Pipeline \& Priority Mapping}{Best-Effort / IntServ / DiffServ Models, Huawei Uplink/Downlink PFE+TM Sequence, DSCP/EXP/802.1p Table, CAR, Shaping \& WRED}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Huawei NetEngine DiffServ QoS Processing Sequence (PFE + TM)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzWanQosPipeline}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{DSCP / IP Precedence / MPLS EXP / 802.1p Mapping Table}
  {%
    \hwTabStyle{7.0}{8.9}{1.31}{2.5pt}
    \begin{tabularx}{\linewidth}{K{1.10cm} K{1.15cm} K{1.10cm} M{1.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{802.1p} & \hdrtext{MPLS EXP} & \hdrtext{IP Prec} & \hdrtext{DSCP Range} & \hdrtext{Class Name \& Typical WAN Traffic} \\
      \textbf{7 / 6} & \textbf{7 / 6} & \textbf{7 / 6} & \textbf{56--63 / 48--55} & \textbf{CS7 / CS6}: Network control (BGP, OSPF, IS-IS, BFD) \\ \tabhline
      \textbf{5} & \textbf{5} & \textbf{5} & \textbf{40--47} & \textbf{EF (46)}: Expedited Forwarding — Voice, Relay Prot. (SP!) \\ \tabhline
      \textbf{4} & \textbf{4} & \textbf{4} & \textbf{32--39} & \textbf{AF4 (AF41--43)}: Core production, HD video conference \\ \tabhline
      \textbf{3} & \textbf{3} & \textbf{3} & \textbf{24--31} & \textbf{AF3 (AF31--33)}: Signaling, critical enterprise apps \\ \tabhline
      \textbf{2 / 1} & \textbf{2 / 1} & \textbf{2 / 1} & \textbf{16--23 / 8--15} & \textbf{AF2 / AF1}: Office OA, transactional data \\ \tabhline
      \textbf{0} & \textbf{0} & \textbf{0} & \textbf{0--7} & \textbf{BE (0)}: Best-Effort bulk downloads / web \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Four DiffServ QoS Components \& Algorithms}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{QoS Component} & \hdrtext{Mechanism \& Huawei Device Behavior} \\
      \textbf{1. Classify \& Mark} & \textbf{BA (Behavior Aggregate)}: rough match on DSCP/EXP/802.1p $\to$ internal Service Class + Color. \textbf{MF (Multi-Field)}: granular 5-tuple ACL/MQC match! \\ \tabhline
      \textbf{2. Police vs Shape} & Both use \textbf{Token Bucket}: \textbf{CAR (Policing)} drops/re-marks excess packets immediately (PFE, In/Out). \textbf{Shaping} buffers excess in queue \& smooths egress rate (TM, Out only!). \\ \tabhline
      \textbf{3. Queue Sched.} & \textbf{SP} (Strict Priority: drains EF/CS first; risk of starving low queues) $\vert$ \textbf{WFQ} (weighted fair BW share) $\vert$ \textbf{FIFO} (no priority). \\ \tabhline
      \textbf{4. Cong. Avoid} & \textbf{Tail Drop} causes TCP global synchronization $\to$ use \textbf{WRED} (drops Yellow/Red packets probabilistically BEFORE queue fills!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Three QoS Service Models (Why DiffServ Dominates)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{QoS Model} & \hdrtext{Characteristics \& Scaling} \\
      \textbf{Best-Effort} & Zero delay/loss guarantee; default Internet forwarding. \\ \tabhline
      \textbf{IntServ (RSVP)} & Per-flow end-to-end resource reservation — exact SLA, terrible core scaling! \\ \tabhline
      \textbf{DiffServ} & Per-Hop Behavior (PHB) by class — stateless in core, standard on WANs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [Slice]: Bearer WAN Network Slicing (FlexE vs Channelized Sub-IF)
% ==============================================================================
\pageheader[15 WAN Slicing]{Bearer WAN SLA II: Network Slicing (FlexE Hard Slicing vs Channelized Sub-IF)}{Why Statistical QoS Falls Short for Production SLAs, FlexE TDM Calendar Architecture, Channelized Sub-Interfaces \& Slice Lifecycle}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{FlexE L1.5 TDM Hard Slicing vs Channelized Sub-IF vs Soft HQoS}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzFlexeSlicing}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{WAN Slicing Technology Comparison (Hard vs Soft Isolation)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} M{2.55cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{FlexE Slicing} & \hdrtext{Channelized Sub-IF} & \hdrtext{QoS / HQoS Queues} \\
      \textbf{Isolation Layer} & \textbf{L1.5 Physical (TDM)} & L2/L3 Logical Sub-IF & L3 Packet Queues \\ \tabhline
      \textbf{Isolation Type} & \textbf{Hard (100\% BW!)} & Hard/Semi-Hard (TM) & Soft (Statistical) \\ \tabhline
      \textbf{Granularity} & \textbf{5\,Gbit/s} (or 1G FlexE+) & \textbf{Mbps-level} (fine!) & Kbps / Flow level \\ \tabhline
      \textbf{Deterministic Dly} & \textbf{Best} (zero burst impact) & High (dedicated sched) & Variable under load \\ \tabhline
      \textbf{Best Use Case} & Power relay, train, finance core & Mid/small branch slices & Common enterprise apps \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{FlexE (Flexible Ethernet) Architecture \& Key Concepts}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{FlexE Concept} & \hdrtext{Technical Function (OIF FlexE 2.0 / 2.1)} \\
      \textbf{FlexE Shim} & Inserted between Ethernet MAC and PHY layers; divides each 100GE PHY into \textbf{20 TDM calendar slots} (5\,Gbit/s each) at 64B/66B block level! \\ \tabhline
      \textbf{3 Core Functions} & \textbf{1. Bonding} (e.g., $2 \times 100\text{GE} \to 200\text{G}$); \textbf{2. Sub-rating} (e.g., 50G over 100GE); \textbf{3. Channelization} (multiple isolated logical FlexE interfaces on 1 PHY!). \\ \tabhline
      \textbf{Hierarchical Slice} & Combines \textbf{FlexE hard slices} for major industries/departments + \textbf{Channelized Sub-IFs / HQoS} inside a slice for sub-services! \\ \tabhline
      \textbf{SRv6 + Slice ID} & Maps a VPN / SRv6 Policy to a dedicated \textbf{FlexE Slice Interface} (or IPv6 Hop-by-Hop \textbf{Slice-ID}) so forwarding stays strictly inside the slice! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Exam Quiz Recap \& Slice Lifecycle Management}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Topic} & \hdrtext{Huawei CloudWAN Key Point} \\
      \textbf{Absolute BW} & \textbf{FlexE-based network slicing} (NOT SRv6 Policy, iFIT, or Telemetry) is the technology that \textbf{absolutely guarantees bandwidth}! \\ \tabhline
      \textbf{NCE-IP Lifecycle} & iMaster NCE-IP automates slice planning, FlexE slot allocation, service-to-slice binding, and real-time per-slice SLA monitoring! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_NCE_IFIT = r"""% ==============================================================================
% sec_nce_ifit.tex — Pages 16-18 [NCEIP, OptCtrl, iFIT]: NCE-IP, Opt & iFIT
% ==============================================================================

% ==============================================================================
% PAGE 16 [NCEIP]: iMaster NCE-IP Controller Service Delivery (Lab 3.1 / 3.2)
% ==============================================================================
\pageheader[16 NCE-IP Delivery]{iMaster NCE-IP I: Controller Architecture, BGP-LS \& Service Delivery (Lab 3)}{BGP-LS Topology Collection, BGP SRv4/SRv6 Policy Distribution, NETCONF/SNMP Mgmt \& Lab 3.1/3.2 End-to-End Playbook}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{iMaster NCE-IP Delivery Architecture: BGP-LS, BGP SR Policy \& NETCONF}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNceIpLab}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{iMaster NCE-IP Southbound Protocol Suite (Lab 3 Architecture)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.50cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Southbound Protocol} & \hdrtext{Direction, Role \& Lab 3 Usage} \\
      \textbf{BGP-LS (RFC 7752)} & \textbf{RR $\to$ NCE-IP}: exports IS-IS / OSPF network topology, Node/Adj SIDs, SRv6 Locators, TE bandwidth \& TWAMP delay to PCE! \\ \tabhline
      \textbf{BGP SR Policy} & \textbf{NCE-IP $\to$ RR $\to$ PEs}: pushes computed SR-MPLS (\cmd{ipv4-family sr-policy}) or SRv6 (\cmd{ipv6-family sr-policy}) candidate paths! \\ \tabhline
      \textbf{NETCONF / YANG} & \textbf{NCE-IP $\leftrightarrow$ All NEs}: delivers L3VPN/EVPN instances, interfaces, tunnel policies, and SR-TE tunnels transactionally! \\ \tabhline
      \textbf{SNMP + LLDP + SSH} & Basic device discovery, inventory sync, L2 physical link restore, and alarm/config backup over management GE0/0/0. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Lab 3.1 / 3.2 Device-Side Pre-Config Playbook (NE8000)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Critical NE8000 Commands Before NCE Onboarding} \\
      \textbf{1. Mgmt \& DCN} & \cmd{undo dcn} (all NEs) $\vert$ \cmd{[GE0/0/0] undo ip binding vpn-instance \_\_LOCAL\_OAM\_VPN\_\_} $\to$ \cmd{ip address 172.21.17.X 24} \\ \tabhline
      \textbf{2. Report IGP} & On RRs (P1/P2): \cmd{[isis-1] bgp-ls enable} + \cmd{bgp-ls identifier 10} (reports IGP/SR/SRv6 topology to BGP-LS!) \\ \tabhline
      \textbf{3. BGP-LS Peer} & \cmd{bgp 65001} $\to$ \cmd{link-state-family unicast} $\to$ \cmd{peer <NCE> enable} \\ \tabhline
      \textbf{4. SR Policy AF} & \cmd{ipv4-family sr-policy} (or \cmd{ipv6-family sr-policy}): enable NCE-IP + PE clients with \cmd{reflect-client} on RRs! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Controller-Driven Provisioning Sequence (Lab 3.1 \& 3.2)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NCE-IP Stage} & \hdrtext{Automated GUI Workflow} \\
      \textbf{1. Onboard NEs} & Add SNMP/NETCONF/SSH templates $\to$ discover PE1--4 \& P1--2 $\to$ verify topology via BGP-LS + LLDP. \\ \tabhline
      \textbf{2. Push Tunnels} & Create SR-MPLS TE / SR-MPLS Policy (Lab 3.1) or SRv6 Policy (Lab 3.2) with latency/BW constraints $\to$ auto-pushed via BGP SR Policy! \\ \tabhline
      \textbf{3. Push L3VPN} & Create L3VPNv4 service, attach Color / tunnel binding $\to$ NCE deploys VRF + BGP + recursion to all PEs in 1 click! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 17 [OptCtrl]: Global Traffic Optimization, TWAMP, PCEP & Cloud-Map
% ==============================================================================
\pageheader[17 Traffic Opt]{iMaster NCE-IP II: Global Traffic Optimization, TWAMP, PCEP \& Cloud-Map}{Overcoming SPF Congestion \& Tunnel-Order Blocking, 6 Computation Constraints, NETCONF vs PCEP vs BGP SR Policy \& Cloud-Map}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{3-Phase Global Traffic Optimization \& Closed-Loop Trigger Cycle}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzWanTrafficOpt}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{Six Global Path Computation Constraints \& Optimization Targets}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Constraint / Target} & \hdrtext{Exact Meaning in iMaster NCE-IP PCE} \\
      \textbf{Bandwidth \& Priority} & Reserves required BW; higher-priority tunnels can preempt lower-priority tunnels during congestion. \\ \tabhline
      \textbf{Hop Count / MSD} & Bounds path length to fit ingress hardware \textbf{MSD (Maximum SID Depth)} for SR-MPLS / SRv6 label stacks! \\ \tabhline
      \textbf{Delay Threshold} & Uses link delays measured by \textbf{TWAMP} (flooded via IGP $\to$ BGP-LS) to guarantee E2E delay $<$ SLA ceiling! \\ \tabhline
      \textbf{Affinity / Explicit} & Link color filters (\cmd{include-all}, \cmd{include-any}, \cmd{exclude}) + strict/loose node or link inclusion/exclusion. \\ \tabhline
      \textbf{4 Opt. Targets} & \textbf{Least-Cost} $\vert$ \textbf{Shortest-Delay} $\vert$ \textbf{Bandwidth-Balanced} (most remaining BW) $\vert$ \textbf{Maximum-Availability}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Path Result Delivery: NETCONF vs PCEP vs BGP SR Policy}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol} & \hdrtext{Strengths} & \hdrtext{Limitations / Best Fit} \\
      \textbf{NETCONF / YANG} & Standardized YANG models; full config push & Slower for mass dynamic LSP churn; best for static/VPN service config. \\ \tabhline
      \textbf{PCEP (TCP 4189)} & Fast stateful LSP creation/delegation & No unified vendor tunnel model; mainly used on legacy MPLS RSVP-TE / SR-TE! \\ \tabhline
      \textbf{BGP SR Policy} & Unified RFC model, RR-scalable, multi-vendor & Preferred standard for \textbf{SR-MPLS Policy \& SRv6 Policy} delivery! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Intelligent Cloud-Map \& Congestion Root Causes Solved}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Optimization Concept} & \hdrtext{How CloudWAN Solves Traditional WAN Limits} \\
      \textbf{SPF / Order Traps} & Distributed IGP/RSVP-TE overloads shortest links (6G/5G) while 10G links sit idle, and sequential tunnel setup blocks later high-BW tunnels $\to$ \textbf{Global PCE recomputes all paths simultaneously!} \\ \tabhline
      \textbf{Cloud-Map Algo} & Integrates \textbf{Cloud Factors} (DC compute/storage load from CMP) + \textbf{Network Factors} (BW, delay, cost, reliability) to steer traffic to the optimal cloud DC via SRv6! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 18 [iFIT]: iFIT (RFC 8321) In-Band SLA Telemetry & Visualization
% ==============================================================================
\pageheader[18 iFIT \& Telemetry]{iMaster NCE-IP III: iFIT (RFC 8321) In-Band SLA Measurement \& Telemetry}{Alternate Marking (Coloring), E2E vs Hop-by-Hop Counting/Timestamping, 10\textsuperscript{$-$6} Loss Precision, Service Scope \& Telemetry Push}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{iFIT (RFC 8321) In-Band Coloring \& Hop-by-Hop Telemetry Pipeline}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzIfitFlow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{iFIT Core Architecture \& Operational Mechanics (RFC 8321)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{iFIT Capability} & \hdrtext{Exact Technical Detail (Huawei CloudWAN)} \\
      \textbf{Alternate Marking} & Ingress PE marks real service packets with periodic alternating \textbf{Loss (L)} and \textbf{Delay (D)} color bits (no extra probe traffic!). \\ \tabhline
      \textbf{Ultra-High Precision} & Measures \textbf{real customer flows} with packet-loss precision up to \textbf{$10^{-6}$} (microsecond delay \& jitter) across MPLS, SR-MPLS, SRv6, L3VPN \& EVPN! \\ \tabhline
      \textbf{On-Demand Hop-by-Hop} & Runs lightweight \textbf{E2E detection} normally; when E2E KPI crosses SLA threshold, NCE-IP triggers \textbf{hop-by-hop} measurement to pinpoint exact faulty link/node! \\ \tabhline
      \textbf{Simple Deployment} & Full flow-matching config is required ONLY on \textbf{Ingress \& Egress PEs}; transit P nodes auto-learn colored flows dynamically! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{iFIT vs Traditional Active Probing (NQA / TWAMP)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{NQA / TWAMP (Active)} & \hdrtext{iFIT (In-Band Hybrid)} \\
      \textbf{Traffic Measured} & Synthetic probe packets (may take diff ECMP path!) & \textbf{Actual customer service packets} (exact data path!) \\ \tabhline
      \textbf{Loss Precision} & Coarse ($\sim 10^{-3}$), misses micro-bursts & \textbf{$10^{-6}$ precision} across every colored packet! \\ \tabhline
      \textbf{Fault Locating} & E2E only (cannot pinpoint transit drop hop) & \textbf{Hop-by-hop} loss/delay + path restoration! \\ \tabhline
      \textbf{Reporting Speed} & SNMP polling (minutes) & \textbf{gRPC Telemetry push} (second-level!) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Telemetry + iFIT Closed-Loop SLA Assurance}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Loop Stage} & \hdrtext{Automated Action on SLA Degradation} \\
      \textbf{1. Detect} & iFIT flags delay $>10$\,ms or loss $>0.001\%$ on SRv6 Policy via gRPC Telemetry. \\ \tabhline
      \textbf{2. Demarcate} & NCE-IP compares per-hop counters (PE1 $\to$ P1 $\to$ P2 $\to$ PE4) to isolate exact degraded link/SFP. \\ \tabhline
      \textbf{3. Self-Heal} & PCE recomputes low-delay backup path avoiding faulty link \& pushes updated SRv6 SID-list via BGP SR Policy! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_OPS_DESIGN = r"""% ==============================================================================
% sec_ops_design.tex — Pages 19-20 [WANOps, FinDes]: O&M, Tshoot & Fin. Design
% ==============================================================================

% ==============================================================================
% PAGE 19 [WANOps]: CloudWAN O&M, Troubleshooting & High-Availability Toolkit
% ==============================================================================
\pageheader[19 CloudWAN O\&M]{CloudWAN O\&M \& Troubleshooting: SR-MPLS, SRv6, BGP-LS \& HA Toolkit}{4-Layer Fault Demarcation, SR-MPLS/SRv6/NCE-IP Fault Trees, NE8000 Diagnostic \& Packet-Capture CLI \& TI-LFA / VPN FRR}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{CloudWAN 4-Layer Fault Demarcation Stack (Bottom-Up Audit)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzWanTshoot}
    \vspace{-4pt}
  \end{center}

  \sectitle[withdrawnred]{High-Yield CloudWAN Protocol Fault Trees (Labs 1--3)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Fault Symptom} & \hdrtext{Top Root Causes \& Exact Fix} \\
      \textbf{SR-MPLS BE Down} & Missing \cmd{cost-style wide} in IS-IS, missing \cmd{mpls lsr-id}, mismatched/missing SRGB, or missing \cmd{isis prefix-sid index}! \\ \tabhline
      \textbf{SR-TE / Policy Down} & Wrong static Adj-SID / Node-SID in \cmd{segment-list}, missing \cmd{mpls te}, missing \cmd{tnl-policy p1 evpn} (for EVPN), or \cmd{Color} mismatch! \\ \tabhline
      \textbf{SRv6 VPN No Route} & Missing \cmd{peer <RR> prefix-sid} on PE or RR, locator not advertised in IS-IS, or missing \cmd{auto-sid-disable} when using manual opcodes! \\ \tabhline
      \textbf{NCE-IP / BGP-LS Fail} & Forgot \cmd{undo dcn} on NE8000, GE0/0/0 still bound to \cmd{\_\_LOCAL\_OAM\_VPN\_\_}, or missing \cmd{[isis-1] bgp-ls enable} on RR! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeBlue]{Essential NE8000 Verification \& Packet-Capture Commands}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{4.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NE8000 VRPv8 Command} & \hdrtext{Diagnostic Output Verified} \\
      \cmd{display segment-routing prefix mpls forwarding} & Active SR-MPLS Node SIDs, Out-Labels \& PHP (3) \\ \tabhline
      \cmd{display segment-routing ipv6 local-sid [end | end-dt4] forwarding} & Local SRv6 \cmd{End} (PSP) \& \cmd{End.DT4} VPN SIDs \\ \tabhline
      \cmd{display tunnel-info all} & All \cmd{srbe-lsp}, \cmd{sr-te}, \cmd{srtepolicygroup}, \cmd{srv6tepolicy} states \\ \tabhline
      \cmd{ping lsp segment-routing ip / te / sr-te policy} & Data-plane OAM reachability of SR-MPLS tunnels \\ \tabhline
      \cmd{capture-packet forwarding interface GE0/3/0 inbound acl 10000 ... file X.cap} & Hardware wire capture of outer/inner MPLS labels or SRv6 SRH headers into \cmd{cfcard:/logfile/}! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Bearer WAN End-to-End Reliability Protection Suite}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{HA Mechanism} & \hdrtext{Protection Scope ($<50$\,ms Carrier Grade)} \\
      \textbf{TI-LFA FRR} & Topology-Independent LFA uses SR-MPLS / SRv6 repair SIDs to provide \textbf{100\% topology coverage} ($<50$\,ms) even on asymmetric rings! \\ \tabhline
      \textbf{VPN / EVPN FRR} & Pre-installs backup egress PE in FIB for dual-homed CE sites (instant switchover on PE node failure!). \\ \tabhline
      \textbf{S-BFD for SR} & Seamless BFD (stateless responder) verifies SR-MPLS / SRv6 Policy candidate paths in milliseconds! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 20 [FinDes]: Financial CloudWAN Design Practice & H12-871 Exam Traps
% ==============================================================================
\pageheader[20 Financial Design]{CloudWAN Design Practice: Financial Two-City 3-Center WAN \& Exam Traps}{Financial Dual-Plane Two-City Three-Center Architecture, Tunnel/Slicing/Security Design Matrix \& Top 8 H12-871 Exam Traps}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Financial Two-City Three-Center Dual-Plane CloudWAN Blueprint}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzFinWanDesign}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Financial Bearer WAN Planning Matrix (Design Practice)}
  {%
    \hwTabStyle{7.1}{9.0}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Layer} & \hdrtext{Recommended Tech} & \hdrtext{Financial Engineering Rationale} \\
      \textbf{Physical Core} & Dual-Plane + Full-Mesh & Intra-city DCs via 10G/100G WDM/fiber; Remote DR & branches via dual-carrier MSTP/OTN! \\ \tabhline
      \textbf{Underlay IGP} & IS-IS L2 Wide + IPv6 MT & Fast convergence (I-SPF/Flash-Flood), clean SRv6 Locator flooding, zero OSPF area rules. \\ \tabhline
      \textbf{Bearer Tunnel} & \textbf{SRv6 TE Policy} + BE DR & Color-based SLA steering (Low-Delay Plane A vs High-BW Plane B) + SRv6 BE auto fallback! \\ \tabhline
      \textbf{Service VPN} & Unified EVPN / L3VPN & Separate VRFs for Production (Core Banking), Office OA, Video, and DMZ / External Partners. \\ \tabhline
      \textbf{SLA \& O\&M} & FlexE + DiffServ + iFIT & FlexE hard slice for core banking/settlement; iFIT + 3-node NCE-IP for real-time SLA monitoring! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Top 8 H12-871 V1.0 Exam Traps (Rapid Review)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Exam Rule / Distinction} \\
      \textbf{1} & \textbf{Absolute Bandwidth Guarantee:} Achieved ONLY by \textbf{FlexE-based network slicing} (NOT SRv6 Policy, iFIT, or Telemetry!). \\ \tabhline
      \textbf{2} & \textbf{SR-MPLS BE Outer Label:} With identical SRGB on all nodes, the outer Node SID label stays \textbf{unchanged} hop-by-hop until PHP! \\ \tabhline
      \textbf{3} & \textbf{SR Policy 3-Tuple:} Uniquely identified by \textbf{\cmd{<Headend, Color, Endpoint>}}; highest Candidate Path \textbf{Preference} wins! \\ \tabhline
      \textbf{4} & \textbf{SRv6 BE vs Policy Header:} SRv6 BE carries \textbf{1 SID (\cmd{End.DT4/DT6})} in IPv6 DA with \textbf{NO SRH}; SRv6 Policy adds \textbf{SRH (NH=43, Type=4)}! \\ \tabhline
      \textbf{5} & \textbf{SRv6 SRH Order:} \cmd{Segment List[0]} is the \textbf{LAST} hop (\cmd{End.DT4}); \cmd{SL} decrements down to 0 (PSP pops SRH on penultimate hop!). \\ \tabhline
      \textbf{6} & \textbf{EVPN Tunnel Policy:} Must include the \cmd{evpn} keyword (\cmd{tnl-policy p1 evpn}) AND \cmd{advertise l2vpn evpn} under VRF BGP! \\ \tabhline
      \textbf{7} & \textbf{RR Mandatory Config:} Disable RT filtering on VPNv4/EVPN RRs (\cmd{undo policy vpn-target}) and enable \cmd{prefix-sid} for SRv6! \\ \tabhline
      \textbf{8} & \textbf{NE8000 Lab Gotchas:} Use \cmd{system-view immediately}, run \cmd{undo dcn}, and configure \cmd{ip binding vpn-instance} BEFORE IP address! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

FILES = {
    "macros_qos_nce.tex": MACROS_QOS_NCE,
    "sec_qos_slice.tex": SEC_QOS_SLICE,
    "sec_nce_ifit.tex": SEC_NCE_IFIT,
    "sec_ops_design.tex": SEC_OPS_DESIGN,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 20 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
