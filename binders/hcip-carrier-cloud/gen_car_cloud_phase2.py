#!/usr/bin/env python3
r"""
gen_car_cloud_phase2.py — Phase 2 Final Production Sheets (Pages 09-16)
Huawei HCIP-Datacom-Carrier Cloud Bearer V1.0
Populates:
  - macros_ccb_p2.tex  : 7 cached hw_tikz diagrams (FW Zones, NAT/HRP, vsys/SFC, E2E I/II/III, Cloud O&M)
  - sec_fw_sec.tex     : P09 [FW1], P10 [FW2], P11 [FW3] (Ch 5)
  - sec_e2e_deploy.tex : P12 [E2E1], P13 [E2E2], P14 [E2E3] (Ch 6)
  - sec_ops_exam.tex   : P15 [Ops], P16 [Traps] (O&M + Exam)

Usage:
    cd ~/Projects/huawei/binders/hcip-carrier-cloud
    python3 gen_car_cloud_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_CCB_P2 = r"""% ==============================================================================
% macros_ccb_p2.tex — Shared hw_tikz Diagrams for Pages 09-15 (Ch 5-6 & O&M)
% ==============================================================================

% ---- P09: Firewall Security Zones, ASPF & Packet Forwarding Flow -------------
\newcommand{\tikzCcbFwZones}{%
  \cachetikz{ccb-fw-zones}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Ch 5: Huawei USG / Eudemon Security Zones, ASPF State Table \& Packet Processing}

      \node[hw box, hw blue, minimum width=2.45cm, minimum height=1.24cm] (z1) at (1.58, 1.72)
        {\textbf{Default Zones}\hwSub{Local: \textbf{100}}\hwSub{Trust: \textbf{85}}\hwSub{DMZ: \textbf{50} $\vert$ Untrust: \textbf{5}}};
      \node[hw box, hw orange, minimum width=3.25cm, minimum height=1.24cm] (z2) at (5.10, 1.72)
        {\textbf{First-Packet Check}\hwSub{1. Session / Server-Map?}\hwSub{2. Route + Security Policy}\hwSub{3. Create Session Table}};
      \node[hw box, hw violet, minimum width=3.25cm, minimum height=1.24cm] (z3) at (8.85, 1.72)
        {\textbf{ASPF (Multi-Channel)}\hwSub{Inspects FTP / SIP / H.323}\hwSub{Auto-Creates Dynamic}\hwSub{Server-Map Pinholes!}};
      \node[hw box, hw green, minimum width=2.45cm, minimum height=1.24cm] (z4) at (12.22, 1.72)
        {\textbf{Subsequent Pkts}\hwSub{Match Session Table}\hwSub{Bypass Policy Lookup}\hwSub{Wire-Speed Forward!}};

      \draw[hw arr, ceeBlue] (z1.east) -- (z2.west);
      \draw[hw arr, wireOrange] (z2.east) -- (z3.west);
      \draw[hw arr, ceeViolet] (z3.east) -- (z4.west);

      \hwNoteStrip[hw red]{6.90, 0.34}{13.20cm}{\textbf{Direction Rule:} Higher $\to$ Lower priority = \textbf{Outbound}; Lower $\to$ Higher = \textbf{Inbound}; Default inter-zone policy = \textbf{DENY}!}
    \end{tikzpicture}%
  }%
}

