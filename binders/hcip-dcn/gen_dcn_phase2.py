#!/usr/bin/env python3
r"""
gen_dcn_phase2.py — Phase 2 Production Sheets (Pages 08-13)
Populates:
  - macros_vxlan_sec.tex : 6 cached hw_tikz diagrams (NVO/VM Migration, Anycast VTEP, EVPN Lab 2, Microseg/SFC, Lossless, CloudFabric)
  - sec_vxlan_dcn.tex    : P08 [VXLAN1], P09 [VXLAN2], P10 [EVPN]
  - sec_sec_lossless.tex : P11 [Micro], P12 [Lossls]
  - sec_cloudfabric.tex  : P13 [CldFab] + stubs for P14-P17 (Phase 3)

Usage:
    cd ~/Projects/huawei/binders/hcip-dcn
    python3 gen_dcn_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_VXLAN_SEC = r"""% ==============================================================================
% macros_vxlan_sec.tex — Shared hw_tikz Diagrams for Pages 08-13 (VXLAN/Sec/Fab)
% ==============================================================================

% ---- P08: Spine-Leaf NVO VXLAN Fabric & Live VM Migration --------------------
\newcommand{\tikzDcnVxlanNvo}{%
  \cachetikz{dcn-vxlan-nvo}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Cloud DC Spine-Leaf NVO (BGP EVPN Control + VXLAN Data Plane) \& Live VM Migration}

      % Spine Layer
      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.52cm] (sp1) at (4.40, 2.34) {Spine-1 (RR)\hwSub{OSPF + EVPN RR}};
      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.52cm] (sp2) at (9.40, 2.34) {Spine-2 (RR)\hwSub{OSPF + EVPN RR}};

      % Leaf Layer
      \node[hw dev, hw green, minimum width=2.55cm, minimum height=0.56cm] (lf1) at (2.15, 1.32) {Leaf-1 (NVE / VTEP)\hwSub{BD 100 $\leftrightarrow$ VNI 100}};
      \node[hw dev, hw green, minimum width=2.55cm, minimum height=0.56cm] (lf2) at (6.90, 1.32) {Leaf-2 (NVE / VTEP)\hwSub{BD 100 $\leftrightarrow$ VNI 100}};
      \node[hw dev, hw orange, minimum width=2.55cm, minimum height=0.56cm] (lf3) at (11.65, 1.32) {Leaf-3 (Border Leaf)\hwSub{L3 VNI 10000 $\to$ WAN}};

      \foreach \s in {sp1,sp2} {
        \foreach \l in {lf1,lf2,lf3} {
          \draw[hw link, ceeBlue!75] (\s.south) -- (\l.north);
        }
      }

      % VMs + Live Migration
      \node[hw box, hw aqua, minimum width=2.55cm, minimum height=0.40cm] (vm1) at (2.15, 0.56) {\textbf{VM1} (\cmd{.10.1}) on OVS-1};
      \node[hw box, hw violet, minimum width=2.55cm, minimum height=0.40cm] (vm2) at (6.90, 0.56) {\textbf{VM1'} (Same IP \& MAC!)};
      \node[hw box, hw muted, minimum width=2.55cm, minimum height=0.40cm] (ext) at (11.65, 0.56) {\textbf{ISP\_AR / FW} (External)};

      \draw[hw link, ceeGreen!80!black] (lf1.south) -- (vm1.north);
      \draw[hw link, ceeGreen!80!black] (lf2.south) -- (vm2.north);
      \draw[hw link, wireOrange] (lf3.south) -- (ext.north);
      \draw[hw arr, ceeViolet, dashed, line width=0.95pt] (vm1.east) -- node[hw lbl, above=1pt, text=ceeViolet] {Live Migration} (vm2.west);

      \hwNoteStrip[hw violet]{6.90, 0.18}{13.20cm}{\textbf{NVO Win:} Single VXLAN tunnel carries all VNIs (like a L3 trunk); EVPN MAC Mobility seq updates Leaf-2 immediately on VM move!}
    \end{tikzpicture}%
  }%
}

