#!/usr/bin/env python3
r"""
gen_hcie_dcn_phase3.py — Phase 2 Hotfix + Phase 3 Final Production Sheets (Pages 14-20)
1. Escapes '&' on line 33 of sec_sec_ai.tex.
2. Populates final 7 sheets (Pages 14-20):
   - macros_dcn_p3.tex : 7 cached hw_tikz diagrams (MDC Arch, Active-Active DCI, Multi-Cloud, Insight, Digital Twin, Lab, Traps)
   - sec_mdc_cloud.tex : P14 [MDC1], P15 [MDC2], P16 [MCloud] (Lab 3)
   - sec_ops_exam.tex  : P17 [Insght], P18 [DTwin], P19 [LabEx], P20 [Traps] (Lab 4 + Exam)

Usage:
    cd ~/Projects/huawei/binders/hcie-dcn
    python3 gen_hcie_dcn_phase3.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_DCN_P3 = r"""% ==============================================================================
% macros_dcn_p3.tex — Shared hw_tikz Diagrams for Pages 14-20 (MDC / Lab 4 / Exam)
% ==============================================================================

% ---- P14: iMaster NCE-Fabric MDC (Multi-DC Controller) Architecture (Lab 3) --
\newcommand{\tikzHcieDcnMdcArch}{%
  \cachetikz{hciedcn-mdc-arch}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{Lab 3: iMaster NCE-Fabric MDC (Multi-DC Controller) Hierarchical Orchestration}

      % Top: MDC Global Orchestrator
      \node[hw box, hw dark, minimum width=7.25cm, minimum height=0.60cm] (mdc) at (6.90, 2.28)
        {\textbf{iMaster NCE-Fabric MDC (Multi-DC Controller — V100R023)}\hwSub{Unified Multi-Site VPCs $\vert$ Cross-DC Security Policies $\vert$ Global DCI Orchestration}};

      % Middle: Regional Controllers
      \node[hw box, hw blue, minimum width=4.65cm, minimum height=0.58cm] (c1) at (3.25, 1.38)
        {\textbf{NCE-Fabric DC1 (Region A)}\hwSub{Manages DC1 Spine-Leaf + USG}};
      \node[hw box, hw green, minimum width=4.65cm, minimum height=0.58cm] (c2) at (10.55, 1.38)
        {\textbf{NCE-Fabric DC2 (Region B)}\hwSub{Manages DC2 Spine-Leaf + USG}};

      % Bottom: Physical Fabrics
      \node[hw box, hw aqua, minimum width=4.65cm, minimum height=0.42cm] (f1) at (3.25, 0.66)
        {\textbf{DC1 Fabric} (Border-1 $\leftrightarrow$ DCI WAN)};
      \node[hw box, hw orange, minimum width=4.65cm, minimum height=0.42cm] (f2) at (10.55, 0.66)
        {\textbf{DC2 Fabric} (Border-2 $\leftrightarrow$ DCI WAN)};

      \draw[hw biarr, ceeBlue] (mdc.south) -- node[hw lbl, left=4pt, text=ceeBlue] {REST / Sync} (c1.north);
      \draw[hw biarr, ceeGreen!80!black] (mdc.south) -- node[hw lbl, right=4pt, text=ceeGreen!80!black] {REST / Sync} (c2.north);
      \draw[hw arr, fiberAqua!85!black] (c1.south) -- (f1.north);
      \draw[hw arr, wireOrange] (c2.south) -- (f2.north);
      \draw[hw biarr, ceeViolet, line width=0.95pt] (f1.east) -- node[hw lbl, above=1pt, text=ceeViolet] {EVPN DCI} (f2.west);

      \hwNoteStrip[hw aqua]{6.90, 0.22}{13.20cm}{\textbf{MDC Value:} Single-pane intent across DC1 + DC2; decouples local DC fault domains while automating cross-DC VXLAN/EVPN stitching!}
    \end{tikzpicture}%
  }%
}