% ---- P10: Firewall NAT (SNAT/DNAT) & HRP Dual-System HA ----------------------
\newcommand{\tikzCcbNatHrp}{%
  \cachetikz{ccb-nat-hrp}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Firewall NAT Modes
      \hwPane{0.00, 0.00}{6.65, 3.05}{withdrawnred}{Firewall NAT Modes \& Server-Map Table}

      \node[hw box, hw blue, minimum width=2.85cm, minimum height=1.24cm] (sn) at (1.68, 1.72)
        {\textbf{Source NAT}\hwSub{No-PAT / NAPT}\hwSub{Easy-IP / Smart-NAT}\hwSub{Outbound VNF $\to$ WAN}};
      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.24cm] (dn) at (4.98, 1.72)
        {\textbf{NAT Server (DNAT)}\hwSub{Public VIP $\to$ Private}\hwSub{Generates Static}\hwSub{Server-Map Entry!}};
      \draw[hw biarr, headerbg] (sn.east) -- (dn.west);

      \hwNoteStrip[hw red]{3.32, 0.34}{6.15cm}{Security Policy matches \textbf{Pre-NAT} Src IP \& \textbf{Post-NAT} Dst IP (or zone)!}

      % Right Pane: HRP Dual-System Hot Standby
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeBlue}{HRP (Huawei Redundancy Protocol) + VGMP HA}

      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.68cm] (f1) at (8.45, 1.88)
        {FW-1 (Active)\hwSub{VGMP Master}\hwSub{Syncs Sessions}};
      \node[hw dev, hw aqua, minimum width=2.45cm, minimum height=0.68cm] (f2) at (12.30, 1.88)
        {FW-2 (Standby)\hwSub{VGMP Backup}\hwSub{Real-Time Mirror}};
      \draw[hw biarr, ceeViolet, line width=0.95pt] (f1.east) -- node[hw lbl, above=1pt, text=ceeViolet] {HRP Heartbeat} node[hw lbl, below=1pt, text=ceeBlue] {State Sync} (f2.west);

      \hwNoteStrip[hw blue]{10.38, 0.34}{6.35cm}{\textbf{VGMP:} Unifies all VRRP groups so Active/Standby switch together cleanly!}
    \end{tikzpicture}%
  }%
}

% ---- P11: Multi-Tenant Virtual Firewalls (vsys) & SFC Steering ---------------
\newcommand{\tikzCcbVsysSfc}{%
  \cachetikz{ccb-vsys-sfc}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Ch 5: Multi-Tenant Virtual Firewalls (\cmd{vsys}) \& SFC Ordered VAS Steering}

      \node[hw dev, hw blue, minimum width=2.35cm, minimum height=0.66cm] (sl) at (1.55, 1.72) {Server Leaf\hwSub{VNF VPC-A / B}\hwSub{VXLAN Fabric}};
      \node[hw dev, hw orange, minimum width=2.45cm, minimum height=0.66cm] (sv) at (5.15, 1.72) {Service Leaf\hwSub{SFC Redirect}\hwSub{PBR / VRF Steer}};
      \node[hw dev, hw red, minimum width=2.95cm, minimum height=0.88cm] (fw) at (9.05, 1.72) {USG6650E / Eudemon\hwSub{\cmd{vsys-A} (5GC) $\vert$ \cmd{vsys-B} (IMS)}\hwSub{Isolated VRFs, Zones \& Pol.}};
      \node[hw dev, hw green, minimum width=2.05cm, minimum height=0.66cm] (dg) at (12.50, 1.72) {DCGW / PE\hwSub{External WAN}\hwSub{SRv6 / MPLS}};

      \draw[hw biarr, ceeBlue] (sl.east) -- (sv.west);
      \draw[hw biarr, withdrawnred, line width=0.90pt] (sv.east) -- node[hw lbl, above=1pt, text=withdrawnred] {M-LAG} (fw.west);
      \draw[hw biarr, ceeGreen!80!black] (fw.east) -- (dg.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{vsys Isolation:} One physical carrier FW splits into $N$ independent virtual firewalls with dedicated CPU/session quotas \& admins!}
    \end{tikzpicture}%
  }%
}