% ---- P09: M-LAG Anycast VTEP (Shared LoopBack0 + Unique LoopBack1) -----------
\newcommand{\tikzMlagAnycastVtep}{%
  \cachetikz{dcn-mlag-vtep}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{DCN Distributed VXLAN Gateway Over M-LAG: Shared Anycast VTEP (\cmd{LoopBack0}) + Unique RID (\cmd{LoopBack1})}

      % Left M-LAG Pair (Leaf1A + Leaf1B)
      \hwZone{ceeGreen}{0.20, 0.68}{5.75, 2.66}{Leaf1 M-LAG Pair (Logical Single VTEP: \cmd{10.5.140.2/32})}
      \node[hw dev, hw blue, minimum width=2.40cm, minimum height=0.68cm] (l1a) at (1.58, 1.88)
        {Leaf1A (Master)\hwSub{Loop0: \textbf{10.5.140.2} (VTEP)}\hwSub{Loop1: \cmd{10.6.140.4} (RID)}};
      \node[hw dev, hw aqua, minimum width=2.40cm, minimum height=0.68cm] (l1b) at (4.38, 1.88)
        {Leaf1B (Backup)\hwSub{Loop0: \textbf{10.5.140.2} (Same!)}\hwSub{Loop1: \cmd{10.6.140.5} (RID)}};
      \node[hw box, hw orange, minimum width=4.85cm, minimum height=0.40cm] (v1) at (2.98, 0.96)
        {\textbf{Nve1 MAC: \cmd{0000-5e00-0100}} $\vert$ \textbf{Vbdif100: \cmd{.10.254}} (\cmd{0000-5e00-0001})};

      \draw[hw biarr, ceeBlue] (l1a.east) -- (l1b.west);

      % Right M-LAG Pair (Leaf2A + Leaf2B)
      \hwZone{ceeViolet}{8.05, 0.68}{13.60, 2.66}{Leaf2 M-LAG Pair (Logical Single VTEP: \cmd{10.5.140.4/32})}
      \node[hw dev, hw violet, minimum width=2.40cm, minimum height=0.68cm] (l2a) at (9.42, 1.88)
        {Leaf2A (Master)\hwSub{Loop0: \textbf{10.5.140.4} (VTEP)}\hwSub{Loop1: \cmd{10.6.140.6} (RID)}};
      \node[hw dev, hw aqua, minimum width=2.40cm, minimum height=0.68cm] (l2b) at (12.22, 1.88)
        {Leaf2B (Backup)\hwSub{Loop0: \textbf{10.5.140.4} (Same!)}\hwSub{Loop1: \cmd{10.6.140.7} (RID)}};
      \node[hw box, hw orange, minimum width=4.85cm, minimum height=0.40cm] (v2) at (10.82, 0.96)
        {\textbf{Nve1 MAC: \cmd{0000-5e00-0101}} $\vert$ \textbf{Vbdif100: \cmd{.10.254}} (\cmd{0000-5e00-0001})};

      \draw[hw biarr, ceeViolet] (l2a.east) -- (l2b.west);

      % Dynamic VXLAN Tunnel between pairs
      \draw[hw biarr, ceeGreen!80!black, dashed, line width=1.0pt] (5.75, 1.88) --
        node[hw lbl, above=1.5pt, text=ceeGreen!80!black] {1 Logical Tunnel}
        node[hw lbl, below=1.5pt, text=ceeBlue] {ECMP Across 2 Spines} (8.05, 1.88);

      \hwNoteStrip[hw blue]{6.90, 0.28}{13.20cm}{\textbf{Why Separate Loop0 \& Loop1?} Shared \cmd{LoopBack0} = Anycast VTEP (ECMP active-active); Unique \cmd{LoopBack1} = OSPF RID, DFS \& IBGP EVPN!}
    \end{tikzpicture}%
  }%
}

