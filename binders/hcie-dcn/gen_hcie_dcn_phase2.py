#!/usr/bin/env python3
r"""
gen_hcie_dcn_phase2.py — Phase 2 Production Sheets (Pages 08-13)
Populates:
  - macros_dcn_p2.tex   : 6 cached hw_tikz diagrams (Microseg, SFC/VAS, Lossless AI, CloudFabric I/II, Compute/K8s)
  - sec_sec_ai.tex      : P08 [Micro], P09 [SFC], P10 [Lossls]
  - sec_cloudfabric.tex : P11 [Fab1], P12 [Fab2], P13 [CmpK8s] (Lab 2)

Usage:
    cd ~/Projects/huawei/binders/hcie-dcn
    python3 gen_hcie_dcn_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_DCN_P2 = r"""% ==============================================================================
% macros_dcn_p2.tex — Shared hw_tikz Diagrams for Pages 08-13 (Sec/AI/Lab 2)
% ==============================================================================

% ---- P08: EPG Microsegmentation (Same-Subnet East-West Zero Trust) -----------
\newcommand{\tikzHcieDcnMicro}{%
  \cachetikz{hciedcn-microseg}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{DCN Microsegmentation: Fine-Grained EPG Zero-Trust Isolation Inside the Same VXLAN Subnet}

      \node[hw box, hw blue, minimum width=2.85cm, minimum height=1.18cm] (e1) at (1.72, 1.72)
        {\textbf{EPG 1: Web Tier}\hwSub{Match: VM Name / IP}\hwSub{BD 100 / VNI 100}\hwSub{Public-Facing}};
      \node[hw box, hw green, minimum width=2.85cm, minimum height=1.18cm] (e2) at (6.90, 1.72)
        {\textbf{EPG 2: App Tier}\hwSub{Match: Subnet / MAC}\hwSub{Same BD 100 / VNI!}\hwSub{Internal Logic}};
      \node[hw box, hw red, minimum width=2.85cm, minimum height=1.18cm] (e3) at (12.08, 1.72)
        {\textbf{EPG 3: DB Tier}\hwSub{Match: Scattered IPs}\hwSub{Same BD 100 / VNI!}\hwSub{Core Sensitive Data}};

      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (e1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {TCP 443 Permit} (e2.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (e2.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {TCP 3306 Permit} (e3.west);
      \draw[hw dasharr, withdrawnred, line width=0.85pt] (e1.south) -- (1.72, 0.88) -- (12.08, 0.88) -- (e3.south);
      \node[hw lbl, text=withdrawnred] at (6.90, 0.72) {Web $\leftrightarrow$ DB Direct Lateral Traffic DENIED on Server Leaf Hardware!};

      \hwNoteStrip[hw red]{6.90, 0.28}{13.20cm}{\textbf{Key Advantage:} Policy binds to \textbf{EPG identity} (not static IP ACLs) — follows VMs automatically on live migration via NCE-Fabric!}
    \end{tikzpicture}%
  }%
}

% ---- P09: Service Function Chaining (SFC), USG vsys & SLB/GSLB ---------------
\newcommand{\tikzHcieDcnSfc}{%
  \cachetikz{hciedcn-sfc-vas}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Service Function Chaining (SFC): Ordered VAS Steering (USG \cmd{vsys} + IPS + SLB) on Service Leaf}

      \node[hw dev, hw blue, minimum width=2.15cm, minimum height=0.66cm] (sl) at (1.42, 1.46) {Server Leaf\hwSub{VXLAN Fabric}\hwSub{Classifier / PBR}};
      \node[hw dev, hw red, minimum width=2.35cm, minimum height=0.66cm] (fw) at (4.85, 2.20) {SF1: USG \cmd{vsys}\hwSub{Tenant FW Policy}\hwSub{NAT / Anti-DDoS}};
      \node[hw dev, hw orange, minimum width=2.35cm, minimum height=0.66cm] (lb) at (8.75, 2.20) {SF2: SLB / IPS\hwSub{L4/L7 Load Balance}\hwSub{One-Arm Bypass}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.66cm] (bl) at (12.25, 1.46) {Border Leaf\hwSub{External WAN /}\hwSub{GSLB Multi-DC}};

      \draw[hw arr, ceeViolet, line width=0.90pt] (sl.north) -- node[hw lbl, left=2pt, text=ceeViolet] {1. Divert} (fw.south west);
      \draw[hw arr, wireOrange, line width=0.90pt] (fw.east) -- node[hw lbl, above=1pt, text=wireOrange] {2. Chain (PBR/NSH)} (lb.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (lb.south east) -- node[hw lbl, right=2pt, text=ceeGreen!80!black] {3. Egress} (bl.north);
      \draw[hw dasharr, shellline] (sl.east) -- node[hw lbl, below=1pt, text=headerbg] {Bypassed Direct Path (Non-VAS Traffic)} (bl.west);

      \hwNoteStrip[hw violet]{6.90, 0.30}{13.20cm}{\textbf{USG \cmd{vsys} Mandatory Prep:} \cmd{vsys enable} + \cmd{firewall forward cross-vsys extended} + \cmd{interface Virtual-if api transform}!}
    \end{tikzpicture}%
  }%
}

% ---- P10: 5-Layer Intelligent Lossless AI/HPC/NVMe-oF Fabric -----------------
\newcommand{\tikzHcieDcnLossless}{%
  \cachetikz{hciedcn-lossless}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Huawei 5-Layer Intelligent Lossless Fabric: Zero-Loss RoCEv2 Ethernet for AI Training, HPC \& NVMe-oF}

      \node[hw box, hw violet, minimum width=8.05cm, minimum height=0.38cm] (l5) at (4.30, 2.34)
        {\textbf{5. Application Acceleration:} \textbf{INC} (In-Network AllReduce) $\vert$ \textbf{iNoF} (Lossless NVMe-oF)};
      \node[hw box, hw blue, minimum width=8.05cm, minimum height=0.38cm] (l4) at (4.30, 1.90)
        {\textbf{4. Flow Control:} \textbf{PFC} (802.1Qbb) $\vert$ \textbf{PFC Deadlock Prevention} $\vert$ \textbf{PFC Storm Control}};
      \node[hw box, hw green, minimum width=8.05cm, minimum height=0.38cm] (l3) at (4.30, 1.46)
        {\textbf{3. Congestion Control:} \textbf{ECN} $\vert$ \textbf{AI ECN} (Dynamic Thresholds) $\vert$ \textbf{NPCC} (Switch CNP)};
      \node[hw box, hw orange, minimum width=8.05cm, minimum height=0.38cm] (l2) at (4.30, 1.02)
        {\textbf{2. Traffic Scheduling:} Dynamic Load Balancing (\textbf{DLB} Flowlets) $\vert$ Intelligent Queue Sched};
      \node[hw box, hw dark, minimum width=8.05cm, minimum height=0.38cm] (l1) at (4.30, 0.58)
        {\textbf{1. Hardware Layer:} CloudEngine AI Chips $\vert$ High-Buffer 100G/400G Switch ASICs};

      \node[hw box, hw red, minimum width=4.95cm, minimum height=1.10cm, align=left] (r1) at (11.10, 2.00)
        {\textbf{RoCEv2 (UDP 4791) Sensitivity:}\\
         $\bullet$ 0.1\% loss drops RDMA throughput 50\%!\\
         $\bullet$ \textbf{AI ECN} slows sender BEFORE PFC pauses\\
         $\bullet$ \textbf{DLB} eliminates ECMP hash polarization};

      \node[hw box, hw aqua, minimum width=4.95cm, minimum height=0.86cm, align=left] (r2) at (11.10, 0.88)
        {\textbf{Long-Distance Dual-DC ($>$70km):}\\
         $\bullet$ Buffer tuning + lossless RoCEv2\\
         $\bullet$ Replaces FC (32G) \& InfiniBand};

      \hwNoteStrip[hw muted]{6.90, 0.18}{13.20cm}{\textbf{iLossless Target:} 0\% Packet Loss + Ultra-Low Latency + 100\% Throughput on 1:1 Non-Blocking Ethernet Clos!}
    \end{tikzpicture}%
  }%
}

