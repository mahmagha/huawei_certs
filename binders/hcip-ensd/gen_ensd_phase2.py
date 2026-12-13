#!/usr/bin/env python3
r"""
gen_ensd_phase2.py — Phase 1 Hotfix + Phase 2 Final Production Sheets (Pages 09-16)
1. Escapes '&' on line 52 of sec_index.tex.
2. Populates final 8 sheets (Pages 09-16):
   - macros_ensd_p2.tex : 8 cached hw_tikz diagrams (Sec, HA, IPv6+, Meth, Finance, Edu, Gov/Power, Exam)
   - sec_cross_des.tex  : P09 [SecDes], P10 [RelDes], P11 [IPv6Des]
   - sec_cases.tex      : P12 [Meth], P13 [FinCase], P14 [EduCase]
   - sec_gov_exam.tex   : P15 [GovPwr], P16 [Exam]

Usage:
    cd ~/Projects/huawei/binders/hcip-ensd
    python3 gen_ensd_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_ENSD_P2 = r"""% ==============================================================================
% macros_ensd_p2.tex — Shared hw_tikz Diagrams for Pages 09-16 (ENSD Phase 2)
% ==============================================================================

% ---- P09: End-to-End Enterprise Defense-in-Depth Security Architecture -------
\newcommand{\tikzEnsdSec}{%
  \cachetikz{ensd-sec-e2e}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{End-to-End Enterprise Defense-in-Depth Security Architecture (Access $\to$ Perimeter $\to$ WAN $\to$ DCN)}

      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (s1) at (1.82, 1.72)
        {\textbf{1. Access Edge}\hwSub{NAC (802.1X/MAC/Prt)}\hwSub{Snooping / DAI / IPSG}\hwSub{Port-Sec / MACsec}};
      \node[hw box, hw red, minimum width=2.95cm, minimum height=1.24cm] (s2) at (5.20, 1.72)
        {\textbf{2. Perimeter / DMZ}\hwSub{USG6000 NGFW Zones}\hwSub{IPS / AV / Anti-DDoS}\hwSub{NAT / SSL VPN}};
      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (s3) at (8.60, 1.72)
        {\textbf{3. WAN Transit}\hwSub{IPsec ESP (AES-256)}\hwSub{FlexE / VRF Isolation}\hwSub{BGP GTSM + MD5}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (s4) at (11.98, 1.72)
        {\textbf{4. Data Center}\hwSub{EPG Microsegmentation}\hwSub{USG \cmd{vsys} + SFC}\hwSub{Zero-Trust Prod/Test}};

      \draw[hw biarr, wireOrange] (s1.east) -- (s2.west);
      \draw[hw biarr, withdrawnred] (s2.east) -- (s3.west);
      \draw[hw biarr, ceeBlue] (s3.east) -- (s4.west);

      \hwNoteStrip[hw red]{6.90, 0.34}{13.20cm}{\textbf{Security Synergy:} HiSec Insight / SecoManager correlates campus, WAN \& DCN telemetry to quarantine compromised hosts automatically!}
    \end{tikzpicture}%
  }%
}

% ---- P10: 4-Layer End-to-End High Availability Design ------------------------
\newcommand{\tikzEnsdRel}{%
  \cachetikz{ensd-rel-4layer}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{4-Layer Enterprise High Availability (HA) Architecture: Link $\to$ Device $\to$ Network $\to$ Controller}

      \node[hw box, hw aqua, minimum width=2.95cm, minimum height=1.24cm] (h1) at (1.82, 1.72)
        {\textbf{1. Link Level}\hwSub{Eth-Trunk (LACP)}\hwSub{BFD (10--50ms)}\hwSub{NQA + Monitor-Link}};
      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (h2) at (5.20, 1.72)
        {\textbf{2. Device Level}\hwSub{Dual MPU / PSU / Fan}\hwSub{iStack / CSS (Campus)}\hwSub{M-LAG (DCN Hitless)}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (h3) at (8.60, 1.72)
        {\textbf{3. Network Level}\hwSub{VRRP + MSTP / Anycast}\hwSub{IP FRR / TI-LFA ($<$50ms)}\hwSub{Dual-Plane / Dual-Hub}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (h4) at (11.98, 1.72)
        {\textbf{4. Control Level}\hwSub{3-Node NCE Cluster}\hwSub{Geo-Redundant DR}\hwSub{Dual RRs (Active-Active)}};

      \draw[hw arr, fiberAqua!85!black] (h1.east) -- (h2.west);
      \draw[hw arr, ceeBlue] (h2.east) -- (h3.west);
      \draw[hw arr, ceeGreen!80!black] (h3.east) -- (h4.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Availability Target:} Eliminating Single Points of Failure (SPOFs) across all 4 layers delivers \textbf{99.99\%--99.999\%} carrier-grade uptime!}
    \end{tikzpicture}%
  }%
}

