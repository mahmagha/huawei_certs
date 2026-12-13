#!/usr/bin/env python3
r"""
gen_car_cloud_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-08)
Huawei HCIP-Datacom-Carrier Cloud Bearer V1.0
16 Pages (8 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-carrier-cloud
    cd ~/Projects/huawei/binders/hcip-carrier-cloud
    python3 gen_car_cloud_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-Carrier Cloud Bearer V1.0 Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-Carrier Cloud Bearer V1.0 Field \& Exam Reference}
\newcommand{\hwBinderRev}{HCIP-Datacom-Carrier Cloud Bearer V1.0 Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/Telco,3/NFVI,4/SDN1,5/SDN2,6/Clos,7/VXLAN,8/EVPN,%
  9/FW1,10/FW2,11/FW3,12/E2E1,13/E2E2,14/E2E3,15/Ops,16/Traps%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom-Carrier Cloud Bearer V1.0
EXPECTED_PAGES := 16
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom-Carrier Cloud Bearer V1.0 Reference Binder
% 16 Pages (8 Duplex A4 Landscape Sheets) | Shared common/ Monorepo Engine
% ==============================================================================

\makeatletter
\@ifundefined{ifdrafttabs}{\newif\ifdrafttabs\drafttabsfalse}{}
\@ifundefined{ifextcache}{\newif\ifextcache\extcachetrue}{}
\@ifundefined{ifduplexprint}{\newif\ifduplexprint\duplexprintfalse}{}
\makeatother

\ifduplexprint
  \PassOptionsToClass{twoside}{article}
\fi

\documentclass[10pt,a4paper,landscape]{article}

\input{track_config}
\usepackage{hw_binder}
\usepackage{hw_tikz}

\input{macros_ccb_p1}
\input{macros_ccb_p2}

\begin{document}

\input{sec_index}       % Pg 01 [Idx] Clickable 16-sheet directory, 6-Ch map & Make
\clearpage
\input{sec_telco_arch}  % Pg 02-03 [Telco, NFVI] Ch 1: Telecom Cloud Bearer & NFV MANO
\clearpage
\input{sec_sdn_proto}   % Pg 04-05 [SDN1, SDN2] Ch 2-3: SDN Arch & Core Protocols
\clearpage
\input{sec_key_net}     % Pg 06-08 [Clos, VXLAN, EVPN] Ch 4: M-LAG, VXLAN & EVPN
\clearpage
\input{sec_fw_sec}      % Pg 09-11 [FW1, FW2, FW3] Ch 5: Firewall, NAT, HRP & vsys
\clearpage
\input{sec_e2e_deploy}  % Pg 12-14 [E2E1, E2E2, E2E3] Ch 6: E2E Telco Cloud Deploy
\clearpage
\input{sec_ops_exam}    % Pg 15-16 [Ops, Traps] Telco Cloud O&M & Exam Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 16-Sheet Directory & Telco Cloud Map
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-Carrier Cloud Bearer V1.0 Reference Binder}{Clickable 16-Sheet Directory, 6-Chapter Telecom Cloud Bearer Syllabus, NFVI / CloudFabric Stack \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 16-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{7.0}{8.8}{1.48}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.25cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core Carrier Cloud Bearer V1.0 Topics (6 Chapters)} & \hdrtext{Chapter} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 16-sheet directory, 6-chapter map \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Telco Cloud} & NFV Transformation, ETSI MANO (NFVI / VIM / VNFM / NFVO) & \dombadge{ceeBlue}{CH 1} & \cmd{sec\_telco\_arch} \\ \dirhline
      \dirlink{3}{NFVI Fabric} & Telco Cloud DC Planes (Mgmt / Service / Storage) \& DCGW & \dombadge{ceeBlue}{CH 1} & \cmd{sec\_telco\_arch} \\ \grprule
      \dirlink{4}{SDN Arch} & SDN Control/Data Separation \& iMaster NCE-Fabric Roles & \dombadge{ceeViolet}{CH 2} & \cmd{sec\_sdn\_proto} \\ \dirhline
      \dirlink{5}{SDN Protos} & NETCONF/YANG, OVSDB, OpenFlow, BGP EVPN \& RESTful & \dombadge{ceeViolet}{CH 3} & \cmd{sec\_sdn\_proto} \\ \grprule
      \dirlink{6}{Clos \& M-LAG} & Spine-Leaf Underlay (OSPF/EBGP), M-LAG DFS/DAD \& ISSU & \dombadge{ceeGreen}{CH 4} & \cmd{sec\_key\_net} \\ \dirhline
      \dirlink{7}{VXLAN Core} & VXLAN +50B Encap, Anycast VTEP (\cmd{Loop0}) \& Dist GW & \dombadge{ceeGreen}{CH 4} & \cmd{sec\_key\_net} \\ \dirhline
      \dirlink{8}{EVPN Control} & BGP EVPN Type 2/3/5, Symmetric IRB \& ARP Suppression & \dombadge{ceeGreen}{CH 4} & \cmd{sec\_key\_net} \\ \grprule
      \dirlink{9}{FW Security} & USG / Eudemon Zones, ASPF State Table \& Security Policies & \dombadge{withdrawnred}{CH 5} & \cmd{sec\_fw\_sec} \\ \dirhline
      \dirlink{10}{NAT \& HRP} & Source/Dest NAT, Server-Map \& HRP Active/Standby HA & \dombadge{withdrawnred}{CH 5} & \cmd{sec\_fw\_sec} \\ \dirhline
      \dirlink{11}{vsys \& SFC} & Multi-Tenant Virtual Firewalls (\cmd{vsys}) \& SFC Steering & \dombadge{withdrawnred}{CH 5} & \cmd{sec\_fw\_sec} \\ \grprule
      \dirlink{12}{E2E Cloud I} & OpenStack / FusionSphere + NCE-Fabric Overlay Synergy & \dombadge{wireOrange}{CH 6} & \cmd{sec\_e2e\_deploy} \\ \dirhline
      \dirlink{13}{E2E Cloud II} & North-South DCGW / PE Egress, Border Leaf \& Multi-DC DCI & \dombadge{wireOrange}{CH 6} & \cmd{sec\_e2e\_deploy} \\ \dirhline
      \dirlink{14}{E2E Cloud III} & VNF Onboarding, SR-IOV / DPDK \& E2E Traffic Verification & \dombadge{wireOrange}{CH 6} & \cmd{sec\_e2e\_deploy} \\ \grprule
      \dirlink{15}{Cloud O\&M} & FabricInsight gRPC Telemetry, Digital Twin \& Fault Trees & \dombadge{fiberAqua}{O\&M} & \cmd{sec\_ops\_exam} \\ \dirhline
      \dirlink{16}{Exam Traps} & Top 10 HCIP-Datacom-Carrier Cloud Bearer V1.0 Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_ops\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{Carrier Cloud Bearer V1.0 Syllabus Weights (5 Days)}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} K{1.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Curriculum Module} & \hdrtext{Days} & \hdrtext{Primary Exam Focus} \\
      \textbf{Telco Cloud \& SDN} & 1.5D & ETSI MANO, NFVI, NETCONF, OVSDB \\ \tabhline
      \textbf{Key Network Tech} & 1.0D & Spine-Leaf, M-LAG, VXLAN, EVPN \\ \tabhline
      \textbf{Firewall Technology} & 1.0D & Zones, ASPF, NAT, HRP, \cmd{vsys} \\ \tabhline
      \textbf{E2E Deployment} & 1.5D & OpenStack+NCE, DCGW, VNF Traffic \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Target Track: \normalfont Built on \textbf{Carrier Core Technology} + \textbf{Carrier Cloud Bearer} for Telecom Cloud (NFVI / 5GC / IMS) network engineers.}

  \vspace{6pt}
  \sectitle[wireOrange]{Key Telco Cloud Bearer Standards \& Benchmarks}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Technology / Term} & \hdrtext{Telco Cloud Standard} \\
      \textbf{ETSI NFV MANO} & \textbf{NFVO} (Orchestrator) + \textbf{VNFM} + \textbf{VIM} (OpenStack) \\ \tabhline
      \textbf{VNF Forwarding} & \textbf{OVS-DPDK} (kernel bypass) or \textbf{SR-IOV} (NIC VF direct!) \\ \tabhline
      \textbf{FW Default Zones} & Local (100), Trust (85), DMZ (50), Untrust (5) \\ \tabhline
      \textbf{FW HA Protocol} & \textbf{HRP} (Huawei Redundancy Protocol) + VGMP + BFD \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{6pt}
  \sectitle[headerbg]{Shared Monorepo Build Controls (\cmd{common/binder.mk})}
  {%
    \hwTabStyle{7.1}{9.0}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Command} & \hdrtext{Action} \\
      \cmd{make verify} & Lint (\cmd{validate\_tex.py}) + build duplex \& simplex + audit log/pages \\ \tabhline
      \cmd{make} / \cmd{make duplex} & Fast cached simplex (\cmd{main.pdf}) or mirrored duplex (\cmd{main\_duplex.pdf}) \\ \tabhline
      \cmd{make png-audit} & Render 150\,DPI PNGs into \cmd{audit\_png/} for visual inspection \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

MACROS_CCB_P1 = r"""% ==============================================================================
% macros_ccb_p1.tex — Shared hw_tikz Diagrams for Pages 02-08 (Ch 1-4)
% ==============================================================================

