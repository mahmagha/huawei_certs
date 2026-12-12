#!/usr/bin/env python3
r"""
gen_dcn_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-07)
Huawei HCIP-Data Center Network V1.0 (H12-881)
20 Pages (10 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-dcn
    cd ~/Projects/huawei/binders/hcip-dcn
    python3 gen_dcn_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Data Center Network V1.0 (H12-881) Field \& Exam Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Data Center Network V1.0 (H12-881) Quick Reference}
\newcommand{\hwBinderRev}{HCIP-Data Center Network V1.0 (H12-881) Field \& Exam Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/DCArch,3/DCIT1,4/DCIT2,5/SLB,6/MLAG1,7/MLAG2,8/VXLAN1,9/VXLAN2,10/EVPN,%
  11/Micro,12/Lossls,13/CldFab,14/Underl,15/RackLs,16/CmpInt,17/DCI,18/FabIns,19/DCOps,20/DCPlan%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Data Center Network V1.0 (H12-881)
EXPECTED_PAGES := 20
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Data Center Network V1.0 (H12-881) Field & Exam Binder
% 20 Pages (10 Duplex A4 Landscape Sheets) | Shared common/ Monorepo Engine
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

\input{macros_dc_mlag}
\input{macros_vxlan_sec}
\input{macros_fab_ops}

\begin{document}

\input{sec_index}         % Pg 01 [Idx] Clickable 20-sheet directory, CloudEngine stack & defaults
\clearpage
\input{sec_dc_found}      % Pg 02-04 [DCArch, DCIT1, DCIT2] Spine-Leaf, Cabling, Virt, Cloud/AI
\clearpage
\input{sec_slb_mlag}      % Pg 05-07 [SLB, MLAG1, MLAG2] SLB/GSLB & M-LAG Tech + Lab 1
\clearpage
\input{sec_vxlan_dcn}     % Pg 08-10 [VXLAN1-2, EVPN] DCN VXLAN, Anycast VTEP & EVPN (Lab 2)
\clearpage
\input{sec_sec_lossless}  % Pg 11-12 [Micro, Lossls] Microsegmentation, SFC & Lossless Network
\clearpage
\input{sec_cloudfabric}   % Pg 13-17 [CldFab, Underl, RackLs, CmpInt, DCI] CloudFabric (Lab 3) & DCI
\clearpage
\input{sec_dcn_ops}       % Pg 18-20 [FabIns, DCOps, DCPlan] FabricInsight (Lab 4), O&M & Design

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 20-Sheet Directory & H12-881 Defaults
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Data Center Network V1.0 (H12-881) Field \& Exam Reference Binder}{Clickable 20-Sheet Directory, CloudFabric Lab Hardware Stack (CE8861 / CE6857 / USG6650E), DCN Defaults \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 20-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.8}{8.5}{1.44}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.42cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core H12-881 Topics, CloudFabric Labs \& CE VRP CLI} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 20-sheet directory, 4-lab stack, DCN defaults \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{DC Architecture} & Spine-Leaf Clos, Server/Service/Border Leaf, ToR/EoR/MoR, PoD, CE & \dombadge{ceeBlue}{ARCH} & \cmd{sec\_dc\_found} \\ \dirhline
      \dirlink{3}{Server Virt} & Type 1/2 Hypervisor, CPU Rings, VA$\to$PA$\to$MA, KVM/Xen, vSwitch & \dombadge{ceeBlue}{DC IT} & \cmd{sec\_dc\_found} \\ \dirhline
      \dirlink{4}{Cloud / AI / HPC} & OpenStack (Nova/Cinder/Neutron), K8s vs VM, Storage, FLOPS, AI & \dombadge{ceeBlue}{DC IT} & \cmd{sec\_dc\_found} \\ \grprule
      \dirlink{5}{SLB \& GSLB} & L3/L4/L7 SLB algorithms (RR/LC/Hash), DNS-based Multi-DC GSLB & \dombadge{ceeGreen}{LB} & \cmd{sec\_slb\_mlag} \\ \dirhline
      \dirlink{6}{M-LAG Principles} & DFS Group, Peer-Link, DAD, V-STP, Split-Brain \& Consistency Check & \dombadge{ceeGreen}{M-LAG} & \cmd{sec\_slb\_mlag} \\ \dirhline
      \dirlink{7}{M-LAG Lab 1 CLI} & Lab 1: Dual-Homed Servers, Monitor-Link (60\,s) \& Fault Simulation & \dombadge{ceeGreen}{LAB 1} & \cmd{sec\_slb\_mlag} \\ \grprule
      \dirlink{8}{DCN VXLAN Core} & Spine-Leaf NVO overlay, Live VM migration, BD/L2VNI/L3VNI, NVE & \dombadge{ceeViolet}{VXLAN} & \cmd{sec\_vxlan\_dcn} \\ \dirhline
      \dirlink{9}{Dist GW + M-LAG} & Shared Anycast VTEP (\cmd{LoopBack0}), Unique RID (\cmd{LoopBack1}), IRB & \dombadge{ceeViolet}{VXLAN} & \cmd{sec\_vxlan\_dcn} \\ \dirhline
      \dirlink{10}{EVPN Lab 2 CLI} & Lab 2: Spine RRs, Type 2/3/5, Border Leaf Egress \& \cmd{service tunnel} & \dombadge{ceeViolet}{LAB 2} & \cmd{sec\_vxlan\_dcn} \\ \grprule
      \dirlink{11}{Microseg \& SFC} & EPG Microsegmentation (IP/MAC/VM) \& SFC VAS Chaining (PBR/NSH) & \dombadge{withdrawnred}{SEC} & \cmd{sec\_sec\_lossless} \\ \dirhline
      \dirlink{12}{Lossless DCN} & 5-Layer iLossless: PFC/Deadlock, AI ECN/NPCC, RoCEv2, iNoF & \dombadge{withdrawnred}{AI NET} & \cmd{sec\_sec\_lossless} \\ \grprule
      \dirlink{13}{CloudFabric Arch} & iMaster NCE-Fabric, VPC/Logical SW/Rtr/FW, NETCONF XML/YANG & \dombadge{wireOrange}{FABRIC} & \cmd{sec\_cloudfabric} \\ \dirhline
      \dirlink{14}{Underlay Labs} & Lab 3.1 Manual (\cmd{hold-max-cost 300s}, FW \cmd{vsys}) vs Lab 3.2 Auto ZTP & \dombadge{wireOrange}{LAB 3} & \cmd{sec\_cloudfabric} \\ \dirhline
      \dirlink{15}{Rack Leasing} & Lab 3.3 CloudFabric Rack Leasing Solution (Tenant VPC + FW VAS) & \dombadge{wireOrange}{LAB 3} & \cmd{sec\_cloudfabric} \\ \dirhline
      \dirlink{16}{Compute Interwk} & Lab 3.4 Computing Interworking: FusionCompute VRM / OpenStack & \dombadge{wireOrange}{LAB 3} & \cmd{sec\_cloudfabric} \\ \dirhline
      \dirlink{17}{Multi-DC DCI} & Multi-Site Active-Active DC, EVPN DCI (VXLAN-to-VXLAN / SRv6) & \dombadge{fiberAqua}{DCI} & \cmd{sec\_cloudfabric} \\ \grprule
      \dirlink{18}{FabricInsight} & Lab 4: Telemetry ($<1$\,s), NetStream, 1-3-5 AI O\&M \& Path Trace & \dombadge{wireBrown}{LAB 4} & \cmd{sec\_dcn\_ops} \\ \dirhline
      \dirlink{19}{DCN O\&M / Tshoot} & Digital Twin Verification, M-LAG/VXLAN/EVPN/FW Fault Trees & \dombadge{wireBrown}{O\&M} & \cmd{sec\_dcn\_ops} \\ \dirhline
      \dirlink{20}{DCN Design/Exam} & Spine-Leaf Oversubscription, Sizing, HA Rules \& Top H12-881 Traps & \dombadge{headerbg}{DESIGN} & \cmd{sec\_dcn\_ops} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{H12-881 V1.0 4-Lab CloudFabric Stack}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.85cm} K{1.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Lab Module} & \hdrtext{Focus} & \hdrtext{Core Experimental Deliverables} \\
      \textbf{Lab 1: M-LAG} & CLI & DFS Group, Peer-Link, V-STP, Monitor-Link \\ \tabhline
      \textbf{Lab 2: VXLAN} & CLI & Anycast VTEP M-LAG + EVPN Dist GW + Border \\ \tabhline
      \textbf{Lab 3: CloudFabric} & NCE+CLI & Manual/Easy Underlay, Rack Lease, Compute \\ \tabhline
      \textbf{Lab 4: O\&M} & Insight & FabricInsight Telemetry \& AI Fault Locating \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{V1.0 Lab Hardware: \normalfont \textbf{2$\times$ CE8861} (Spine) + \textbf{6$\times$ CE6857} (Leaf) + \textbf{2$\times$ USG6650E} (FW \cmd{vsys}) + \textbf{iMaster NCE-Fabric} + \textbf{FabricInsight} + \textbf{FusionCompute 8.3}.}

  \vspace{6pt}
  \sectitle[wireOrange]{DCN High-Frequency Defaults \& Rules (CloudEngine)}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Technology / Parameter} & \hdrtext{Exact Rule / Default on CloudEngine} \\
      \textbf{L3 Main-IF Prep} & \cmd{vlan reserved for main-interface 3800 to 3999} before \cmd{undo portswitch}! \\ \tabhline
      \textbf{M-LAG + OSPF Hold} & \cmd{ospf peer hold-max-cost timer 300000} (240\,s M-LAG Up + 60\,s sync!) \\ \tabhline
      \textbf{M-LAG VTEP Plan} & \textbf{Shared \cmd{LoopBack0}} (Anycast VTEP) + \textbf{Unique \cmd{LoopBack1}} (RID / DFS)! \\ \tabhline
      \textbf{Cabinet / PoD} & Standard rack = \textbf{42U} ($1\text{U}=4.445$\,cm); ToR vs MoR vs EoR \\ \tabhline
      \textbf{Server Utilization} & Bare metal: \textbf{5\%--30\%} $\to$ Virtualized cluster: \textbf{$>60\%$!} \\ \tabhline
      \textbf{Telemetry vs SNMP} & Telemetry push: \textbf{$T < 1$\,s} vs SNMP pull: $T > 5$\,min \\ \tabbottomrule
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

MACROS_DC_MLAG = r"""% ==============================================================================
% macros_dc_mlag.tex — Shared hw_tikz Diagrams for Pages 02-07 (Arch/IT/SLB/MLAG)
% ==============================================================================

