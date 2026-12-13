#!/usr/bin/env python3
r"""
gen_dcn_phase3.py — Phase 2 Hotfix + Phase 3 Final Production Sheets (Pages 14-20)
1. Escapes '&' in sec_vxlan_dcn.tex:66 and replaces backticks in sec_sec_lossless.tex.
2. Populates final 7 sheets (Pages 14-20):
   - macros_fab_ops.tex  : 7 cached hw_tikz diagrams (Underlay, RackLease, Compute, DCI, Insight, Tshoot, Design)
   - sec_cloudfabric.tex : Replaces P14-P17 stubs with Lab 3.1-3.4 & Multi-DC DCI
   - sec_dcn_ops.tex     : P18 [FabIns] Lab 4, P19 [DCOps], P20 [DCPlan]

Usage:
    cd ~/Projects/huawei/binders/hcip-dcn
    python3 gen_dcn_phase3.py
    make verify && make png-audit
"""

from pathlib import Path
import re

ROOT = Path.cwd()

MACROS_FAB_OPS = r"""% ==============================================================================
% macros_fab_ops.tex — Shared hw_tikz Diagrams for Pages 14-20 (Lab 3-4 & Ops)
% ==============================================================================

% ---- P14: Manual Underlay (Lab 3.1) vs Automatic Easy Mode ZTP (Lab 3.2) -----
\newcommand{\tikzDcnUnderlay}{%
  \cachetikz{dcn-underlay-modes}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Lab 3.1 Manual Underlay Preparation
      \hwPane{0.00, 0.00}{6.70, 3.05}{wireOrange}{Lab 3.1: Manual Underlay Pre-Config (Greenfield / Brownfield)}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=0.52cm] (m1) at (1.72, 2.24) {\textbf{1. Base + Mgmt}\hwSub{MEth0/0/0 + LLDP + VLAN 3800--3999}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=0.52cm] (m2) at (4.98, 2.24) {\textbf{2. M-LAG + FW vsys}\hwSub{DFS/V-STP + \cmd{vsys} + Best-Effort}};
      \node[hw step, hw violet, minimum width=2.85cm, minimum height=0.52cm] (m3) at (1.72, 1.24) {\textbf{3. OSPF + EVPN}\hwSub{P2P + \cmd{hold-max-cost 300s} + RR}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=0.52cm] (m4) at (4.98, 1.24) {\textbf{4. SNMP + NETCONF}\hwSub{NCE-Fabric Onboards Spine/Leaf/FW}};

      \draw[hw arr, ceeBlue] (m1.east) -- (m2.west);
      \draw[hw arr, ceeGreen!80!black] (m2.south) -- (4.98, 1.74) -- (1.72, 1.74) -- (m3.north);
      \draw[hw arr, ceeViolet] (m3.east) -- (m4.west);

      \hwNoteStrip[hw orange]{3.35, 0.36}{6.20cm}{\textbf{Hold-Max-Cost 300s:} 240\,s M-LAG Up delay + 60\,s entry sync!}

      % Right Pane: Lab 3.2 Automatic Underlay (Easy Mode ZTP)
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Lab 3.2: Automatic Underlay Deployment (Easy Mode ZTP)}

      \node[hw step, hw aqua, minimum width=1.95cm, minimum height=1.18cm] (a1) at (8.18, 1.72) {\textbf{1. DHCP ZTP}\hwSub{Factory SW}\hwSub{Pulls Image}\hwSub{+ NCE IP}};
      \node[hw step, hw blue, minimum width=2.05cm, minimum height=1.18cm] (a2) at (10.42, 1.72) {\textbf{2. LLDP Disc.}\hwSub{Auto Spine/Leaf}\hwSub{Auto M-LAG}\hwSub{Auto P2P IPs}};
      \node[hw step, hw green, minimum width=1.95cm, minimum height=1.18cm] (a3) at (12.66, 1.72) {\textbf{3. Auto Fabric}\hwSub{Push OSPF/BGP}\hwSub{Push VXLAN}\hwSub{Ready in Mins!}};

      \draw[hw arr, fiberAqua!85!black] (a1.east) -- (a2.west);
      \draw[hw arr, ceeBlue] (a2.east) -- (a3.west);

      \hwNoteStrip[hw green]{10.40, 0.36}{6.28cm}{Eliminates manual P2P /30 IP, Loop0/1, OSPF \& M-LAG CLI errors!}
    \end{tikzpicture}%
  }%
}

% ---- P15: CloudFabric Rack Leasing Solution (Lab 3.3) ------------------------
\newcommand{\tikzRackLeasing}{%
  \cachetikz{dcn-rack-leasing}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Lab 3.3: CloudFabric Rack Leasing Solution (Tenant VPC + Border FW vsys + External Egress)}

      \node[hw box, hw blue, minimum width=2.55cm, minimum height=1.24cm] (t1) at (1.60, 1.72)
        {\textbf{Tenant A (VPC 1)}\hwSub{Logical SW: BD 100}\hwSub{Logical Rtr: VRF 1}\hwSub{VM1 / VM2 (Leaf1)}};
      \node[hw box, hw green, minimum width=2.55cm, minimum height=1.24cm] (t2) at (4.72, 1.72)
        {\textbf{Tenant B (VPC 2)}\hwSub{Logical SW: BD 200}\hwSub{Logical Rtr: VRF 2}\hwSub{VM3 / VM4 (Leaf2)}};
      \node[hw dev, hw orange, minimum width=2.65cm, minimum height=1.24cm] (bl) at (8.10, 1.72)
        {Border/Service Leaf\hwSub{Leaf3A/B (M-LAG)}\hwSub{VXLAN $\leftrightarrow$ FW vsys}\hwSub{SFC Policy Redirect}};
      \node[hw dev, hw red, minimum width=2.55cm, minimum height=1.24cm] (fw) at (11.85, 1.72)
        {USG6650E (FW Pool)\hwSub{vsys-A (Tenant A)}\hwSub{vsys-B (Tenant B)}\hwSub{NAT + Policy $\to$ AR}};

      \draw[hw biarr, ceeBlue] (t1.east) -- (t2.west);
      \draw[hw biarr, ceeGreen!80!black] (t2.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {VXLAN} (bl.west);
      \draw[hw biarr, withdrawnred] (bl.east) -- node[hw lbl, above=1pt, text=withdrawnred] {M-LAG 2/3} (fw.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{Rack Leasing Model:} Physical/bare-metal servers bind to Logical Ports on NCE-Fabric; each tenant gets isolated VPC + dedicated virtual FW!}
    \end{tikzpicture}%
  }%
}

% ---- P16: Computing Interworking (FusionCompute VRM / OpenStack — Lab 3.4) ---
\newcommand{\tikzComputeInterwk}{%
  \cachetikz{dcn-compute-interwk}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Lab 3.4: CloudFabric Computing Interworking (FusionCompute VRM / OpenStack $\leftrightarrow$ iMaster NCE-Fabric)}

      % Top: Compute Platform <-> NCE-Fabric
      \node[hw box, hw violet, minimum width=4.45cm, minimum height=0.62cm] (fc) at (2.85, 2.26)
        {\textbf{FusionCompute VRM / OpenStack}\hwSub{Creates VM + Port Group (DVS) $\to$ Notifies NCE}};
      \node[hw box, hw blue, minimum width=4.65cm, minimum height=0.62cm] (nc) at (10.75, 2.26)
        {\textbf{iMaster NCE-Fabric (SDN Controller)}\hwSub{Auto-Creates BD/VNI + Pushes Sub-IF to Leaf!}};

      % Bottom: Physical Server + Leaf Fabric
      \node[hw dev, hw green, minimum width=3.85cm, minimum height=0.62cm] (srv) at (2.85, 1.08)
        {Compute Host (CNA / KVM)\hwSub{VM1 $\to$ DVS / OVS $\to$ Physical NICs}};
      \node[hw dev, hw orange, minimum width=4.25cm, minimum height=0.62cm] (lf) at (10.75, 1.08)
        {Server Leaf (CE6857 M-LAG)\hwSub{Auto-Configures VLAN/BD Binding on Port}};

      \draw[hw biarr, ceeViolet, line width=0.90pt] (fc.east) -- node[hw lbl, above=1pt, text=ceeViolet] {1. REST / ML2 API Sync} (nc.west);
      \draw[hw dasharr, ceeBlue] (fc.south) -- node[hw lbl, left=2pt, text=ceeBlue] {VM Lifecycle} (srv.north);
      \draw[hw dasharr, wireOrange] (nc.south) -- node[hw lbl, right=2pt, text=wireOrange] {2. NETCONF Auto-Push} (lf.north);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (srv.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {LLDP Host Discovery + LACP M-LAG} (lf.west);

      \hwNoteStrip[hw blue]{6.90, 0.28}{13.20cm}{\textbf{Zero-Touch VM Move:} When VRM live-migrates a VM from Host 1 to Host 2, NCE-Fabric auto-provisions the target Leaf port \& cleans up the old one!}
    \end{tikzpicture}%
  }%
}

% ---- P17: Multi-DC Interconnection (DCI) — EVPN VXLAN-to-VXLAN / SRv6 --------
\newcommand{\tikzMultiDcDci}{%
  \cachetikz{dcn-multi-dc-dci}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{Multi-DC Interconnection (DCI): Multi-Site EVPN L2/L3 Stretch Across Active-Active Data Centers}

      \hwZone{ceeBlue}{0.20, 0.68}{4.65, 2.66}{Data Center A (Primary)}
      \node[hw dev, hw green, minimum width=1.65cm, minimum height=0.58cm] (la) at (1.28, 1.66) {Leaf-A\hwSub{VXLAN Fabric}};
      \node[hw dev, hw blue, minimum width=1.65cm, minimum height=0.58cm] (ba) at (3.58, 1.66) {Border-A\hwSub{DCI Edge GW}};
      \draw[hw biarr, ceeGreen!80!black] (la.east) -- (ba.west);

      \node[hw box, hw violet, minimum width=3.15cm, minimum height=0.92cm] (dci) at (6.90, 1.66)
        {\textbf{DCI WAN Backbone}\hwSub{EBGP EVPN (Option B/C)}\hwSub{VXLAN / MPLS / SRv6}\hwSub{GSLB + Active-Active}};

      \hwZone{ceeGreen}{9.15, 0.68}{13.60, 2.66}{Data Center B (Active DR)}
      \node[hw dev, hw blue, minimum width=1.65cm, minimum height=0.58cm] (bb) at (10.22, 1.66) {Border-B\hwSub{DCI Edge GW}};
      \node[hw dev, hw green, minimum width=1.65cm, minimum height=0.58cm] (lb) at (12.52, 1.66) {Leaf-B\hwSub{VXLAN Fabric}};
      \draw[hw biarr, ceeGreen!80!black] (bb.east) -- (lb.west);

      \draw[hw biarr, ceeViolet, line width=0.95pt] (ba.east) -- (dci.west);
      \draw[hw biarr, ceeViolet, line width=0.95pt] (dci.east) -- (bb.west);

      \hwNoteStrip[hw aqua]{6.90, 0.28}{13.20cm}{\textbf{DCI Best Practice:} Terminate intra-DC VXLAN on \textbf{Border Leafs (DCI GWs)} to isolate BUM domains \& translate VNI/MPLS/SRv6 across WAN!}
    \end{tikzpicture}%
  }%
}

% ---- P18: FabricInsight Intelligent O&M Pipeline (Lab 4) ---------------------
\newcommand{\tikzFabricInsight}{%
  \cachetikz{dcn-fabric-insight}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{Lab 4: iMaster NCE-FabricInsight Intelligent O\&M (Sub-Second Telemetry $\to$ 1-3-5 AI Fault Locating)}

      \node[hw box, hw blue, minimum width=2.85cm, minimum height=1.22cm] (c1) at (1.72, 1.72)
        {\textbf{1. Real-Time Collect}\hwSub{gRPC Telemetry ($<$1s)}\hwSub{NetStream / sFlow}\hwSub{ERSPAN / Syslog}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.22cm] (c2) at (5.16, 1.72)
        {\textbf{2. AI Analytics}\hwSub{75+ Fault Signatures}\hwSub{Dynamic KPI Baseline}\hwSub{Microburst / Drop AI}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.22cm] (c3) at (8.62, 1.72)
        {\textbf{3. Visual Visibility}\hwSub{Overlay-Underlay Map}\hwSub{Flow Path Trace}\hwSub{App/VM Health Score}};
      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.22cm] (c4) at (12.04, 1.72)
        {\textbf{4. Closed-Loop Fix}\hwSub{1m Detect / 3m Locate}\hwSub{5m Auto-Remediate}\hwSub{Push via NCE-Fabric}};

      \draw[hw arr, ceeBlue] (c1.east) -- (c2.west);
      \draw[hw arr, ceeViolet] (c2.east) -- (c3.west);
      \draw[hw arr, ceeGreen!80!black] (c3.east) -- (c4.west);

      \hwNoteStrip[hw yellow]{6.90, 0.34}{13.20cm}{\textbf{Overlay-Underlay Correlation:} Instantly maps a slow VM flow in Overlay VPC to the exact congested Spine-Leaf optical port in Underlay!}
    \end{tikzpicture}%
  }%
}

% ---- P19: Digital Twin Pre-Verification & DCN Layered Fault Tree -------------
\newcommand{\tikzDcnTshoot}{%
  \cachetikz{dcn-tshoot-twin}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{CloudFabric Digital Twin Verification \& 4-Layer DCN Fault Demarcation Stack}

      \node[hw step, hw blue, minimum width=2.95cm, minimum height=1.18cm] (f1) at (1.78, 1.74)
        {\textbf{L1: M-LAG \& Access}\hwSub{DFS Master/Backup}\hwSub{Consistency Code 1--6}\hwSub{Monitor-Link 60s}};
      \node[hw step, hw green, minimum width=2.95cm, minimum height=1.18cm] (f2) at (5.20, 1.74)
        {\textbf{L2: Underlay OSPF}\hwSub{Loop0 (VTEP) ECMP}\hwSub{Loop1 (RID) Reach}\hwSub{P2P + Hold-Max-Cost}};
      \node[hw step, hw violet, minimum width=2.95cm, minimum height=1.18cm] (f3) at (8.62, 1.74)
        {\textbf{L3: VXLAN \& EVPN}\hwSub{\cmd{evpn-overlay enable}}\hwSub{Unique RD + Match RT}\hwSub{Nve1 MAC / VBDIF}};
      \node[hw step, hw red, minimum width=2.95cm, minimum height=1.18cm] (f4) at (12.04, 1.74)
        {\textbf{L4: Border \& FW}\hwSub{\cmd{service type tunnel}}\hwSub{FW \cmd{vsys} + Zone}\hwSub{NCE NETCONF Sync}};

      \draw[hw arr, ceeBlue] (f1.east) -- (f2.west);
      \draw[hw arr, ceeGreen!80!black] (f2.east) -- (f3.west);
      \draw[hw arr, ceeViolet] (f3.east) -- (f4.west);

      \hwNoteStrip[hw muted]{6.90, 0.36}{13.20cm}{\textbf{Digital Twin (Pre-Change Verify):} Simulates forwarding tables \& security policies BEFORE pushing config to live switches — zero human-error outages!}
    \end{tikzpicture}%
  }%
}

% ---- P20: DCN Spine-Leaf Sizing & Planning Decision Blueprint ----------------
\newcommand{\tikzDcnDesign}{%
  \cachetikz{dcn-design-plan}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Enterprise Data Center Network Day-0 Planning \& Sizing Blueprint}

      \node[hw box, hw dark, minimum width=2.45cm, minimum height=0.88cm] (d1) at (1.52, 1.74)
        {\textbf{DC Requirements}\hwSub{Server Density / PoD}\hwSub{AI / Cloud / Tenants}};
      \node[hw box, hw blue, minimum width=3.15cm, minimum height=0.72cm] (d2) at (5.30, 2.26)
        {\textbf{General Cloud Fabric}\hwSub{2-Tier Spine-Leaf + M-LAG}\hwSub{3:1 Oversubscription (10/25G)}};
      \node[hw box, hw red, minimum width=3.15cm, minimum height=0.72cm] (d3) at (5.30, 1.22)
        {\textbf{AI / HPC / NVMe-oF PoD}\hwSub{1:1 Non-Blocking Clos}\hwSub{100G/400G + iLossless}};
      \node[hw box, hw green, minimum width=4.35cm, minimum height=1.75cm, align=left] (d4) at (11.20, 1.74)
        {\textbf{Mandatory CloudFabric Standards:}\\
         $\bullet$ \textbf{Underlay:} OSPF P2P / EBGP + Jumbo MTU\\
         $\bullet$ \textbf{Overlay:} BGP EVPN Dist GW + Anycast VTEP\\
         $\bullet$ \textbf{VAS:} Service Leaf + USG \cmd{vsys} + SLB/GSLB\\
         $\bullet$ \textbf{O\&M:} 3-Node NCE-Fabric + FabricInsight};

      \draw[hw arr, ceeBlue] (d1.east) -- (3.20, 1.74) |- (d2.west);
      \draw[hw arr, withdrawnred] (d1.east) -- (3.20, 1.74) |- (d3.west);
      \draw[hw arr, ceeGreen!80!black] (d2.east) -- (d4.west |- d2.east);
      \draw[hw arr, ceeGreen!80!black] (d3.east) -- (d4.west |- d3.east);

      \hwNoteStrip[hw blue]{6.90, 0.28}{13.20cm}{\textbf{Golden DCN Rule:} Always separate \textbf{Out-of-Band Management (BMC / MEth0/0/0)} from the in-band VXLAN service fabric!}
    \end{tikzpicture}%
  }%
}
"""