% ---- P11: CloudFabric I — NCE-Fabric V100R023 & Underlay Automation (Lab 2) --
\newcommand{\tikzHcieDcnFabOne}{%
  \cachetikz{hciedcn-fab1}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Lab 2: iMaster NCE-Fabric V100R023 Architecture — Auto ZTP Underlay $\to$ Logical VPC Orchestration}

      \node[hw step, hw aqua, minimum width=2.35cm, minimum height=0.98cm] (f1) at (1.45, 1.74)
        {\textbf{1. OOB / ZTP}\hwSub{MEth0/0/0 + LLDP}\hwSub{DHCP ZTP / Easy}\hwSub{NETCONF Callhome}};
      \node[hw step, hw blue, minimum width=2.35cm, minimum height=0.98cm] (f2) at (4.18, 1.74)
        {\textbf{2. Underlay}\hwSub{Auto M-LAG + P2P}\hwSub{OSPF / EBGP + RR}\hwSub{Loop0 / Loop1}};
      \node[hw step, hw violet, minimum width=2.35cm, minimum height=0.98cm] (f3) at (6.90, 1.74)
        {\textbf{3. Tenant VPC}\hwSub{VRF + L3 VNI}\hwSub{Logical SW (BD)}\hwSub{Logical Rtr (VBDIF)}};
      \node[hw step, hw orange, minimum width=2.35cm, minimum height=0.98cm] (f4) at (9.62, 1.74)
        {\textbf{4. VAS \& Ext}\hwSub{USG \cmd{vsys} Pool}\hwSub{External GW / NAT}\hwSub{SFC Steering}};
      \node[hw step, hw green, minimum width=2.30cm, minimum height=0.98cm] (f5) at (12.35, 1.74)
        {\textbf{5. Digital Twin}\hwSub{Pre-Change Verify}\hwSub{NETCONF XML Push}\hwSub{Atomic Rollback}};

      \draw[hw arr, fiberAqua!85!black] (f1.east) -- (f2.west);
      \draw[hw arr, ceeBlue] (f2.east) -- (f3.west);
      \draw[hw arr, ceeViolet] (f3.east) -- (f4.west);
      \draw[hw arr, wireOrange] (f4.east) -- (f5.west);

      \hwNoteStrip[hw orange]{6.90, 0.40}{13.20cm}{\textbf{NETCONF XML/YANG:} Every logical VPC change is formally verified by the Digital Twin BEFORE atomic push to CloudEngine switches!}
    \end{tikzpicture}%
  }%
}