% ---- P15: Active-Active Dual-DC DCI & Anti-Tromboning (Lab 3) ----------------
\newcommand{\tikzHcieDcnDci}{%
  \cachetikz{hciedcn-active-dci}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Lab 3: Active-Active Dual-DC DCI (Segmented EVPN Option B/C) \& North-South Anti-Tromboning}

      \node[hw dev, hw blue, minimum width=2.45cm, minimum height=0.66cm] (dc1) at (1.60, 1.66)
        {DC1 Border Leaf\hwSub{Terminates DC1 VNI}\hwSub{Adv \cmd{/32} Host Routes}};
      \node[hw box, hw violet, minimum width=3.95cm, minimum height=0.92cm] (wan) at (6.90, 1.66)
        {\textbf{DCI WAN Backbone}\hwSub{EBGP EVPN (Option B / C)}\hwSub{VXLAN-to-VXLAN or SRv6}\hwSub{BUM Rate-Limit + ARP Supp}};
      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.66cm] (dc2) at (12.20, 1.66)
        {DC2 Border Leaf\hwSub{Terminates DC2 VNI}\hwSub{Local Anycast GW}};

      \node[hw box, hw orange, minimum width=6.15cm, minimum height=0.44cm] (gs) at (6.90, 2.42)
        {\textbf{GSLB + External /32 Host Injection:} Steers Client Directly to VM's Current DC!};

      \draw[hw biarr, ceeBlue, line width=0.95pt] (dc1.east) -- (wan.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.95pt] (wan.east) -- (dc2.west);
      \draw[hw dasharr, wireOrange] (gs.south) -- (dc1.north east);
      \draw[hw dasharr, wireOrange] (gs.south) -- (dc2.north west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{Anti-Tromboning:} When VM1 migrates DC1$\to$DC2, Border-2 advertises \cmd{VM1/32} to WAN so ingress hits DC2 directly (no DCI hairpin)!}
    \end{tikzpicture}%
  }%
}

% ---- P16: Multi-Cloud Hybrid VPC Interworking (Lab 3) ------------------------
\newcommand{\tikzHcieDcnMCloud}{%
  \cachetikz{hciedcn-multi-cloud}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Lab 3: Multi-Cloud Network Solution — On-Prem CloudFabric DC $\leftrightarrow$ Public Cloud VPCs}

      \node[hw box, hw blue, minimum width=3.35cm, minimum height=1.24cm] (onp) at (2.02, 1.72)
        {\textbf{On-Premises CloudFabric}\hwSub{NCE-Fabric + Border Leaf}\hwSub{Core DB / Legacy Apps}\hwSub{USG FW + Direct Connect}};
      \node[hw box, hw orange, minimum width=3.35cm, minimum height=1.24cm] (gw) at (6.90, 1.72)
        {\textbf{Cloud Interconnect}\hwSub{Direct Connect / IPsec}\hwSub{Cloud vGW / Transit GW}\hwSub{Unified BGP / EVPN}};
      \node[hw box, hw green, minimum width=3.35cm, minimum height=1.24cm] (pub) at (11.78, 1.72)
        {\textbf{Public Cloud VPCs}\hwSub{Huawei Cloud / AWS / Azure}\hwSub{Elastic Web / AI Burst}\hwSub{Managed by NCE MDC}};

      \draw[hw biarr, ceeBlue, line width=0.95pt] (onp.east) -- (gw.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.95pt] (gw.east) -- (pub.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Hybrid Cloud Win:} NCE-Fabric MDC orchestrates on-prem VPCs and public cloud VPCs with consistent security policies \& routing!}
    \end{tikzpicture}%
  }%
}