% ---- P02: Spine-Leaf Clos Fabric, Leaf Roles & ToR/MoR/EoR Cabling -----------
\newcommand{\tikzDcnArch}{%
  \cachetikz{dcn-spine-leaf-arch}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Spine-Leaf Clos Architecture & 3 Leaf Roles
      \hwPane{0.00, 0.00}{7.20, 3.05}{ceeBlue}{Spine-Leaf Clos Architecture (L3 Full-Mesh ECMP + VXLAN Overlay)}

      \node[hw dev, hw blue, minimum width=1.85cm, minimum height=0.52cm] (sp1) at (2.15, 2.30) {Spine-1 (CE8861)\hwSub{High-Speed L3 / RR}};
      \node[hw dev, hw blue, minimum width=1.85cm, minimum height=0.52cm] (sp2) at (5.05, 2.30) {Spine-2 (CE8861)\hwSub{High-Speed L3 / RR}};

      \node[hw dev, hw green, minimum width=1.95cm, minimum height=0.56cm] (lf1) at (1.28, 1.18) {Server Leaf\hwSub{Compute / VMs}};
      \node[hw dev, hw violet, minimum width=1.95cm, minimum height=0.56cm] (lf2) at (3.60, 1.18) {Service Leaf\hwSub{L4--L7 VAS (FW/LB)}};
      \node[hw dev, hw orange, minimum width=1.95cm, minimum height=0.56cm] (lf3) at (5.92, 1.18) {Border Leaf\hwSub{WAN / Internet Exit}};

      \foreach \s in {sp1,sp2} {
        \foreach \l in {lf1,lf2,lf3} {
          \draw[hw link, ceeBlue!80] (\s.south) -- (\l.north);
        }
      }

      \hwNoteStrip[hw blue]{3.60, 0.34}{6.70cm}{\textbf{Clos Rules:} Full-mesh Leaf$\leftrightarrow$Spine; zero Leaf$\leftrightarrow$Leaf horizontal links (except M-LAG peer-link); Spine=SFU, Leaf=LPU!}

      % Right Pane: ToR vs MoR vs EoR Cabling
      \hwPane{7.50, 0.00}{13.80, 3.05}{wireOrange}{DC Integrated Cabling: ToR vs MoR vs EoR (42U Racks)}

      \node[hw box, hw green, minimum width=1.80cm, minimum height=1.35cm] (tor) at (8.62, 1.66)
        {\textbf{ToR}\hwSub{Top of Rack}\hwSub{Short Cables}\hwSub{Cloud DC Def!}};
      \node[hw box, hw aqua, minimum width=1.80cm, minimum height=1.35cm] (mor) at (10.65, 1.66)
        {\textbf{MoR}\hwSub{Middle of Row}\hwSub{Balanced Cable}\hwSub{Central SW}};
      \node[hw box, hw muted, minimum width=1.80cm, minimum height=1.35cm] (eor) at (12.68, 1.66)
        {\textbf{EoR}\hwSub{End of Row}\hwSub{Heavy Cabling}\hwSub{Legacy DC}};

      \hwNoteStrip[hw orange]{10.65, 0.34}{5.80cm}{\textbf{PoD:} Modular physical partition (Compute+Storage+Net).}
    \end{tikzpicture}%
  }%
}