% ---- P02: ETSI NFV MANO Architecture (NFVI / VNF / VIM / VNFM / NFVO) -------
\newcommand{\tikzCcbMano}{%
  \cachetikz{ccb-nfv-mano}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Ch 1: Telecom Cloud NFV Reference Architecture (ETSI MANO: NFVO + VNFM + VIM $\leftrightarrow$ NFVI)}

      % Left: VNF + NFVI Stack
      \node[hw box, hw green, minimum width=7.45cm, minimum height=0.52cm] (vnf) at (4.05, 2.26)
        {\textbf{VNFs (Virtualized Network Functions):} v5GC (AMF/SMF/UPF) $\vert$ vIMS $\vert$ vBRAS};
      \node[hw box, hw blue, minimum width=7.45cm, minimum height=0.52cm] (vir) at (4.05, 1.62)
        {\textbf{Virtualization Layer (Hypervisor / K8s):} KVM / OVS-DPDK / SR-IOV / Virtual Storage};
      \node[hw box, hw dark, minimum width=7.45cm, minimum height=0.52cm] (hw) at (4.05, 0.98)
        {\textbf{NFVI Physical Hardware:} x86/ARM Compute $\vert$ \textbf{CloudFabric DCN} $\vert$ Distributed Storage};

      % Right: MANO Stack
      \node[hw box, hw violet, minimum width=4.65cm, minimum height=0.52cm] (nfvo) at (11.10, 2.26)
        {\textbf{NFVO:} E2E Network Service Orch.};
      \node[hw box, hw orange, minimum width=4.65cm, minimum height=0.52cm] (vnfm) at (11.10, 1.62)
        {\textbf{VNFM:} VNF Lifecycle (Scale/Heal)};
      \node[hw box, hw aqua, minimum width=4.65cm, minimum height=0.52cm] (vim) at (11.10, 0.98)
        {\textbf{VIM (OpenStack):} NFVI Resource Mgmt};

      \draw[hw biarr, ceeViolet] (vnf.east) -- (nfvo.west);
      \draw[hw biarr, wireOrange] (vir.east) -- (vnfm.west);
      \draw[hw biarr, fiberAqua!85!black] (hw.east) -- (vim.west);

      \hwNoteStrip[hw blue]{6.90, 0.30}{13.20cm}{\textbf{Cloud Bearer Role:} Connects NFVI compute/storage servers via Spine-Leaf VXLAN \& links VNFs to carrier IP WAN via DCGW!}
    \end{tikzpicture}%
  }%
}

