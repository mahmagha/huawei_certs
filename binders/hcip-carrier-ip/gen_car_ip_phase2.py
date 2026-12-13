#!/usr/bin/env python3
r"""
gen_car_ip_phase2.py — Phase 1 Hotfix + Phase 2 Final Production Sheets (Pages 09-16)
1. Escapes '&' in sec_wan_access.tex ('session tables & routes').
2. Populates final 8 sheets (Pages 09-16):
   - macros_cip_p2.tex : 7 cached hw_tikz diagrams (FMC, SDN, 5G SBA, 5G Transport, Clock, OAM, iFIT)
   - sec_fmc_sdn.tex   : P09 [FMC], P10 [SDN] (Ch 5-6)
   - sec_5g_trans.tex  : P11 [5GBas], P12 [5GTrn], P13 [Clock] (Ch 7 & 9)
   - sec_qual_exam.tex : P14 [Qual1], P15 [Qual2], P16 [Traps] (Ch 8 + Exam)

Usage:
    cd ~/Projects/huawei/binders/hcip-carrier-ip
    python3 gen_car_ip_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_CIP_P2 = r"""% ==============================================================================
% macros_cip_p2.tex — Shared hw_tikz Diagrams for Pages 09-15 (Ch 5-9)
% ==============================================================================

% ---- P09: Converged Service Bearer (FMC) & Seamless MPLS ---------------------
\newcommand{\tikzCipFmc}{%
  \cachetikz{cip-fmc-seamless}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Ch 5: Converged FMC Service Bearer (MBB + FBB + B2B) \& Seamless MPLS Stitching}

      \node[hw box, hw orange, minimum width=2.45cm, minimum height=1.24cm] (ac) at (1.58, 1.72)
        {\textbf{Access (CSG/OLT)}\hwSub{5G gNodeB (MBB)}\hwSub{FTTH ONT (FBB)}\hwSub{Enterprise B2B}};
      \node[hw box, hw blue, minimum width=3.15cm, minimum height=1.24cm] (ag) at (5.00, 1.72)
        {\textbf{Metro Agg (ASG / BNG)}\hwSub{Separate IGP Area}\hwSub{BGP-LU (\cmd{next-hop-local})}\hwSub{vBRAS-UP + MEC}};
      \node[hw box, hw green, minimum width=3.15cm, minimum height=1.24cm] (co) at (8.80, 1.72)
        {\textbf{Core Backbone (MASG/P)}\hwSub{Core IGP Domain}\hwSub{Zero VPN State on ABR}\hwSub{SR-MPLS / SRv6}};
      \node[hw box, hw violet, minimum width=2.45cm, minimum height=1.24cm] (dc) at (12.22, 1.72)
        {\textbf{Core DC / 5GC}\hwSub{UPF / IMS / Cloud}\hwSub{E2E EVPN / L3VPN}\hwSub{iMaster NCE-IP}};

      \draw[hw biarr, wireOrange, line width=0.90pt] (ac.east) -- (ag.west);
      \draw[hw biarr, ceeBlue, line width=0.90pt] (ag.east) -- (co.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (co.east) -- (dc.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{Seamless MPLS:} Isolates IGP domains (Access/Agg/Core) and stitches end-to-end LSPs via \textbf{BGP-LU} — scales to 100k+ nodes!}
    \end{tikzpicture}%
  }%
}