% ---- P12: E2E Cloud Bearer I — OpenStack / FusionSphere + NCE-Fabric ---------
\newcommand{\tikzCcbEtoEOne}{%
  \cachetikz{ccb-e2e-cloud1}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Ch 6: E2E Telco Cloud Orchestration — OpenStack / FusionSphere VIM $\leftrightarrow$ iMaster NCE-Fabric}

      \node[hw step, hw violet, minimum width=2.85cm, minimum height=1.18cm] (e1) at (1.72, 1.74)
        {\textbf{1. VIM API Call}\hwSub{OpenStack Neutron}\hwSub{Creates Network /}\hwSub{Subnet / Router}};
      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (e2) at (5.16, 1.74)
        {\textbf{2. ML2 Plugin}\hwSub{Huawei ML2 Driver}\hwSub{Translates REST}\hwSub{$\to$ NCE-Fabric}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (e3) at (8.60, 1.74)
        {\textbf{3. NCE Mapping}\hwSub{Allocates BD / VNI}\hwSub{Matches Host Port}\hwSub{via LLDP Discovery}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (e4) at (12.04, 1.74)
        {\textbf{4. NETCONF Push}\hwSub{Configures CE Leafs}\hwSub{\& USG \cmd{vsys} Pool}\hwSub{VNF Online!}};

      \draw[hw arr, ceeViolet] (e1.east) -- (e2.west);
      \draw[hw arr, ceeBlue] (e2.east) -- (e3.west);
      \draw[hw arr, wireOrange] (e3.east) -- (e4.west);

      \hwNoteStrip[hw orange]{6.90, 0.36}{13.20cm}{\textbf{Zero-Touch Sync:} When VNFM scales out a new vUPF instance, NCE-Fabric auto-provisions the Leaf M-LAG sub-interface in seconds!}
    \end{tikzpicture}%
  }%
}

% ---- P13: E2E Cloud Bearer II — North-South DCGW Egress & Multi-DC DCI -------
\newcommand{\tikzCcbEtoETwo}{%
  \cachetikz{ccb-e2e-cloud2}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Ch 6: North-South DCGW External Egress \& Multi-DC Telco Cloud DCI Interconnection}

      \node[hw dev, hw blue, minimum width=2.45cm, minimum height=0.66cm] (lf) at (1.58, 1.72) {Server Leaf\hwSub{VNF Subnets}\hwSub{L3 VNI $\to$ Border}};
      \node[hw dev, hw orange, minimum width=2.65cm, minimum height=0.66cm] (bl) at (5.15, 1.72) {Border Leaf\hwSub{EVPN Type 5}\hwSub{VRF-Lite / EBGP}};
      \node[hw dev, hw violet, minimum width=2.75cm, minimum height=0.66cm] (dg) at (8.85, 1.72) {DCGW (NE8000)\hwSub{VXLAN $\leftrightarrow$ MPLS/SRv6}\hwSub{Dual-Homed HA}};
      \node[hw dev, hw green, minimum width=2.35cm, minimum height=0.66cm] (wn) at (12.30, 1.72) {Carrier IP WAN\hwSub{5G Backhaul /}\hwSub{Remote DC2}};

      \draw[hw biarr, ceeBlue, line width=0.90pt] (lf.east) -- (bl.west);
      \draw[hw biarr, wireOrange, line width=0.90pt] (bl.east) -- node[hw lbl, above=1pt, text=wireOrange] {EBGP} (dg.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (dg.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {SRv6/VPN} (wn.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{DCI Isolation:} Terminating VXLAN at Border Leaf / DCGW keeps intra-DC BUM floods strictly inside each Telco Cloud DC!}
    \end{tikzpicture}%
  }%
}