% ---- P12: CloudFabric II — Rack Leasing & Multi-Tenant FW vsys (Lab 2) -------
\newcommand{\tikzHcieDcnFabTwo}{%
  \cachetikz{hciedcn-fab2}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Lab 2: CloudFabric Rack Leasing Solution — Multi-Tenant VPCs, Logical Ports \& USG \cmd{vsys} Isolation}

      \node[hw box, hw blue, minimum width=2.75cm, minimum height=1.24cm] (t1) at (1.72, 1.72)
        {\textbf{Tenant A (VPC 1)}\hwSub{BD 100 / VRF 1}\hwSub{Bare-Metal / Coloc}\hwSub{Logical Port $\to$ Leaf1}};
      \node[hw box, hw green, minimum width=2.75cm, minimum height=1.24cm] (t2) at (5.15, 1.72)
        {\textbf{Tenant B (VPC 2)}\hwSub{BD 200 / VRF 2}\hwSub{Isolated Subnets}\hwSub{Logical Port $\to$ Leaf2}};
      \node[hw dev, hw orange, minimum width=2.55cm, minimum height=1.24cm] (bl) at (8.55, 1.72)
        {Border/Service Leaf\hwSub{Leaf3A/B (M-LAG)}\hwSub{VXLAN $\leftrightarrow$ USG}\hwSub{SFC Redirect}};
      \node[hw dev, hw red, minimum width=2.55cm, minimum height=1.24cm] (fw) at (12.05, 1.72)
        {USG FW Pool\hwSub{\cmd{vsys-A} + \cmd{vsys-B}}\hwSub{Inter-VPC Policy}\hwSub{SNAT/DNAT $\to$ AR}};

      \draw[hw biarr, ceeBlue] (t1.east) -- (t2.west);
      \draw[hw biarr, ceeGreen!80!black] (t2.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {VXLAN} (bl.west);
      \draw[hw biarr, withdrawnred] (bl.east) -- node[hw lbl, above=1pt, text=withdrawnred] {M-LAG} (fw.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{Zero Cross-Tenant Leak:} Tenant A \& Tenant B cannot communicate directly — NCE-Fabric steers inter-VPC traffic strictly through USG \cmd{vsys}!}
    \end{tikzpicture}%
  }%
}