% ---- P10: Lab 2 EVPN Distributed GW + Border Leaf Egress & Loopback Trunk ----
\newcommand{\tikzDcnEvpnBorder}{%
  \cachetikz{dcn-evpn-border}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Lab 2: BGP EVPN Distributed Gateway (Leaf1/2) \& Border Leaf External Egress (Leaf3 $\to$ ISP\_AR)}

      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.68cm] (l1) at (1.50, 1.66)
        {Leaf1A/B (VTEP .2)\hwSub{BD 100 (VM1 .10.1)}\hwSub{BD 200 (VM2 .20.1)}};
      \node[hw dev, hw blue, minimum width=2.15cm, minimum height=0.68cm] (sp) at (4.95, 1.66)
        {Spine1/2 (EVPN RR)\hwSub{\cmd{undo policy vpn-target}}\hwSub{\cmd{advertise irb}}};
      \node[hw dev, hw orange, minimum width=2.65cm, minimum height=0.68cm] (l3) at (8.80, 1.66)
        {Leaf3A/B (Border .6)\hwSub{VRF \cmd{vpn1} $\leftrightarrow$ Public GRT}\hwSub{\cmd{Eth-Trunk10 service tunnel}}};
      \node[hw dev, hw red, minimum width=2.05cm, minimum height=0.68cm] (ar) at (12.40, 1.66)
        {ISP\_AR (WAN)\hwSub{Vlanif1499: .1.2/30}\hwSub{Loop0: \cmd{50.1.1.1/32}}};

      % Control Plane: EVPN Type 5 Default Route
      \draw[hw dasharr, ceeViolet, line width=0.85pt] (l3.north) -- (8.80, 2.48) -- (1.50, 2.48) -- (l1.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (5.15, 2.48) {EVPN Type 5: Default Route \cmd{0.0.0.0/0} (NH \cmd{10.5.140.6}, L3 VNI \cmd{10000})};

      % Data Plane: VM2 -> External 50.1.1.1
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (l1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {L3VNI 10000} (sp.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (sp.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {VXLAN} (l3.west);
      \draw[hw arr, withdrawnred, line width=0.95pt] (l3.east) -- node[hw lbl, above=1pt, text=withdrawnred] {V1499} (ar.west);

      \hwNoteStrip[hw violet]{6.90, 0.32}{13.20cm}{\textbf{Lab 2 Border Trick:} Inter-VPN static leak (\cmd{vpn1 $\leftrightarrow$ public}) requires an internal loopback trunk (\cmd{service type tunnel}) on Leaf3!}
    \end{tikzpicture}%
  }%
}

% ---- P11: Microsegmentation (EPG) & SFC VAS Chaining (PBR / NSH) -------------
\newcommand{\tikzMicrosegSfc}{%
  \cachetikz{dcn-micro-sfc}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Microsegmentation (EPG Policy Isolation)
      \hwPane{0.00, 0.00}{6.65, 3.05}{withdrawnred}{Microsegmentation: Fine-Grained EPG Policies (Same Subnet!)}

      \node[hw box, hw blue, minimum width=1.65cm, minimum height=0.82cm] (e1) at (1.15, 1.85)
        {\textbf{EPG 1 (Web)}\hwSub{VM1, VM2}\hwSub{Match IP/VM}};
      \node[hw box, hw green, minimum width=1.65cm, minimum height=0.82cm] (e2) at (3.32, 1.85)
        {\textbf{EPG 2 (App)}\hwSub{VM3, VM4}\hwSub{Same VNI!}};
      \node[hw box, hw red, minimum width=1.65cm, minimum height=0.82cm] (e3) at (5.50, 1.85)
        {\textbf{EPG 3 (DB)}\hwSub{VM5, VM6}\hwSub{Strict Deny}};

      \draw[hw biarr, ceeGreen!80!black, line width=0.85pt] (e1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {443} (e2.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.85pt] (e2.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {3306} (e3.west);
      \draw[hw dasharr, withdrawnred, line width=0.80pt] (e1.south) -- (1.15, 1.02) -- (5.50, 1.02) -- (e3.south);
      \node[hw lbl, text=withdrawnred] at (3.32, 0.84) {Direct Web $\to$ DB DENIED (Even in Same VLAN/VNI!)};

      \hwNoteStrip[hw red]{3.32, 0.30}{6.15cm}{Groups VMs by IP, MAC, Subnet, or VM Name — stops East-West lateral attacks!}

      % Right Pane: Service Function Chaining (SFC) VAS Orchestration
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{SFC (Service Function Chaining): Ordered VAS Steering (PBR / NSH)}

      \node[hw dev, hw blue, minimum width=1.35cm, minimum height=0.56cm] (sv1) at (7.85, 1.24) {Server Leaf\hwSub{VM1 Src}};
      \node[hw dev, hw orange, minimum width=1.42cm, minimum height=0.56cm] (fw) at (9.65, 2.18) {SF1: FW\hwSub{USG6650E}};
      \node[hw dev, hw red, minimum width=1.42cm, minimum height=0.56cm] (ips) at (11.55, 2.18) {SF2: IPS/LB\hwSub{VAS Pool}};
      \node[hw dev, hw green, minimum width=1.35cm, minimum height=0.56cm] (sv2) at (12.92, 1.24) {Border/Leaf\hwSub{VM2 / Ext}};

      \draw[hw arr, ceeViolet, line width=0.90pt] (sv1.north) -- node[hw lbl, left=1pt, text=ceeViolet] {1. Divert} (fw.south west);
      \draw[hw arr, wireOrange, line width=0.90pt] (fw.east) -- node[hw lbl, above=1pt, text=wireOrange] {2. Chain} (ips.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (ips.south east) -- node[hw lbl, right=1pt, text=ceeGreen!80!black] {3. Deliver} (sv2.north);

      \hwNoteStrip[hw violet]{10.38, 0.34}{6.35cm}{Orchestrated by NCE-Fabric via \textbf{PBR} (static/policy) or \textbf{NSH} header!}
    \end{tikzpicture}%
  }%
}

% ---- P12: 5-Layer Intelligent Lossless Network Architecture ------------------
\newcommand{\tikzLosslessFiveLayer}{%
  \cachetikz{dcn-lossless-5layer}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Huawei Intelligent Lossless DCN: 5-Layer Architecture (Zero Packet Loss for AI / HPC / NVMe-oF)}

      % 5 Horizontal Stacked Architectural Layers on Left (x = 0.25 .. 8.35)
      \node[hw box, hw violet, minimum width=8.05cm, minimum height=0.38cm] (l5) at (4.30, 2.34)
        {\textbf{5. Application Acceleration Layer:} \textbf{INC} (In-Network Computing) $\vert$ \textbf{iNoF} (Intelligent NVMe-oF)};
      \node[hw box, hw blue, minimum width=8.05cm, minimum height=0.38cm] (l4) at (4.30, 1.90)
        {\textbf{4. Flow Control Layer:} \textbf{PFC} (802.1Qbb) $\vert$ \textbf{PFC Deadlock Prevention} $\vert$ \textbf{PFC Storm Control}};
      \node[hw box, hw green, minimum width=8.05cm, minimum height=0.38cm] (l3) at (4.30, 1.46)
        {\textbf{3. Congestion Control Layer:} \textbf{ECN} $\vert$ \textbf{AI ECN} (Dynamic Thresholds) $\vert$ \textbf{NPCC} (Switch-Side)};
      \node[hw box, hw orange, minimum width=8.05cm, minimum height=0.38cm] (l2) at (4.30, 1.02)
        {\textbf{2. Traffic Scheduling Layer:} Dynamic Load Balancing (DLB) $\vert$ Intelligent Queue Scheduling};
      \node[hw box, hw dark, minimum width=8.05cm, minimum height=0.38cm] (l1) at (4.30, 0.58)
        {\textbf{1. Hardware Layer:} CloudEngine AI Chips $\vert$ NP / FPGA / High-Buffer ASICs};

      % Right Panel: Closed-Loop AI ECN + PFC Summary
      \node[hw box, hw red, minimum width=4.95cm, minimum height=1.10cm, align=left] (r1) at (11.10, 2.00)
        {\textbf{Why Lossless Matters (RoCEv2):}\\
         $\bullet$ 0.1\% loss drops RDMA throughput by 50\%!\\
         $\bullet$ \textbf{PFC} pauses upstream hop-by-hop (0 loss)\\
         $\bullet$ \textbf{AI ECN} slows sender BEFORE PFC pauses!};

      \node[hw box, hw aqua, minimum width=4.95cm, minimum height=0.86cm, align=left] (r2) at (11.10, 0.88)
        {\textbf{Target Closed Clusters:}\\
         $\bullet$ Distributed AI Training (Parameter Plane)\\
         $\bullet$ HPC Compute \& All-Flash NVMe-oF Storage};

      \hwNoteStrip[hw muted]{6.90, 0.18}{13.20cm}{\textbf{iLossless Formula:} Zero Packet Loss (PFC) + Lowest Latency (AI ECN) + Max Throughput (DLB / iNoF) on Standard Ethernet!}
    \end{tikzpicture}%
  }%
}

% ---- P13: Huawei CloudFabric Architecture & Multi-VPC Logical Mapping --------
\newcommand{\tikzCloudFabricArch}{%
  \cachetikz{dcn-cloudfabric-arch}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Huawei CloudFabric Solution: iMaster NCE-Fabric Translating Tenant VPC Intent into Physical VXLAN Fabric}

      % Top: Cloud / Tenant Layer
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=0.62cm] (cmp) at (2.30, 2.26)
        {\textbf{Cloud / Virt Platforms}\hwSub{OpenStack (Neutron) $\vert$ FusionCompute}\hwSub{Kubernetes (K8s) $\vert$ Self-Service}};
      \node[hw box, hw blue, minimum width=4.55cm, minimum height=0.62cm] (nce) at (7.05, 2.26)
        {\textbf{iMaster NCE-Fabric (Controller)}\hwSub{Intent Orchestration $\vert$ Digital Twin Verify}\hwSub{Logical VPC $\to$ Physical Config (NETCONF)}};
      \node[hw box, hw aqua, minimum width=3.55cm, minimum height=0.62cm] (ins) at (11.75, 2.26)
        {\textbf{FabricInsight (Analyzer)}\hwSub{gRPC Telemetry ($<$1s)}\hwSub{1-3-5 AI Fault Locating}};

      % Bottom: Logical VPC -> Physical Fabric Mapping
      \node[hw box, hw green, minimum width=5.65cm, minimum height=0.82cm] (log) at (3.25, 1.06)
        {\textbf{Logical Tenant VPC (Security Domain)}\hwSub{\textbf{Logical Switch (BD)} + \textbf{Logical Router (VRF)}}\hwSub{+ \textbf{Logical FW (vsys)} + \textbf{External Network}}};
      \node[hw box, hw orange, minimum width=6.15cm, minimum height=0.82cm] (phy) at (10.45, 1.06)
        {\textbf{Physical CloudEngine Fabric + VAS Pool}\hwSub{2$\times$ Spine (CE8861) + 6$\times$ Leaf (CE6857 M-LAG)}\hwSub{+ 2$\times$ USG6650E (FW vsys) + AR6300 Egress}};

      \draw[hw biarr, ceeViolet] (cmp.east) -- node[hw lbl, above=1pt, text=ceeViolet] {REST} (nce.west);
      \draw[hw biarr, fiberAqua!85!black] (nce.east) -- (ins.west);
      \draw[hw arr, ceeBlue] (nce.south) -- (log.north east);
      \draw[hw arr, wireOrange] (nce.south) -- node[hw lbl, right=2pt, text=wireOrange] {NETCONF/XML} (phy.north west);
      \draw[hw dasharr, ceeGreen!80!black] (log.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Maps To} (phy.west);

      \hwNoteStrip[hw orange]{6.90, 0.28}{13.20cm}{\textbf{NETCONF Advantage:} Machine-to-machine XML/YANG with atomic trial-run \& rollback (unlike SNMP/CLI); 1 physical fabric serves $N$ isolated VPCs!}
    \end{tikzpicture}%
  }%
}
"""

SEC_VXLAN_DCN = r"""% ==============================================================================
% sec_vxlan_dcn.tex — Pages 8-10 [VXLAN1, VXLAN2, EVPN]: DCN VXLAN & Lab 2
% ==============================================================================