% ---- P17: FabricInsight Intelligent O&M Pipeline (Lab 4) ---------------------
\newcommand{\tikzHcieDcnInsight}{%
  \cachetikz{hciedcn-insight}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{Lab 4: iMaster NCE-FabricInsight Intelligent O\&M (Sub-Second Telemetry $\to$ 1-3-5 AI Self-Healing)}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (i1) at (1.72, 1.74)
        {\textbf{1. Sub-Sec Collect}\hwSub{gRPC Telemetry ($<$1s)}\hwSub{NetStream / sFlow}\hwSub{ERSPAN / Syslog}};
      \node[hw step, hw violet, minimum width=2.85cm, minimum height=1.18cm] (i2) at (5.16, 1.74)
        {\textbf{2. AI Baseline}\hwSub{75+ Fault Signatures}\hwSub{Microburst Catch}\hwSub{Knowledge Graph}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (i3) at (8.60, 1.74)
        {\textbf{3. Path Correlate}\hwSub{Overlay $\leftrightarrow$ Underlay}\hwSub{Exact ECMP Hop}\hwSub{Optical / Drop Pin}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (i4) at (12.04, 1.74)
        {\textbf{4. 1-3-5 Heal}\hwSub{1m Detect / 3m Locate}\hwSub{5m Auto-Remediate}\hwSub{Isolate / Rollback}};

      \draw[hw arr, ceeBlue] (i1.east) -- (i2.west);
      \draw[hw arr, ceeViolet] (i2.east) -- (i3.west);
      \draw[hw arr, ceeGreen!80!black] (i3.east) -- (i4.west);

      \hwNoteStrip[hw yellow]{6.90, 0.36}{13.20cm}{\textbf{Microburst Visibility:} Sub-second buffer telemetry catches millisecond incast drops that 5-minute SNMP polling completely misses!}
    \end{tikzpicture}%
  }%
}

% ---- P18: Digital Twin Pre-Verification & 4-Layer Fault Tree (Lab 4) ---------
\newcommand{\tikzHcieDcnTwin}{%
  \cachetikz{hciedcn-dtwin}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{Lab 4: CloudFabric Digital Twin Formal Verification \& 4-Layer DCN Fault Demarcation}

      \node[hw step, hw blue, minimum width=2.95cm, minimum height=1.18cm] (f1) at (1.78, 1.74)
        {\textbf{L1: M-LAG / Access}\hwSub{DFS Master/Backup}\hwSub{Consistency 1--6}\hwSub{Monitor-Link 60s}};
      \node[hw step, hw green, minimum width=2.95cm, minimum height=1.18cm] (f2) at (5.20, 1.74)
        {\textbf{L2: Underlay OSPF}\hwSub{Loop0 VTEP ECMP}\hwSub{Loop1 RID Reach}\hwSub{Hold-Max-Cost 300s}};
      \node[hw step, hw violet, minimum width=2.95cm, minimum height=1.18cm] (f3) at (8.62, 1.74)
        {\textbf{L3: VXLAN / EVPN}\hwSub{\cmd{evpn-overlay enable}}\hwSub{Unique RD + Match RT}\hwSub{Anycast VBDIF}};
      \node[hw step, hw red, minimum width=2.95cm, minimum height=1.18cm] (f4) at (12.04, 1.74)
        {\textbf{L4: Border / MDC}\hwSub{\cmd{service type tunnel}}\hwSub{USG \cmd{vsys} + Zone}\hwSub{MDC Sync Audit}};

      \draw[hw arr, ceeBlue] (f1.east) -- (f2.west);
      \draw[hw arr, ceeGreen!80!black] (f2.east) -- (f3.west);
      \draw[hw arr, ceeViolet] (f3.east) -- (f4.west);

      \hwNoteStrip[hw muted]{6.90, 0.36}{13.20cm}{\textbf{Digital Twin Engine:} Mathematically verifies reachability, loop-freedom \& security policy compliance BEFORE pushing config to live switches!}
    \end{tikzpicture}%
  }%
}