% ---- P14: E2E Cloud Bearer III — VNF High-Speed Access (OVS-DPDK vs SR-IOV) --
\newcommand{\tikzCcbEtoEThree}{%
  \cachetikz{ccb-e2e-cloud3}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Ch 6: High-Speed VNF Packet Forwarding — Legacy Virtio vs OVS-DPDK vs SR-IOV Hardware Passthrough}

      \node[hw box, hw muted, minimum width=3.95cm, minimum height=1.24cm] (v1) at (2.25, 1.72)
        {\textbf{1. Standard OVS (Kernel)}\hwSub{Linux Kernel Interrupts}\hwSub{High CPU Overhead}\hwSub{Mgmt / Low-Rate Only}};
      \node[hw box, hw blue, minimum width=4.05cm, minimum height=1.24cm] (v2) at (6.90, 1.72)
        {\textbf{2. OVS-DPDK (User Space)}\hwSub{Poll-Mode Kernel Bypass}\hwSub{5--10$\times$ Higher PPS!}\hwSub{Supports Live Migration}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (v3) at (11.55, 1.72)
        {\textbf{3. SR-IOV (NIC Hardware)}\hwSub{Physical NIC Splits VFs}\hwSub{Direct VNF $\to$ NIC DMA}\hwSub{Line-Rate vUPF (100G+)!}};

      \draw[hw arr, headerbg] (v1.east) -- (v2.west);
      \draw[hw arr, ceeBlue] (v2.east) -- (v3.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Telco Cloud Rule:} Use \textbf{SR-IOV} for high-throughput user-plane VNFs (vUPF/vBRAS-UP); use \textbf{OVS-DPDK} for flexible control-plane VNFs!}
    \end{tikzpicture}%
  }%
}

% ---- P15: Telco Cloud O&M — FabricInsight Telemetry & 4-Layer Fault Tree -----
\newcommand{\tikzCcbOps}{%
  \cachetikz{ccb-cloud-ops}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{Telco Cloud O\&M: FabricInsight Sub-Second Telemetry, Digital Twin \& 4-Layer Fault Demarcation}

      \node[hw step, hw blue, minimum width=2.95cm, minimum height=1.18cm] (f1) at (1.78, 1.74)
        {\textbf{L1: Host / VNF}\hwSub{SR-IOV VF / OVS-DPDK}\hwSub{LACP Bond + LLDP}\hwSub{VLAN Tag Match}};
      \node[hw step, hw green, minimum width=2.95cm, minimum height=1.18cm] (f2) at (5.20, 1.74)
        {\textbf{L2: M-LAG / Underlay}\hwSub{DFS Active-Active}\hwSub{Loop0 VTEP ECMP}\hwSub{OSPF Hold-Max-Cost}};
      \node[hw step, hw violet, minimum width=2.95cm, minimum height=1.18cm] (f3) at (8.62, 1.74)
        {\textbf{L3: VXLAN / EVPN}\hwSub{Type 2/3/5 Routes}\hwSub{Unique RD + Match RT}\hwSub{Anycast VBDIF}};
      \node[hw step, hw red, minimum width=2.95cm, minimum height=1.18cm] (f4) at (12.04, 1.74)
        {\textbf{L4: FW / DCGW}\hwSub{HRP Active/Standby}\hwSub{USG \cmd{vsys} Policy}\hwSub{DCGW EBGP / SRv6}};

      \draw[hw arr, ceeBlue] (f1.east) -- (f2.west);
      \draw[hw arr, ceeGreen!80!black] (f2.east) -- (f3.west);
      \draw[hw arr, ceeViolet] (f3.east) -- (f4.west);

      \hwNoteStrip[hw aqua]{6.90, 0.36}{13.20cm}{\textbf{FabricInsight 1-3-5 O\&M:} Correlates VNF Overlay flows onto physical Spine-Leaf optics \& catches millisecond microbursts via gRPC!}
    \end{tikzpicture}%
  }%
}
"""

SEC_FW_SEC = r"""% ==============================================================================
% sec_fw_sec.tex — Pages 9-11 [FW1, FW2, FW3]: Ch 5 Firewall Technology
% ==============================================================================