PAGES_14_TO_17 = r"""% ==============================================================================
% PAGE 14 [Underl]: CloudFabric Underlay — Manual (Lab 3.1) vs Auto Easy (3.2)
% ==============================================================================
\pageheader[14 Underlay Labs]{CloudFabric Underlay: Manual Prep (Lab 3.1) vs Auto Easy Mode (Lab 3.2)}{Manual Underlay Pre-Configuration (OSPF Hold-Max-Cost, FW vsys, Best-Effort Route, SNMP/NETCONF) vs Easy Mode ZTP Automation}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Lab 3.1 Manual Underlay Pre-Config vs Lab 3.2 Auto Easy Mode ZTP}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzDcnUnderlay}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Mandatory Lab 3.1 Underlay Tricks (CloudEngine + USG6650E)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Lab 3.1 Mechanism} & \hdrtext{Exact Purpose \& Command} \\
      \textbf{OSPF Hold-Max-Cost} & \cmd{[25GE1/1/1] ospf network-type p2p} + \cmd{ospf peer hold-max-cost timer 300000} (300\,s = 240\,s M-LAG Up delay + 60\,s table sync $\to$ prevents recovery blackholes!). \\ \tabhline
      \textbf{Fast OSPF LSA} & \cmd{[ospf-1] lsa-arrival-interval intelligent-timer 50 50 50} accelerates Spine-Leaf underlay convergence! \\ \tabhline
      \textbf{Border Best-Effort} & Dedicated \cmd{Vlanif1000} (\cmd{20.1.1.1/30} $\leftrightarrow$ \cmd{.2/30}) between Leaf3A \& Leaf3B with floating \cmd{ip route-static 0.0.0.0 0 20.1.1.2 preference 150} for M-LAG uplink failover! \\ \tabhline
      \textbf{USG6650E vsys Prep} & \cmd{vsys enable} $\vert$ \cmd{firewall forward cross-vsys extended} $\vert$ \cmd{interface Virtual-if api transform} (required for multi-tenant VPC FW!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Manual Underlay (Lab 3.1) vs Easy Mode Auto ZTP (Lab 3.2)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Manual (Lab 3.1)} & \hdrtext{Easy Mode ZTP (Lab 3.2)} \\
      \textbf{Best Scenario} & Brownfield / custom legacy DCs & \textbf{Greenfield CloudFabric DCs!} \\ \tabhline
      \textbf{Underlay IPs} & Manual \cmd{/30} + Loop0/1 CLI & \textbf{Auto-allocated} from NCE IP pools! \\ \tabhline
      \textbf{M-LAG \& OSPF} & Manual DFS, Peer-Link, OSPF & \textbf{Auto-discovered via LLDP} \& pushed! \\ \tabhline
      \textbf{Deployment Time} & Hours / error-prone & \textbf{Minutes} with zero manual CLI! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Out-of-Band Management (BMC) \& NCE Onboarding}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Requirement} & \hdrtext{Lab 3.1 Verification Checklist} \\
      \textbf{MEth0/0/0 + LLDP} & All 8 switches + 2 FWs connect to OOB BMC switch (\cmd{172.18.110.x/24}) with \cmd{lldp enable} for topology discovery! \\ \tabhline
      \textbf{SNMP + NETCONF} & Enable SNMPv3 (monitoring/discovery) + NETCONF callhome (config push) on every managed switch \& firewall! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [RackLs]: CloudFabric Rack Leasing Solution (Lab 3.3)
% ==============================================================================
\pageheader[15 Rack Leasing]{CloudFabric Rack Leasing Solution: Multi-Tenant VPC \& FW vsys (Lab 3.3)}{Bare-Metal / Colocation Rack Leasing Workflow, Tenant VPC Isolation, Logical Port Binding, Virtual Firewall Orchestration \& Verification}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Lab 3.3 Rack Leasing Solution: Multi-Tenant VPC + Border FW vsys}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzRackLeasing}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{CloudFabric Rack Leasing End-to-End Orchestration (Lab 3.3)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.70cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{NCE-Fabric Stage} & \hdrtext{Automated Configuration Delivered} \\
      \textbf{1} & \textbf{Create Tenant / VPC} & Defines Tenant A \& Tenant B; allocates isolated L3 VNI, VRF, and RD/RT pools automatically! \\ \tabhline
      \textbf{2} & \textbf{Logical Network} & Creates \textbf{Logical Switch} (BD + L2 VNI), \textbf{Logical Router} (Anycast \cmd{Vbdif}), and \textbf{Logical Ports} bound to Server Leaf M-LAG ports! \\ \tabhline
      \textbf{3} & \textbf{External Network} & Creates external gateway on Border Leaf3 connected to \cmd{ISP\_AR} (\cmd{Vlanif1499}) for North-South traffic! \\ \tabhline
      \textbf{4} & \textbf{VAS / FW Orchest.} & Attaches \textbf{USG6650E} Service Resource Pool; NCE auto-creates per-tenant \cmd{vsys} + security zones + NAT + SFC steering! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Rack Leasing vs Computing Interworking (When to Use Each)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Aspect} & \hdrtext{Rack Leasing (3.3)} & \hdrtext{Compute Interwk (3.4)} \\
      \textbf{Server Type} & Bare-metal / Colocation / Static VMs & Dynamic Virtualized / Cloud VMs \\ \tabhline
      \textbf{Cloud Platform} & \textbf{None required} (NCE-Fabric only!) & \textbf{FusionCompute / OpenStack / K8s} \\ \tabhline
      \textbf{Port Binding} & Admin binds physical Leaf ports manually in NCE & \textbf{Automatic} via VRM / Neutron API! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Lab 3.3 Verification Checkpoints}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Check} & \hdrtext{Expected Result} \\
      \textbf{Intra-VPC} & VM1 \& VM2 communicate at L2/L3 across Leaf1/Leaf2 via VXLAN Distributed GW. \\ \tabhline
      \textbf{Inter-VPC / Ext} & Tenant A $\leftrightarrow$ Tenant B blocked by default; allowed ONLY through USG6650E \cmd{vsys} security policy! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [CmpInt]: CloudFabric Computing Interworking (Lab 3.4)
% ==============================================================================
\pageheader[16 Compute Interwk]{CloudFabric Computing Interworking: FusionCompute VRM \& OpenStack (Lab 3.4)}{Cloud-Network Synergy, VMM / OpenStack Integration, LLDP Host Discovery, Auto-Provisioning on VM Creation/Migration \& Verification}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Lab 3.4 Computing Interworking: VRM / OpenStack $\leftrightarrow$ NCE-Fabric}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzComputeInterwk}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Automated Cloud-Network Linkage Workflow (Lab 3.4 — FusionCompute)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.70cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Interworking Step} & \hdrtext{Exact Cloud-Network Automation Event} \\
      \textbf{1} & \textbf{VMM Integration} & Add \textbf{FusionCompute 8.3 VRM} IP/credentials into NCE-Fabric $\to$ NCE syncs Clusters, CNA Hosts, and DVS Port Groups! \\ \tabhline
      \textbf{2} & \textbf{Host Discovery} & Server Leafs detect CNA physical NICs via \textbf{LLDP} and report exact Host-to-Leaf port topology to NCE-Fabric! \\ \tabhline
      \textbf{3} & \textbf{VM Online Trigger} & Admin creates VM in VRM $\to$ VRM notifies NCE $\to$ NCE auto-pushes VLAN + BD + VNI sub-interface config to the connected Leaf M-LAG! \\ \tabhline
      \textbf{4} & \textbf{Live Migration} & When VM moves from CNA-1 (Leaf1) to CNA-2 (Leaf2), NCE pre-provisions Leaf2 and withdraws stale config from Leaf1 (zero outage)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{OpenStack Neutron Integration Architecture (ML2 Plugin)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Integration Layer} & \hdrtext{Role in OpenStack + CloudFabric} \\
      \textbf{Neutron Server} & Receives tenant API calls (Create Network / Subnet / Router / Security Group) from CMP or Horizon UI. \\ \tabhline
      \textbf{Huawei ML2 Driver} & Translates Neutron REST calls into northbound RESTful APIs sent to \textbf{iMaster NCE-Fabric}! \\ \tabhline
      \textbf{Hardware vs Software} & \textbf{Hardware Overlay}: NCE configures VXLAN on physical CE Leafs (highest line-rate perf!). \textbf{Hybrid/Software}: OVS on host handles VXLAN! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Mandatory Pre-Checks for Computing Interworking}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Pre-Check} & \hdrtext{Why It Fails Without It} \\
      \textbf{LLDP on Both Ends} & Must enable LLDP on BOTH CloudEngine Leafs AND FusionCompute DVS/NICs so NCE maps server ports automatically! \\ \tabhline
      \textbf{VLAN Pool Sync} & DVS Port Group VLAN range on VRM MUST match the dynamic VLAN pool configured in NCE-Fabric! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 17 [DCI]: Multi-DC Interconnection (DCI) & Active-Active DC
% ==============================================================================
\pageheader[17 Multi-DC DCI]{Multi-DC Interconnection (DCI): Active-Active DC \& EVPN DCI Architecture}{Multi-DC Business Drivers, L2 vs L3 DCI Models, Border Leaf DCI Gateways, EBGP EVPN Option B/C \& Traffic Tromboning Prevention}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{Multi-DC EVPN DCI Architecture Across Active-Active Data Centers}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMultiDcDci}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Multi-DC DCI Interconnection Models Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DCI Model} & \hdrtext{Scope / Control} & \hdrtext{Pros, Cons \& Best Fit} \\
      \textbf{End-to-End VXLAN} & Single VXLAN domain across DCs & Simple, but stretches BUM/fault domains across WAN (small metro DCs only!). \\ \tabhline
      \textbf{Multi-Site EVPN (Border GW)} & \textbf{Segmented VXLAN} (Option B/C) & \textbf{Recommended!} Border Leafs terminate intra-DC VXLAN, re-originate EVPN routes across DCI WAN (VXLAN/MPLS/SRv6), isolating fault domains! \\ \tabhline
      \textbf{L3-Only DCI} & EVPN Type 5 / L3VPN only & Cleanest isolation (zero L2 stretch); used when cross-DC live VM migration is NOT needed! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Active-Active DC Challenges \& CloudFabric Solutions}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Multi-DC Challenge} & \hdrtext{Huawei CloudFabric Engineering Fix} \\
      \textbf{North-South Tromboning} & When VM1 migrates from DC-A to DC-B, external traffic still enters DC-A $\to$ advertise \textbf{EVPN /32 Host Routes} out local Border Leaf + \textbf{GSLB} so ingress hits DC-B directly! \\ \tabhline
      \textbf{East-West Optimal GW} & Distributed Anycast \cmd{Vbdif} gateways in BOTH DC-A and DC-B ensure VMs always route locally without crossing the DCI link! \\ \tabhline
      \textbf{BUM Storm Isolation} & Enable \textbf{ARP Broadcast Suppression} + Border Leaf BUM rate-limiting so unknown unicast/ARP floods never saturate DCI WAN bandwidth! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_DCN_OPS = r"""% ==============================================================================