% ==============================================================================
% PAGE 8 [VXLAN1]: DCN VXLAN Core — NVO Architecture & Live VM Migration
% ==============================================================================
\pageheader[08 DCN VXLAN Core]{DCN VXLAN I: Spine-Leaf NVO Fabric, VNI Architecture \& Live VM Migration}{NVO Control/Data Decoupling, 16.7M Tenant VNIs, Live VM Mobility Without IP/MAC Change \& CloudEngine BD/NVE Model}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Spine-Leaf NVO (EVPN + VXLAN) Fabric \& Live VM Migration}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzDcnVxlanNvo}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Why Cloud Data Centers Standardize on Spine-Leaf + VXLAN (NVO)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Cloud DC Challenge} & \hdrtext{How VXLAN + EVPN (NVO) Solves It} \\
      \textbf{1. Live VM Migration} & VMs migrate across server racks/Leafs inside a cluster without changing IP or MAC! VXLAN stretches L2 across an L3 Spine-Leaf fabric seamlessly! \\ \tabhline
      \textbf{2. Multi-Tenant Scale} & Traditional 12-bit VLAN (4,094 max) exhausts fast in cloud DCs $\to$ 24-bit \textbf{VNI (16.7M)} scales effortlessly across thousands of tenants! \\ \tabhline
      \textbf{3. MAC Table Explosion} & Core Spines forward purely on \textbf{Underlay VTEP IPs} (zero tenant VM MACs on Spines!); Leaf ToRs store only active local + remote peer MACs! \\ \tabhline
      \textbf{4. Non-Blocking ECMP} & Eliminates L2 STP link blocking: all Spine-Leaf uplinks forward active-active via VXLAN UDP Src-Port entropy hashing! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{NVO Control/Data Plane Architecture (MPLS EVPN vs VXLAN EVPN)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Aspect} & \hdrtext{MPLS EVPN (WAN)} & \hdrtext{NVO VXLAN EVPN (DC)} \\
      \textbf{Control Plane} & MP-BGP EVPN & \textbf{MP-BGP EVPN} (RFC 7432) \\ \tabhline
      \textbf{Data Plane} & MPLS Labels & \textbf{VXLAN MAC-in-UDP (4789)} \\ \tabhline
      \textbf{Tunnel Mapping} & 1 LSP per peer/FEC & \textbf{1 VXLAN Tunnel} per VTEP pair carries ALL VNIs! \\ \tabhline
      \textbf{Underlay Req.} & MPLS / SR core & Pure \textbf{IPv4 OSPF / EBGP} (no MPLS needed!) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{CloudEngine VXLAN Object Hierarchy (Lab 2 Model)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CE Switch Object} & \hdrtext{Exact Mapping in Lab 2 Distributed Fabric} \\
      \textbf{L2 Sub-IF $\to$ BD} & \cmd{Eth-Trunk1.1 mode l2} (\cmd{dot1q vid 1300}) $\to$ \cmd{bridge-domain 100} \\ \tabhline
      \textbf{BD $\to$ L2 VNI + EVPN} & \cmd{[bd100] vxlan vni 100} + embedded \cmd{evpn} block (RD + RT!) \\ \tabhline
      \textbf{VBDIF $\to$ VRF + L3 VNI} & \cmd{Vbdif100} binds \cmd{vpn-instance vpn1} (\cmd{vxlan vni 10000})! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 9 [VXLAN2]: Distributed Gateway Over M-LAG & Anycast VTEP (Lab 2)