% ---- P13: Computing Interworking (FusionCompute, OpenStack ML2 & K8s CNI) ----
\newcommand{\tikzHcieDcnCompute}{%
  \cachetikz{hciedcn-compute-k8s}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Lab 2: Cloud-Network Synergy — FusionCompute VRM, OpenStack Neutron ML2 \& Kubernetes CNI}

      \node[hw box, hw violet, minimum width=3.95cm, minimum height=1.24cm] (cm) at (2.25, 1.72)
        {\textbf{Cloud / Virt / K8s}\hwSub{1. \textbf{FusionCompute VRM} (DVS)}\hwSub{2. \textbf{OpenStack} (Neutron ML2)}\hwSub{3. \textbf{Kubernetes} (CNI Plugin)}};
      \node[hw box, hw blue, minimum width=4.05cm, minimum height=1.24cm] (nc) at (6.90, 1.72)
        {\textbf{iMaster NCE-Fabric}\hwSub{Syncs VM / Pod Lifecycle}\hwSub{LLDP Host-to-Leaf Discovery}\hwSub{Auto-Pushes BD / VNI / VLAN}};
      \node[hw dev, hw green, minimum width=3.95cm, minimum height=1.24cm] (lf) at (11.55, 1.72)
        {Server Leaf + Hosts\hwSub{Hardware Overlay (Line-Rate)}\hwSub{Zero-Touch Live Migration}\hwSub{Unified VM + Container VPC}};

      \draw[hw biarr, ceeViolet, line width=0.90pt] (cm.east) -- node[hw lbl, above=1pt, text=ceeViolet] {REST} (nc.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (nc.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {NETCONF} (lf.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Hardware vs Software Overlay:} Hardware Overlay terminates VXLAN on CE Leaf ASICs (max throughput); Software terminates on host OVS!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SEC_AI = r"""% ==============================================================================
% sec_sec_ai.tex — Pages 8-10 [Micro, SFC, Lossls]: Security, SFC & Lossless AI
% ==============================================================================

% ==============================================================================
% PAGE 8 [Micro]: DCN Security I — EPG Microsegmentation
% ==============================================================================
\pageheader[08 Microseg]{DCN Security I: EPG Microsegmentation \& Zero-Trust East-West Control}{Same-Subnet Lateral Attack Prevention, EPG Grouping Criteria (IP/MAC/VM Name), Hardware Enforcement \& NCE-Fabric Policy Push}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{EPG Microsegmentation: Zero-Trust Isolation Within One VXLAN Subnet}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnMicro}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Microsegmentation vs Traditional Perimeter / VLAN Security}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Traditional VLAN / FW} & \hdrtext{EPG Microsegmentation} \\
      \textbf{East-West Scope} & Blind to intra-subnet lateral movement & \textbf{Enforces policy inside SAME BD / VNI!} \\ \tabhline
      \textbf{Grouping Basis} & Rigid IP/subnet ACLs & Flexible \textbf{IP, Scattered IPs, MAC, VM Name}! \\ \tabhline
      \textbf{VM Mobility} & Static ACLs break on migration & \textbf{Auto-follows VM} via NCE-Fabric + EVPN! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Microsegmentation Enforcement & Policy Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Aspect} & \hdrtext{CloudFabric Implementation} \\
      \textbf{GBP / EPG Tag} & Server Leaf classifies ingress VM packets into a Source EPG and enforces EPG-to-EPG rules at line rate in hardware ASICs! \\ \tabhline
      \textbf{Default Action} & Zero-Trust model: whitelist only required ports (e.g., Web$\to$App 443, App$\to$DB 3306) and deny all other lateral flows! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 9 [SFC]: DCN Security II — SFC, USG vsys & SLB/GSLB
% ==============================================================================
\pageheader[09 SFC \& VAS]{DCN Security II: Service Function Chaining (PBR / NSH), USG \cmd{vsys} \& SLB}{Ordered L4--L7 VAS Steering on Service Leaf, PBR vs NSH SFC, Multi-Tenant USG \cmd{vsys} \& Intra/Inter-DC SLB/GSLB}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{SFC Ordered VAS Steering (USG \cmd{vsys} + IPS + SLB) on Service Leaf}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnSfc}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{PBR-Based SFC vs NSH-Based SFC (RFC 8300)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{PBR-Based SFC (Mainstream)} & \hdrtext{NSH-Based SFC (RFC 8300)} \\
      \textbf{VAS Compatibility} & Works with \textbf{ALL legacy FW/LB/IPS} boxes & Requires NSH-aware VAS appliances (or proxy) \\ \tabhline
      \textbf{Steering Mechanism} & Leaf VRF / PBR redirect per hop & Carries \textbf{SPI + SI} metadata header in VXLAN-GPE \\ \tabhline
      \textbf{Orchestration} & Automated by iMaster NCE-Fabric & Automated by SDN Controller \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{SLB (Intra-DC) \& GSLB (Multi-DC) Integration}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{VAS Component} & \hdrtext{CloudFabric Deployment Standard} \\
      \textbf{One-Arm SLB} & Attached to Service Leaf via M-LAG; SFC redirects client VIP traffic to SLB (L4/L7: RR, Least-Conn, Hash, Weighted)! \\ \tabhline
      \textbf{DNS GSLB} & Syncs health across DC1 \& DC2 SLBs; resolves user DNS queries to the closest healthy DC's SLB VIP! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [Lossls]: Intelligent Lossless AI/HPC/NVMe-oF Fabric
% ==============================================================================
\pageheader[10 Lossless AI]{Intelligent Lossless AI / HPC Fabric: 5-Layer iLossless, PFC, AI ECN \& iNoF}{RoCEv2 Sensitivity, 5-Layer Lossless Stack, PFC Deadlock Prevention, AI ECN vs NPCC, DLB Flowlet Spraying \& iNoF}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Huawei 5-Layer Intelligent Lossless Ethernet Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnLossless}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core iLossless Technologies Matrix (AI / HPC / All-Flash SAN)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Lossless Tech} & \hdrtext{Exact Function in Closed AI / Storage Clusters} \\
      \textbf{PFC + Deadlock Prev} & 802.1Qbb pauses per-priority queue (0 loss); Deadlock Prevention \& Storm Control break cyclic PAUSE loops or faulty NIC floods! \\ \tabhline
      \textbf{AI ECN \& NPCC} & \textbf{AI ECN}: switch AI chip dynamically tunes ECN marking thresholds for live traffic. \textbf{NPCC}: switch sends CNP directly to sender (cuts RTT)! \\ \tabhline
      \textbf{DLB (Flowlets)} & Dynamic Load Balancing sprays AI gradient flowlets across Spine uplinks by real-time queue depth (beats static 5-tuple ECMP!). \\ \tabhline
      \textbf{iNoF \& INC} & \textbf{iNoF}: auto-discovery \& sub-second failover for NVMe-oF storage. \textbf{INC}: switch ASIC accelerates AI AllReduce collective ops! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Full-Ethernet Evolution Benchmarks (AI Era)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Legacy $\to$ Ethernet} & \hdrtext{Performance \& Cost Gain} \\
      \textbf{FC (32G) $\to$ RoCEv2} & 400G lossless Ethernet replaces proprietary Fibre Channel SANs (higher IOPS, unified O\&M!). \\ \tabhline
      \textbf{IB $\to$ AI Ethernet} & Eliminates InfiniBand vendor lock-in while matching zero-loss RDMA training efficiency! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_CLOUDFABRIC = r"""% ==============================================================================
% sec_cloudfabric.tex — Pages 11-13 [Fab1, Fab2, CmpK8s]: CloudFabric (Lab 2)
% ==============================================================================

% ==============================================================================
% PAGE 11 [Fab1]: CloudFabric Solution I — NCE-Fabric & Underlay ZTP (Lab 2)
% ==============================================================================
\pageheader[11 CloudFabric I]{CloudFabric Solution I: NCE-Fabric V100R023, Underlay ZTP \& VPCs (Lab 2)}{Manual vs Easy Mode ZTP Underlay, Logical-to-Physical VPC Mapping, NETCONF XML/YANG Transactions \& Digital Twin}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{iMaster NCE-Fabric V100R023 End-to-End Orchestration Pipeline (Lab 2)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnFabOne}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Logical VPC Objects $\to$ Physical CloudEngine / USG Mapping}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NCE-Fabric Object} & \hdrtext{Physical Device Realization (NETCONF XML)} \\
      \textbf{Tenant / VPC} & Isolated \textbf{IP VPN-Instance (VRF)} + \textbf{L3 VNI} + RD/RT pools across Leafs. \\ \tabhline
      \textbf{Logical Switch} & \textbf{Bridge Domain (BD)} + \textbf{L2 VNI} + L2 sub-interfaces on Server Leafs. \\ \tabhline
      \textbf{Logical Router} & Distributed Anycast \textbf{VBDIF} gateways + EVPN IRB / Type 5 routes. \\ \tabhline
      \textbf{Logical FW / Ext} & Dedicated \textbf{USG \cmd{vsys}} + SFC steering + Border Leaf external VLANIF/EBGP! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Manual Underlay vs Easy Mode ZTP Selection}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.60cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Aspect} & \hdrtext{Manual Underlay} & \hdrtext{Easy Mode ZTP} \\
      \textbf{Use Case} & Brownfield / custom DCs & \textbf{Greenfield CloudFabric!} \\ \tabhline
      \textbf{Provisioning} & Manual P2P/M-LAG/OSPF & \textbf{Auto via DHCP + LLDP!} \\ \tabhline
      \textbf{Error Risk} & High (human CLI typos) & \textbf{Near zero} (minutes!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [Fab2]: CloudFabric Solution II — Rack Leasing & FW vsys (Lab 2)
% ==============================================================================
\pageheader[12 CloudFabric II]{CloudFabric Solution II: Rack Leasing, FW \cmd{vsys} \& Automated SFC (Lab 2)}{Multi-Tenant Bare-Metal / Colocation VPC Isolation, Logical Port Binding, USG \cmd{vsys} Pool Orchestration \& Verification}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{CloudFabric Rack Leasing Solution (Multi-Tenant VPC + USG \cmd{vsys})}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnFabTwo}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Rack Leasing 4-Step Orchestration Sequence (Lab 2)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{NCE-Fabric Step} & \hdrtext{Automated Configuration Outcome} \\
      \textbf{1} & \textbf{Tenant \& VPC} & Creates isolated Tenant A \& B VRFs with non-overlapping L3 VNIs. \\ \tabhline
      \textbf{2} & \textbf{Logical SW/Rtr} & Allocates BDs, Anycast \cmd{Vbdif} gateways, and binds Server Leaf M-LAG Logical Ports! \\ \tabhline
      \textbf{3} & \textbf{USG \cmd{vsys} Pool} & Instantiates dedicated virtual firewalls (\cmd{vsys-A}/\cmd{vsys-B}) + NAT/ACL rules! \\ \tabhline
      \textbf{4} & \textbf{External Egress} & Connects Border Leaf3 to AR egress router and verifies North-South \& Inter-VPC policies! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Key Lab 2 Security \& Isolation Verification}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Test Case} & \hdrtext{Expected Result in CloudFabric} \\
      \textbf{Intra-VPC L2/L3} & Direct optimal VXLAN Distributed GW forwarding (zero FW hairpin). \\ \tabhline
      \textbf{Inter-VPC Traffic} & Blocked by default; permitted ONLY via USG \cmd{vsys} cross-vsys policy! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [CmpK8s]: CloudFabric Solution III — Compute, OpenStack & K8s (Lab 2)