% ---- P11: IPv6+ Evolution Roadmap (Dual-Stack -> SRv6 -> Slicing -> AI) ------
\newcommand{\tikzEnsdIpvSix}{%
  \cachetikz{ensd-ipv6-plus}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Enterprise IPv6+ Evolution Roadmap: Dual-Stack Transition $\to$ SRv6 $\to$ Network Slicing $\to$ Autonomous IP}

      \node[hw step, hw blue, minimum width=2.95cm, minimum height=1.22cm] (v1) at (1.78, 1.72)
        {\textbf{Phase 1: Dual-Stack}\hwSub{IPv4 + IPv6 Parallel}\hwSub{OSPFv3 / IS-IS MT}\hwSub{BGP4+ \& NAT64 Edge}};
      \node[hw step, hw violet, minimum width=2.95cm, minimum height=1.22cm] (v2) at (5.20, 1.72)
        {\textbf{Phase 2: SRv6 Core}\hwSub{Replace LDP / RSVP}\hwSub{128b Network Prog.}\hwSub{One-Hop Cloud Access}};
      \node[hw step, hw orange, minimum width=2.95cm, minimum height=1.22cm] (v3) at (8.62, 1.72)
        {\textbf{Phase 3: IPv6+ SLA}\hwSub{FlexE + Slice-ID}\hwSub{iFIT ($10^{-6}$ Loss)}\hwSub{APN6 App-Aware}};
      \node[hw step, hw green, minimum width=2.95cm, minimum height=1.22cm] (v4) at (12.04, 1.72)
        {\textbf{Phase 4: Auto IP}\hwSub{iMaster NCE + AI}\hwSub{Closed-Loop Self-Heal}\hwSub{Zero-Touch O\&M}};

      \draw[hw arr, ceeBlue] (v1.east) -- (v2.west);
      \draw[hw arr, ceeViolet] (v2.east) -- (v3.west);
      \draw[hw arr, wireOrange] (v3.east) -- (v4.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{IPv6+ Formula:} IPv6 Addressing + Protocol Innovation (\textbf{SRv6, Slicing, iFIT, BIERv6, APN6}) + AI Autonomous Driving!}
    \end{tikzpicture}%
  }%
}

% ---- P12: 5-Step Enterprise Solution Design Methodology ----------------------
\newcommand{\tikzEnsdMethod}{%
  \cachetikz{ensd-design-meth}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{Huawei 5-Step Enterprise Network Solution Design Methodology (Survey $\to$ HLD $\to$ LLD $\to$ Sizing $\to$ Delivery)}

      \node[hw step, hw blue, minimum width=2.35cm, minimum height=1.02cm] (d1) at (1.45, 1.74)
        {\textbf{1. Survey}\hwSub{Business Goals}\hwSub{Scale / SLA / Budget}\hwSub{Existing Pain Points}};
      \node[hw step, hw violet, minimum width=2.35cm, minimum height=1.02cm] (d2) at (4.18, 1.74)
        {\textbf{2. HLD}\hwSub{Architecture \& Roles}\hwSub{Controller / Redund.}\hwSub{Security \& Zones}};
      \node[hw step, hw green, minimum width=2.35cm, minimum height=1.02cm] (d3) at (6.90, 1.74)
        {\textbf{3. LLD}\hwSub{IP / VLAN / VNI Plan}\hwSub{IGP / BGP / EVPN}\hwSub{QoS / ACL / Naming}};
      \node[hw step, hw orange, minimum width=2.35cm, minimum height=1.02cm] (d4) at (9.62, 1.74)
        {\textbf{4. BoQ Sizing}\hwSub{Throughput / Ports}\hwSub{PoE / Optics / Lic.}\hwSub{Spares \& Power}};
      \node[hw step, hw dark, minimum width=2.30cm, minimum height=1.02cm] (d5) at (12.35, 1.74)
        {\textbf{5. Delivery}\hwSub{Lab PoC / Staging}\hwSub{Cutover + Rollback}\hwSub{As-Built Handover}};

      \draw[hw arr, ceeBlue] (d1.east) -- (d2.west);
      \draw[hw arr, ceeViolet] (d2.east) -- (d3.west);
      \draw[hw arr, ceeGreen!80!black] (d3.east) -- (d4.west);
      \draw[hw arr, wireOrange] (d4.east) -- (d5.west);

      \hwNoteStrip[hw yellow]{6.90, 0.38}{13.20cm}{\textbf{HLD vs LLD:} \textbf{HLD} (High-Level Design) = topology, architecture \& tech selection; \textbf{LLD} (Low-Level Design) = exact IPs, ports, VLANs \& CLI!}
    \end{tikzpicture}%
  }%
}