% ---- P03: Telco Cloud DC Physical Planes (Mgmt / Service / Storage) ----------
\newcommand{\tikzCcbNfviPlanes}{%
  \cachetikz{ccb-nfvi-planes}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Ch 1: Telecom Cloud DC Three-Plane Isolation (Management, Service \& Storage) + DCGW}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (p1) at (2.25, 1.72)
        {\textbf{1. Service Plane (VXLAN)}\hwSub{25G/100G Spine-Leaf}\hwSub{VNF East-West \& N-S}\hwSub{M-LAG Server Leafs}};
      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (p2) at (6.90, 1.72)
        {\textbf{2. Storage Plane (Lossless)}\hwSub{Distributed All-Flash}\hwSub{RoCEv2 / iLossless}\hwSub{Zero-Loss Replication}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (p3) at (11.55, 1.72)
        {\textbf{3. OOB Mgmt + DCGW}\hwSub{Dedicated BMC Switch}\hwSub{DCGW (NE8000 / CE)}\hwSub{WAN L3VPN / SRv6}};

      \draw[hw biarr, ceeBlue] (p1.east) -- (p2.west);
      \draw[hw biarr, wireOrange] (p2.east) -- (p3.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Physical vs Logical Isolation:} Carrier Telco Clouds physically separate OOB Management from Service/Storage planes for 99.999\% HA!}
    \end{tikzpicture}%
  }%
}

% ---- P04: SDN Control/Data Separation & iMaster NCE-Fabric -------------------
\newcommand{\tikzCcbSdnArch}{%
  \cachetikz{ccb-sdn-arch}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Ch 2: SDN 3-Layer Architecture in Telecom Cloud (VIM/OpenStack $\to$ NCE-Fabric $\to$ CloudEngine)}

      \node[hw box, hw violet, minimum width=3.15cm, minimum height=1.24cm] (app) at (1.92, 1.72)
        {\textbf{Application / VIM}\hwSub{OpenStack Neutron}\hwSub{FusionSphere VIM}\hwSub{RESTful / ML2 API}};
      \node[hw box, hw blue, minimum width=4.15cm, minimum height=1.24cm] (ctl) at (6.90, 1.72)
        {\textbf{SDN Controller (NCE-Fabric)}\hwSub{Global Logical VPC Model}\hwSub{Digital Twin Pre-Verify}\hwSub{Auto-Maps Intent $\to$ Config}};
      \node[hw dev, hw green, minimum width=3.15cm, minimum height=1.24cm] (fwd) at (11.88, 1.72)
        {Forwarding Plane\hwSub{CloudEngine Spine/Leaf}\hwSub{USG FW / DCGW}\hwSub{Host OVS (Optional)}};

      \draw[hw biarr, ceeViolet, line width=0.90pt] (app.east) -- node[hw lbl, above=1pt, text=ceeViolet] {Northbound} (ctl.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (ctl.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Southbound} (fwd.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{SDN Core Value:} Automates minute-level VNF network provisioning across hundreds of servers without manual CLI!}
    \end{tikzpicture}%
  }%
}