% ==============================================================================
\pageheader[09 Dist GW + M-LAG]{DCN VXLAN II: M-LAG Anycast VTEP \& Distributed Gateway Mechanics}{Shared LoopBack0 Anycast VTEP vs Unique LoopBack1 RID, Identical NVE & VBDIF MACs, ARP Host Collection \& Symmetric IRB}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{M-LAG Anycast VTEP (\cmd{LoopBack0}) + Unique RID (\cmd{LoopBack1})}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMlagAnycastVtep}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Dual-Homed M-LAG + VXLAN Design Rules (Lab 2 Exam Favorite!)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Rule} & \hdrtext{Exact Requirement on CloudEngine M-LAG Leaf Pairs} \\
      \textbf{1. Shared \cmd{LoopBack0}} & Both Leaf1A \& Leaf1B configure the \textbf{IDENTICAL \cmd{LoopBack0}} IP (\cmd{10.5.140.2/32}) as \cmd{[Nve1] source} $\Rightarrow$ remote Leafs see 1 logical Anycast VTEP with ECMP to both Leafs! \\ \tabhline
      \textbf{2. Unique \cmd{LoopBack1}} & Each Leaf keeps a \textbf{UNIQUE \cmd{LoopBack1}} IP (\cmd{10.6.140.4} vs \cmd{.5}) for OSPF Router-ID, DFS Group source, and IBGP EVPN peering to Spine RRs! \\ \tabhline
      \textbf{3. Shared \cmd{Nve1} MAC} & Configure \textbf{IDENTICAL \cmd{[Nve1] mac-address}} per M-LAG pair (Leaf1: \cmd{0000-5e00-0100}, Leaf2: \cmd{-0101}, Leaf3: \cmd{-0102}) for Symmetric IRB Router-MAC consistency! \\ \tabhline
      \textbf{4. Shared \cmd{Vbdif} GW} & All Server Leafs share identical \cmd{Vbdif100} IP (\cmd{.10.254}) + MAC (\cmd{0000-5e00-0001}) + \cmd{arp collect host enable} + \cmd{arp distribute-gateway enable}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Lab 2 Addressing, RD \& RT Planning Blueprint}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{M{1.65cm} M{2.10cm} M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Node} & \hdrtext{Loop0 (VTEP)} & \hdrtext{Loop1 (RID)} & \hdrtext{RD (BD100 / VRF)} \\
      \textbf{Spine1/2} & --- & \cmd{.140.2 / .3} & EVPN RRs (AS 100) \\ \tabhline
      \textbf{Leaf1A/B} & \cmd{10.5.140.2} & \cmd{.140.4 / .5} & \cmd{3:100, 4:100} / \cmd{3:3, 4:4} \\ \tabhline
      \textbf{Leaf2A/B} & \cmd{10.5.140.4} & \cmd{.140.6 / .7} & \cmd{5:100, 6:100} / \cmd{5:5, 6:6} \\ \tabhline
      \textbf{Leaf3A/B} & \cmd{10.5.140.6} & \cmd{.140.8 / .9} & Border / \cmd{1:1, 2:2} \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Unique RD Rule: \normalfont Even inside the same M-LAG pair (Leaf1A vs Leaf1B), assign \textbf{UNIQUE RDs} (\cmd{3:100} vs \cmd{4:100}) so Spine RRs reflect BOTH Leafs' paths without hiding one!}

  \vspace{6pt}
  \sectitle[wireOrange]{Symmetric IRB Packet Flow Summary (VM2 $\to$ VM3)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Inter-Subnet Distributed Forwarding Steps (Lab 2)} \\
      \textbf{1} & VM2 (\cmd{.20.1}) sends to GW \cmd{Vbdif200} (\cmd{0000-5e00-0002}) on Leaf1A/B. \\ \tabhline
      \textbf{2} & Leaf1 routes in \cmd{vpn1} $\to$ hits \cmd{192.168.10.2/32} (NH \cmd{10.5.140.4}, L3VNI \cmd{10000}, DMAC = Leaf2 Nve1 MAC \cmd{0000-5e00-0101})! \\ \tabhline
      \textbf{3} & Leaf2 decaps L3VNI \cmd{10000}, routes in \cmd{vpn1}, resolves local ARP for VM3 (\cmd{.10.2}) \& delivers via \cmd{Eth-Trunk1.1} (VLAN 1300)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [EVPN]: BGP EVPN Distributed GW & Border Leaf Egress CLI (Lab 2)