% ---- P10: Carrier SDN Technologies — iMaster NCE-IP Control Stack ------------
\newcommand{\tikzCipSdn}{%
  \cachetikz{cip-sdn-nce}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Ch 6: Carrier SDN Architecture — iMaster NCE-IP Southbound \& Northbound Protocol Stack}

      \node[hw box, hw violet, minimum width=3.15cm, minimum height=1.24cm] (nb) at (1.92, 1.72)
        {\textbf{Carrier OSS / BSS}\hwSub{RESTful / RESTCONF}\hwSub{Service Work Orders}\hwSub{YANG Service Intent}};
      \node[hw box, hw blue, minimum width=4.15cm, minimum height=1.24cm] (nc) at (6.90, 1.72)
        {\textbf{iMaster NCE-IP (SDN Brain)}\hwSub{Manage + Control + Analyze}\hwSub{Centralized PCE Engine}\hwSub{Global Path Optimization}};
      \node[hw dev, hw green, minimum width=3.15cm, minimum height=1.24cm] (sb) at (11.88, 1.72)
        {Carrier NE8000 / ATN\hwSub{\textbf{BGP-LS} (Topo/Delay)}\hwSub{\textbf{PCEP / BGP SR Policy}}\hwSub{\textbf{NETCONF} + \textbf{gRPC}}};

      \draw[hw biarr, ceeViolet, line width=0.90pt] (nb.east) -- node[hw lbl, above=1pt, text=ceeViolet] {REST} (nc.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (nc.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {SB APIs} (sb.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{SDN Decoupling:} Separates centralized path computation (NCE-IP PCE) from high-speed hardware forwarding (NE8000/NE9000)!}
    \end{tikzpicture}%
  }%
}

% ---- P11: 5G Core SBA Architecture (SA vs NSA & 3 Service Slices) ------------
\newcommand{\tikzCipFiveGBas}{%
  \cachetikz{cip-5g-sba}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{Ch 9: 5G Service-Based Architecture (SBA), Control/User Separation (CUPS) \& 3 Service Slices}

      \node[hw box, hw violet, minimum width=5.65cm, minimum height=0.58cm] (cp) at (6.90, 2.28)
        {\textbf{5GC Control Plane (SBA HTTP/2 Bus):} \textbf{AMF} (Mobility) $\vert$ \textbf{SMF} (Session) $\vert$ \textbf{AUSF/UDM/NSSF}};

      \node[hw dev, hw orange, minimum width=2.25cm, minimum height=0.62cm] (ue) at (1.52, 1.08) {5G UE / gNodeB\hwSub{eMBB / uRLLC}\hwSub{mMTC}};
      \node[hw dev, hw blue, minimum width=2.85cm, minimum height=0.62cm] (tr) at (5.35, 1.08) {5G Bearer (SRv6)\hwSub{N2 (CP) + N3 (UP)}\hwSub{Xn (Inter-gNodeB)}};
      \node[hw dev, hw green, minimum width=2.65cm, minimum height=0.62cm] (up) at (9.35, 1.08) {UPF (User Plane)\hwSub{Edge MEC / Core DC}\hwSub{GTP-U Forwarding}};
      \node[hw dev, hw aqua, minimum width=1.95cm, minimum height=0.62cm] (dn) at (12.55, 1.08) {Data Net (DN)\hwSub{Internet /}\hwSub{Enterprise}};

      \draw[hw biarr, wireOrange] (ue.east) -- (tr.west);
      \draw[hw biarr, ceeBlue] (tr.east) -- node[hw lbl, above=1pt, text=ceeBlue] {N3} (up.west);
      \draw[hw biarr, ceeGreen!80!black] (up.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {N6} (dn.west);
      \draw[hw dasharr, ceeViolet] (cp.south) -- node[hw lbl, left=3pt, text=ceeViolet] {N2} (tr.north);
      \draw[hw dasharr, ceeViolet] (cp.south) -- node[hw lbl, right=3pt, text=ceeViolet] {N4 (PFCP)} (up.north);

      \hwNoteStrip[hw aqua]{6.90, 0.28}{13.20cm}{\textbf{SA vs NSA:} \textbf{NSA} anchors control plane on 4G eNodeB/EPC; \textbf{SA} uses native 5GC (SBA) unlocking Network Slicing \& uRLLC!}
    \end{tikzpicture}%
  }%
}