% ---- P05: Core SDN Southbound & Northbound Protocols -------------------------
\newcommand{\tikzCcbSdnProto}{%
  \cachetikz{ccb-sdn-proto}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Ch 3: Core Telecom Cloud SDN Protocols (NETCONF, OVSDB, OpenFlow, BGP EVPN \& RESTful)}

      \node[hw box, hw blue, minimum width=2.55cm, minimum height=1.24cm] (p1) at (1.58, 1.72)
        {\textbf{NETCONF}\hwSub{SSH TCP 830}\hwSub{XML + YANG 1.1}\hwSub{HW Switch Config}};
      \node[hw box, hw orange, minimum width=2.55cm, minimum height=1.24cm] (p2) at (4.24, 1.72)
        {\textbf{OVSDB}\hwSub{RFC 7047 JSON}\hwSub{TCP 6640}\hwSub{OVS Port/Bridge}};
      \node[hw box, hw red, minimum width=2.55cm, minimum height=1.24cm] (p3) at (6.90, 1.72)
        {\textbf{OpenFlow}\hwSub{TCP 6653}\hwSub{Flow Tables}\hwSub{OVS Packet Match}};
      \node[hw box, hw green, minimum width=2.55cm, minimum height=1.24cm] (p4) at (9.56, 1.72)
        {\textbf{BGP EVPN}\hwSub{TCP 179}\hwSub{MAC/IP + VTEP}\hwSub{Distributed Ctrl}};
      \node[hw box, hw aqua, minimum width=2.55cm, minimum height=1.24cm] (p5) at (12.22, 1.72)
        {\textbf{RESTful API}\hwSub{HTTPS 443}\hwSub{JSON CRUD}\hwSub{VIM $\leftrightarrow$ NCE}};

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{Huawei CloudFabric Choice:} Uses \textbf{NETCONF/YANG} + \textbf{BGP EVPN} for Hardware Overlay (avoids OpenFlow controller bottlenecks)!}
    \end{tikzpicture}%
  }%
}

% ---- P06: Spine-Leaf Clos & M-LAG Expert Architecture ------------------------
\newcommand{\tikzCcbClosMlag}{%
  \cachetikz{ccb-clos-mlag}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Ch 4: Spine-Leaf Clos Underlay \& M-LAG Dual-Homing (DFS + Peer-Link + DAD)}

      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.52cm] (sp1) at (2.40, 2.30) {Spine-1 (RR)\hwSub{OSPF / EBGP}};
      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.52cm] (sp2) at (5.60, 2.30) {Spine-2 (RR)\hwSub{L3 ECMP}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.56cm] (la) at (2.40, 1.26) {Leaf1A (Master)\hwSub{DFS Pri 150}};
      \node[hw dev, hw aqua, minimum width=2.25cm, minimum height=0.56cm] (lb) at (5.60, 1.26) {Leaf1B (Backup)\hwSub{Peer-Link + DAD}};
      \foreach \s in {sp1,sp2} {\foreach \l in {la,lb} {\draw[hw link, ceeBlue!75] (\s.south) -- (\l.north);}}
      \draw[hw biarr, withdrawnred] (la.east) -- node[hw lbl, above=1pt, text=withdrawnred] {Peer-Link} (lb.west);

      \node[hw box, hw orange, minimum width=5.65cm, minimum height=1.55cm, align=left] (rl) at (10.65, 1.68)
        {\textbf{Telco Cloud M-LAG Safeguards:}\\
         1. \textbf{Hitless ISSU:} Independent control planes\\
         2. \textbf{Split-Brain Guard:} Peer-Link down + DAD OK\\
         \quad $\Rightarrow$ Backup service ports \cmd{Error-Down}!\\
         3. \textbf{Monitor-Link + OSPF Hold 300s:}\\
         \quad Zero VNF traffic blackhole on failover!};

      \hwNoteStrip[hw green]{6.90, 0.28}{13.20cm}{\textbf{Why M-LAG Beats iStack:} Dual-active server homing with independent upgrades — mandatory for 99.999\% Telco Cloud SLA!}
    \end{tikzpicture}%
  }%
}