% ==============================================================================
\pageheader[10 EVPN Lab 2 CLI]{DCN VXLAN III: BGP EVPN Control Plane \& Border Leaf Egress (Lab 2)}{CloudEngine \cmd{evpn-overlay enable}, Spine RR Reflection, Embedded BD EVPN CLI, Border Leaf Inter-VPN Leak \& \cmd{service type tunnel}}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Lab 2 BGP EVPN Distributed Gateway \& Border Leaf Egress Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzDcnEvpnBorder}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{CloudEngine EVPN Distributed Gateway CLI (Lab 2 — Leaf1A)}
  {%
    \hwTabStyle{7.0}{8.9}{1.31}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Block} & \hdrtext{Exact CloudEngine FM6857 Commands} \\
      \textbf{1. EVPN + BGP} & \cmd{evpn-overlay enable} (\textbf{Mandatory on ALL Spines \& Leafs!})\newline
        \cmd{bgp 100} $\to$ \cmd{router-id 10.6.140.4} $\vert$ \cmd{peer 10.6.140.2 connect-interface LoopBack1}\newline
        \cmd{l2vpn-family evpn} $\to$ \cmd{peer 10.6.140.2 enable} $\vert$ \cmd{peer 10.6.140.2 advertise irb} \\ \tabhline
      \textbf{2. BD + EVPN} & \cmd{bridge-domain 100} $\to$ \cmd{vxlan vni 100} $\to$ \cmd{evpn}\newline
        \cmd{route-distinguisher 3:100} $\vert$ \cmd{vpn-target 100:1}\newline
        \cmd{vpn-target 1000:1 export-extcommunity} (exports IRB into \cmd{vpn1}!) \\ \tabhline
      \textbf{3. NVE + VRF} & \cmd{int Nve1} $\to$ \cmd{source 10.5.140.2} $\vert$ \cmd{mac-address 0000-5e00-0100}\newline
        \cmd{vni 100 head-end peer-list protocol bgp}\newline
        \cmd{ip vpn-instance vpn1} $\to$ \cmd{vxlan vni 10000} $\vert$ \cmd{vpn-target 1000:1 evpn} \\ \tabhline
      \textbf{4. VBDIF + Sub-IF} & \cmd{int Vbdif100} $\to$ \cmd{ip binding vpn-instance vpn1} $\vert$ \cmd{ip address 192.168.10.254 24}\newline
        \cmd{mac-address 0000-5e00-0001} $\vert$ \cmd{arp collect host enable} $\vert$ \cmd{arp distribute-gateway enable}\newline
        \cmd{int Eth-Trunk1.1 mode l2} $\to$ \cmd{encapsulation dot1q vid 1300} $\vert$ \cmd{bridge-domain 100} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Border Leaf Egress \& Inter-VPN Leak CLI (Lab 2 — Leaf3A)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact Border Leaf (Leaf3A) Commands} \\
      \textbf{1. Spine RR} & On Spine1/2: \cmd{l2vpn-family evpn} $\to$ \cmd{undo policy vpn-target}\newline
        \cmd{peer <Leaf> enable} $\vert$ \cmd{advertise irb} $\vert$ \cmd{reflect-client} \\ \tabhline
      \textbf{2. Loopback Trunk} & Required for VRF$\leftrightarrow$Public static leaks without next-hop IP:\newline
        \cmd{int Eth-Trunk10} $\to$ \cmd{trunkport 100GE 1/0/1} $\vert$ \cmd{service type tunnel} \\ \tabhline
      \textbf{3. Inter-VPN Leak} & \cmd{ip route-static vpn-instance vpn1 0.0.0.0 0 public preference 120}\newline
        \cmd{ip route-static 0.0.0.0 0 100.1.1.2} (to ISP\_AR)\newline
        \cmd{ip route-static 192.168.20.0 24 vpn-instance vpn1 preference 120} \\ \tabhline
      \textbf{4. EVPN Type 5} & \cmd{bgp 100} $\to$ \cmd{ipv4-family vpn-instance vpn1}\newline
        \cmd{default-route imported} $\vert$ \cmd{import-route static}\newline
        \cmd{import-route direct} $\vert$ \cmd{advertise l2vpn evpn} \\ \tabhline
      \textbf{5. Verify} & \cmd{display vxlan tunnel} (\cmd{dynamic}) $\vert$ \cmd{display bgp evpn all routing-table mac-route} $\vert$ \cmd{display ip routing-table vpn-instance vpn1} \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{CE Syntax Difference: \normalfont Unlike Campus S5731 (\cmd{evpn vpn-instance} + \cmd{evpn binding}), CloudEngine DCN embeds \cmd{evpn} directly inside \cmd{bridge-domain} and requires \cmd{evpn-overlay enable}!}