% ---- P12: 5G Transport Technologies (Fronthaul/Midhaul/Backhaul + FlexE) -----
\newcommand{\tikzCipFiveGTrn}{%
  \cachetikz{cip-5g-trans}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{Ch 7: 5G Transport Architecture — AAU / DU / CU Split, L3-to-Edge \& FlexE Hard Slicing}

      \node[hw dev, hw orange, minimum width=1.85cm, minimum height=0.64cm] (aau) at (1.30, 1.72) {AAU\hwSub{RF / eCPRI}};
      \node[hw dev, hw blue, minimum width=2.05cm, minimum height=0.64cm] (du) at (4.55, 1.72) {DU / CSG\hwSub{L3-to-Edge!}};
      \node[hw dev, hw green, minimum width=2.15cm, minimum height=0.64cm] (cu) at (8.15, 1.72) {CU / ASG\hwSub{FlexE 5G Slots}};
      \node[hw dev, hw violet, minimum width=2.35cm, minimum height=0.64cm] (gc) at (12.10, 1.72) {5GC (UPF/AMF)\hwSub{SRv6 + EVPN}};

      \draw[hw biarr, wireOrange, line width=0.90pt] (aau.east) -- node[hw lbl, above=1pt, text=wireOrange] {Fronthaul} (du.west);
      \draw[hw biarr, ceeBlue, line width=0.90pt] (du.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Midhaul (F1)} (cu.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (cu.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Backhaul (N2/N3/Xn)} (gc.west);

      \hwNoteStrip[hw aqua]{6.90, 0.34}{13.20cm}{\textbf{FlexE L1.5 Shim:} Carves 100GE PHY into \textbf{20 $\times$ 5\,Gbit/s} TDM calendar slots (64B/66B) — 100\% zero-congestion uRLLC isolation!}
    \end{tikzpicture}%
  }%
}

% ---- P13: Carrier Clock Synchronization (SyncE + IEEE 1588v2 PTP) ------------
\newcommand{\tikzCipClock}{%
  \cachetikz{cip-clock-sync}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Ch 7: 5G Carrier Clock Synchronization — SyncE (Frequency) + IEEE 1588v2 PTP (Phase $\le \pm 1.5\,\mu$s)}

      \node[hw dev, hw red, minimum width=2.25cm, minimum height=0.66cm] (gm) at (1.50, 1.72) {Grandmaster\hwSub{GNSS / PRC}\hwSub{Primary Clock}};
      \node[hw dev, hw blue, minimum width=2.65cm, minimum height=0.66cm] (bc1) at (5.15, 1.72) {Core / Agg (BC)\hwSub{Boundary Clock}\hwSub{HW Timestamp}};
      \node[hw dev, hw green, minimum width=2.65cm, minimum height=0.66cm] (bc2) at (8.95, 1.72) {Cell-Site (BC)\hwSub{SyncE + 1588v2}\hwSub{BMCA Election}};
      \node[hw dev, hw orange, minimum width=2.15cm, minimum height=0.66cm] (gn) at (12.40, 1.72) {5G gNodeB\hwSub{TDD Air Sync}\hwSub{$\le \pm 1.5\,\mu$s}};

      \draw[hw arr, withdrawnred, line width=0.90pt] (gm.east) -- node[hw lbl, above=1pt, text=withdrawnred] {Sync / Announce} (bc1.west);
      \draw[hw arr, ceeBlue, line width=0.90pt] (bc1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Delay\_Req/Resp} (bc2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (bc2.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {1PPS + ToD} (gn.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{SyncE vs 1588v2:} \textbf{SyncE} locks physical frequency (immune to packet jitter); \textbf{1588v2 PTP} delivers exact phase \& time-of-day!}
    \end{tikzpicture}%
  }%
}