% ---- P07: VXLAN Encapsulation, Anycast VTEP & Distributed GW -----------------
\newcommand{\tikzCcbVxlan}{%
  \cachetikz{ccb-vxlan-gw}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Ch 4: VXLAN MAC-in-UDP Encapsulation (+50\,B), Anycast VTEP \& Distributed Gateway}

      % Top: VXLAN Packet Strip
      \node[hw seg, hw muted, minimum width=1.85cm] (h1) at (1.25, 2.24) {Outer Eth\hwSub{14\,B}};
      \node[hw seg, hw blue, minimum width=2.15cm] (h2) at (3.30, 2.24) {Outer IP\hwSub{20\,B (VTEP)}};
      \node[hw seg, hw orange, minimum width=2.25cm] (h3) at (5.55, 2.24) {Outer UDP\hwSub{8\,B (Dst 4789)}};
      \node[hw seg, hw violet, minimum width=2.35cm] (h4) at (7.90, 2.24) {\textbf{VXLAN Hdr}\hwSub{8\,B (24b VNI)}};
      \node[hw seg, hw green, minimum width=4.15cm] (h5) at (11.20, 2.24) {\textbf{Original Inner L2 Frame}\hwSub{Inner Eth + VNF IP + Payload}};

      % Bottom: M-LAG VTEP Rules
      \node[hw box, hw blue, minimum width=6.15cm, minimum height=0.62cm] (r1) at (3.35, 1.12)
        {\textbf{Shared \cmd{LoopBack0}:} Anycast VTEP IP (ECMP to both Leafs!)};
      \node[hw box, hw aqua, minimum width=6.45cm, minimum height=0.62cm] (r2) at (10.25, 1.12)
        {\textbf{Unique \cmd{LoopBack1}:} OSPF RID, DFS Source \& IBGP EVPN Peer!};

      \hwNoteStrip[hw green]{6.90, 0.30}{13.20cm}{\textbf{MTU Rule:} Set Underlay MTU $\ge$ \textbf{9216\,B} (Jumbo) to carry +50\,B VXLAN + GTP-U / Telco frames without fragmentation!}
    \end{tikzpicture}%
  }%
}

% ---- P08: BGP EVPN Control Plane & Symmetric IRB -----------------------------
\newcommand{\tikzCcbEvpn}{%
  \cachetikz{ccb-evpn-irb}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Ch 4: BGP EVPN Control Plane (Type 2/3/5), Symmetric IRB \& ARP Broadcast Suppression}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (e1) at (2.25, 1.72)
        {\textbf{Type 2 (MAC / IP IRB)}\hwSub{L2 MAC + L3 /32 Host}\hwSub{ARP Broadcast Supp.}\hwSub{VM Mobility Seq \#}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (e2) at (6.90, 1.72)
        {\textbf{Type 3 (IMET)}\hwSub{Auto VTEP Discovery}\hwSub{Ingress Replication}\hwSub{BUM Flooding List}};
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=1.24cm] (e3) at (11.55, 1.72)
        {\textbf{Type 5 (IP Prefix)}\hwSub{External WAN / DCGW}\hwSub{Default \cmd{0/0} Route}\hwSub{L3 VNI Symmetric IRB}};

      \draw[hw biarr, ceeBlue] (e1.east) -- (e2.west);
      \draw[hw biarr, ceeViolet] (e2.east) -- (e3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Symmetric IRB:} Both Ingress \& Egress Leafs route in the tenant VRF using the \textbf{L3 VNI} — shortest East-West VNF path!}
    \end{tikzpicture}%
  }%
}
"""

SEC_TELCO_ARCH = r"""% ==============================================================================
% sec_telco_arch.tex — Pages 2-3 [Telco, NFVI]: Ch 1 Telecom Cloud Bearer
% ==============================================================================

% ==============================================================================
% PAGE 2 [Telco]: Ch 1 Telecom Cloud & ETSI NFV MANO Architecture
% ==============================================================================
\pageheader[02 Telco Cloud]{Ch 1: Telecom Cloud Bearer Overview \& ETSI NFV MANO Architecture}{Legacy Hardware Appliance Silos vs NFV Cloudification, ETSI MANO Layers (NFVO / VNFM / VIM) \& Cloud Bearer Role}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{ETSI NFV MANO Reference Architecture (VNF $\leftrightarrow$ NFVI $\leftrightarrow$ MANO)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbMano}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Four Core Components of ETSI NFV Architecture}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NFV Component} & \hdrtext{Exact Role in Telecom Cloud} \\
      \textbf{NFVI} & NFV Infrastructure: physical x86/ARM compute, \textbf{CloudFabric DCN}, storage + virtualization layer (KVM/K8s)! \\ \tabhline
      \textbf{VNF / CNF} & Virtualized / Cloud-Native Network Functions (e.g., 5GC AMF/SMF/UPF, vIMS, vBRAS-CP) running as VMs/Pods! \\ \tabhline
      \textbf{VIM (OpenStack)} & Virtualized Infrastructure Manager: allocates compute, storage \& virtual network resources (via NCE-Fabric ML2)! \\ \tabhline
      \textbf{VNFM \& NFVO} & \textbf{VNFM} manages VNF lifecycle (instantiate/scale/heal); \textbf{NFVO} orchestrates end-to-end network services! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Why Carriers Migrate to Telecom Cloud (NFV)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Telco Driver} & \hdrtext{Cloudification Benefit} \\
      \textbf{Resource Pooling} & Replaces proprietary single-purpose telecom boxes with pooled COTS servers (cuts CAPEX)! \\ \tabhline
      \textbf{Elastic Scaling} & Auto-scales v5GC / vIMS capacity in minutes during peak events (holidays, concerts)! \\ \tabhline
      \textbf{Rapid Rollout} & Software-driven VNF onboarding cuts new 5G service launch from months to days! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [NFVI]: Ch 1 Telecom Cloud DC Planes & DCGW Architecture