% ---- P19: HCIE-DCN 8-Hour Lab Execution Plan ---------------------------------
\newcommand{\tikzHcieDcnLabPlan}{%
  \cachetikz{hciedcn-lab-plan}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{HCIE-Data Center Network 8-Hour Lab Execution Blueprint \& Mandatory Verification Gates}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (l1) at (1.72, 1.74)
        {\textbf{Hr 0--1: Audit}\hwSub{Check OOB BMC}\hwSub{Map Loop0 / Loop1}\hwSub{Verify M-LAG / FW}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (l2) at (5.16, 1.74)
        {\textbf{Hr 1--3.5: Fabric}\hwSub{Underlay + EVPN}\hwSub{NCE-Fabric VPCs}\hwSub{USG \cmd{vsys} + Compute}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (l3) at (8.60, 1.74)
        {\textbf{Hr 3.5--6.5: MDC}\hwSub{DC1 + DC2 DCI}\hwSub{Multi-Cloud VPC}\hwSub{FabricInsight O\&M}};
      \node[hw step, hw red, minimum width=2.85cm, minimum height=1.18cm] (l4) at (12.04, 1.74)
        {\textbf{Hr 6.5--8: Verify}\hwSub{VM Ping + Migrate}\hwSub{Link Failover Test}\hwSub{\cmd{save} All Devices!}};

      \draw[hw arr, ceeBlue] (l1.east) -- (l2.west);
      \draw[hw arr, ceeGreen!80!black] (l2.east) -- (l3.west);
      \draw[hw arr, wireOrange] (l3.east) -- (l4.west);

      \hwNoteStrip[hw blue]{6.90, 0.36}{13.20cm}{\textbf{Lab Survival Rule:} Always verify M-LAG \cmd{active(*)-active} \& OSPF \cmd{Full} BEFORE onboarding switches into NCE-Fabric!}
    \end{tikzpicture}%
  }%
}
"""

SEC_MDC_CLOUD = r"""% ==============================================================================
% sec_mdc_cloud.tex — Pages 14-16 [MDC1, MDC2, MCloud]: Multi-DC & Cloud (Lab 3)
% ==============================================================================

% ==============================================================================
% PAGE 14 [MDC1]: Multi-DC Solution I — iMaster NCE-Fabric MDC (Lab 3)
% ==============================================================================
\pageheader[14 MDC Arch]{Multi-DC Solution I: iMaster NCE-Fabric MDC Architecture (Lab 3)}{Hierarchical Multi-DC Orchestration (MDC $\to$ DC1/DC2 NCE-Fabric), Global Tenant VPCs, Cross-DC Policy Sync \& Fault Isolation}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{iMaster NCE-Fabric MDC (Multi-DC Controller) Architecture (Lab 3)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnMdcArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Single-DC NCE-Fabric vs Multi-DC NCE-Fabric MDC}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Local NCE-Fabric (DC1/DC2)} & \hdrtext{iMaster NCE-Fabric MDC} \\
      \textbf{Control Scope} & Single physical DC fabric & \textbf{Multiple geo-distributed DCs + Clouds!} \\ \tabhline
      \textbf{Tenant VPCs} & Local DC VPCs only & \textbf{Global cross-DC VPCs} (1-click stretch!) \\ \tabhline
      \textbf{DCI Stitching} & Manual Border Leaf config & \textbf{Automated EVPN DCI} tunnel \& route sync! \\ \tabhline
      \textbf{Fault Domain} & Local DC autonomy & MDC outage does NOT disrupt local DC controllers! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Lab 3 MDC Deployment Sequence (V100R023)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{MDC Multi-DC Onboarding Steps} \\
      \textbf{1} & Deploy independent \textbf{NCE-Fabric DC1} \& \textbf{NCE-Fabric DC2} managing local Spine-Leaf fabrics. \\ \tabhline
      \textbf{2} & Register DC1 \& DC2 controllers as managed regions inside \textbf{iMaster NCE-Fabric MDC}. \\ \tabhline
      \textbf{3} & Configure DCI Border Leaf links (EBGP EVPN) and orchestrate stretched L2/L3 VPCs from MDC GUI! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [MDC2]: Multi-DC Solution II — Active-Active DCI & Anti-Tromboning