% ---- P13: Industry Case I — Financial Two-City 3-Center Network --------------
\newcommand{\tikzCaseFinance}{%
  \cachetikz{ensd-case-fin}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Case Study I: Financial Enterprise Two-City Three-Center Architecture (Multi-Zone DCN + Dual-Plane WAN)}

      \node[hw box, hw blue, minimum width=3.25cm, minimum height=1.24cm] (dc1) at (1.98, 1.72)
        {\textbf{City A: Prod DC1 + DR DC2}\hwSub{CloudFabric Spine-Leaf}\hwSub{Prod / Test / DMZ Zones}\hwSub{Active-Active WDM Ring}};
      \node[hw box, hw violet, minimum width=3.55cm, minimum height=1.24cm] (wan) at (6.05, 1.72)
        {\textbf{Dual-Plane Bearer WAN}\hwSub{Plane A: Prod (MSTP / FlexE)}\hwSub{Plane B: OA / Video (SRv6)}\hwSub{iMaster NCE-IP + iFIT}};
      \node[hw box, hw orange, minimum width=2.75cm, minimum height=1.24cm] (dc3) at (9.85, 1.72)
        {\textbf{City B: Remote DR}\hwSub{Async Replication}\hwSub{Dual-Homed DC-PE}\hwSub{GSLB Failover}};
      \node[hw box, hw green, minimum width=2.10cm, minimum height=1.24cm] (br) at (12.60, 1.72)
        {\textbf{L1/L2 Branches}\hwSub{MPLS + Inet}\hwSub{SD-WAN / IPSec}\hwSub{Branch FW}};

      \draw[hw biarr, ceeBlue] (dc1.east) -- (wan.west);
      \draw[hw biarr, ceeViolet] (wan.east) -- (dc3.west);
      \draw[hw biarr, wireOrange] (dc3.east) -- (br.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Financial Priority:} Zero data loss (RPO=0 intra-city), strict Prod vs OA isolation (FW cross-zone only), and deterministic settlement SLA!}
    \end{tikzpicture}%
  }%
}

% ---- P14: Industry Case II — Higher-Education Smart Campus & Education MAN ---
\newcommand{\tikzCaseEdu}{%
  \cachetikz{ensd-case-edu}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Case Study II: Higher-Education Smart Campus (Multi-VN CloudCampus) \& Regional Education MAN}

      \node[hw box, hw blue, minimum width=2.75cm, minimum height=1.24cm] (bb) at (1.72, 1.72)
        {\textbf{CERNET / Internet}\hwSub{Dual Egress + PBR}\hwSub{Anti-DDoS + FW}\hwSub{IPv4/IPv6 Dual-Stack}};
      \node[hw box, hw violet, minimum width=3.55cm, minimum height=1.24cm] (co) at (5.55, 1.72)
        {\textbf{Campus Core (CSS + Native AC)}\hwSub{VXLAN Border + EVPN RR}\hwSub{iMaster NCE-Campus + Insight}\hwSub{3 VNs: Teach / Dorm / IoT}};
      \node[hw box, hw green, minimum width=3.25cm, minimum height=1.24cm] (ar) at (9.65, 1.72)
        {\textbf{Functional Zones (Edge)}\hwSub{Teaching / Library (Wi-Fi 6)}\hwSub{Dormitory (Agile Dist RU)}\hwSub{802.1X + Portal + FreeMob}};
      \node[hw box, hw orange, minimum width=1.95cm, minimum height=1.24cm] (man) at (12.60, 1.72)
        {\textbf{Branch / MAN}\hwSub{Bare Fiber /}\hwSub{VPN Link}\hwSub{K-12 Schools}};

      \draw[hw biarr, ceeBlue] (bb.east) -- (co.west);
      \draw[hw biarr, ceeViolet] (co.east) -- (ar.west);
      \draw[hw biarr, ceeGreen!80!black] (ar.east) -- (man.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Higher-Ed Highlights:} High-density auditorium Wi-Fi 6 + Agile Distributed RUs in dorms + strict teaching vs student VN isolation!}
    \end{tikzpicture}%
  }%
}