% ==============================================================================
% PAGE 9 [FW1]: Ch 5 Firewall Fundamentals — Zones, ASPF & Policies
% ==============================================================================
\pageheader[09 FW Security]{Ch 5: Firewall Fundamentals — Security Zones, ASPF \& Policies}{Default Security Zones \& Priorities, Stateful Session Table, ASPF Multi-Channel Server-Map \& Security Policy Order}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Huawei USG / Eudemon Security Zones, ASPF \& Packet Processing}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbFwZones}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Default Security Zones \& Stateful Inspection Rules}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} K{1.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Zone} & \hdrtext{Priority} & \hdrtext{Typical Telco Cloud Interface Binding} \\
      \textbf{Local} & \textbf{100} & Firewall itself (mgmt, BGP/OSPF/HRP control packets!). \\ \tabhline
      \textbf{Trust} & \textbf{85} & Internal Telco Cloud VNF service fabric (Service Leaf). \\ \tabhline
      \textbf{DMZ} & \textbf{50} & Semi-trusted edge servers / external-facing portals. \\ \tabhline
      \textbf{Untrust} & \textbf{5} & External carrier WAN / Internet / untrusted peers. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{ASPF (Application Specific Packet Filter) Mechanics}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{ASPF Concept} & \hdrtext{Operational Function} \\
      \textbf{Multi-Channel Apps} & Protocols like FTP, SIP, and H.323 negotiate dynamic data ports inside the control channel! \\ \tabhline
      \textbf{Server-Map Table} & ASPF inspects control payloads and creates a temporary 3-tuple \textbf{Server-Map} pinhole so return/data flows pass safely! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [FW2]: Ch 5 Firewall NAT & HRP Dual-System Hot Standby
% ==============================================================================
\pageheader[10 NAT \& HRP]{Ch 5: Firewall NAT (SNAT / DNAT / Server-Map) \& HRP Dual-System HA}{Source NAT Modes (No-PAT / NAPT / Easy-IP), NAT Server Static Server-Map, HRP State Sync \& VGMP Unified Switchover}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Firewall NAT Modes \& HRP Dual-System Hot Standby (VGMP)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbNatHrp}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{HRP Active/Standby vs Active/Active Networking}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{HRP Mode} & \hdrtext{Traffic Forwarding} & \hdrtext{Session Sync \& Telco Cloud Fit} \\
      \textbf{Active/Standby} & 100\% on Active FW; Standby mirrors state & Simple, zero asymmetric routing issues (most common!). \\ \tabhline
      \textbf{Active/Active} & Both FWs forward different VRRP groups & Doubles throughput; requires HRP real-time session sync for asymmetric paths! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Mandatory HRP Pre-Checks (Exam Favorite!)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{HRP Requirement} & \hdrtext{Exact Rule} \\
      \textbf{Heartbeat Link} & Dedicated Eth-Trunk (add to a security zone!) carrying \cmd{hrp interface} state/config backups! \\ \tabhline
      \textbf{VGMP Tracking} & VGMP monitors uplink/downlink interfaces & BFD; any link failure lowers VGMP priority (-2) to trigger clean group failover! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 11 [FW3]: Ch 5 Multi-Tenant Virtual Firewalls (vsys) & SFC Steering