\end{minipage}
"""

SEC_SEC_LOSSLESS = r"""% ==============================================================================
% sec_sec_lossless.tex — Pages 11-12 [Micro, Lossls]: Microseg, SFC & Lossless
% ==============================================================================

% ==============================================================================
% PAGE 11 [Micro]: DCN Microsegmentation (EPG) & Service Function Chaining (SFC)
% ==============================================================================
\pageheader[11 Microseg \& SFC]{DCN Security \& VAS: Microsegmentation (EPG) \& Service Function Chaining (SFC)}{Zero-Trust East-West Isolation Within Subnets, EPG Grouping Criteria, Ordered VAS Chaining (FW/IPS/LB) \& PBR vs NSH}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{EPG Microsegmentation Isolation \& SFC Ordered VAS Steering}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMicrosegSfc}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Microsegmentation vs Traditional VLAN / Subnet Isolation}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Traditional VLAN / VNI} & \hdrtext{Microsegmentation (EPG)} \\
      \textbf{Granularity} & Coarse (whole subnet / VLAN / VNI) & \textbf{Fine-grained}: IP, scattered IPs, MAC, \textbf{VM Name}! \\ \tabhline
      \textbf{Same-Subnet Ctrl} & Cannot stop intra-VLAN lateral attacks & \textbf{Blocks East-West} between VMs in the SAME BD/VNI! \\ \tabhline
      \textbf{Policy Model} & Complex per-IP ACLs (breaks on VM move) & Clean \textbf{EPG-to-EPG} (Group 1 $\to$ Group 2 Permit/Deny)! \\ \tabhline
      \textbf{Deployment} & Manual switch/FW ACLs & Standalone CloudEngine SW OR \textbf{iMaster NCE-Fabric} auto-push! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Service Function Chaining (SFC) Architecture \& Modes}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SFC Component} & \hdrtext{Role in CloudFabric VAS Steering} \\
      \textbf{Service Functions (SF)} & L4--L7 Value-Added Service (VAS) appliances: \textbf{Firewall (USG6650E vsys)}, \textbf{IPS}, \textbf{Load Balancer (SLB)}, and DPI attached to \textbf{Service Leaf}! \\ \tabhline
      \textbf{Traffic Steering} & Matches East-West (inter-VPC/EPG) or North-South flows on Leaf/Border and redirects them hop-by-hop through the ordered SF chain without physical rewiring! \\ \tabhline
      \textbf{PBR vs NSH} & \textbf{PBR-Based SFC}: Leaf uses policy-based routing / VRF redirection (works with legacy VAS boxes — zero NSH support needed!). \textbf{NSH (RFC 8300)}: adds metadata service header inside VXLAN-GPE! \\ \tabhline
      \textbf{FW vsys Support} & Lab 3.1 enables \cmd{vsys enable} + \cmd{firewall forward cross-vsys extended} + \cmd{interface Virtual-if api transform} so 1 physical USG serves $N$ tenant VPCs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [Lossls]: Intelligent Lossless Network (AI / HPC / NVMe-oF)