% ==============================================================================
\pageheader[03 NFVI Fabric]{Ch 1: Telecom Cloud DC Planes (Mgmt / Service / Storage) \& DCGW}{Three-Plane Network Isolation, Spine-Leaf Fabric Roles, DCGW External Peering \& Carrier-Grade 99.999\% Reliability}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Telecom Cloud DC Three-Plane Isolation \& DCGW Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbNfviPlanes}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Telecom Cloud DC Three Network Planes}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DC Plane} & \hdrtext{Traffic Carried \& Isolation Standard} \\
      \textbf{1. Service Plane} & Carries live VNF signaling (N2/N4) and user-plane (N3/N6) over 25G/100G VXLAN Spine-Leaf! \\ \tabhline
      \textbf{2. Storage Plane} & Carries distributed storage I/O \& replication over dedicated lossless Ethernet (RoCEv2 / iLossless)! \\ \tabhline
      \textbf{3. Mgmt Plane} & Dedicated OOB BMC switch isolating iBMC, OpenStack API \& NCE-Fabric NETCONF from service traffic! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{DCGW (Data Center Gateway) Role in Telco Cloud}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DCGW Function} & \hdrtext{Carrier Border Responsibility} \\
      \textbf{VXLAN $\leftrightarrow$ WAN} & Terminates intra-DC VXLAN / EVPN and bridges to Carrier IP Backbone (MPLS L3VPN / SRv6)! \\ \tabhline
      \textbf{Dual-Homed HA} & Deployed in active-active pairs (NetEngine 8000 / CE16800) with BFD + EBGP to WAN PEs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SDN_PROTO = r"""% ==============================================================================
% sec_sdn_proto.tex — Pages 4-5 [SDN1, SDN2]: Ch 2-3 SDN & Core Protocols
% ==============================================================================

% ==============================================================================
% PAGE 4 [SDN1]: Ch 2 SDN Architecture & iMaster NCE-Fabric
% ==============================================================================
\pageheader[04 SDN Arch]{Ch 2: SDN Architecture \& iMaster NCE-Fabric in Telecom Cloud}{SDN Control/Forwarding Separation, OpenStack/FusionSphere Integration, Hardware vs Software Overlay \& NCE-Fabric Roles}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{SDN 3-Layer Architecture in Telecom Cloud (VIM $\to$ NCE-Fabric $\to$ Fabric)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbSdnArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Hardware Overlay vs Software Overlay vs Hybrid Overlay}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Overlay Mode} & \hdrtext{VTEP Location} & \hdrtext{Telco Cloud Fit \& Performance} \\
      \textbf{Hardware Overlay} & Physical CloudEngine Leaf & \textbf{Best Performance!} Line-rate ASIC, native SR-IOV \& bare-metal! \\ \tabhline
      \textbf{Software Overlay} & Host Hypervisor (OVS-DPDK) & High flexibility, consumes host CPU cores; needs L2 GW for bare-metal! \\ \tabhline
      \textbf{Hybrid Overlay} & Both Leaf + Host OVS & Bridges OVS-based VNFs and SR-IOV/bare-metal VNFs in one VPC! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Three Core Characteristics of SDN}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SDN Feature} & \hdrtext{Telecom Cloud Benefit} \\
      \textbf{1. Control/Data Split} & Centralized NCE-Fabric computes global policy; switches forward at wire speed! \\ \tabhline
      \textbf{2. Centralized Ctrl} & Unified topology, resource pools \& Digital Twin pre-verification across the DC! \\ \tabhline
      \textbf{3. Open APIs} & Northbound RESTful / ML2 APIs automate VNF onboarding from OpenStack/MANO! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 5 [SDN2]: Ch 3 Core SDN Southbound & Northbound Protocols
% ==============================================================================
\pageheader[05 SDN Protos]{Ch 3: Core SDN Protocols (NETCONF, OVSDB, OpenFlow, EVPN \& REST)}{NETCONF/YANG (TCP 830), OVSDB (TCP 6640), OpenFlow (TCP 6653), BGP EVPN Control Plane \& RESTful Northbound APIs}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Core Telecom Cloud SDN Protocol Suite (Southbound \& Northbound)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbSdnProto}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SDN Protocol Comparison Matrix (Ch 3 Exam Favorite!)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} M{1.90cm} M{1.75cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol} & \hdrtext{Port} & \hdrtext{Format} & \hdrtext{Primary Role in Telco Cloud} \\
      \textbf{NETCONF} & SSH 830 & \textbf{XML/YANG} & Atomic config push to CloudEngine \& USG! \\ \tabhline
      \textbf{OVSDB} & TCP 6640 & JSON-RPC & Manages OVS bridges, ports \& VXLAN tunnels! \\ \tabhline
      \textbf{OpenFlow} & TCP 6653 & Binary & Pushes flow-table match/action rules to OVS! \\ \tabhline
      \textbf{BGP EVPN} & TCP 179 & MP-BGP & Distributed VTEP discovery \& MAC/IP sync! \\ \tabhline
      \textbf{RESTful} & HTTPS 443 & \textbf{JSON} & Northbound VIM (OpenStack) $\leftrightarrow$ NCE-Fabric! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Why NETCONF + BGP EVPN Replaces Pure OpenFlow}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Factor} & \hdrtext{Architectural Advantage} \\
      \textbf{No Controller SPOF} & With BGP EVPN, if NCE-Fabric goes offline, switches keep learning MACs \& forwarding VNF traffic! \\ \tabhline
      \textbf{Atomic Transactions} & NETCONF supports \cmd{candidate} datastore, \cmd{<validate>}, and instant rollback on error! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_KEY_NET = r"""% ==============================================================================