% ==============================================================================
\pageheader[15 Active-Active]{Multi-DC Solution II: Active-Active Dual-DC DCI \& Anti-Tromboning (Lab 3)}{Segmented EVPN DCI (Option B/C), VXLAN-to-VXLAN vs SRv6 DCI, North-South /32 Host Route Injection \& East-West Local GW}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Active-Active Dual-DC Segmented EVPN DCI \& Anti-Tromboning}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnDci}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{DCI Interconnection Models Comparison (HCIE-DCN Core!)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DCI Architecture} & \hdrtext{Encapsulation} & \hdrtext{Fault Isolation \& Best Fit} \\
      \textbf{E2E VXLAN} & Single VXLAN domain & Poor isolation (BUM/ARP stretches across WAN); small metro DCs only! \\ \tabhline
      \textbf{Segmented EVPN} & \textbf{VXLAN $\leftrightarrow$ VXLAN / SRv6} & \textbf{Best Practice!} Border Leafs terminate local VXLAN \& re-originate EVPN across DCI! \\ \tabhline
      \textbf{L3-Only DCI} & EVPN Type 5 / L3VPN & Cleanest isolation (no L2 stretch); used when cross-DC live VM move is not required! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Solving Active-Active Dual-DC Traffic Traps}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Active-Active Trap} & \hdrtext{Huawei CloudFabric Solution} \\
      \textbf{North-South Hairpin} & Border Leaf advertises \textbf{EVPN /32 Host Routes} (converted from Type 2) + \textbf{GSLB} so external traffic enters the VM's exact active DC! \\ \tabhline
      \textbf{East-West Hairpin} & Deploy Distributed Anycast \cmd{Vbdif} gateways in BOTH DC1 \& DC2 so local VMs route locally! \\ \tabhline
      \textbf{DCI BUM Flood} & Enable \textbf{ARP Broadcast Suppression} + Border Leaf BUM rate-limiting on DCI uplinks! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [MCloud]: Multi-Cloud Solution — Hybrid Public Cloud VPCs (Lab 3)