% ==============================================================================
\pageheader[12 Lossless DCN]{Intelligent Lossless Data Center Network: 5-Layer Architecture \& iLossless}{RoCEv2 / RDMA Sensitivity, 5-Layer Technology Stack, PFC \& Deadlock Prevention, AI ECN / NPCC, DLB \& iNoF Storage}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Huawei 5-Layer Intelligent Lossless Network Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzLosslessFiveLayer}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core Lossless Mechanisms: PFC vs ECN vs AI ECN vs NPCC}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Exact Function \& Limitation Addressed} \\
      \textbf{PFC (802.1Qbb)} & Priority-based Flow Control: sends hop-by-hop PAUSE frame for a specific CoS queue when buffer hits XOFF threshold $\to$ \textbf{0 packet loss}! \\ \tabhline
      \textbf{PFC Deadlock / Storm} & Cyclic buffer dependencies cause permanent PFC lockup, or a faulty NIC floods PAUSE frames $\to$ \textbf{PFC Deadlock Prevention} \& \textbf{Storm Control} detect and break loops! \\ \tabhline
      \textbf{ECN \& AI ECN} & Switch marks IP ECN bits (`CE`) during early congestion so receiver sends CNP to slow sender BEFORE PFC triggers! \textbf{AI ECN} auto-tunes ECN thresholds in real time using embedded AI chips! \\ \tabhline
      \textbf{NPCC} & \textbf{Network-based Proactive Congestion Control}: switch sends CNP directly back to sender (cuts RTT feedback latency vs waiting for receiver!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Application Acceleration Layer (INC \& iNoF) \& Traffic Scheduling}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Technology} & \hdrtext{How It Boosts AI, HPC \& All-Flash Storage} \\
      \textbf{RoCEv2} & \textbf{RDMA over Converged Ethernet v2} (UDP 4791): kernel-bypass direct memory access over standard IP/Ethernet (replaces expensive InfiniBand!). \\ \tabhline
      \textbf{iNoF (Storage)} & \textbf{Intelligent Lossless NVMe over Fabrics}: auto-discovers storage nodes, detects link faults in sub-second, and isolates faulty paths for zero-loss all-flash SANs! \\ \tabhline
      \textbf{INC (AI / HPC)} & \textbf{In-Network Computing}: offloads AI collective reduction (AllReduce gradient aggregation) onto switch ASICs to cut training latency! \\ \tabhline
      \textbf{DLB (Scheduling)} & \textbf{Dynamic Load Balancing}: sprays flowlets across Spine ECMP paths by real-time link load (eliminates hash polarization on elephant AI flows!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Closed Lossless Cluster vs General Service Network}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DC Network Zone} & \hdrtext{Recommended Transport Architecture} \\
      \textbf{Service Network} & Standard TCP/IP lossy VXLAN/EVPN fabric (office/web/cloud apps). \\ \tabhline
      \textbf{AI / HPC / Storage} & Dedicated closed 2- or 3-tier Spine-Leaf \textbf{Intelligent Lossless Fabric} (100G/400G RoCEv2)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_CLOUDFABRIC = r"""% ==============================================================================
% sec_cloudfabric.tex — Pages 13-17 [CldFab, Underl, RackLs, CmpInt, DCI]
% ==============================================================================

% ==============================================================================
% PAGE 13 [CldFab]: Huawei CloudFabric Solution & iMaster NCE-Fabric Overview
% ==============================================================================
\pageheader[13 CloudFabric Arch]{Huawei CloudFabric Solution: iMaster NCE-Fabric, Logical VPC \& NETCONF}{Autonomous Driving DCN Architecture, Logical-to-Physical VPC Mapping, NETCONF XML/YANG vs SNMP/CLI \& Solution Scenarios}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Huawei CloudFabric: Logical Tenant VPC $\to$ Physical VXLAN Fabric}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCloudFabricArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{NETCONF vs SNMP vs CLI in Data Center Automation (Exam Table!)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.65cm} M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Capability} & \hdrtext{NETCONF (CloudFabric Std)} & \hdrtext{SNMP} & \hdrtext{CLI} \\
      \textbf{Interface / Enc.} & Machine-to-Machine (\textbf{XML / YANG}) & Machine (MIB) & Man-Machine \\ \tabhline
      \textbf{Efficiency} & \textbf{High} (object batch / filter) & Medium & Low \\ \tabhline
      \textbf{Transactions} & \textbf{Full} (trial-run, atomic rollback!) & \textbf{None} & Partial \\ \tabhline
      \textbf{Transport Sec.} & SSH, TLS, BEEP/TLS, SOAP/HTTPS & SNMPv3 only & SSH \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{CloudFabric Logical-to-Physical Object Mapping}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NCE-Fabric Object} & \hdrtext{Physical CloudEngine / USG Realization} \\
      \textbf{Fabric} & Managed physical Spine-Leaf switch group + global VXLAN/VLAN/IP resource pools. \\ \tabhline
      \textbf{Tenant / VPC} & Isolated logical security domain; maps 1:1 to an \textbf{IP VPN-Instance (VRF)} + \textbf{L3 VNI} across Leafs! \\ \tabhline
      \textbf{Logical Switch} & Maps to a \textbf{Bridge Domain (BD)} + \textbf{L2 VNI} + L2 sub-interfaces on Server Leafs! \\ \tabhline
      \textbf{Logical Router} & Maps to Distributed \textbf{VBDIF} gateways + EVPN IRB/Type 5 routes! \\ \tabhline
      \textbf{Logical FW / VAS} & Maps to a dedicated \textbf{USG6650E Virtual System (vsys)} + SFC redirection policies on Border/Service Leaf! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Three CloudFabric Core Deployment Scenarios (Lab 3)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Scenario} & \hdrtext{Orchestration Source} \\
      \textbf{1. Rack Leasing (3.3)} & Pure network virtualization via NCE-Fabric GUI (bare-metal / colocation / manual VM ports). \\ \tabhline
      \textbf{2. Compute Interwk (3.4)} & Integrates NCE-Fabric with \textbf{FusionCompute VRM} or \textbf{OpenStack} for zero-touch VM-to-network sync! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

\pageheader[14 Underlay Labs]{CloudFabric Underlay: Manual Prep (Lab 3.1) vs Automatic Easy Mode (Lab 3.2)}{Phase 3 Pending}
\notebox[hybridbg]{ceeBlue}{Phase 3 Placeholder — Page 14: \normalfont Content and \cmd{hw\_tikz} vector diagrams will be populated in Phase 3.}

\clearpage

\pageheader[15 Rack Leasing]{CloudFabric Rack Leasing Solution: Multi-Tenant VPC \& FW vsys (Lab 3.3)}{Phase 3 Pending}
\notebox[hybridbg]{ceeBlue}{Phase 3 Placeholder — Page 15: \normalfont Content and \cmd{hw\_tikz} vector diagrams will be populated in Phase 3.}

\clearpage

\pageheader[16 Compute Interwk]{CloudFabric Computing Interworking: FusionCompute VRM \& OpenStack (Lab 3.4)}{Phase 3 Pending}
\notebox[hybridbg]{ceeBlue}{Phase 3 Placeholder — Page 16: \normalfont Content and \cmd{hw\_tikz} vector diagrams will be populated in Phase 3.}

\clearpage

\pageheader[17 Multi-DC DCI]{Multi-DC Interconnection (DCI): Active-Active DC \& EVPN DCI Architecture}{Phase 3 Pending}
\notebox[hybridbg]{ceeBlue}{Phase 3 Placeholder — Page 17: \normalfont Content and \cmd{hw\_tikz} vector diagrams will be populated in Phase 3.}
"""

FILES = {
    "macros_vxlan_sec.tex": MACROS_VXLAN_SEC,
    "sec_vxlan_dcn.tex": SEC_VXLAN_DCN,
    "sec_sec_lossless.tex": SEC_SEC_LOSSLESS,
    "sec_cloudfabric.tex": SEC_CLOUDFABRIC,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 08-13)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