% ==============================================================================
\pageheader[11 vsys \& SFC]{Ch 5: Multi-Tenant Virtual Firewalls (\cmd{vsys}) \& SFC VAS Steering}{One Physical FW Serving $N$ Telco Tenants, Resource Quotas, Inter-vsys Virtual-if Routing \& CloudFabric SFC Integration}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Multi-Tenant Virtual Firewalls (\cmd{vsys}) \& SFC Steering on Service Leaf}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbVsysSfc}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Virtual Firewall (\cmd{vsys}) Resource & Routing Architecture}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\cmd{vsys} Feature} & \hdrtext{Exact Huawei USG / Eudemon Capability} \\
      \textbf{Complete Isolation} & Each \cmd{vsys} has its own VRF routing table, security zones, NAT policies, session table, and tenant administrator! \\ \tabhline
      \textbf{Resource Classes} & Root admin assigns guaranteed/max quotas (sessions, policies, bandwidth) so one VNF tenant cannot starve another! \\ \tabhline
      \textbf{Virtual-if Interconnect} & Cross-vsys traffic routes through logical \cmd{Virtual-if} interfaces (requires \cmd{firewall forward cross-vsys extended})! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{NCE-Fabric USG \cmd{vsys} Prep Commands}
  {%
    \hwTabStyle{7.0}{8.9}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Mandatory USG Pre-Onboarding CLI} \\
      \textbf{1. Enable vsys} & \cmd{vsys enable} $\vert$ \cmd{firewall forward cross-vsys extended} \\ \tabhline
      \textbf{2. API Transform} & \cmd{interface Virtual-if api transform} (required for NCE-Fabric automated SFC!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_E2E_DEPLOY = r"""% ==============================================================================
% sec_e2e_deploy.tex — Pages 12-14 [E2E1, E2E2, E2E3]: Ch 6 E2E Cloud Bearer
% ==============================================================================

% ==============================================================================
% PAGE 12 [E2E1]: Ch 6 E2E Cloud Bearer I — OpenStack + NCE-Fabric Synergy
% ==============================================================================
\pageheader[12 E2E Cloud I]{Ch 6: E2E Cloud Bearer I — OpenStack / FusionSphere + NCE-Fabric}{Automated VIM-to-SDN Orchestration, Neutron ML2 Driver, LLDP Host Discovery, Auto BD/VNI Provisioning \& VNF Scaling}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{E2E Telco Cloud Orchestration: OpenStack VIM $\leftrightarrow$ NCE-Fabric}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbEtoEOne}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{OpenStack Neutron $\to$ NCE-Fabric $\to$ CloudEngine Object Map}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{OpenStack Object} & \hdrtext{NCE-Fabric Object} & \hdrtext{Physical Switch Config} \\
      \textbf{Project / Tenant} & Tenant / VPC & IP VPN-Instance (VRF) + L3 VNI \\ \tabhline
      \textbf{Neutron Network} & Logical Switch & Bridge Domain (BD) + L2 VNI \\ \tabhline
      \textbf{Neutron Router} & Logical Router & Distributed Anycast \cmd{Vbdif} GW \\ \tabhline
      \textbf{VNF Port} & Logical Port & Leaf M-LAG L2 Sub-IF (\cmd{dot1q})! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Mandatory VIM-SDN Interworking Pre-Checks}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Pre-Check} & \hdrtext{Why Interworking Fails Without It} \\
      \textbf{LLDP on Both Ends} & NCE-Fabric relies on LLDP between Server Leaf and compute host NICs to auto-discover physical port bindings! \\ \tabhline
      \textbf{VLAN Range Match} & OpenStack Neutron VLAN pool MUST match the dynamic VLAN range allocated in NCE-Fabric! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [E2E2]: Ch 6 E2E Cloud Bearer II — DCGW Egress & Multi-DC DCI
% ==============================================================================
\pageheader[13 E2E Cloud II]{Ch 6: E2E Cloud Bearer II — North-South DCGW Egress \& Multi-DC DCI}{Border Leaf to DCGW Peering (EBGP / VRF-Lite), VXLAN-to-SRv6 / MPLS Bridging, Segmented EVPN DCI \& Anti-Tromboning}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{North-South DCGW External Egress \& Multi-DC Telco Cloud DCI}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbEtoETwo}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{North-South Egress & Multi-DC DCI Design Rules}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Boundary} & \hdrtext{Carrier Cloud Bearer Standard} \\
      \textbf{Border $\leftrightarrow$ DCGW} & Per-VRF EBGP (or Option B/C EVPN) over dual M-LAG links with BFD ($<50$\,ms failover)! \\ \tabhline
      \textbf{DCGW $\leftrightarrow$ WAN} & Translates intra-DC VXLAN / EVPN routes into Carrier IP Backbone \textbf{SRv6 / MPLS L3VPN}! \\ \tabhline
      \textbf{Active-Active DCI} & Border/DCGW advertises \textbf{EVPN /32 Host Routes} so external 5G/IMS traffic enters the VNF's active DC directly! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Separated vs Integrated Border Leaf + DCGW}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Topology Option} & \hdrtext{When to Choose Each} \\
      \textbf{Separated (Def)} & CloudEngine Border Leaf + NetEngine 8000 DCGW: highest WAN routing table scale & SRv6/FlexE! \\ \tabhline
      \textbf{Integrated} & Single high-end CE16800/NE8000 acts as both Border & DCGW for compact Edge MEC DCs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 14 [E2E3]: Ch 6 E2E Cloud Bearer III — VNF Access (OVS-DPDK vs SR-IOV)
% ==============================================================================
\pageheader[14 E2E Cloud III]{Ch 6: E2E Cloud Bearer III — VNF Onboarding, SR-IOV / DPDK \& Verify}{Comparing Kernel OVS, OVS-DPDK \& SR-IOV Hardware Passthrough, NUMA Pinning, Bonding Modes \& E2E Traffic Verification}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{VNF High-Speed Packet Forwarding: Kernel OVS vs OVS-DPDK vs SR-IOV}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbEtoEThree}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{OVS-DPDK vs SR-IOV Comparison for Telecom VNFs}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{OVS-DPDK (User Space)} & \hdrtext{SR-IOV (Hardware VF)} \\
      \textbf{Throughput} & High (5--10$\times$ kernel OVS) & \textbf{Line-Rate (100G+)} with lowest jitter! \\ \tabhline
      \textbf{Live Migration} & \textbf{Supported natively} & Complex (bound to physical NIC VF) \\ \tabhline
      \textbf{Best VNF Fit} & Control-plane VNFs (AMF/SMF/vIMS) & \textbf{User-plane VNFs (vUPF / vBRAS-UP)!} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{E2E Telco Cloud Traffic Verification Path}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Hop-by-Hop Verification Gate} \\
      \textbf{1} & VNF NIC / SR-IOV VF $\to$ Server Leaf M-LAG sub-IF (\cmd{display mac-address bd}). \\ \tabhline
      \textbf{2} & Server Leaf $\to$ Spine $\to$ Border/Service Leaf (\cmd{display vxlan tunnel} + EVPN Type 2/5). \\ \tabhline
      \textbf{3} & USG \cmd{vsys} session table (\cmd{display firewall session table}) $\to$ DCGW WAN ping! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_OPS_EXAM = r"""% ==============================================================================
% sec_ops_exam.tex — Pages 15-16 [Ops, Traps]: Telco Cloud O&M & Exam Traps
% ==============================================================================

% ==============================================================================
% PAGE 15 [Ops]: Telco Cloud O&M — FabricInsight, Digital Twin & Fault Trees
% ==============================================================================
\pageheader[15 Cloud O\&M]{Telco Cloud O\&M: FabricInsight Telemetry, Digital Twin \& Fault Trees}{Sub-Second gRPC Telemetry, Overlay-Underlay Path Correlation, Digital Twin Pre-Verification \& 4-Layer Fault Trees}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{Telco Cloud 4-Layer Fault Demarcation \& FabricInsight Telemetry}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbOps}
    \vspace{-4pt}
  \end{center}

  \sectitle[withdrawnred]{High-Yield Telco Cloud Bearer Fault Trees}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Fault Symptom} & \hdrtext{Top Root Causes to Check First} \\
      \textbf{VNF No Connectivity} & Missing LLDP host discovery, VLAN mismatch between OpenStack \& Leaf, or M-LAG consistency error! \\ \tabhline
      \textbf{FW Drops Return} & Asymmetric path across Active/Active FWs without HRP session sync, or missing ASPF for FTP/SIP! \\ \tabhline
      \textbf{WAN Egress Fail} & Missing EVPN Type 5 default route on Border Leaf, or DCGW missing VRF-to-SRv6/MPLS import! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Digital Twin Pre-Change Verification}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Zero-Outage Telco Cloud Guarantee} \\
      \textbf{Pre-Verify} & Simulates forwarding & FW policies mathematically BEFORE pushing NETCONF XML to live switches! \\ \tabhline
      \textbf{1-Click Rollback} & Atomic NETCONF rollback restores previous working state instantly if post-check fails! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [Traps]: Top 10 HCIP-Datacom-Carrier Cloud Bearer Exam Traps