% ---- P03: Server Virtualization (Type 1 vs Type 2) & Memory VA->PA->MA -------
\newcommand{\tikzServerVirt}{%
  \cachetikz{dcn-server-virt}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Type 1 Bare-Metal vs Type 2 Hosted
      \hwPane{0.00, 0.00}{6.75, 3.05}{ceeBlue}{Hypervisor (VMM): Type 1 (Bare-Metal) vs Type 2 (Hosted)}

      % Type 1 Stack
      \node[hw box, hw green, minimum width=2.70cm, minimum height=0.40cm] (t1v) at (1.65, 2.28) {\textbf{VM1 / VM2} (App + Guest OS)};
      \node[hw box, hw blue, minimum width=2.70cm, minimum height=0.44cm] (t1h) at (1.65, 1.72) {\textbf{Type 1 Hypervisor}\hwSub{KVM / ESXi / FusionSphere}};
      \node[hw box, hw dark, minimum width=2.70cm, minimum height=0.40cm] (t1p) at (1.65, 1.14) {\textbf{Server Hardware}};

      % Type 2 Stack
      \node[hw box, hw orange, minimum width=2.70cm, minimum height=0.38cm] (t2v) at (5.05, 2.34) {\textbf{VM} (Guest OS) $\vert$ App};
      \node[hw box, hw violet, minimum width=2.70cm, minimum height=0.36cm] (t2h) at (5.05, 1.88) {\textbf{Type 2 Hypervisor}};
      \node[hw box, hw muted, minimum width=2.70cm, minimum height=0.36cm] (t2o) at (5.05, 1.44) {\textbf{Host OS} (Win / Linux)};
      \node[hw box, hw dark, minimum width=2.70cm, minimum height=0.34cm] (t2p) at (5.05, 1.02) {\textbf{Server Hardware}};

      \hwNoteStrip[hw blue]{3.38, 0.34}{6.25cm}{Type 1 runs directly on hardware (Enterprise DC standard); Type 2 is for labs!}

      % Right Pane: Memory Virtualization (VA -> PA -> MA) & vSwitch
      \hwPane{7.05, 0.00}{13.80, 3.05}{ceeViolet}{Memory Address Translation (\cmd{VA $\to$ PA $\to$ MA}) \& Server vSwitch}

      \node[hw box, hw blue, minimum width=1.65cm, minimum height=0.68cm] (va) at (8.10, 1.98) {\textbf{Guest VA}\hwSub{VM Virtual}\hwSub{Starts at 0}};
      \node[hw box, hw violet, minimum width=1.65cm, minimum height=0.68cm] (pa) at (10.42, 1.98) {\textbf{Guest PA}\hwSub{Guest OS}\hwSub{Maps VA$\to$PA}};
      \node[hw box, hw green, minimum width=1.75cm, minimum height=0.68cm] (ma) at (12.70, 1.98) {\textbf{Machine MA}\hwSub{Hypervisor}\hwSub{Maps PA$\to$MA}};

      \draw[hw arr, ceeBlue] (va.east) -- (pa.west);
      \draw[hw arr, ceeViolet] (pa.east) -- (ma.west);

      \node[hw box, hw aqua, minimum width=6.20cm, minimum height=0.46cm] (vs) at (10.42, 1.05)
        {\textbf{Server Network Virt:} VMs $\leftrightarrow$ \textbf{vSwitch / OVS / DVS} $\leftrightarrow$ Physical NIC $\leftrightarrow$ ToR Leaf};

      \hwNoteStrip[hw violet]{10.42, 0.34}{6.25cm}{\textbf{CPU Rings:} Ring 0 = Privileged (Hypervisor); Ring 3 = User Apps.}
    \end{tikzpicture}%
  }%
}

% ---- P04: OpenStack Resource Pools & Containers vs VMs -----------------------
\newcommand{\tikzCloudContainer}{%
  \cachetikz{dcn-cloud-k8s}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: OpenStack Core Architecture
      \hwPane{0.00, 0.00}{6.75, 3.05}{ceeBlue}{OpenStack Cloud OS Architecture (Nova / Cinder / Neutron)}

      \node[hw box, hw violet, minimum width=6.10cm, minimum height=0.44cm] (cmp) at (3.38, 2.34)
        {\textbf{Cloud Management Platform (CMP):} Tenant Portal, Billing, Multi-Cloud};
      \node[hw box, hw blue, minimum width=1.88cm, minimum height=0.62cm] (nv) at (1.28, 1.54) {\textbf{Nova}\hwSub{Compute Pool}\hwSub{(Hypervisor)}};
      \node[hw box, hw green, minimum width=1.88cm, minimum height=0.62cm] (cn) at (3.38, 1.54) {\textbf{Cinder}\hwSub{Block Storage}\hwSub{(SAN / SDS)}};
      \node[hw box, hw orange, minimum width=1.88cm, minimum height=0.62cm] (nt) at (5.48, 1.54) {\textbf{Neutron}\hwSub{Network Pool}\hwSub{(NCE-Fabric)}};

      \draw[hw arr, ceeViolet] (cmp.south) -- (nv.north);
      \draw[hw arr, ceeViolet] (cmp.south) -- (cn.north);
      \draw[hw arr, ceeViolet] (cmp.south) -- (nt.north);

      \hwNoteStrip[hw blue]{3.38, 0.44}{6.25cm}{\textbf{Note:} OpenStack orchestrates resource pools via Hypervisors, SDS \& SDN Controllers!}

      % Right Pane: VM vs Container Architecture
      \hwPane{7.05, 0.00}{13.80, 3.05}{ceeGreen!85!black}{VM (Hardware Virt) vs Container (OS-Level Shared Kernel)}

      \node[hw box, hw orange, minimum width=2.80cm, minimum height=1.55cm] (vm) at (8.75, 1.66)
        {\textbf{Virtual Machine}\hwSub{App + Bins/Libs}\hwSub{\textbf{Full Guest OS} (Heavy)}\hwSub{Hypervisor (Hardware)}\hwSub{Strong Isolation, Slow Boot}};
      \node[hw box, hw green, minimum width=2.85cm, minimum height=1.55cm] (ct) at (12.10, 1.66)
        {\textbf{Container (Docker/K8s)}\hwSub{App + Bins/Libs}\hwSub{\textbf{NO Guest OS!}}\hwSub{Container Engine + Host OS}\hwSub{Shared Kernel, ms Boot!}};

      \draw[hw biarr, headerbg] (vm.east) -- node[hw lbl, above=1pt, text=headerbg] {vs} (ct.west);

      \hwNoteStrip[hw green]{10.42, 0.34}{6.25cm}{\textbf{Container Platforms:} Kubernetes (K8s), Docker Swarm, Apache Mesos.}
    \end{tikzpicture}%
  }%
}