% sec_key_net.tex — Pages 6-8 [Clos, VXLAN, EVPN]: Ch 4 Key Network Tech
% ==============================================================================

% ==============================================================================
% PAGE 6 [Clos]: Ch 4 Spine-Leaf Clos & M-LAG Dual-Homing
% ==============================================================================
\pageheader[06 Clos \& M-LAG]{Ch 4: Spine-Leaf Clos Underlay \& M-LAG Dual-Homing}{L3 ECMP Spine-Leaf Underlay (OSPF / EBGP), M-LAG DFS Sync, Peer-Link Unidirectional Isolation, DAD \& Hitless ISSU}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Spine-Leaf Clos Underlay \& M-LAG Split-Brain Safeguards}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbClosMlag}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{M-LAG vs iStack / CSS in Telecom Cloud DCs}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{iStack / CSS} & \hdrtext{M-LAG (Telco Cloud Std!)} \\
      \textbf{Control Plane} & Single shared control plane & \textbf{Independent control planes} (no fate sharing!) \\ \tabhline
      \textbf{Software Upgrade} & Service interruption on reboot & \textbf{Hitless ISSU} (upgrade 1 Leaf at a time!) \\ \tabhline
      \textbf{Split-Brain Guard} & MAD detection & \textbf{DAD heartbeat} $\to$ Backup \cmd{Error-Down}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Underlay Routing Choice: OSPF vs EBGP}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Underlay IGP/BGP} & \hdrtext{Best Telco Cloud Fit} \\
      \textbf{OSPF Area 0 (P2P)} & Fast, simple single-PoD underlay; pair with \cmd{ospf peer hold-max-cost timer 300000} for M-LAG! \\ \tabhline
      \textbf{EBGP Underlay} & Hyperscale multi-PoD Telco Clouds (unique ASN per Leaf pair, shared ASN on Spines)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [VXLAN]: Ch 4 VXLAN Encapsulation, Anycast VTEP & Distributed GW
% ==============================================================================
\pageheader[07 VXLAN Core]{Ch 4: VXLAN Encapsulation, Anycast VTEP \& Distributed Gateway}{RFC 7348 MAC-in-UDP (+50B / UDP 4789), 24-Bit VNI (16.7M), Shared LoopBack0 VTEP vs Unique LoopBack1 RID \& Jumbo MTU}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{VXLAN MAC-in-UDP Encapsulation (+50\,B) \& M-LAG Anycast VTEP}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbVxlan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{VXLAN Key Architectural Advantages for Telco Cloud}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{VXLAN Capability} & \hdrtext{Value for Virtualized VNFs} \\
      \textbf{16.7M Tenant VNIs} & 24-bit VNI breaks the 4,094 VLAN ceiling for multi-tenant 5GC / IMS / Enterprise slices! \\ \tabhline
      \textbf{Live VNF Migration} & Stretches L2 across L3 Spine-Leaf fabric so VNFs migrate across racks without changing IP/MAC! \\ \tabhline
      \textbf{Spine ECMP Entropy} & Hash of inner 5-tuple into outer UDP Source Port load-balances VNF flows evenly across all Spines! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Centralized vs Distributed VXLAN Gateway}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Gateway Model} & \hdrtext{Telco Cloud Impact} \\
      \textbf{Centralized GW} & L3 \cmd{Vbdif} on Spine/Border only — East-West VNF traffic hairpins up to Spine! \\ \tabhline
      \textbf{Distributed GW} & Anycast \cmd{Vbdif} on every Server Leaf — optimal shortest East-West VNF routing + linear ARP scale! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 8 [EVPN]: Ch 4 BGP EVPN Control Plane & Symmetric IRB