% ==============================================================================
\pageheader[16 Exam Traps]{Top 10 HCIP-Datacom-Carrier Cloud Bearer V1.0 Exam Traps}{Rapid-Fire Distinctions Across ETSI MANO, SDN Protocols, M-LAG/VXLAN/EVPN, USG Zones/ASPF/HRP/vsys \& SR-IOV/DPDK}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[withdrawnred]{Traps 1--5: NFV MANO, SDN, M-LAG \& VXLAN}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Carrier Cloud Bearer Distinction} \\
      \textbf{1} & \textbf{ETSI MANO Roles:} \textbf{VIM} (OpenStack) manages NFVI resources; \textbf{VNFM} manages VNF lifecycle; \textbf{NFVO} orchestrates E2E services! \\ \tabhline
      \textbf{2} & \textbf{SDN Ports:} \textbf{NETCONF} = SSH 830 (XML); \textbf{OVSDB} = TCP 6640 (JSON); \textbf{OpenFlow} = TCP 6653; \textbf{RESTful} = HTTPS 443! \\ \tabhline
      \textbf{3} & \textbf{M-LAG Split-Brain:} Peer-Link down + DAD heartbeat OK puts Backup Leaf service ports into \cmd{Error-Down}! \\ \tabhline
      \textbf{4} & \textbf{M-LAG Anycast VTEP:} \textbf{Shared \cmd{LoopBack0}} = VTEP IP; \textbf{Unique \cmd{LoopBack1}} = OSPF RID, DFS \& EVPN! \\ \tabhline
      \textbf{5} & \textbf{EVPN Unique RDs:} Always assign unique RDs to LeafA vs LeafB in an M-LAG pair so Spine RRs reflect BOTH paths! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeBlue]{Traps 6--10: Firewall, HRP, vsys, OpenStack \& SR-IOV}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Carrier Cloud Bearer Distinction} \\
      \textbf{6} & \textbf{USG Default Zones:} \textbf{Local (100)}, \textbf{Trust (85)}, \textbf{DMZ (50)}, \textbf{Untrust (5)}; default inter-zone policy is \textbf{DENY}! \\ \tabhline
      \textbf{7} & \textbf{ASPF Server-Map:} Dynamically opens data-channel pinholes for multi-channel protocols (FTP, SIP, H.323)! \\ \tabhline
      \textbf{8} & \textbf{HRP + VGMP:} \textbf{VGMP} unifies all VRRP groups on a firewall so Active/Standby switch over together cleanly! \\ \tabhline
      \textbf{9} & \textbf{USG \cmd{vsys} Prep:} Requires \cmd{vsys enable}, \cmd{cross-vsys extended}, and \cmd{interface Virtual-if api transform}! \\ \tabhline
      \textbf{10} & \textbf{SR-IOV vs OVS-DPDK:} \textbf{SR-IOV} delivers line-rate 100G+ for user-plane vUPF; \textbf{OVS-DPDK} supports live VNF migration! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

FILES = {
    "macros_ccb_p2.tex": MACROS_CCB_P2,
    "sec_fw_sec.tex": SEC_FW_SEC,
    "sec_e2e_deploy.tex": SEC_E2E_DEPLOY,
    "sec_ops_exam.tex": SEC_OPS_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 complete (all 16 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