% ---- P05: Multi-DC DNS GSLB + Intra-DC SLB 6-Step Flow -----------------------
\newcommand{\tikzSlbGslb}{%
  \cachetikz{dcn-slb-gslb}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Multi-DC Load Balancing: DNS-Based GSLB (Inter-DC) + SLB (Intra-DC) 6-Step Workflow}

      \node[hw dev, hw orange, minimum width=1.65cm, minimum height=0.60cm] (usr) at (1.12, 1.68) {Client User\hwSub{HTTPS Req}};
      \node[hw dev, hw blue, minimum width=1.80cm, minimum height=0.60cm] (dns) at (4.15, 2.24) {Local DNS\hwSub{NS Forward}};
      \node[hw dev, hw violet, minimum width=2.05cm, minimum height=0.60cm] (gslb) at (7.65, 2.24) {GSLB (Smart DNS)\hwSub{Health Sync DC-A/B}};
      \node[hw dev, hw green, minimum width=2.10cm, minimum height=0.62cm] (slb) at (7.65, 1.08) {DC-A SLB (Active)\hwSub{VIP: 192.168.1.100}};
      \node[hw box, hw aqua, minimum width=2.45cm, minimum height=1.18cm] (srv) at (12.15, 1.66)
        {\textbf{Backend Servers}\hwSub{.10 (Web 1)}\hwSub{.11 (Web 2)}\hwSub{.12 (Web 3)}};

      \draw[hw biarr, ceeBlue] (usr.north east) -- node[hw lbl, above=1pt, sloped, text=ceeBlue] {1. Query / 4. VIP} (dns.west);
      \draw[hw biarr, ceeViolet] (dns.east) -- node[hw lbl, above=1pt, text=ceeViolet] {2. Fwd / 3. Best VIP} (gslb.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (usr.south east) -- node[hw lbl, below=1pt, text=ceeGreen!80!black] {5. Access Optimal DC-A VIP} (slb.west);
      \draw[hw arr, fiberAqua!85!black, line width=0.90pt] (slb.east) -- node[hw lbl, below=1pt, sloped, text=fiberAqua!85!black] {6. RR / LC / Hash} (srv.west);
      \draw[hw dasharr, ceeViolet] (gslb.south) -- node[hw lbl, right=1pt, text=ceeViolet] {Health Check} (slb.north);

      \hwNoteStrip[hw green]{6.90, 0.30}{13.20cm}{\textbf{Layers:} L3 (IP/Router ECMP) $\vert$ L4 (IP+Port: LVS/HAProxy) $\vert$ L7 (HTTP URL/Cookie: Nginx/HAProxy/Hardware ADC).}
    \end{tikzpicture}%
  }%
}

% ---- P06: M-LAG Architecture (DFS, Peer-Link, DAD & Dual-Active Failover) ----
\newcommand{\tikzMlagArch}{%
  \cachetikz{dcn-mlag-arch}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: M-LAG Logical & Physical Architecture
      \hwPane{0.00, 0.00}{6.75, 3.05}{ceeGreen!85!black}{M-LAG Dual-Homed Architecture (DFS Group + Peer-Link + DAD)}

      \node[hw dev, hw blue, minimum width=1.95cm, minimum height=0.62cm] (la) at (1.55, 2.08) {Leaf1A (Master)\hwSub{DFS Pri 150}\hwSub{V-STP Virtual Bridge}};
      \node[hw dev, hw aqua, minimum width=1.95cm, minimum height=0.62cm] (lb) at (5.20, 2.08) {Leaf1B (Backup)\hwSub{DFS Pri 100}\hwSub{Sync MAC/ARP/IGMP}};
      \node[hw dev, hw orange, minimum width=2.45cm, minimum height=0.52cm] (sv) at (3.38, 0.96) {Server / FW / AR\hwSub{LACP Bond (Sees 1 Switch!)}};

      \draw[hw biarr, ceeBlue, line width=1.0pt] ([yshift=0.14cm]la.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Peer-Link (Eth-Trunk0)} ([yshift=0.14cm]lb.west);
      \draw[hw biarr, withdrawnred, dashed, line width=0.80pt] ([yshift=-0.16cm]la.east) -- node[hw lbl, below=1pt, text=withdrawnred] {DAD Heartbeat (L3)} ([yshift=-0.16cm]lb.west);
      \draw[hw link, ceeGreen!80!black, line width=0.85pt] (la.south) -- node[hw lbl, left=2pt, text=ceeGreen!80!black] {M-LAG 1} (sv.north west);
      \draw[hw link, ceeGreen!80!black, line width=0.85pt] (lb.south) -- node[hw lbl, right=2pt, text=ceeGreen!80!black] {M-LAG 1} (sv.north east);

      \hwNoteStrip[hw green]{3.38, 0.28}{6.25cm}{Independent control planes $\Rightarrow$ \textbf{Hitless ISSU upgrade} (vs iStack)!}

      % Right Pane: Peer-Link Failure (Split-Brain) & Traffic Isolation Rule
      \hwPane{7.05, 0.00}{13.80, 3.05}{withdrawnred}{M-LAG Anti-Loop Rule \& Peer-Link Failure (DAD Action)}

      \node[hw box, hw blue, minimum width=2.85cm, minimum height=1.22cm] (r1) at (8.70, 1.72)
        {\textbf{Unidirectional Isolation}\hwSub{Traffic arriving on}\hwSub{\textbf{Peer-Link} is NEVER}\hwSub{sent out M-LAG ports!}\hwSub{(Prevents L2 Loops!)}};
      \node[hw box, hw red, minimum width=2.95cm, minimum height=1.22cm] (r2) at (12.08, 1.72)
        {\textbf{Peer-Link Down + DAD OK}\hwSub{Backup enters \cmd{Error-Down}}\hwSub{on all ports EXCEPT}\hwSub{Peer-Link / Mgmt / DAD}\hwSub{(Master keeps forwarding!)}};

      \draw[hw arr, withdrawnred] (r1.east) -- (r2.west);

      \hwNoteStrip[hw red]{10.42, 0.34}{6.25cm}{If Peer-Link AND DAD both fail $\to$ Peer is dead; surviving node stays Master!}
    \end{tikzpicture}%
  }%
}