% ==============================================================================
\pageheader[08 EVPN Control]{Ch 4: BGP EVPN Control Plane (Type 2/3/5) \& Symmetric IRB}{MP-BGP EVPN Route Types 2, 3 \& 5, L2 VNI vs L3 VNI Symmetric IRB Routing, ARP Broadcast Suppression \& Unique RDs}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{BGP EVPN Control Plane (Type 2 / 3 / 5) \& Symmetric IRB}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCcbEvpn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{BGP EVPN Route Types in CloudFabric Telco DCs}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.95cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Type} & \hdrtext{Route Name} & \hdrtext{Exact Role in VXLAN Overlay} \\
      \textbf{Type 2} & \textbf{MAC / IP Adv} & Advertises VNF MAC (L2) + Host /32 IP (IRB L3) + ARP Suppression! \\ \tabhline
      \textbf{Type 3} & \textbf{IMET} & Auto-discovers remote VTEPs \& builds Ingress Replication BUM lists! \\ \tabhline
      \textbf{Type 5} & \textbf{IP Prefix Route} & Advertises external subnets (\cmd{0/0}) from Border Leaf / DCGW! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Critical EVPN Control-Plane Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{EVPN Rule} & \hdrtext{Why It Matters in Production} \\
      \textbf{Unique RDs} & Assign unique RDs to LeafA vs LeafB in an M-LAG pair so Spine RRs reflect BOTH paths! \\ \tabhline
      \textbf{ARP Suppression} & Local Leaf answers ARP Requests from Type 2 cache — eliminates VXLAN broadcast storms! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phase 2 (Pages 09-16) so 16-page build passes ----------
MACROS_CCB_P2 = "% macros_ccb_p2.tex — Populated in Phase 2 (Pages 09-16)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in Phase 2.}}\n"
    )


SEC_FW_SEC = "\n\\clearpage\n\n".join([
    make_stub_page(9, "FW Security", "Ch 5: Firewall Fundamentals — Security Zones, ASPF \\& Policies", "Phase 2 Pending"),
    make_stub_page(10, "NAT \\& HRP", "Ch 5: Firewall NAT (SNAT/DNAT/Server-Map) \\& HRP Dual-System HA", "Phase 2 Pending"),
    make_stub_page(11, "vsys \\& SFC", "Ch 5: Multi-Tenant Virtual Firewalls (vsys) \\& SFC VAS Steering", "Phase 2 Pending"),
])

SEC_E2E_DEPLOY = "\n\\clearpage\n\n".join([
    make_stub_page(12, "E2E Cloud I", "Ch 6: E2E Cloud Bearer I — OpenStack / FusionSphere + NCE-Fabric", "Phase 2 Pending"),
    make_stub_page(13, "E2E Cloud II", "Ch 6: E2E Cloud Bearer II — North-South DCGW Egress \\& Multi-DC DCI", "Phase 2 Pending"),
    make_stub_page(14, "E2E Cloud III", "Ch 6: E2E Cloud Bearer III — VNF Onboarding, SR-IOV/DPDK \\& Verify", "Phase 2 Pending"),
])

SEC_OPS_EXAM = "\n\\clearpage\n\n".join([
    make_stub_page(15, "Cloud O\\&M", "Telco Cloud O\\&M: FabricInsight Telemetry, Digital Twin \\& Faults", "Phase 2 Pending"),
    make_stub_page(16, "Exam Traps", "Top 10 HCIP-Datacom-Carrier Cloud Bearer V1.0 Exam Traps", "Phase 2 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_ccb_p1.tex": MACROS_CCB_P1,
    "macros_ccb_p2.tex": MACROS_CCB_P2,
    "sec_telco_arch.tex": SEC_TELCO_ARCH,
    "sec_sdn_proto.tex": SEC_SDN_PROTO,
    "sec_key_net.tex": SEC_KEY_NET,
    "sec_fw_sec.tex": SEC_FW_SEC,
    "sec_e2e_deploy.tex": SEC_E2E_DEPLOY,
    "sec_ops_exam.tex": SEC_OPS_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-08)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