% ==============================================================================
\pageheader[16 Multi-Cloud]{Multi-Cloud Solution: Hybrid Public Cloud VPC Interworking (Lab 3)}{Connecting On-Prem CloudFabric to Public Cloud VPCs (Huawei Cloud / AWS / Azure), Unified Policy \& Direct Connect / IPsec}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Hybrid Multi-Cloud Architecture (On-Prem CloudFabric $\leftrightarrow$ Public VPCs)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnMCloud}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Hybrid Multi-Cloud Connectivity Options}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Connectivity Mode} & \hdrtext{Performance, Security \& Use Case} \\
      \textbf{Direct Connect} & Dedicated carrier private line (MSTP/WDM/MPLS) into cloud PoP: deterministic low latency, high BW (core production workloads!). \\ \tabhline
      \textbf{IPsec VPN / vGW} & Encrypted overlay over Internet to cloud virtual gateway: fast low-cost rollout for dev/test or backup links! \\ \tabhline
      \textbf{Unified MDC Policy} & NCE-Fabric MDC syncs security groups, NAT, and BGP routes consistently across on-prem \& public cloud VPCs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Multi-Cloud Design Considerations}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Factor} & \hdrtext{Engineering Requirement} \\
      \textbf{IP Address Plan} & Enforce strictly non-overlapping CIDR blocks across DC1, DC2, and all Public Cloud VPCs! \\ \tabhline
      \textbf{Dual Cloud Links} & Terminate redundant Direct Connect circuits on dual Border Leafs (M-LAG) with BFD + EBGP! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_OPS_EXAM = r"""% ==============================================================================
% sec_ops_exam.tex — Pages 17-20 [Insght, DTwin, LabEx, Traps]: O&M & Exam
% ==============================================================================

% ==============================================================================
% PAGE 17 [Insght]: CloudFabric O&M I — FabricInsight Telemetry & AI (Lab 4)
% ==============================================================================
\pageheader[17 FabricInsight]{CloudFabric O\&M I: FabricInsight Telemetry, NetStream \& 1-3-5 AI (Lab 4)}{Sub-Second gRPC Telemetry vs SNMP, Microburst Detection, Overlay-Underlay Path Correlation \& 1-3-5 Fault Remediation}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{iMaster NCE-FabricInsight Telemetry \& 1-3-5 AI O\&M Pipeline (Lab 4)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnInsight}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{FabricInsight Telemetry Collection Sources (Lab 4)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Source} & \hdrtext{Granularity} & \hdrtext{Diagnostic Visibility} \\
      \textbf{gRPC Telemetry} & Sub-second ($<1$\,s) & Queue buffer depth, microbursts, optical power, CPU/Mem! \\ \tabhline
      \textbf{NetStream / sFlow} & Per-flow & TCP RTT, retransmit ratio, East-West top talkers! \\ \tabhline
      \textbf{ERSPAN} & Packet-level & Remote packet capture across VXLAN fabric! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{1-3-5 Intelligent O\&M Targets (Lab 4)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Target} & \hdrtext{Automated Capability} \\
      \textbf{1-Min Detect} & Dynamic AI baselines flag anomalies immediately without static threshold floods. \\ \tabhline
      \textbf{3-Min Locate} & 75+ built-in fault signatures + Overlay-Underlay correlation pinpoint exact faulty link/SFP! \\ \tabhline
      \textbf{5-Min Heal} & 1-click Port Isolation or NETCONF Config Rollback via NCE-Fabric! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 18 [DTwin]: CloudFabric O&M II — Digital Twin & Fault Trees (Lab 4)
% ==============================================================================
\pageheader[18 Digital Twin]{CloudFabric O\&M II: Digital Twin Verification \& DCN Fault Trees (Lab 4)}{Pre-Change Formal Verification Engine, 4-Layer DCN Fault Demarcation (M-LAG, OSPF, EVPN, Border/FW) \& CE Verification CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{Digital Twin Formal Verification \& 4-Layer DCN Fault Stack}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnTwin}
    \vspace{-4pt}
  \end{center}

  \sectitle[withdrawnred]{High-Yield CloudEngine DCN Fault Trees}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Symptom} & \hdrtext{Top Root Causes \& Exact Fix} \\
      \textbf{M-LAG Error-Down} & Peer-Link down while DAD OK (Backup shuts down service ports); check consistency codes 1--6! \\ \tabhline
      \textbf{VXLAN Tunnel Down} & Missing \cmd{evpn-overlay enable}, \cmd{LoopBack0} missing in OSPF, or RR missing \cmd{undo policy vpn-target}! \\ \tabhline
      \textbf{Border Egress Fail} & Missing \cmd{Eth-Trunk10 service type tunnel}, missing \cmd{default-route imported}, or USG missing \cmd{Virtual-if api transform}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeBlue]{Essential CloudEngine Verification CLI}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{3.85cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CloudEngine Command} & \hdrtext{Diagnostic Check} \\
      \cmd{display dfs-group node 1 m-lag brief} & \cmd{active(*)-active} \& Consistency \cmd{success} \\ \tabhline
      \cmd{display vxlan tunnel / vni} & Dynamic VXLAN tunnels \cmd{up} \\ \tabhline
      \cmd{display bgp evpn all routing-table mac-route} & Type 2 MAC/IP IRB routes \& unique RDs \\ \tabhline
      \cmd{display ip routing-table vpn-instance vpn1} & Remote /32 host routes + \cmd{0/0} via Border \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 19 [LabEx]: HCIE-DCN 8-Hour Lab Strategy & Verification Gates
% ==============================================================================
\pageheader[19 HCIE-DCN Lab]{HCIE-DCN 8-Hour Lab Exam Strategy, Verification Gates \& Save Habits}{Time Allocation Blueprint, Mandatory Underlay-Before-Overlay Gates, MDC Multi-DC Checklist \& Common Lab Pitfalls}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{HCIE-DCN 8-Hour Lab Execution Timeline \& Gates}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnLabPlan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Mandatory Pre-Onboarding Checklist (Before Opening NCE-Fabric!)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Gate} & \hdrtext{Exact Verification Before Moving Forward} \\
      \textbf{1} & \textbf{OOB \& LLDP} & Ping all switches/FWs from BMC; confirm \cmd{lldp enable} on every port! \\ \tabhline
      \textbf{2} & \textbf{M-LAG \& OSPF} & Confirm \cmd{active(*)-active}, Consistency \cmd{success}, and OSPF \cmd{Full} across all Spines! \\ \tabhline
      \textbf{3} & \textbf{FW vsys Prep} & Confirm \cmd{vsys enable}, \cmd{cross-vsys extended} \& \cmd{Virtual-if api transform} on USG! \\ \tabhline
      \textbf{4} & \textbf{Save All} & Run \cmd{save} on every CloudEngine, USG \& AR after each major milestone! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Top 4 HCIE-DCN Lab Pitfalls to Avoid}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Pitfall \& Prevention} \\
      \textbf{1} & \textbf{Two-Stage Commit:} Run \cmd{system-view immediately} on CloudEngine (or explicitly type \cmd{commit}!). \\ \tabhline
      \textbf{2} & \textbf{Duplicate RDs:} Never assign the same RD to LeafA \& LeafB in an M-LAG pair (RR will hide one path!). \\ \tabhline
      \textbf{3} & \textbf{Missing VLAN Reserve:} Run \cmd{vlan reserved for main-interface} before switching ports to L3 (\cmd{undo portswitch})! \\ \tabhline
      \textbf{4} & \textbf{Skipping Digital Twin:} Always run NCE pre-verification before pushing MDC changes to DC1/DC2! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 20 [Traps]: Top 10 High-Frequency HCIE-DCN Written & Lab Exam Traps
% ==============================================================================
\pageheader[20 HCIE Traps]{Top 10 High-Frequency HCIE-Data Center Network Written \& Lab Traps}{Rapid-Fire Expert Distinctions Across Clos, M-LAG, VXLAN, EVPN, Lossless AI, CloudFabric, MDC \& FabricInsight}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[withdrawnred]{Traps 1--5: Fabric, M-LAG, VXLAN \& EVPN}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Expert Distinction} \\
      \textbf{1} & \textbf{M-LAG vs iStack:} M-LAG has \textbf{independent control planes} (hitless ISSU upgrade); Peer-Link down + DAD OK puts Backup into \cmd{Error-Down}! \\ \tabhline
      \textbf{2} & \textbf{M-LAG + OSPF Hold:} Set \cmd{ospf peer hold-max-cost timer 300000} (240\,s M-LAG Up + 60\,s sync) on Spine-Leaf P2P links! \\ \tabhline
      \textbf{3} & \textbf{M-LAG Anycast VTEP:} \textbf{Shared \cmd{LoopBack0}} = VTEP; \textbf{Unique \cmd{LoopBack1}} = OSPF RID, DFS \& EVPN! \\ \tabhline
      \textbf{4} & \textbf{EVPN Multi-Homing:} \textbf{Type 1} = Aliasing + Mass-Withdraw; \textbf{Type 4} = ES discovery + \textbf{DF Election} (no Peer-Link needed)! \\ \tabhline
      \textbf{5} & \textbf{Border Inter-VPN Leak:} Static VRF$\leftrightarrow$Public leak without next-hop IP requires an internal \cmd{service type tunnel} loopback trunk! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeBlue]{Traps 6--10: Lossless AI, CloudFabric, MDC \& O\&M}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Expert Distinction} \\
      \textbf{6} & \textbf{RoCEv2 Lossless:} 0.1\% loss cuts RDMA throughput 50\%; \textbf{AI ECN} slows sender BEFORE \textbf{PFC} triggers; \textbf{iNoF} accelerates NVMe-oF! \\ \tabhline
      \textbf{7} & \textbf{NETCONF Encoding:} iMaster NCE-Fabric pushes configurations via NETCONF encoded in \textbf{XML} (YANG 1.1), NOT JSON! \\ \tabhline
      \textbf{8} & \textbf{USG \cmd{vsys} Prep:} Requires \cmd{vsys enable}, \cmd{firewall forward cross-vsys extended}, and \cmd{interface Virtual-if api transform}! \\ \tabhline
      \textbf{9} & \textbf{Active-Active Anti-Tromboning:} Border Leafs inject \textbf{EVPN /32 Host Routes} + \textbf{GSLB} so ingress hits the VM's exact active DC! \\ \tabhline
      \textbf{10} & \textbf{FabricInsight Microbursts:} Sub-second \textbf{gRPC Telemetry} catches millisecond incast drops invisible to 5-minute SNMP polling! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase2() -> None:
    p = ROOT / "sec_sec_ai.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    old = r"\sectitle[ceeGreen]{Microsegmentation Enforcement & Policy Rules}"
    new = r"\sectitle[ceeGreen]{Microsegmentation Enforcement \& Policy Rules}"
    if old in txt:
        p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
        print(" [OK] Patched unescaped '&' in sec_sec_ai.tex")
    else:
        print(" [SKIP] sec_sec_ai.tex already patched")


def main() -> None:
    patch_phase2()
    files = {
        "macros_dcn_p3.tex": MACROS_DCN_P3,
        "sec_mdc_cloud.tex": SEC_MDC_CLOUD,
        "sec_ops_exam.tex": SEC_OPS_EXAM,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 20 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