% ---- P07: M-LAG Lab 1 Topology & Monitor-Link Uplink Failover ----------------
\newcommand{\tikzMlagLabOne}{%
  \cachetikz{dcn-mlag-lab1}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Lab 1: M-LAG Dual-Homing + Monitor-Link Uplink-Downlink Association (\cmd{recover-time 60})}

      \node[hw dev, hw violet, minimum width=2.65cm, minimum height=0.56cm] (sp) at (6.90, 2.34)
        {Spine1 (OSPF Area 0)\hwSub{Loop1: 10.6.140.2/32 (Ext Test)}};

      \node[hw dev, hw blue, minimum width=3.15cm, minimum height=0.66cm] (la) at (3.25, 1.46)
        {Leaf1A (Master — 10.6.140.4)\hwSub{Vlanif1300/1301 (Anycast MAC)}\hwSub{Monitor-Link: 10GE1/0/1 $\to$ 47/48}};
      \node[hw dev, hw green, minimum width=3.15cm, minimum height=0.66cm] (lb) at (10.55, 1.46)
        {Leaf1B (Backup — 10.6.140.5)\hwSub{Vlanif1300/1301 (Same MAC)}\hwSub{Takes 100\% Traffic on Fault!}};

      \node[hw box, hw orange, minimum width=2.85cm, minimum height=0.44cm] (vm1) at (3.65, 0.58)
        {\textbf{VM1} (VLAN 1300: \cmd{.10.1}) $\vert$ M-LAG 1};
      \node[hw box, hw aqua, minimum width=2.85cm, minimum height=0.44cm] (vm2) at (10.15, 0.58)
        {\textbf{VM2} (VLAN 1301: \cmd{.20.1}) $\vert$ M-LAG 2};

      \draw[hw dasharr, withdrawnred, line width=0.90pt] (sp.south west) -- node[hw lbl, left=2pt, text=withdrawnred] {10GE1/0/1 ($\times$ Down!)} (la.north);
      \draw[hw link, ceeGreen!80!black, line width=0.95pt] (sp.south east) -- node[hw lbl, right=2pt, text=ceeGreen!80!black] {Active Uplink} (lb.north);
      \draw[hw biarr, ceeBlue] (la.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Peer-Link Eth-Trunk0} node[hw lbl, below=1pt, text=headerbg] {10GE1/0/11--12} (lb.west);
      \draw[hw dasharr, withdrawnred] (la.south) -- (vm1.north);
      \draw[hw link, ceeGreen!80!black] (lb.south) -- (vm2.north);
      \draw[hw link, ceeGreen!80!black] (lb.south west) -- (vm1.north east);

      \hwNoteStrip[hw blue]{6.90, 0.20}{13.20cm}{\textbf{Why Monitor-Link?} When Leaf1A's uplink fails, Monitor-Link shuts downlines \cmd{47/48} $\to$ VM instantly shifts to Leaf1B; waits \textbf{60\,s} on recovery for OSPF!}
    \end{tikzpicture}%
  }%
}
"""

SEC_DC_FOUND = r"""% ==============================================================================
% sec_dc_found.tex — Pages 2-4 [DCArch, DCIT1, DCIT2]: DCN Arch & IT Tech
% ==============================================================================

% ==============================================================================
% PAGE 2 [DCArch]: Data Center & Spine-Leaf Network Architecture
% ==============================================================================
\pageheader[02 DC Architecture]{Data Center \& Spine-Leaf Network Architecture, Cabling \& Hardware}{DC 3-System Stack, Spine-Leaf Clos Roles, Underlay/Overlay/VPC, ToR/MoR/EoR Cabling, Equipment Modules, PoD \& CloudEngine Series}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Spine-Leaf Clos Architecture, Leaf Roles \& DC Integrated Cabling}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzDcnArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Spine-Leaf Fabric Roles \& Underlay / Overlay / VPC Layers}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DCN Entity} & \hdrtext{Exact Function in Huawei CloudFabric Spine-Leaf} \\
      \textbf{Spine Node} & Backbone L3 IP forwarding core (acts like SFU of a giant distributed switch); expands to 4+ Spines (limited by Leaf uplink count) or 3-tier Clos! \\ \tabhline
      \textbf{Server Leaf} & Connects virtualized/bare-metal servers to the VXLAN fabric (ToR access). \\ \tabhline
      \textbf{Service Leaf} & Connects L4--L7 \textbf{VAS} devices (Firewalls, Load Balancers, IPS) to fabric. \\ \tabhline
      \textbf{Border Leaf} & Connects DC fabric to external WAN / Internet / DCI routers (often co-deployed with Service Leaf in midsize DCs!). \\ \tabhline
      \textbf{Underlay vs Overlay} & \textbf{Underlay}: physical IPv4 L3 fabric (OSPF/EBGP, unaware of tenant routes). \textbf{Overlay}: VXLAN logical tunnels carrying isolated tenant \textbf{VPCs} (security domains)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{DC Physical Partitioning: Modules, PoD \& Switch Evolution}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Physical Concept} & \hdrtext{Planning Standard \& Trade-Offs} \\
      \textbf{Equipment Modules} & Divided by function \& power density (High/Med/Low): \textbf{Network}, \textbf{Storage} (SAN/NAS), \textbf{Open Server}, \textbf{Testing}, and \textbf{Internet / Extranet} (high-security DMZ!). \\ \tabhline
      \textbf{PoD (Point of Delivery)} & Modular DC building block integrating compute + storage + network (e.g., 4 Spines + 48 ToR Leafs in large DC, or 1--2 rows in midsize DC). \\ \tabhline
      \textbf{ToR vs MoR vs EoR} & \textbf{ToR} (42U rack top): minimal cable clutter, standard for Cloud DCs. \textbf{EoR}: centralized switch cabinet at row end, heavy cable runs. \textbf{MoR}: compromise at row middle. \\ \tabhline
      \textbf{DC Switch Phases} & P1 (2000--06): FE/GE $\to$ P2 (06--12): GE/10GE $\to$ P3 (12--20+): 10G/25G/40G access + 100G/400G uplinks! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Huawei CloudEngine (CE) Data Center Switch Portfolio}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Switch Series} & \hdrtext{Target Role in CloudFabric DCs} \\
      \textbf{CE16800 / CE12800} & Modular chassis Spine/Core switches (high-speed AI-ready forwarding). \\ \tabhline
      \textbf{CE9800 / 8800 / 6800 / 5800} & Fixed high-density Spine/Leaf ToR switches (Lab: CE8861 Spine, CE6857 Leaf!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [DCIT1]: Server Virtualization — Compute, Memory, I/O, Storage & Net
% ==============================================================================
\pageheader[03 Server Virt]{Data Center IT I: Server Virtualization (Compute, Memory, I/O, Storage \& Net)}{Type 1 vs Type 2 Hypervisors, CPU Rings 0--3, VA$\to$PA$\to$MA Memory Mapping, I/O Virtualization Modes, Storage Pools \& vSwitches}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Type 1 vs Type 2 Hypervisors, Memory Translation \& Server vSwitch}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzServerVirt}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Compute Virtualization Mechanics (CPU, Memory \& I/O)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Resource Layer} & \hdrtext{Technical Mechanism \& Modes} \\
      \textbf{CPU Rings (0--3)} & Ring 0 = highest privilege (Hypervisor / OS kernel); Ring 3 = user apps. Guest OS \textbf{sensitive instructions} are intercepted and scheduled by the Hypervisor (VMM)! \\ \tabhline
      \textbf{Memory (VA$\to$PA$\to$MA)} & Guest OS maps VM Virtual Address (\textbf{VA}) $\to$ Guest Physical Address (\textbf{PA}); Hypervisor maps \textbf{PA} $\to$ real Host Machine Address (\textbf{MA}) so every VM sees contiguous RAM starting at 0! \\ \tabhline
      \textbf{I/O Virtualization} & \textbf{Full Virt}: software emulation (slow). \textbf{Para-Virt}: privileged \textbf{Domain 0} runs drivers (Xen). \textbf{Hardware-Assisted}: mainstream! Guest driver accesses smart NIC (SR-IOV) directly! \\ \tabhline
      \textbf{Mainstream VMMs} & \textbf{Open-Source}: \textbf{KVM} (Linux kernel + QEMU I/O, dominant!) \& \textbf{Xen} (Dom0/DomU). \textbf{Closed-Source}: \textbf{Huawei FusionSphere}, \textbf{VMware ESXi}, \textbf{MS Hyper-V}. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Storage Virtualization vs Compute Virtualization}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Comparison} & \hdrtext{Key Architectural Difference (Exam Favorite!)} \\
      \textbf{Compute Virt} & \textbf{Divides} 1 physical server's CPU/RAM into many smaller isolated VMs (raises utilization from 5--30\% $\to$ $>60\%$!). \\ \tabhline
      \textbf{Storage Virt} & \textbf{Aggregates} disparate HDD/SSD/SAN arrays into ONE unified storage pool, shielding physical disk differences from VMs via SCSI/iSCSI/NFS! \\ \tabhline
      \textbf{Cluster Mgmt} & Platforms like \textbf{Huawei FusionCompute VRM}, \textbf{VMware vCenter}, and \textbf{MS System Center} manage live VM migration, DRS, and VM HA! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{IT vs Network Engineer View of "Network Virtualization"}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Perspective} & \hdrtext{Technologies Included} \\
      \textbf{IT Engineer} & In-server \textbf{vSwitch / Open vSwitch (OVS) / DVS}, Bridge, NAT — connects VMs inside/across servers with L2 VLAN, QoS \& port mirroring! \\ \tabhline
      \textbf{Network Engineer} & Switch/fabric virtualization: \textbf{iStack / CSS}, \textbf{M-LAG}, \textbf{VS / vsys} (virtual systems), and \textbf{VXLAN} overlay fabrics! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 4 [DCIT2]: Cloud Computing, OpenStack, Containers, Storage, HPC & AI