% sec_dcn_ops.tex — Pages 18-20 [FabIns, DCOps, DCPlan]: Insight, O&M & Design
% ==============================================================================

% ==============================================================================
% PAGE 18 [FabIns]: iMaster NCE-FabricInsight Intelligent O&M (Lab 4)
% ==============================================================================
\pageheader[18 FabricInsight]{iMaster NCE-FabricInsight Intelligent O\&M: Telemetry \& AI Analytics (Lab 4)}{Sub-Second gRPC Telemetry vs SNMP, NetStream/ERSPAN, Overlay-Underlay Correlation, 75+ AI Fault Signatures \& 1-3-5 O\&M}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{Lab 4: iMaster NCE-FabricInsight Telemetry \& 1-3-5 AI O\&M Pipeline}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzFabricInsight}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{FabricInsight Data Collection Technologies (Lab 4 Architecture)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Telemetry Source} & \hdrtext{Granularity} & \hdrtext{What FabricInsight Analyzes} \\
      \textbf{gRPC Telemetry} & \textbf{Sub-second ($<1$\,s)} & Push-based interface KPIs, queue buffer depth, microbursts, CPU/mem, optical power! \\ \tabhline
      \textbf{NetStream / sFlow} & Per-flow & East-West / North-South flow latency, TCP handshake/retransmit anomalies, top talkers! \\ \tabhline
      \textbf{ERSPAN / Mirror} & Packet-level & Targeted remote packet capture across VXLAN fabric without onsite tapping! \\ \tabhline
      \textbf{SNMP / Syslog} & Event-driven & Device alarms, BGP/OSPF/M-LAG state flaps, hardware fan/PSU faults! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{5 Core Intelligent O\&M Capabilities of FabricInsight}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Capability} & \hdrtext{Operational Value in Cloud DCs} \\
      \textbf{1. 1-3-5 Fault O\&M} & \textbf{1 min} fault detection $\to$ \textbf{3 min} AI root-cause locating (75+ built-in fault scenarios!) $\to$ \textbf{5 min} remediation via NCE-Fabric! \\ \tabhline
      \textbf{2. Overlay-Underlay Map} & Correlates tenant VM/VPC flows directly onto physical Spine-Leaf ECMP links and optical modules! \\ \tabhline
      \textbf{3. Microburst Detect} & Sub-second buffer telemetry catches millisecond incast microbursts invisible to 5-minute SNMP polling! \\ \tabhline
      \textbf{4. Dynamic Baseline} & AI learns normal hourly traffic/latency curves; alerts ONLY on genuine anomalies (eliminates alarm fatigue!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 19 [DCOps]: DCN O&M, Digital Twin Verification & Fault Trees
% ==============================================================================
\pageheader[19 DCN O\&M / Tshoot]{DCN O\&M, Digital Twin Pre-Verification \& Protocol Fault Trees}{Pre-Change Digital Twin Simulation, 4-Layer DCN Fault Demarcation (M-LAG, Underlay, VXLAN/EVPN, Border/FW) \& CE Verification CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{CloudFabric Digital Twin \& 4-Layer DCN Fault Demarcation Stack}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzDcnTshoot}
    \vspace{-4pt}
  \end{center}

  \sectitle[withdrawnred]{High-Yield CloudEngine DCN Fault Trees (Labs 1--3)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Fault Symptom} & \hdrtext{Top Root Causes \& Exact Fix} \\
      \textbf{M-LAG Down / Loop} & Consistency-check error (codes 1--6), missing \cmd{stp v-stp enable}, Peer-Link down (Backup Error-Down via DAD), or missing \cmd{monitor-link}! \\ \tabhline
      \textbf{VXLAN Tunnel Down} & Missing \cmd{evpn-overlay enable}, \cmd{LoopBack0} not advertised in OSPF, missing \cmd{undo policy vpn-target} on Spine RRs, or mismatched VNI! \\ \tabhline
      \textbf{Inter-Subnet Fail} & Missing \cmd{advertise irb}, missing \cmd{arp collect host enable} / \cmd{arp distribute-gateway enable}, or EVPN export RT $\ne$ VRF import RT! \\ \tabhline
      \textbf{Border Egress Fail} & Missing \cmd{Eth-Trunk10 service type tunnel}, missing \cmd{default-route imported} in VRF BGP, or USG6650E \cmd{vsys} missing \cmd{Virtual-if api transform}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeBlue]{Essential CloudEngine DCN Verification Commands}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{3.85cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CloudEngine Command} & \hdrtext{What It Confirms} \\
      \cmd{display dfs-group 1 m-lag} & DFS Master/Backup state \& heartbeat OK \\ \tabhline
      \cmd{display dfs-group node 1 m-lag brief} & \cmd{active(*)-active} \& Consistency \cmd{success} \\ \tabhline
      \cmd{display vxlan tunnel / vni} & Dynamic VXLAN tunnels \cmd{up} \& VNI$\leftrightarrow$BD state \\ \tabhline
      \cmd{display bgp evpn all routing-table mac-route} & Type 2 MAC/IP IRB routes \& unique RDs \\ \tabhline
      \cmd{display ip routing-table vpn-instance vpn1} & Remote /32 host routes + \cmd{0/0} via Border VTEP \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Digital Twin Pre-Change Verification (CloudFabric)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Verification Stage} & \hdrtext{Zero-Error Change Guarantee} \\
      \textbf{1. Pre-Verify} & Builds mathematical forwarding graph of proposed VPC/FW change BEFORE touching switches (catches loops/blackholes!). \\ \tabhline
      \textbf{2. Post-Verify} & Confirms live FIB/EVPN state matches intent; 1-click NETCONF atomic rollback if any check fails! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 20 [DCPlan]: Data Center Network Planning, Sizing & Top H12-881 Traps