% ---- P14: Active Service Quality Measurement (TWAMP / Y.1731 / RFC 2544) -----
\newcommand{\tikzCipActiveOam}{%
  \cachetikz{cip-active-oam}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Ch 8: Active Service Quality Measurement Suite (TWAMP, Y.1731 / 802.1ag, NQA \& RFC 2544)}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (o1) at (1.82, 1.72)
        {\textbf{TWAMP (RFC 5357)}\hwSub{L3 IP Two-Way}\hwSub{Delay / Jitter / Loss}\hwSub{Feeds BGP-LS / PCE}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (o2) at (5.20, 1.72)
        {\textbf{Y.1731 / 802.1ag}\hwSub{L2 Ethernet OAM}\hwSub{CCM / LBM / LTM}\hwSub{ETH-LM \& ETH-DM}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (o3) at (8.60, 1.72)
        {\textbf{NQA (Huawei)}\hwSub{ICMP / TCP / UDP}\hwSub{DNS / HTTP Probes}\hwSub{Tracks Static/VRRP}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (o4) at (11.98, 1.72)
        {\textbf{RFC 2544 / Y.1564}\hwSub{Pre-Service Turn-Up}\hwSub{Throughput / Latency}\hwSub{Frame Loss Audit}};

      \draw[hw biarr, ceeBlue] (o1.east) -- (o2.west);
      \draw[hw biarr, ceeGreen!80!black] (o2.east) -- (o3.west);
      \draw[hw biarr, wireOrange] (o3.east) -- (o4.west);

      \hwNoteStrip[hw red]{6.90, 0.34}{13.20cm}{\textbf{Limitation of Active OAM:} Uses synthetic probe packets (may hash onto a different ECMP path than real customer flows)!}
    \end{tikzpicture}%
  }%
}

% ---- P15: In-Band Flow Telemetry — iFIT (RFC 8321) & gRPC Push ---------------
\newcommand{\tikzCipIfit}{%
  \cachetikz{cip-ifit-qual}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Ch 8: iFIT (RFC 8321) In-Band Flow Telemetry — Real-Flow Coloring ($10^{-6}$) \& Hop-by-Hop Isolation}

      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.66cm] (in) at (1.50, 1.66) {Ingress PE\hwSub{Colors Real Pkts}\hwSub{L-Bit / D-Bit}};
      \node[hw dev, hw violet, minimum width=2.45cm, minimum height=0.66cm] (p1) at (5.10, 1.66) {Transit P1\hwSub{Counts Color Block}\hwSub{Zero Drop}};
      \node[hw dev, hw red, minimum width=2.45cm, minimum height=0.66cm] (p2) at (8.70, 1.66) {Transit P2 ($\times$)\hwSub{Detects Drop!}\hwSub{Streams gRPC}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.66cm] (eg) at (12.30, 1.66) {Egress PE\hwSub{Strips iFIT Hdr}\hwSub{E2E SLA Report}};

      \draw[hw arr, ceeBlue, line width=0.90pt] (in.east) -- (p1.west);
      \draw[hw arr, withdrawnred, line width=0.90pt] (p1.east) -- node[hw lbl, above=1pt, text=withdrawnred] {Drop} (p2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (p2.east) -- (eg.west);

      \node[hw box, hw orange, minimum width=7.25cm, minimum height=0.44cm] (col) at (6.90, 2.42)
        {\textbf{iMaster NCE-IP Analyzer (gRPC / GPB):} Pinpoints Exact Faulty Hop (P1--P2) in Seconds!};
      \draw[hw dasharr, wireOrange] (p2.north) -- (col.south);

      \hwNoteStrip[hw red]{6.90, 0.34}{13.20cm}{\textbf{iFIT Precision:} Measures \textbf{100\% real customer packets} at \textbf{$10^{-6}$} loss accuracy — zero synthetic probe distortion!}
    \end{tikzpicture}%
  }%
}
"""

SEC_FMC_SDN = r"""% ==============================================================================
% sec_fmc_sdn.tex — Pages 9-10 [FMC, SDN]: Ch 5-6 Converged Bearer & SDN
% ==============================================================================