% ==============================================================================
\pageheader[04 Cloud / AI / HPC]{Data Center IT II: OpenStack, Containers, Storage Types, HPC \& AI Networks}{OpenStack (Nova/Cinder/Neutron), Containers vs VMs (K8s), Block/File/Object \& Distributed Storage, HPC FLOPS \& AI Network Requirements}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{OpenStack Cloud OS Components \& VM vs Container Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCloudContainer}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Enterprise Storage Taxonomy (Block vs File vs Object)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Storage Type} & \hdrtext{Typical Device / Proto} & \hdrtext{Target Enterprise Data Center Scenario} \\
      \textbf{Block Storage} & Disk arrays / SAN (FC/iSCSI) & Ultra-high I/O structured databases (Oracle, banking core!). \\ \tabhline
      \textbf{File Storage} & NAS / FTP / NFS / CIFS & LAN file sharing, video editing, animation rendering, HPC parallel FS. \\ \tabhline
      \textbf{Object Storage} & Distributed x86 servers (HTTP/S3) & Massive unstructured capacity: VOD, surveillance video, static web, archive! \\ \tabhline
      \textbf{Cent vs Dist} & Mainframe Array (PB) vs Cluster (EB) & Centralized = simple, controller bottleneck; \textbf{Distributed} = scale-out x86 nodes, EB-level elasticity! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{HPC Power Measurement \& AI Computing Network Demands}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Domain} & \hdrtext{Key Formulas, Elements \& Network Demands} \\
      \textbf{HPC Metrics} & Measured in \textbf{FLOPS} ($10^3$ K $\to$ $10^{12}$ T $\to$ $10^{15}$ P $\to$ $10^{18}$ E $\to$ $10^{21}$ Z FLOPS).\\
      & $\text{HPL Efficiency} = R_{\text{max}} / R_{\text{peak}}$ ($R_{\text{peak}} = \text{Freq} \times \text{FLOP/cycle} \times \text{Cores}$). \\ \tabhline
      \textbf{AI 4 Elements} & \textbf{Data}, \textbf{Algorithm}, \textbf{Computing Power}, and \textbf{Scenario}. Hierarchy: AI (1950) $\supset$ Machine Learning (1980) $\supset$ Deep Learning (2010). \\ \tabhline
      \textbf{AI Network Needs} & Model-parallel training exchanges huge gradient shards across 100G/400G clusters $\Rightarrow$ demands \textbf{zero packet loss}, \textbf{incast traffic control}, fast congestion control, and balanced ECMP! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{OpenStack + CMP Integration Summary}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Component} & \hdrtext{Core Function} \\
      \textbf{OpenStack Core} & \textbf{Nova} (compute), \textbf{Cinder} (block storage), \textbf{Neutron} (network $\to$ integrates with \textbf{iMaster NCE-Fabric} via ML2 plugin!). \\ \tabhline
      \textbf{Container Orch.} & \textbf{Kubernetes (K8s)} dominates cluster scheduling, auto-scaling, service discovery, and canary/gray upgrades! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SLB_MLAG = r"""% ==============================================================================
% sec_slb_mlag.tex — Pages 5-7 [SLB, MLAG1, MLAG2]: SLB/GSLB & M-LAG (Lab 1)
% ==============================================================================

% ==============================================================================
% PAGE 5 [SLB]: Server Load Balancing (SLB) & Global Server Load Balancing (GSLB)
% ==============================================================================
\pageheader[05 SLB \& GSLB]{Data Center Load Balancing: Intra-DC SLB \& Multi-DC DNS GSLB}{L3/L4/L7 Load Balancing Taxonomy, Round-Robin/Least-Conn/Hash/Weight Algorithms, Virtual/Floating IP \& 6-Step GSLB Workflow}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Multi-DC DNS-Based GSLB \& Intra-DC SLB 6-Step Traffic Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSlbGslb}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SLB Classification (Layers 3 / 4 / 7) \& Scheduling Algorithms}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Layer / Algorithm} & \hdrtext{Typical Tech} & \hdrtext{Forwarding Criteria \& Ideal Use Case} \\
      \textbf{Layer 3 SLB} & Routers / ECMP & Balances strictly by IP address (VIP / OpenStack Floating IP); fastest, no app awareness. \\ \tabhline
      \textbf{Layer 4 SLB} & LVS / HAProxy / ADC & Balances by \textbf{IP + TCP/UDP Port}; high throughput, supports NAT/DR/Tunnel modes. \\ \tabhline
      \textbf{Layer 7 SLB} & Nginx / HAProxy / ADC & Terminates HTTP/HTTPS; routes by \textbf{URL, Host, Cookie} (richest control, highest CPU!). \\ \tabhline
      \textbf{4 Core Algorithms} & RR / LC / Hash / Wgt & \textbf{Round-Robin} (cyclic), \textbf{Least Connections} (smart for uneven sessions), \textbf{Hash} (session persistence by Src IP), \textbf{Weighted Random} (heterogeneous servers!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{GSLB (Global Server Load Balancing) 6-Step Resolution Logic}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.70cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{DNS-Based GSLB Sequence Across Multi-Region DCs} \\
      \textbf{1} & User browser queries Local DNS server for \cmd{www.huawei.com}. \\ \tabhline
      \textbf{2} & Authoritative DNS NS record delegates resolution to the \textbf{GSLB} device. \\ \tabhline
      \textbf{3} & GSLB checks synchronized DC health status \& proximity policy $\to$ picks optimal DC's \textbf{SLB VIP} (e.g., Active DC-A)! \\ \tabhline
      \textbf{4} & Local DNS returns the chosen SLB VIP to the client. \\ \tabhline
      \textbf{5--6} & Client connects to DC-A's SLB VIP $\to$ SLB distributes the request to a healthy backend server! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{SLB Deployment Modes (Inline vs Bypass / One-Arm)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Deployment} & \hdrtext{Design Trade-Off in CloudFabric DCs} \\
      \textbf{Inline (Series)} & All traffic crosses LB (simple return path, potential bottleneck/SPOF). \\ \tabhline
      \textbf{Bypass (One-Arm)} & LB attaches to \textbf{Service Leaf} via M-LAG; SFC/PBR steers only target flows to LB (Huawei DC standard!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [MLAG1]: M-LAG Principles, DFS, Peer-Link, DAD & Failover Mechanics
% ==============================================================================
\pageheader[06 M-LAG Principles]{M-LAG Architecture: DFS Group, Peer-Link, DAD, V-STP \& Failure Modes}{Device-Level Active-Active Dual-Homing, Independent Control Planes vs iStack, Unidirectional Isolation, Split-Brain DAD \& Consistency Checks}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{M-LAG Architecture (DFS + Peer-Link + DAD) \& Split-Brain Handling}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMlagArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core M-LAG Components \& Operational Rules}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{M-LAG Element} & \hdrtext{Exact Role on CloudEngine Switches} \\
      \textbf{DFS Group} & \textbf{Dynamic Fabric Service}: pairs two ToR switches via a shared \cmd{dfs-group 1}; negotiates \textbf{Master/Backup} (highest \cmd{priority}, def 100 $\to$ smallest System MAC) and syncs MAC, ARP, IGMP \& LACP state! \\ \tabhline
      \textbf{Peer-Link} & Dedicated L2 Eth-Trunk (\cmd{peer-link 1}, $\ge 2$ links) carrying DFS sync packets + cross-switch backup data traffic when one access/uplink fails. \\ \tabhline
      \textbf{DAD (Dual-Active)} & Independent L3 heartbeat link (usually management \cmd{MEth0/0/0} or L3 Spine path): detects \textbf{Peer-Link failure vs Peer dead} to prevent split-brain! \\ \tabhline
      \textbf{V-STP (\cmd{stp v-stp})} & Virtualizes both M-LAG switches into ONE STP root/bridge ID (alternative: Root-Bridge mode with identical manual Bridge ID!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{M-LAG vs Traditional Stacking (iStack / CSS)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{iStack / CSS} & \hdrtext{M-LAG (Cloud DC Standard!)} \\
      \textbf{Control Plane} & Single shared control plane (1 bug crashes both!) & \textbf{Independent control planes} (high fault isolation!) \\ \tabhline
      \textbf{OS Upgrade} & Full stack reboot (service outage!) & \textbf{Hitless upgrade}: upgrade Backup, then Master! \\ \tabhline
      \textbf{Hardware Match} & Strict model/version match & Flexible; supports independent management IPs \\ \tabhline
      \textbf{Complexity} & Simple single CLI & Requires config consistency (checked automatically!) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[withdrawnred]{M-LAG Consistency Check — 6 Failure Codes (Lab 1 Output!)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Code} & \hdrtext{Exact Consistency-Check Error (\cmd{display dfs-group node 1 m-lag brief})} \\
      \textbf{1} & VLAN-to-port membership mismatch between LeafA \& LeafB \\ \tabhline
      \textbf{2 / 3} & STP configuration mismatch (2) or STP port priority mismatch (3) \\ \tabhline
      \textbf{4 / 5} & LACP mode mismatch (4) or M-LAG parameter mismatch (5) \\ \tabhline
      \textbf{6} & Number of M-LAG member ports mismatch (non-fatal warning) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [MLAG2]: M-LAG Lab 1 Configuration, Monitor-Link & Fault Verification
% ==============================================================================
\pageheader[07 M-LAG Lab 1 CLI]{M-LAG Implementation Playbook: Dual-Homing \& Monitor-Link (Lab 1)}{Reserved Main-IF VLANs, DFS/Peer-Link/V-STP CLI, Identical Anycast Vlanif Gateway MAC, Monitor-Link Uplink Protection \& Fault Verification}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Lab 1 Topology: M-LAG Dual-Homing \& Monitor-Link Failover}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMlagLabOne}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{M-LAG Fault Scenario Matrix (Verified in Lab 1)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Simulated Fault} & \hdrtext{Exact Data-Plane Behavior \& ARP Table Proof} \\
      \textbf{1. Access Link Down} & Shutdown \cmd{10GE1/0/47} on Leaf1A $\to$ VM1 shifts to Leaf1B via LACP with 0\% ping loss; Leaf1A's ARP for VM1 automatically points to \cmd{Eth-Trunk0} (Peer-Link)! \\ \tabhline
      \textbf{2. Uplink Down (With Monitor-Link)} & Shutdown \cmd{10GE1/0/1} on Leaf1A $\to$ \textbf{Monitor-Link} forces downlinks \cmd{47/48} Down $\to$ VM1/VM2 shift cleanly to Leaf1B's active uplink! \\ \tabhline
      \textbf{3. Uplink Recovers} & \cmd{undo shutdown 10GE1/0/1} $\to$ Monitor-Link holds downlinks Down for \textbf{\cmd{timer recover-time 60} (60\,s)} so OSPF fully reconverges BEFORE traffic returns! \\ \tabhline
      \textbf{4. Anycast Vlanif} & Both Leaf1A \& Leaf1B configure identical \cmd{Vlanif1300} IP (\cmd{.10.254/24}) + manual \cmd{mac-address 0000-5e00-0101} so VMs forward active-active through either Leaf! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Complete CloudEngine M-LAG + Monitor-Link CLI (Lab 1 — Leaf1A)}
  {%
    \hwTabStyle{7.0}{8.9}{1.31}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact CloudEngine FM6857 Commands} \\
      \textbf{1. Prep \& L3 IF} & \cmd{system-view immediately}\newline
        \cmd{vlan reserved for main-interface 3800 to 3999}\newline
        \cmd{[10GE1/0/1] undo portswitch} $\vert$ \cmd{ip address 192.168.140.6 30} \\ \tabhline
      \textbf{2. DFS + V-STP} & \cmd{stp mode rstp} $\vert$ \cmd{stp v-stp enable}\newline
        \cmd{dfs-group 1} $\to$ \cmd{source ip 10.6.140.4} $\vert$ \cmd{priority 150} \\ \tabhline
      \textbf{3. Peer-Link} & \cmd{int Eth-Trunk0} $\to$ \cmd{trunkport 10GE 1/0/11 to 1/0/12}\newline
        \cmd{mode lacp-static} $\vert$ \cmd{peer-link 1} \\ \tabhline
      \textbf{4. Server M-LAG} & \cmd{int Eth-Trunk1} $\to$ \cmd{trunkport 10GE 1/0/47}\newline
        \cmd{port link-type trunk} $\vert$ \cmd{undo port trunk allow-pass vlan 1}\newline
        \cmd{mode lacp-static} $\vert$ \cmd{dfs-group 1 m-lag 1} \\ \tabhline
      \textbf{5. Monitor-Link} & \cmd{monitor-link group 1} $\to$ \cmd{port 10GE1/0/1 uplink}\newline
        \cmd{port 10GE1/0/47 downlink 1} $\vert$ \cmd{port 10GE1/0/48 downlink 2}\newline
        \cmd{timer recover-time 60} \\ \tabhline
      \textbf{6. Verify} & \cmd{display dfs-group 1 m-lag} $\vert$ \cmd{display dfs-group node 1 m-lag brief} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 08-20) so 20-page build passes -----
MACROS_VXLAN_SEC = "% macros_vxlan_sec.tex — Populated in Phase 2 (Pages 08-13)\n"
MACROS_FAB_OPS = "% macros_fab_ops.tex — Populated in Phase 3 (Pages 14-20)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_VXLAN_DCN = "\n\\clearpage\n\n".join([
    make_stub_page(8, "DCN VXLAN Core", "DCN VXLAN I: Spine-Leaf NVO Fabric \\& Live VM Migration", "Phase 2 Pending"),
    make_stub_page(9, "Dist GW + M-LAG", "DCN VXLAN II: M-LAG Anycast VTEP \\& Distributed Gateway Architecture", "Phase 2 Pending"),
    make_stub_page(10, "EVPN Lab 2 CLI", "DCN VXLAN III: BGP EVPN Distributed Gateway \\& Border Leaf Egress (Lab 2)", "Phase 2 Pending"),
])

SEC_SEC_LOSSLESS = "\n\\clearpage\n\n".join([
    make_stub_page(11, "Microseg \\& SFC", "DCN Security \\& VAS: Microsegmentation (EPG) \\& Service Function Chaining", "Phase 2 Pending"),
    make_stub_page(12, "Lossless DCN", "Intelligent Lossless Network: 5-Layer Architecture, PFC, AI ECN \\& iNoF", "Phase 2 Pending"),
])

SEC_CLOUDFABRIC = "\n\\clearpage\n\n".join([
    make_stub_page(13, "CloudFabric Arch", "Huawei CloudFabric Solution: iMaster NCE-Fabric, Logical VPC \\& NETCONF", "Phase 2 Pending"),
    make_stub_page(14, "Underlay Labs", "CloudFabric Underlay: Manual Prep (Lab 3.1) vs Automatic Easy Mode (Lab 3.2)", "Phase 3 Pending"),
    make_stub_page(15, "Rack Leasing", "CloudFabric Rack Leasing Solution: Multi-Tenant VPC \\& FW vsys (Lab 3.3)", "Phase 3 Pending"),
    make_stub_page(16, "Compute Interwk", "CloudFabric Computing Interworking: FusionCompute VRM \\& OpenStack (Lab 3.4)", "Phase 3 Pending"),
    make_stub_page(17, "Multi-DC DCI", "Multi-DC Interconnection (DCI): Active-Active DC \\& EVPN DCI Architecture", "Phase 3 Pending"),
])

SEC_DCN_OPS = "\n\\clearpage\n\n".join([
    make_stub_page(18, "FabricInsight", "iMaster NCE-FabricInsight: Telemetry, AI Analytics \\& 1-3-5 O\\&M (Lab 4)", "Phase 3 Pending"),
    make_stub_page(19, "DCN O\\&M / Tshoot", "DCN O\\&M, Digital Twin Verification \\& M-LAG / VXLAN / EVPN Fault Trees", "Phase 3 Pending"),
    make_stub_page(20, "DCN Design/Exam", "Data Center Network Planning, Sizing, HA Rules \\& Top H12-881 Exam Traps", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_dc_mlag.tex": MACROS_DC_MLAG,
    "macros_vxlan_sec.tex": MACROS_VXLAN_SEC,
    "macros_fab_ops.tex": MACROS_FAB_OPS,
    "sec_dc_found.tex": SEC_DC_FOUND,
    "sec_slb_mlag.tex": SEC_SLB_MLAG,
    "sec_vxlan_dcn.tex": SEC_VXLAN_DCN,
    "sec_sec_lossless.tex": SEC_SEC_LOSSLESS,
    "sec_cloudfabric.tex": SEC_CLOUDFABRIC,
    "sec_dcn_ops.tex": SEC_DCN_OPS,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-07)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