% ==============================================================================
\pageheader[13 Compute \& K8s]{CloudFabric Solution III: FusionCompute VRM, OpenStack ML2 \& K8s CNI (Lab 2)}{Automated Cloud-Network Synergy, LLDP Host Discovery, Zero-Touch VM Migration, Hardware vs Software Overlay \& Container CNI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Cloud-Network Synergy: FusionCompute, OpenStack ML2 \& Kubernetes CNI}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieDcnCompute}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Three Cloud-Network Integration Models in CloudFabric}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Platform} & \hdrtext{Integration Protocol \& Automated Trigger} \\
      \textbf{FusionCompute VRM} & NCE-Fabric polls/subscribes to VRM API + LLDP Host Discovery $\to$ auto-provisions Leaf M-LAG VLAN/BD when VMs boot or migrate! \\ \tabhline
      \textbf{OpenStack Neutron} & Huawei \textbf{ML2 Driver} translates Neutron API calls (Network/Subnet/Router/SG) into NCE-Fabric REST calls (Hardware Overlay)! \\ \tabhline
      \textbf{Kubernetes (K8s)} & Container CNI integrates Pods directly into the physical VXLAN VPC — unified VM + Container + Bare-Metal networking! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Hardware Overlay vs Software Overlay (OVS)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{Hardware Overlay (CE)} & \hdrtext{Software Overlay (OVS)} \\
      \textbf{VTEP Location} & Physical CloudEngine Leaf & Host Hypervisor vSwitch \\ \tabhline
      \textbf{Throughput} & \textbf{Line-rate ASIC (100G+)} & Consumes server CPU cores \\ \tabhline
      \textbf{Bare-Metal Mix} & \textbf{Native (same fabric!)} & Needs L2 GW bridge \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

FILES = {
    "macros_dcn_p2.tex": MACROS_DCN_P2,
    "sec_sec_ai.tex": SEC_SEC_AI,
    "sec_cloudfabric.tex": SEC_CLOUDFABRIC,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 08-13)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