% ==============================================================================
% PAGE 9 [FMC]: Ch 5 Converged Service Bearer (FMC) & Seamless MPLS
% ==============================================================================
\pageheader[09 FMC Bearer]{Ch 5: Converged Service Bearer (FMC) \& Seamless MPLS}{Fixed-Mobile Convergence (MBB + FBB + B2B on 1 Network), Seamless MPLS BGP-LU Domain Stitching \& SRv6 Evolution}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Converged FMC Service Bearer \& End-to-End Seamless MPLS}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipFmc}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Three Converged Carrier Services on One IPv6+ / MPLS Network}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Service Type} & \hdrtext{Access Edge} & \hdrtext{Bearer Technology \& SLA} \\
      \textbf{MBB (5G Mobile)} & ATN / CSG & L3-to-Edge, FlexE Slicing, 1588v2 ($\le 1.5\,\mu$s), SRv6! \\ \tabhline
      \textbf{FBB (FTTH/IPTV)} & OLT $\to$ BNG/vBRAS & IPoE/PPPoE, CGNAT/IPv6, BIERv6/NG-MVPN 4K IPTV! \\ \tabhline
      \textbf{B2B Private Line} & Enterprise CPE & EVPN VPWS/L3VPN, FlexE Hard Slice, iFIT SLA! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Seamless MPLS Core Design Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Rule} & \hdrtext{How It Scales to 100,000+ Carrier Routers} \\
      \textbf{IGP Isolation} & Access, Aggregation, and Core run independent IGP processes so edge flaps never trigger core SPF! \\ \tabhline
      \textbf{BGP-LU Stitching} & ABRs (ASG/MASG) redistribute PE Loopbacks via \textbf{BGP-LU} with \cmd{next-hop-local} (zero VPN state on ABRs!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [SDN]: Ch 6 Carrier SDN Technologies & iMaster NCE-IP
% ==============================================================================
\pageheader[10 SDN \& NCE-IP]{Ch 6: Carrier SDN Technologies — iMaster NCE-IP, BGP-LS \& PCEP}{SDN Control/Forwarding Separation, BGP-LS Topology/Delay Collection, PCEP vs BGP SR Policy, NETCONF/YANG \& gRPC}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Carrier SDN Architecture: iMaster NCE-IP Northbound \& Southbound Stack}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipSdn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{NCE-IP Southbound Protocol Roles (Ch 6 Exam Matrix!)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SDN Protocol} & \hdrtext{Exact Function in Carrier IP Bearer} \\
      \textbf{BGP-LS (RFC 7752)} & Exports IGP topology, SR/SRv6 SIDs, FlexE slices \& TWAMP link delay from RRs to NCE-IP! \\ \tabhline
      \textbf{PCEP / BGP SR Pol} & Delivers centralized PCE-computed SR-MPLS / SRv6 Policies to headend PEs! \\ \tabhline
      \textbf{NETCONF / YANG} & Stateful SSH 830 XML service provisioning with \cmd{<lock>}, \cmd{<validate>} \& atomic \cmd{<commit>}! \\ \tabhline
      \textbf{gRPC Telemetry} & Sub-second push of interface KPIs, queue depth \& iFIT SLA counters to NCE-IP Analyzer! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{PCEP vs BGP SR Policy Selection}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol} & \hdrtext{Best Carrier Scenario} \\
      \textbf{PCEP (TCP 4189)} & Direct controller-to-headend stateful delegation with strict bandwidth reservation. \\ \tabhline
      \textbf{BGP SR Policy} & Large-scale carriers reusing existing BGP RRs (zero direct PCEP sessions to 1,000+ PEs!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_5G_TRANS = r"""% ==============================================================================
% sec_5g_trans.tex — Pages 11-13 [5GBas, 5GTrn, Clock]: Ch 7 & 9 (5G & Clock)
% ==============================================================================

% ==============================================================================
% PAGE 11 [5GBas]: Ch 9 5G Related Knowledge — SBA, SA/NSA & 3 Slices
% ==============================================================================
\pageheader[11 5G Basics]{Ch 9: 5G Core Architecture (SBA), SA / NSA \& 3 Service Slices}{5G Service-Based Architecture (AMF/SMF/UPF), SA vs NSA Evolution, eMBB / uRLLC / mMTC KPIs \& MEC Edge Computing}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{5G Service-Based Architecture (SBA) \& Control/User Plane Separation}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipFiveGBas}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Three 5G Application Scenarios (ITU IMT-2020 Benchmarks)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{5G Slice} & \hdrtext{Target KPI} & \hdrtext{Typical Use Cases \& Bearer Needs} \\
      \textbf{eMBB} & 10--20\,Gbps peak & 4K/8K VR, Cloud Gaming (ultra-broadband 100G/400G core). \\ \tabhline
      \textbf{uRLLC} & \textbf{$<$1\,ms air / 99.999\%} & Autonomous driving, Smart Grid, Tele-surgery (\textbf{FlexE Hard Slice!}). \\ \tabhline
      \textbf{mMTC} & \textbf{1M devices / km$^2$} & Smart meters, industrial IoT sensors (massive signaling scale). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Key 5GC Network Functions (SBA)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{5GC NF} & \hdrtext{Core Responsibility} \\
      \textbf{AMF / SMF} & \textbf{AMF}: Access \& Mobility Mgmt (N2); \textbf{SMF}: Session Mgmt \& UPF control (N4 PFCP)! \\ \tabhline
      \textbf{UPF (User Plane)} & High-speed packet forwarding (N3/N6); deployed at \textbf{Edge MEC} for ultra-low latency! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [5GTrn]: Ch 7 5G Transport Technologies & FlexE Slicing
% ==============================================================================
\pageheader[12 5G Transport]{Ch 7: 5G Transport Technologies — L3-to-Edge \& FlexE Slicing}{AAU/DU/CU Split (Fronthaul/Midhaul/Backhaul), L3-to-Edge Xn Routing, FlexE 2.0/2.1 Hard TDM Slicing \& Slice-ID}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{5G Transport Split (Fronthaul / Midhaul / Backhaul) \& FlexE Slicing}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipFiveGTrn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{FlexE Hard Slicing vs HQoS Soft Slicing}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{HQoS (Soft Slicing)} & \hdrtext{FlexE 2.0/2.1 (Hard Slicing)} \\
      \textbf{Isolation Layer} & L2/L3 Packet Queues (shared PHY) & \textbf{L1.5 TDM 64B/66B Calendar Slots!} \\ \tabhline
      \textbf{Congestion Impact} & Bursts can still add jitter/delay & \textbf{ZERO cross-slice interference!} \\ \tabhline
      \textbf{Granularity} & Flexible (Mbps/Gbps) & \textbf{5\,Gbit/s} slots (or 1G sub-slots) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Why 5G Requires L3-to-Edge (CSG)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Driver} & \hdrtext{Architectural Impact} \\
      \textbf{Xn Handover} & Inter-gNodeB East-West traffic routes directly at CSG/ASG without hairpining to core! \\ \tabhline
      \textbf{Edge UPF / MEC} & Dynamic N3 steering to local Edge DC UPFs requires L3 EVPN/SRv6 right at the cell site! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [Clock]: Ch 7 Carrier Clock Synchronization (SyncE & 1588v2 PTP)
% ==============================================================================
\pageheader[13 Clock Sync]{Ch 7: Carrier Clock Synchronization — SyncE \& IEEE 1588v2 PTP}{5G TDD Phase Accuracy ($\le \pm 1.5\,\mu$s), SyncE Frequency vs 1588v2 Phase/Time, OC/BC/TC Roles, BMCA \& Offset Math}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{5G Carrier Clock Sync Pipeline (SyncE + IEEE 1588v2 PTP)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipClock}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IEEE 1588v2 PTP Clock Types \& Synchronization Formulas}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{PTP Concept} & \hdrtext{Exact Carrier Definition} \\
      \textbf{OC / BC / TC} & \textbf{OC}: Grandmaster/Slave; \textbf{BC}: terminates \& regenerates PTP hop-by-hop (carrier std); \textbf{TC}: corrects residence time in transit! \\ \tabhline
      \textbf{BMCA Election} & Selects best clock via \cmd{Priority1 $\to$ ClockClass $\to$ Accuracy $\to$ Variance $\to$ Priority2}! \\ \tabhline
      \textbf{Offset Math} & \cmd{Sync} ($t_1, t_2$) + \cmd{Delay\_Req/Resp} ($t_3, t_4$) $\Rightarrow$ $\text{Offset} = \frac{(t_2-t_1)-(t_4-t_3)}{2}$! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{SyncE + 1588v2 Hybrid Deployment Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Rule} & \hdrtext{Engineering Requirement} \\
      \textbf{Hybrid Sync} & \textbf{SyncE} locks physical frequency (SSM QL); \textbf{1588v2} locks phase/time ($\le \pm 1.5\,\mu$s) on top! \\ \tabhline
      \textbf{Fiber Symmetry} & 1\,m Tx/Rx fiber length mismatch causes $\sim 5$\,ns phase error — compensate asymmetric links manually! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_QUAL_EXAM = r"""% ==============================================================================
% sec_qual_exam.tex — Pages 14-16 [Qual1, Qual2, Traps]: Ch 8 Quality & Traps
% ==============================================================================

% ==============================================================================
% PAGE 14 [Qual1]: Ch 8 Active Service Quality Measurement (TWAMP / Y.1731)
% ==============================================================================
\pageheader[14 Active OAM]{Ch 8: Active Service Quality Measurement (TWAMP, Y.1731 \& RFC 2544)}{L3 TWAMP Two-Way Probing, L2 IEEE 802.1ag / ITU-T Y.1731 Ethernet OAM, Huawei NQA \& RFC 2544 / Y.1564 Turn-Up}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Carrier Active Service Quality Measurement Toolkit}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipActiveOam}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Active OAM Protocol Selection by Layer \& Task}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{OAM Tool} & \hdrtext{Layer} & \hdrtext{Measured SLA Metrics} \\
      \textbf{TWAMP (5357)} & L3 IP & Two-way delay, jitter \& packet loss (feeds BGP-LS / PCE!) \\ \tabhline
      \textbf{802.1ag / Y.1731} & L2 Ethernet & Continuity (CCM), Loopback (LBM), Linktrace (LTM), LM/DM! \\ \tabhline
      \textbf{RFC 2544 / Y.1564} & Pre-Service & Out-of-service throughput, burst \& multi-CoS SLA turn-up! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Y.1731 / 802.1ag Maintenance Points (MEP vs MIP)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{OAM Entity} & \hdrtext{Role in Carrier Ethernet} \\
      \textbf{MEP (Endpoint)} & Sits at domain edge; initiates/terminates CCM, LBM, LTM, ETH-LM \& ETH-DM frames! \\ \tabhline
      \textbf{MIP (Intermediate)} & Sits on transit switches; responds to LBM/LTM for hop-by-hop fault isolation! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [Qual2]: Ch 8 In-Band Flow Telemetry — iFIT (RFC 8321)