% ==============================================================================
\pageheader[20 DCN Design/Exam]{Data Center Network Planning, Sizing \& Top H12-881 Exam Traps}{Day-0 Spine-Leaf Oversubscription \& Sizing Blueprint, Mandatory Design Standards \& Top 8 High-Frequency H12-881 Exam Traps}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Enterprise Data Center Network Day-0 Planning \& Sizing Blueprint}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzDcnDesign}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{DCN Spine-Leaf Planning & Oversubscription Guidelines}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Planning Dimension} & \hdrtext{Recommended Spec} & \hdrtext{Engineering Rationale} \\
      \textbf{Oversubscription} & \textbf{3:1} (General) / \textbf{1:1} (AI) & General cloud apps tolerate 3:1; AI/HPC/Storage require 1:1 non-blocking Clos! \\ \tabhline
      \textbf{Spine Expansion} & 2, 4, or 8 Spines & Max Spines $\le$ Leaf uplink ports; Spine failure cuts fabric BW by only $1/N$! \\ \tabhline
      \textbf{OOB Mgmt (BMC)} & Dedicated L3 Mgmt SW & Isolates \cmd{MEth0/0/0} + server BMC/iBMC from in-band VXLAN traffic! \\ \tabhline
      \textbf{Underlay MTU} & \textbf{9216 Bytes (Jumbo)} & Carries +50\,B VXLAN + RoCEv2 frames with zero fragmentation! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Top 8 H12-881 V1.0 Exam Traps (Rapid Review)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Exam Rule / Distinction} \\
      \textbf{1} & \textbf{NETCONF Encoding:} iMaster NCE-Fabric delivers NETCONF messages encoded in \textbf{XML} (using YANG models), NOT JSON! \\ \tabhline
      \textbf{2} & \textbf{Compute vs Storage Virt:} Compute \textbf{divides} 1 server into many VMs; Storage \textbf{aggregates} many disks into 1 pool! \\ \tabhline
      \textbf{3} & \textbf{M-LAG vs iStack:} M-LAG has \textbf{independent control planes} (hitless upgrade); Peer-Link failure + DAD OK puts Backup into \cmd{Error-Down}! \\ \tabhline
      \textbf{4} & \textbf{M-LAG + VXLAN Loopbacks:} \textbf{Shared \cmd{LoopBack0}} = Anycast VTEP; \textbf{Unique \cmd{LoopBack1}} = OSPF RID, DFS \& EVPN! \\ \tabhline
      \textbf{5} & \textbf{M-LAG + OSPF Hold:} Set \cmd{ospf peer hold-max-cost timer 300000} (240\,s M-LAG Up + 60\,s sync) on Spine-Leaf P2P links! \\ \tabhline
      \textbf{6} & \textbf{CloudEngine EVPN CLI:} Requires global \cmd{evpn-overlay enable} and \cmd{vlan reserved for main-interface} before L3 main-IFs! \\ \tabhline
      \textbf{7} & \textbf{Border Leaf Inter-VPN Leak:} Static VRF$\leftrightarrow$Public leak without next-hop IP requires an internal \cmd{service type tunnel} loopback trunk! \\ \tabhline
      \textbf{8} & \textbf{Intelligent Lossless:} \textbf{PFC} prevents loss; \textbf{AI ECN} throttles sender before PFC triggers; \textbf{iNoF} accelerates all-flash NVMe-oF storage! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase2() -> None:
    patches = [
        ("sec_vxlan_dcn.tex", "Identical NVE & VBDIF MACs", r"Identical NVE \& VBDIF MACs"),
        ("sec_sec_lossless.tex", "(`CE`)", r"(\cmd{CE})"),
    ]
    for fname, old, new in patches:
        p = ROOT / fname
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        if old in txt:
            p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
            print(f" [OK] Patched {fname}")
        else:
            print(f" [SKIP] {fname} already patched")


def update_cloudfabric() -> None:
    p = ROOT / "sec_cloudfabric.tex"
    txt = p.read_text(encoding="utf-8")
    pat = re.compile(r"\\pageheader\[14 Underlay Labs\].*\Z", re.S)
    if pat.search(txt):
        txt = pat.sub(lambda _: PAGES_14_TO_17.lstrip("\n"), txt, count=1)
        p.write_text(txt, encoding="utf-8", newline="\n")
        print(" [OK] Updated Pages 14-17 in sec_cloudfabric.tex")


def main() -> None:
    patch_phase2()
    update_cloudfabric()
    files = {
        "macros_fab_ops.tex": MACROS_FAB_OPS,
        "sec_dcn_ops.tex": SEC_DCN_OPS,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 20 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