% ---- P15: Industry Case III — e-Government Extranet & Electric Power Grid ----
\newcommand{\tikzCaseGovPwr}{%
  \cachetikz{ensd-case-govpwr}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: e-Government Extranet (SRv6 Multi-Cloud)
      \hwPane{0.00, 0.00}{6.70, 3.05}{ceeBlue}{Case III-A: e-Government Extranet (SDN + SRv6 Cloud)}

      \node[hw box, hw blue, minimum width=2.85cm, minimum height=1.24cm] (g1) at (1.72, 1.72)
        {\textbf{Agency Branches}\hwSub{Policing / Healthcare}\hwSub{Civil Affairs / HRSS}\hwSub{One-Hop SRv6}};
      \node[hw box, hw green, minimum width=2.85cm, minimum height=1.24cm] (g2) at (5.00, 1.72)
        {\textbf{Gov Cloud DC}\hwSub{NCE-IP + NCE-Fabric}\hwSub{Minutes Provisioning}\hwSub{Multi-Agency Sharing}};
      \draw[hw biarr, ceeBlue] (g1.east) -- (g2.west);

      \hwNoteStrip[hw blue]{3.35, 0.34}{6.20cm}{Breaks siloed agency nets; cuts cloudification from weeks $\to$ hours!}

      % Right Pane: Electric Power Grid (Dual Net + FlexE Slicing)
      \hwPane{7.00, 0.00}{13.80, 3.05}{wireOrange}{Case III-B: Electric Power Grid (Dispatching vs Integrated)}

      \node[hw box, hw red, minimum width=2.95cm, minimum height=1.24cm] (p1) at (8.72, 1.72)
        {\textbf{Dispatching Net}\hwSub{Relay Prot. ($<$5ms)}\hwSub{WAMS / Substations}\hwSub{FlexE Hard Slice 1}};
      \node[hw box, hw aqua, minimum width=2.95cm, minimum height=1.24cm] (p2) at (12.08, 1.72)
        {\textbf{Integrated Data Net}\hwSub{OA / Video / Weather}\hwSub{Nat $\to$ Prov $\to$ Muni}\hwSub{FlexE Slice 2 / VPN}};
      \draw[hw biarr, wireOrange, dashed] (p1.east) -- node[hw lbl, above=1pt, text=withdrawnred] {Isolated!} (p2.west);

      \hwNoteStrip[hw orange]{10.40, 0.34}{6.28cm}{Physically/TDM isolated production vs office; smooth 100G/200G evolution!}
    \end{tikzpicture}%
  }%
}

% ---- P16: Cross-Domain Solution Selection Matrix -----------------------------
\newcommand{\tikzEnsdSelect}{%
  \cachetikz{ensd-select-flow}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{Huawei Enterprise Network Cross-Domain Solution Selection Blueprint (H12-861)}

      \node[hw box, hw green, minimum width=3.05cm, minimum height=1.28cm] (c1) at (1.82, 1.72)
        {\textbf{Campus Network}\hwSub{\textbf{CloudCampus}}\hwSub{iMaster NCE-Campus}\hwSub{VXLAN + Native AC}};
      \node[hw box, hw orange, minimum width=3.05cm, minimum height=1.28cm] (c2) at (5.20, 1.72)
        {\textbf{Branch WAN}\hwSub{\textbf{Huawei SD-WAN}}\hwSub{iMaster NCE-WAN}\hwSub{Hybrid + App-ID/A-FEC}};
      \node[hw box, hw blue, minimum width=3.05cm, minimum height=1.28cm] (c3) at (8.60, 1.72)
        {\textbf{Bearer IP WAN}\hwSub{\textbf{CloudWAN 3.0}}\hwSub{iMaster NCE-IP}\hwSub{SRv6 + FlexE + iFIT}};
      \node[hw box, hw violet, minimum width=3.05cm, minimum height=1.28cm] (c4) at (11.98, 1.72)
        {\textbf{Data Center}\hwSub{\textbf{CloudFabric}}\hwSub{iMaster NCE-Fabric}\hwSub{Spine-Leaf + iLossless}};

      \draw[hw biarr, headerbg] (c1.east) -- (c2.west);
      \draw[hw biarr, headerbg] (c2.east) -- (c3.west);
      \draw[hw biarr, headerbg] (c3.east) -- (c4.west);

      \hwNoteStrip[hw muted]{6.90, 0.34}{13.20cm}{\textbf{Unified Architecture:} All 4 domains share \textbf{NETCONF/YANG}, \textbf{gRPC Telemetry}, \textbf{BGP EVPN}, and \textbf{iMaster NCE AI O\&M}!}
    \end{tikzpicture}%
  }%
}
"""

SEC_CROSS_DES = r"""% ==============================================================================
% sec_cross_des.tex — Pages 9-11 [SecDes, RelDes, IPv6Des]: Cross-Domain Design
% ==============================================================================