% ==============================================================================
\pageheader[15 iFIT Quality]{Ch 8: In-Band Flow Telemetry — iFIT (RFC 8321) \& gRPC Push}{Alternate-Marking Real-Flow Coloring ($10^{-6}$), E2E vs Hop-by-Hop Demarcation, Static vs Dynamic Flows \& gRPC Stream}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{iFIT Alternate-Marking Coloring \& Hop-by-Hop Fault Isolation}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipIfit}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{iFIT vs Active OAM (TWAMP / NQA) Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{Active OAM (TWAMP/NQA)} & \hdrtext{iFIT (In-Band — RFC 8321)} \\
      \textbf{Traffic Measured} & Synthetic probe packets & \textbf{100\% real customer packets!} \\ \tabhline
      \textbf{Loss Precision} & $10^{-3}$--$10^{-4}$ & \textbf{$10^{-6}$ per-flow precision!} \\ \tabhline
      \textbf{Fault Pinpoint} & E2E only & \textbf{Hop-by-hop} in seconds via gRPC! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{iFIT Coloring Bits (L-Bit \& D-Bit)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Coloring Bit} & \hdrtext{Measurement Mechanism} \\
      \textbf{L-Bit (Loss)} & Alternates 0/1 every fixed period (e.g., 10\,s); comparing Ingress vs Egress counts yields exact loss! \\ \tabhline
      \textbf{D-Bit (Delay)} & Marks single sample packets per interval to record exact hardware ingress/egress timestamps! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [Traps]: Top 10 HCIP-Datacom-Carrier IP Bearer Exam Traps
% ==============================================================================
\pageheader[16 Exam Traps]{Top 10 HCIP-Datacom-Carrier IP Bearer V1.0 Exam Traps}{Rapid-Fire Distinctions Across BNG/CGNAT, SRv6/G-SRv6, Inter-AS/CSC, BIERv6, Seamless MPLS, 5G/FlexE, 1588v2 \& iFIT}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[withdrawnred]{Traps 1--5: WAN Access, Tunnels, VPN \& Multicast}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Carrier IP Bearer Distinction} \\
      \textbf{1} & \textbf{PPPoE vs IPoE:} PPPoE adds 8\,B overhead (MTU \textbf{1492}); \textbf{IPoE} uses DHCP Option 82 (MTU 1500) \& native IPTV multicast! \\ \tabhline
      \textbf{2} & \textbf{CGNAT vs DS-Lite:} CGNAT uses RFC 6598 \cmd{100.64.0.0/10}; \textbf{DS-Lite} tunnels IPv4-in-IPv6 (B4 $\to$ AFTR) for pure IPv6 access! \\ \tabhline
      \textbf{3} & \textbf{vBRAS CUPS Interfaces:} Mgmt = \textbf{NETCONF}; Control = \textbf{CUSP}; Service auth punt = \textbf{VXLAN}! \\ \tabhline
      \textbf{4} & \textbf{G-SRv6 Compression:} Packs \textbf{4 $\times$ 32-bit C-SIDs} per 128-bit slot (cuts SRH overhead up to 75\%)! \\ \tabhline
      \textbf{5} & \textbf{BIER / BIERv6:} Eliminates per-flow $(S,G)$ state on transit BFRs using a \textbf{BitString} + BIFT bitwise AND! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeBlue]{Traps 6--10: Seamless MPLS, 5G, FlexE, Clock \& iFIT}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Carrier IP Bearer Distinction} \\
      \textbf{6} & \textbf{Seamless MPLS:} Isolates Access/Agg/Core IGPs and stitches LSPs end-to-end via \textbf{BGP-LU} (zero VPN state on ABRs)! \\ \tabhline
      \textbf{7} & \textbf{5G SA vs NSA:} \textbf{NSA} anchors control on 4G EPC; \textbf{SA} uses native 5GC (SBA) unlocking Network Slicing \& uRLLC! \\ \tabhline
      \textbf{8} & \textbf{FlexE Slot Size:} L1.5 TDM shim carves 100GE into \textbf{20 $\times$ 5\,Gbit/s} hard-isolated calendar slots (zero burst cross-talk)! \\ \tabhline
      \textbf{9} & \textbf{SyncE vs 1588v2:} \textbf{SyncE} syncs \textbf{Frequency ONLY}; \textbf{1588v2 PTP} syncs \textbf{Phase + Time} ($\le \pm 1.5\,\mu$s for 5G TDD)! \\ \tabhline
      \textbf{10} & \textbf{iFIT vs TWAMP:} \textbf{iFIT} colors \textbf{100\% real customer packets} ($10^{-6}$ loss, hop-by-hop) vs synthetic TWAMP probes! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase1() -> None:
    p = ROOT / "sec_wan_access.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    old = "dynamic subscriber session tables & routes"
    new = r"dynamic subscriber session tables \& routes"
    if old in txt:
        p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
        print(" [OK] Patched unescaped '&' in sec_wan_access.tex")
    else:
        print(" [SKIP] sec_wan_access.tex already patched")


def main() -> None:
    patch_phase1()
    files = {
        "macros_cip_p2.tex": MACROS_CIP_P2,
        "sec_fmc_sdn.tex": SEC_FMC_SDN,
        "sec_5g_trans.tex": SEC_5G_TRANS,
        "sec_qual_exam.tex": SEC_QUAL_EXAM,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 complete (all 16 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