% ==============================================================================
% PAGE 9 [SecDes]: End-to-End Enterprise Network Security Solution Design
% ==============================================================================
\pageheader[09 E2E Security]{End-to-End Enterprise Network Security Solution Design}{Defense-in-Depth Across Access, Perimeter, WAN \& DCN, Zone Partitioning, Zero-Trust Microsegmentation \& Threat Synergy}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{End-to-End Defense-in-Depth Enterprise Security Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdSec}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Domain-by-Domain Security Design Controls}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Security Zone} & \hdrtext{Mandatory Controls in Enterprise Design} \\
      \textbf{Campus Access} & \textbf{NAC} (802.1X/MAC/Portal) + \textbf{Free Mobility} SG matrix + \textbf{DHCP Snooping / DAI / IPSG} + \textbf{Port Isolation} + \textbf{MACsec}! \\ \tabhline
      \textbf{Egress Perimeter} & Dual \textbf{USG6000 NGFWs} (Trust/DMZ/Untrust zones, ASPF, IPS, AV, Anti-DDoS) + \textbf{SSL VPN} for mobile staff! \\ \tabhline
      \textbf{WAN Backbone} & \textbf{IPsec ESP} (AES-256) on Internet overlays + \textbf{VRF / FlexE} isolation + \textbf{BGP MD5 / GTSM} on EBGP edges! \\ \tabhline
      \textbf{Data Center} & \textbf{VPC VRF} isolation + \textbf{EPG Microsegmentation} (East-West) + \textbf{USG \cmd{vsys} + SFC} (North-South \& Inter-VPC)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Core Security Design Principles (ENSD)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Principle} & \hdrtext{Architectural Application} \\
      \textbf{Zone Partitioning} & Separate Production, Office, DMZ, Test, and O\&M zones; enforce \textbf{default-deny} inter-zone policies! \\ \tabhline
      \textbf{Defense-in-Depth} & Never rely on a single perimeter firewall — layer L2 edge guards, L3 VRF isolation, and L4--L7 NGFW/IPS! \\ \tabhline
      \textbf{OOB Mgmt Isolation} & Dedicated out-of-band management network (\cmd{MEth0/0/0}) + AAA HWTACACS/RADIUS + SNMPv3 \cmd{authPriv} + SSHv2! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [RelDes]: End-to-End High Availability (4-Layer Reliability) Design
% ==============================================================================
\pageheader[10 HA Reliability]{End-to-End High Availability (4-Layer Reliability) Design}{Eliminating Single Points of Failure Across Link, Device, Network \& Controller Layers, Sub-Second Convergence \& Dual-Plane Rules}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{4-Layer Enterprise High Availability Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdRel}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Reliability Technology Selection by Domain}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Domain} & \hdrtext{Primary HA Tech} & \hdrtext{Failover Speed \& Role} \\
      \textbf{Campus} & iStack / CSS + Eth-Trunk + VRRP/BFD & $<1$\,s gateway \& link failover; eliminates STP loops! \\ \tabhline
      \textbf{DCN} & \textbf{M-LAG} + Spine-Leaf ECMP + Anycast VTEP & Hitless ISSU upgrade; zero-loss server dual-homing! \\ \tabhline
      \textbf{IP WAN} & Dual-Plane + \textbf{TI-LFA FRR} + VPN FRR + BFD & \textbf{$<50$\,ms} carrier-grade link/node/PE protection! \\ \tabhline
      \textbf{SD-WAN} & Dual-CPE + Interlink + Multi-Link + Dual Hub & Sub-second app-aware failover across MPLS/Inet/5G! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Golden HA Engineering Rules (Avoid Hidden SPOFs)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{HA Rule} & \hdrtext{Preventing Common Failure Traps} \\
      \textbf{No Single Link/Power} & Dual uplinks across diverse optical ducts/carriers + dual AC/DC PSUs on independent UPS circuits! \\ \tabhline
      \textbf{Hold-Down Timers} & Use VRRP \cmd{preempt-mode timer delay}, OSPF \cmd{stub-router on-startup}, and Monitor-Link \cmd{recover-time 60} to prevent recovery blackholes! \\ \tabhline
      \textbf{Control Separation} & Decouple SDN controller (NCE) from live forwarding plane so controller outage never drops traffic! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 11 [IPv6Des]: IPv6+ Enterprise Network Evolution Design
% ==============================================================================
\pageheader[11 IPv6+ Evolution]{IPv6+ Enterprise Network Evolution (Dual-Stack, SRv6 \& Slicing)}{4-Phase IPv6+ Roadmap, Dual-Stack vs Tunneling vs NAT64 Transition, SRv6/FlexE/iFIT Synergy \& Addressing Plan}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Enterprise IPv6+ 4-Phase Evolution Roadmap}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdIpvSix}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IPv4-to-IPv6 Transition Technologies Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} M{2.50cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Transition Mode} & \hdrtext{Mechanism} & \hdrtext{Best Enterprise Scenario} \\
      \textbf{Dual-Stack (Def)} & Run IPv4 \& IPv6 side-by-side & \textbf{Recommended} for Campus, DCN \& WAN backbones (IS-IS MT / OSPFv3 / BGP4+)! \\ \tabhline
      \textbf{Tunneling (6in4/GRE)} & Encapsulate IPv6 inside IPv4 & Connect isolated IPv6 islands across legacy IPv4-only WANs. \\ \tabhline
      \textbf{NAT64 + DNS64} & Translate IPv6 $\leftrightarrow$ IPv4 at egress & Allow IPv6-only clients/IoT to reach legacy IPv4-only Internet servers! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{IPv6 Addressing & Summarization Planning Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Address Block} & \hdrtext{Enterprise Hierarchical Allocation} \\
      \textbf{End-User Subnets} & Always allocate \textbf{\cmd{/64}} per VLAN/subnet (required for SLAAC/NDP!). \\ \tabhline
      \textbf{Loopbacks \& P2P} & LoopBack0 = \textbf{\cmd{/128}}; P2P router links = \cmd{/64} or \cmd{/127} (RFC 6164, blocks neighbor-cache DoS!). \\ \tabhline
      \textbf{SRv6 Locators} & Reserve contiguous \cmd{/64} or \cmd{/96} Locator blocks per router for clean IGP summarization! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_CASES = r"""% ==============================================================================
% sec_cases.tex — Pages 12-14 [Meth, FinCase, EduCase]: Methodology & Cases
% ==============================================================================

% ==============================================================================
% PAGE 12 [Meth]: Enterprise Network Solution Design Methodology
% ==============================================================================
\pageheader[12 Design Method]{Enterprise Network Solution Design Methodology (Survey to Delivery)}{5-Step Design Lifecycle, HLD vs LLD Deliverables, Capacity/Oversubscription Sizing \& Migration Risk Control}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{Huawei 5-Step Enterprise Solution Design Methodology}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdMethod}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{HLD (High-Level Design) vs LLD (Low-Level Design) Deliverables}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Deliverable} & \hdrtext{HLD (Architecture Blueprint)} & \hdrtext{LLD (Implementation Spec)} \\
      \textbf{Audience} & CIO, Architects, Project Sponsors & Deployment \& Cutover Engineers \\ \tabhline
      \textbf{Network Scope} & Domain topology, redundancy model, controller \& protocol choices & Exact \textbf{IP/VLAN/VNI tables}, port cabling matrix, ASNs, RDs/RTs, CLI templates! \\ \tabhline
      \textbf{Security / QoS} & Zone boundaries, NAC/FW strategy, SLA tiers & Exact ACLs, DSCP/EXP queues, WRED thresholds, firewall rules! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Device Sizing \& BoQ Checklist (Avoid Under-Sizing!)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sizing Factor} & \hdrtext{Mandatory Calculation Check} \\
      \textbf{Port & Growth} & Count access/uplink ports + reserve \textbf{20\%--30\% spare capacity} for 3--5 year expansion! \\ \tabhline
      \textbf{Performance} & Size FWs/CPEs for \textbf{IPsec + IPS + AV} throughput; check switch forwarding rate (Mpps) \& MAC/FIB/VXLAN table limits! \\ \tabhline
      \textbf{Power & Optics} & Verify PoE+/PoE++ budget for Wi-Fi 6/7 APs, dual PSUs, and matching SMF/MMF SFP+ transceivers! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [FinCase]: Industry Case I — Financial Two-City 3-Center Network
% ==============================================================================
\pageheader[13 Finance Case]{Industry Case I: Financial Two-City Three-Center Enterprise Network}{Multi-Zone Financial DCN (Prod/Test/DMZ/Extranet), Dual-Plane WAN (Prod vs OA), Branch Resilience \& Zero-Loss Compliance}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Financial Two-City Three-Center Multi-Zone Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCaseFinance}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Financial Network Requirements $\to$ Technical Mapping}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Financial Requirement} & \hdrtext{Recommended Huawei Architecture} \\
      \textbf{Zero-Downtime Core} & \textbf{Two-City Three-Center}: City A Active-Active DC1/DC2 (WDM $<2$\,ms, RPO=0) + City B Remote DR DC3 (async replication + GSLB)! \\ \tabhline
      \textbf{Strict Regulatory Isolation} & Separate \textbf{Production} (core banking) from \textbf{OA/Office} via dual physical networks or FlexE hard slices; inter-zone traffic MUST cross \textbf{USG NGFW}! \\ \tabhline
      \textbf{Branch Connectivity} & L1/L2 branches use \textbf{MSTP / MPLS (Primary)} + \textbf{Internet IPsec / SD-WAN (Backup)} with dual-homed BR-PEs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Financial DCN Zone Security Checklist}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Zone} & \hdrtext{Mandatory Isolation Rule} \\
      \textbf{Internet / Extranet} & Dedicated DMZ + Anti-DDoS + dual NGFW + SLB/WAF (never direct to Prod DB!). \\ \tabhline
      \textbf{Prod vs Test} & Separate VXLAN VPCs / physical fabrics so staging bugs never impact live banking! \\ \tabhline
      \textbf{O\&M Audit} & Dedicated OOB management zone + bastion host + Syslog/iFIT compliance archive! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 14 [EduCase]: Industry Case II — Higher-Education Smart Campus & MAN
% ==============================================================================
\pageheader[14 Education Case]{Industry Case II: Higher-Education Smart Campus \& Education MAN}{Multi-Service Virtualized University Campus, High-Density Wi-Fi 6 & Dorm Agile RUs, CERNET Multi-Egress PBR \& K-12 MAN}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Higher-Education Smart Campus \& Regional Education MAN Blueprint}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCaseEdu}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Education Network Design Highlights (Higher-Ed vs K-12)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Campus Zone / Need} & \hdrtext{Huawei CloudCampus Design Choice} \\
      \textbf{Multi-Service Isolation} & Single physical VXLAN fabric split into \textbf{3 VNs}: Teaching/Research, Student Dormitory, and Campus IoT/Cameras! \\ \tabhline
      \textbf{Dormitory Wi-Fi} & \textbf{Agile Distributed AP} (1 Central AP + wall-plate RUs per room): eliminates wall attenuation \& lowers port cost! \\ \tabhline
      \textbf{Multi-Egress PBR} & Dual uplinks to \textbf{CERNET} (academic/IPv6) + Commercial \textbf{ISPs} (student Internet) steered by PBR / source subnet! \\ \tabhline
      \textbf{K-12 Schools} & Managed centrally via \textbf{Education MAN} + Cloud APs (zero onsite IT staff per school!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{University Access Auth \& AI O\&M Strategy}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Campus Need} & \hdrtext{Solution} \\
      \textbf{10,000+ Users Auth} & \textbf{802.1X} (staff/labs) + \textbf{Portal} (students/guests) + \textbf{MAC Auth} (IP cameras/smartboards) with \textbf{Free Mobility}! \\ \tabhline
      \textbf{Peak Class Rush} & \textbf{CampusInsight} monitors 7-dim Wi-Fi experience \& runs Predictive RF Calibration for lecture halls! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_GOV_EXAM = r"""% ==============================================================================
% sec_gov_exam.tex — Pages 15-16 [GovPwr, Exam]: Gov/Power Case & Exam Traps
% ==============================================================================

% ==============================================================================
% PAGE 15 [GovPwr]: Industry Case III — e-Government Extranet & Electric Power
% ==============================================================================
\pageheader[15 Gov \& Power]{Industry Case III: e-Government Extranet \& Electric Power Grid}{SRv6 Multi-Cloud Government Extranet (Hours vs Weeks) \& Electric Power Dual Networks (Dispatching vs Integrated + FlexE)}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{e-Government SRv6 Extranet \& Electric Power Dual-Network Blueprint}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCaseGovPwr}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{e-Government & Electric Power Solution Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{3.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{e-Government Extranet} & \hdrtext{Electric Power Grid} \\
      \textbf{Core Pain Point} & Siloed agency networks; slow cross-agency cloud access & Strict isolation + $<5$\,ms delay for relay protection \\ \tabhline
      \textbf{Key Tech} & \textbf{SDN + SRv6} (One-Hop Cloud) + Multi-Tenant VNs & \textbf{Dual Physical Nets} (Dispatch vs Integrated) + \textbf{FlexE Slicing} \\ \tabhline
      \textbf{Primary Gain} & Cloudification cut from \textbf{weeks $\to$ hours}; data sharing! & \textbf{100\% guaranteed BW} + smooth 100G/200G evolution! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Government & Power Security & Compliance Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Compliance Rule} & \hdrtext{Architectural Enforcement} \\
      \textbf{Gov Internal/Ext} & Strict physical/logical isolation between classified Government Intranet and public-facing Extranet! \\ \tabhline
      \textbf{Power Dispatch} & Power dispatching control plane MUST remain isolated from OA/video (physical net or FlexE TDM slots)! \\ \tabhline
      \textbf{Unified O\&M} & \textbf{iMaster NCE-IP + iFIT} gives real-time hop-by-hop SLA visibility across provincial/municipal nodes! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [Exam]: Cross-Domain Selection Matrix & Top H12-861 Exam Traps
% ==============================================================================
\pageheader[16 H12-861 Traps]{Cross-Domain Solution Selection Matrix \& Top H12-861 Exam Traps}{Huawei 4-Domain Solution Selection Blueprint \& Top 8 High-Frequency HCIP-Datacom-ENSD Exam Traps}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{Huawei 4-Domain Enterprise Network Solution Selection Blueprint}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdSelect}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Quick Scenario-to-Solution Lookup Table (H12-861)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{M{2.85cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Customer Scenario} & \hdrtext{Huawei Solution} & \hdrtext{Controller} \\
      \textbf{Large Univ / Enterprise Campus} & CloudCampus (VXLAN+AC) & \textbf{iMaster NCE-Campus} \\ \tabhline
      \textbf{100+ Retail / Bank Branches} & Huawei SD-WAN (Hybrid) & \textbf{iMaster NCE-WAN} \\ \tabhline
      \textbf{Prov/National Backbone WAN} & CloudWAN 3.0 (SRv6/FlexE) & \textbf{iMaster NCE-IP} \\ \tabhline
      \textbf{Cloud / AI / Financial DC} & CloudFabric (Spine-Leaf) & \textbf{iMaster NCE-Fabric} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Top 8 H12-861 V1.0 Exam Traps (Rapid Review)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Exam Rule / Distinction} \\
      \textbf{1} & \textbf{Controller Mapping:} DC = \textbf{NCE-Fabric} (NOT NCE-DCN!); Campus = NCE-Campus; SD-WAN = NCE-WAN; IP WAN = NCE-IP; Optical = NCE-T! \\ \tabhline
      \textbf{2} & \textbf{Railway HQ Node:} Acts as the service \textbf{aggregation node ONLY} — does NOT transit traffic between railway bureaus! \\ \tabhline
      \textbf{3} & \textbf{K-12 vs Higher-Ed:} K-12 schools connect via \textbf{Education MAN} (NOT directly to CERNET backbone!). \\ \tabhline
      \textbf{4} & \textbf{RoCEv1 vs RoCEv2:} RoCEv1 = L2 only; \textbf{RoCEv2} = L3 routable over UDP/IP (used in Full-Ethernet DCs!). \\ \tabhline
      \textbf{5} & \textbf{IPSG Scope:} IPSG filters \textbf{IP packets ONLY} (does NOT check ARP — pair with \textbf{DAI} + DHCP Snooping!). \\ \tabhline
      \textbf{6} & \textbf{Port Isolation + Proxy ARP:} Centralized L3 forwarding with L2 port isolation requires \textbf{intra-VLAN Proxy ARP} on the core gateway! \\ \tabhline
      \textbf{7} & \textbf{Voice VLAN Modes:} Untagged IP phones = \textbf{OUI MAC mode}; Tagged IP phones (LLDP) = \textbf{VLAN ID mode}! \\ \tabhline
      \textbf{8} & \textbf{HLD vs LLD:} HLD = high-level architecture/tech choices; LLD = exact IP/VLAN/port/CLI implementation details! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase1() -> None:
    p = ROOT / "sec_index.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    old = r"\sectitle[wireOrange]{Key Industry & Technology Benchmarks (ENSD)}"
    new = r"\sectitle[wireOrange]{Key Industry \& Technology Benchmarks (ENSD)}"
    if old in txt:
        p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
        print(" [OK] Patched unescaped '&' in sec_index.tex")
    else:
        print(" [SKIP] sec_index.tex already patched")


def main() -> None:
    patch_phase1()
    files = {
        "macros_ensd_p2.tex": MACROS_ENSD_P2,
        "sec_cross_des.tex": SEC_CROSS_DES,
        "sec_cases.tex": SEC_CASES,
        "sec_gov_exam.tex": SEC_GOV_EXAM,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 complete (all 16 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
