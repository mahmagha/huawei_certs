#!/usr/bin/env python3
r"""
gen_ensd_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-08)
Huawei HCIP-Datacom-Enterprise Network Solution Design V1.0 (H12-861)
16 Pages (8 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-ensd
    cd ~/Projects/huawei/binders/hcip-ensd
    python3 gen_ensd_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-Enterprise Network Solution Design V1.0 (H12-861) Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-Enterprise Network Solution Design V1.0 (H12-861)}
\newcommand{\hwBinderRev}{HCIP-Datacom-ENSD V1.0 (H12-861) Field \& Exam Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/EntArch,3/IndScen,4/NCE,5/CampDes,6/WANDes,7/SDWDes,8/DCNDes,%
  9/SecDes,10/RelDes,11/IPv6Des,12/Meth,13/FinCase,14/EduCase,15/GovPwr,16/Exam%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom-ENSD V1.0 (H12-861)
EXPECTED_PAGES := 16
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom-Enterprise Network Solution Design V1.0 (H12-861)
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

\input{macros_ensd_p1}
\input{macros_ensd_p2}

\begin{document}

\input{sec_index}      % Pg 01 [Idx] Clickable 16-sheet directory, NCE map & Make
\clearpage
\input{sec_ent_ind}    % Pg 02-03 [EntArch, IndScen] Enterprise 4-Domain Arch & 4 Industries
\clearpage
\input{sec_nce_camp}   % Pg 04-05 [NCE, CampDes] iMaster NCE Suite & Campus Design
\clearpage
\input{sec_wan_dcn}    % Pg 06-08 [WANDes, SDWDes, DCNDes] WAN, SD-WAN & DCN Design
\clearpage
\input{sec_cross_des}  % Pg 09-11 [SecDes, RelDes, IPv6Des] Security, HA & IPv6+ Design
\clearpage
\input{sec_cases}      % Pg 12-14 [Meth, FinCase, EduCase] Methodology, Finance & Edu Cases
\clearpage
\input{sec_gov_exam}   % Pg 15-16 [GovPwr, Exam] Gov/Power Case & H12-861 Exam Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 16-Sheet Directory & ENSD Reference
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-Enterprise Network Solution Design V1.0 (H12-861) Binder}{Clickable 16-Sheet Directory, iMaster NCE 5-Controller Matrix, Cross-Domain Design Scope \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 16-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{7.0}{8.8}{1.48}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.25cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core H12-861 Design Domains, Architectures \& Cases} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 16-sheet directory, NCE 5-controller map \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Enterprise Arch} & 4-Domain Enterprise Net (WAN/MAN/Campus/DCN) \& Financial Zones & \dombadge{ceeBlue}{ARCH} & \cmd{sec\_ent\_ind} \\ \dirhline
      \dirlink{3}{Industry Scen.} & Education (CERNET), Finance, Railway (CTC/RBC) \& Electric Power & \dombadge{ceeBlue}{IND} & \cmd{sec\_ent\_ind} \\ \grprule
      \dirlink{4}{iMaster NCE} & 5 NCE Controllers, Manage+Control+Analyze+AI Autonomous Driving & \dombadge{ceeViolet}{NCE} & \cmd{sec\_nce\_camp} \\ \dirhline
      \dirlink{5}{Campus Design} & CloudCampus 3 Pillars, Scale Tiers, 6 WLAN Modes, NAC \& L2 Sec & \dombadge{ceeGreen}{CAMPUS} & \cmd{sec\_nce\_camp} \\ \grprule
      \dirlink{6}{IP WAN Design} & Intelligent IP WAN: SRv6, iFIT, FlexE Slicing \& Path Navigation & \dombadge{wireOrange}{IP WAN} & \cmd{sec\_wan\_dcn} \\ \dirhline
      \dirlink{7}{SD-WAN Design} & Hybrid WAN, App-ID Steering, A-FEC, Cloud Breakout \& Multi-Site & \dombadge{wireOrange}{SD-WAN} & \cmd{sec\_wan\_dcn} \\ \dirhline
      \dirlink{8}{DCN Design} & CloudFabric Spine-Leaf, Full-Ethernet RoCEv2, AI Lossless \& O\&M & \dombadge{fiberAqua}{DCN} & \cmd{sec\_wan\_dcn} \\ \grprule
      \dirlink{9}{E2E Security} & Access NAC/IPSG/MACsec, Perimeter USG, DCN Microseg \& vsys & \dombadge{withdrawnred}{SEC} & \cmd{sec\_cross\_des} \\ \dirhline
      \dirlink{10}{HA Reliability} & 4-Layer HA: Eth-Trunk/BFD, iStack/M-LAG, VRRP/FRR, NCE Cluster & \dombadge{withdrawnred}{HA} & \cmd{sec\_cross\_des} \\ \dirhline
      \dirlink{11}{IPv6+ Evolution} & Dual-Stack Migration, SRv6, Network Slicing \& Full-Ethernet AI & \dombadge{ceeViolet}{IPv6+} & \cmd{sec\_cross\_des} \\ \grprule
      \dirlink{12}{Design Method} & 5-Step Methodology: Survey $\to$ HLD $\to$ LLD $\to$ Sizing $\to$ Cutover & \dombadge{wireBrown}{METH} & \cmd{sec\_cases} \\ \dirhline
      \dirlink{13}{Finance Case} & Financial Two-City 3-Center Dual-Plane WAN + Multi-Zone DCN & \dombadge{wireBrown}{CASE} & \cmd{sec\_cases} \\ \dirhline
      \dirlink{14}{Education Case} & Higher-Ed Multi-Service Virtualized Campus + Education MAN & \dombadge{wireBrown}{CASE} & \cmd{sec\_cases} \\ \grprule
      \dirlink{15}{Gov \& Power} & e-Government Extranet (SRv6) \& Electric Power FlexE Slicing & \dombadge{wireBrown}{CASE} & \cmd{sec\_gov\_exam} \\ \dirhline
      \dirlink{16}{H12-861 Traps} & Cross-Domain Solution Selection Matrix \& Top H12-861 Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_gov\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeViolet]{Huawei iMaster NCE 5-Controller Domain Map}
  {%
    \hwTabStyle{7.2}{9.2}{1.40}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.85cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Controller Product} & \hdrtext{Target Enterprise Network Domain} \\
      \textbf{iMaster NCE-Campus} & Enterprise Campus Networks (LAN + WLAN + Branch) \\ \tabhline
      \textbf{iMaster NCE-Fabric} & Data Center Networks (CloudFabric Spine-Leaf / VXLAN) \\ \tabhline
      \textbf{iMaster NCE-WAN} & Enterprise SD-WAN Multi-Branch Interconnection \\ \tabhline
      \textbf{iMaster NCE-IP} & Enterprise \& Carrier IP Bearer WAN (SR-MPLS / SRv6) \\ \tabhline
      \textbf{iMaster NCE-T} & Optical / WAN Transmission Networks (WDM / OTN) \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Exam Quiz Key: \normalfont \textbf{iMaster NCE-Fabric} = DC; \textbf{NCE-Campus} = Campus; \textbf{NCE-WAN} = SD-WAN; \textbf{NCE-IP} = IP WAN; \textbf{NCE-T} = Optical Transport!}

  \vspace{6pt}
  \sectitle[wireOrange]{Key Industry & Technology Benchmarks (ENSD)}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Domain / Metric} & \hdrtext{Design Benchmark} \\
      \textbf{DC Full-Ethernet} & FC (32G) $\to$ \textbf{RoCEv2 (400G)}; PCIe/IB $\to$ Ethernet; HDD $\to$ SSD/NVMe \\ \tabhline
      \textbf{Intra-City Dual-DC} & $>70$\,km distance; traditional Ethernet suffers 0.2--0.3\% loss! \\ \tabhline
      \textbf{Campus Scale} & Small $<200$ $\vert$ Mid $200$--$2000$ $\vert$ Large $>2000$ terminals \\ \tabhline
      \textbf{Cloud Traffic Shift} & Enterprise egress traffic rose from 20\% (2016) $\to$ \textbf{80\%} (2020+) \\ \tabbottomrule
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

MACROS_ENSD_P1 = r"""% ==============================================================================
% macros_ensd_p1.tex — Shared hw_tikz Diagrams for Pages 02-08 (ENSD Phase 1)
% ==============================================================================

% ---- P02: 4-Domain Enterprise Network Architecture (WAN/MAN/Campus/DCN) ------
\newcommand{\tikzEntFourDomain}{%
  \cachetikz{ensd-ent-4domain}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{End-to-End Enterprise Data Communications Architecture (WAN + MAN + Campus + DCN + E2E Security)}

      \node[hw box, hw green, minimum width=2.85cm, minimum height=1.24cm] (cm) at (1.72, 1.72)
        {\textbf{1. Campus Network}\hwSub{Office / School / Mall}\hwSub{Core / Agg / Access}\hwSub{Wired + Wi-Fi + IoT}};
      \node[hw box, hw aqua, minimum width=2.85cm, minimum height=1.24cm] (mn) at (5.16, 1.72)
        {\textbf{2. Enterprise MAN}\hwSub{Metro Core + Agg}\hwSub{Interconnects City}\hwSub{Campuses \& Branches}};
      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.24cm] (wn) at (8.60, 1.72)
        {\textbf{3. Enterprise WAN}\hwSub{National / Provincial}\hwSub{Private Line / MPLS}\hwSub{SD-WAN / SRv6}};
      \node[hw box, hw violet, minimum width=2.85cm, minimum height=1.24cm] (dc) at (12.04, 1.72)
        {\textbf{4. Enterprise DCN}\hwSub{Spine-Leaf + VXLAN}\hwSub{Prod / Test / DMZ}\hwSub{Compute + Storage}};

      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (cm.east) -- (mn.west);
      \draw[hw biarr, fiberAqua!85!black, line width=0.90pt] (mn.east) -- (wn.west);
      \draw[hw biarr, wireOrange, line width=0.90pt] (wn.east) -- (dc.west);

      \hwNoteStrip[hw red]{6.90, 0.34}{13.20cm}{\textbf{E2E Security Blanket:} Security (NAC, Firewall Zones, IPsec/MACsec, Microsegmentation) spans ALL 4 domains end-to-end!}
    \end{tikzpicture}%
  }%
}

% ---- P03: 4 Typical Industry Network Architectures ---------------------------
\newcommand{\tikzIndustryScen}{%
  \cachetikz{ensd-industry-4}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Four Typical Enterprise Industry Network Architectures (Education, Finance, Railway \& Electric Power)}

      \node[hw box, hw blue, minimum width=3.05cm, minimum height=1.42cm] (i1) at (1.82, 1.72)
        {\textbf{1. Education}\hwSub{CERNET Backbone}\hwSub{Education MAN}\hwSub{Higher-Ed / K-12}\hwSub{Smart Classroom/AR}};
      \node[hw box, hw green, minimum width=3.05cm, minimum height=1.42cm] (i2) at (5.20, 1.72)
        {\textbf{2. Finance}\hwSub{Two-City 3-Center}\hwSub{2-Net (Prod vs OA)}\hwSub{or 1-Net Converged}\hwSub{FW Cross-Zone}};
      \node[hw box, hw orange, minimum width=3.05cm, minimum height=1.42cm] (i3) at (8.60, 1.72)
        {\textbf{3. Railway}\hwSub{Backbone + Regional}\hwSub{HQ = Agg (No Transit)}\hwSub{CTC / RBC / PIS}\hwSub{GSM-R Dual-Homed}};
      \node[hw box, hw red, minimum width=3.05cm, minimum height=1.42cm] (i4) at (11.98, 1.72)
        {\textbf{4. Electric Power}\hwSub{2 Physical Nets:}\hwSub{Dispatching Net}\hwSub{+ Integrated Data}\hwSub{FlexE Hard Slicing}};

      \hwNoteStrip[hw violet]{6.90, 0.32}{13.20cm}{\textbf{Design Pattern:} Regulated industries (Finance, Railway, Power) isolate \textbf{Production/Control} strictly from \textbf{OA/Office} via physical nets or FlexE/VRFs!}
    \end{tikzpicture}%
  }%
}

% ---- P04: iMaster NCE Autonomous Driving 4-in-1 Engine -----------------------
\newcommand{\tikzNceSuite}{%
  \cachetikz{ensd-nce-suite}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Huawei iMaster NCE Autonomous Driving Platform: Manage + Control + Analyze + AI}

      \node[hw box, hw dark, minimum width=13.10cm, minimum height=0.46cm] (app) at (6.90, 2.34)
        {\textbf{Application Layer:} Self-Service Portal $\vert$ Cloud Platform (OpenStack/K8s) $\vert$ 3rd-Party OSS/BSS (RESTful Open APIs)};

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=0.68cm] (n1) at (1.82, 1.48) {\textbf{NCE-Campus}\hwSub{CloudCampus LAN/WLAN}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=0.68cm] (n2) at (5.20, 1.48) {\textbf{NCE-Fabric}\hwSub{CloudFabric DCN}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=0.68cm] (n3) at (8.60, 1.48) {\textbf{NCE-WAN}\hwSub{Enterprise SD-WAN}};
      \node[hw box, hw red, minimum width=2.95cm, minimum height=0.68cm] (n4) at (11.98, 1.48) {\textbf{NCE-IP / NCE-T}\hwSub{IP WAN / Optical}};

      \draw[hw biarr, headerbg] (app.south) -- (n1.north);
      \draw[hw biarr, headerbg] (app.south) -- (n2.north);
      \draw[hw biarr, headerbg] (app.south) -- (n3.north);
      \draw[hw biarr, headerbg] (app.south) -- (n4.north);

      \hwNoteStrip[hw violet]{6.90, 0.42}{13.20cm}{\textbf{Full Lifecycle Automation:} Plan $\to$ Construct (ZTP) $\to$ Maintain (Telemetry/iFIT) $\to$ Optimize (AI Closed-Loop) via NETCONF/YANG!}
    \end{tikzpicture}%
  }%
}

% ---- P05: Enterprise Campus Solution Design Blueprint ------------------------
\newcommand{\tikzEnsdCampus}{%
  \cachetikz{ensd-campus-des}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Enterprise Campus Design: Modular 5-Layer Physical Topology + CloudCampus Multi-VN Overlay}

      \node[hw box, hw red, minimum width=2.35cm, minimum height=1.18cm] (eg) at (1.52, 1.72)
        {\textbf{Egress Zone}\hwSub{Dual FW / AR}\hwSub{NAT / Anti-DDoS}\hwSub{PBR Multi-ISP}};
      \node[hw box, hw blue, minimum width=2.65cm, minimum height=1.18cm] (co) at (4.70, 1.72)
        {\textbf{Core Layer (CSS)}\hwSub{OSPF Area 0}\hwSub{Border + Native AC}\hwSub{DC / O\&M Access}};
      \node[hw box, hw green, minimum width=2.65cm, minimum height=1.18cm] (ag) at (8.00, 1.72)
        {\textbf{Aggregation}\hwSub{MSTP+VRRP or}\hwSub{VXLAN Dist GW}\hwSub{OSPF ABR}};
      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.18cm] (ac) at (11.65, 1.72)
        {\textbf{Access \& Terminals}\hwSub{iStack + PoE + AP}\hwSub{Voice VLAN + NAC}\hwSub{Port-Sec/DAI/IPSG}};

      \draw[hw biarr, withdrawnred] (eg.east) -- (co.west);
      \draw[hw biarr, ceeBlue] (co.east) -- (ag.west);
      \draw[hw biarr, ceeGreen!80!black] (ag.east) -- (ac.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Design Rule:} Use \textbf{Cloud AP + ZTP} for Small/Multi-Branch ($<200$ users); use \textbf{VXLAN Fabric + Native AC + Free Mobility} for Large Multi-Service!}
    \end{tikzpicture}%
  }%
}

% ---- P06: Intelligent IP WAN Design (SRv6 + iFIT + FlexE + Path Nav) ---------
\newcommand{\tikzEnsdIpWan}{%
  \cachetikz{ensd-ipwan-des}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Huawei Intelligent IP WAN Solution: Service Abstraction, Path Navigation, Slicing \& iFIT}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.22cm] (w1) at (1.82, 1.72)
        {\textbf{1. Auto Provision}\hwSub{EVPN / L3VPN / PWE3}\hwSub{Service Templates}\hwSub{Site PnP + Work Order}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.22cm] (w2) at (5.20, 1.72)
        {\textbf{2. Path Navigation}\hwSub{Centralized PCE}\hwSub{MPLS TE / SRv6 Policy}\hwSub{One-Hop DC Egress}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.22cm] (w3) at (8.60, 1.72)
        {\textbf{3. Network Slicing}\hwSub{FlexE Hard Slices}\hwSub{Resource Isolation}\hwSub{Deterministic SLA}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.22cm] (w4) at (11.98, 1.72)
        {\textbf{4. iFIT Closed-Loop}\hwSub{In-Band Flow Measure}\hwSub{Sub-Sec Telemetry}\hwSub{Auto Self-Healing}};

      \draw[hw arr, ceeBlue] (w1.east) -- (w2.west);
      \draw[hw arr, ceeViolet] (w2.east) -- (w3.west);
      \draw[hw arr, wireOrange] (w3.east) -- (w4.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{Goal:} Cut WAN failover from 10\,s $\to$ \textbf{$<1$\,s} (50\,ms TI-LFA), lift backbone utilization, and guarantee SLA (99.99\%+)!}
    \end{tikzpicture}%
  }%
}

% ---- P07: Enterprise SD-WAN Design Architecture ------------------------------
\newcommand{\tikzEnsdSdwan}{%
  \cachetikz{ensd-sdwan-des}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Enterprise SD-WAN Multi-Branch Interconnection Design (Hybrid Links + App Steering + A-FEC)}

      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.66cm] (b1) at (1.60, 1.72) {Branch CPEs\hwSub{MPLS + Inet + 5G}\hwSub{ZTP Plug-and-Play}};
      \node[hw box, hw blue, minimum width=3.55cm, minimum height=1.26cm] (ov) at (5.75, 1.72)
        {\textbf{Encrypted IP Overlay}\hwSub{L3--L7 App-ID (6,000+)}\hwSub{SLA/BW Steering (80/50\%)}\hwSub{A-FEC (20\% Video Loss)}};
      \node[hw dev, hw violet, minimum width=2.35cm, minimum height=0.66cm] (hq) at (9.80, 1.72) {HQ / DC Hub\hwSub{Dual CPE + RR}\hwSub{IWG $\to$ Legacy}};
      \node[hw dev, hw aqua, minimum width=2.15cm, minimum height=0.66cm] (cl) at (12.60, 1.72) {Public Cloud\hwSub{Auto vCPE}\hwSub{SaaS Breakout}};

      \draw[hw biarr, ceeGreen!80!black] (b1.east) -- (ov.west);
      \draw[hw biarr, ceeViolet] (ov.east) -- (hq.west);
      \draw[hw biarr, fiberAqua!85!black] (hq.east) -- (cl.west);

      \hwNoteStrip[hw orange]{6.90, 0.32}{13.20cm}{\textbf{Driver:} Cloud adoption pushed enterprise egress traffic from 20\% $\to$ 80\%; SD-WAN slashes private-line OPEX while protecting VIP apps!}
    \end{tikzpicture}%
  }%
}

% ---- P08: CloudFabric DCN Full-Ethernet & AI-Driven O&M Design ---------------
\newcommand{\tikzEnsdDcn}{%
  \cachetikz{ensd-dcn-des}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{CloudFabric Intelligent DCN Design: 3 IT Transformations $\to$ Full-Ethernet Lossless Fabric + AI O\&M}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (it) at (2.25, 1.72)
        {\textbf{3 IT Transformations}\hwSub{1. Centralized $\to$ Distributed (100$\times$)}\hwSub{2. PCIe/IB $\to$ Ethernet (CPU/GPU)}\hwSub{3. HDD/FC $\to$ SSD/NVMe RoCE (400G)}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (fb) at (6.90, 1.72)
        {\textbf{CloudFabric Spine-Leaf}\hwSub{VXLAN + EVPN + M-LAG}\hwSub{Zero-Loss iLossless (AI ECN/PFC)}\hwSub{Pre-Change Digital Twin Sim}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (ai) at (11.55, 1.72)
        {\textbf{AI Closed-Loop O\&M}\hwSub{Telemetry + ERSPAN Collect}\hwSub{Knowledge Graph (30+ yrs)}\hwSub{Auto Isolate / Rollback}};

      \draw[hw arr, ceeBlue] (it.east) -- (fb.west);
      \draw[hw arr, ceeViolet] (fb.east) -- (ai.west);

      \hwNoteStrip[hw aqua]{6.90, 0.34}{13.20cm}{\textbf{RoCEv1 vs RoCEv2:} RoCEv1 = L2 only (single broadcast domain); \textbf{RoCEv2} = L3 routable over UDP/IP (DCN standard)!}
    \end{tikzpicture}%
  }%
}
"""

SEC_ENT_IND = r"""% ==============================================================================
% sec_ent_ind.tex — Pages 2-3 [EntArch, IndScen]: Enterprise Arch & Industries
% ==============================================================================

% ==============================================================================
% PAGE 2 [EntArch]: Enterprise Network 4-Domain Architecture & DCN Zones
% ==============================================================================
\pageheader[02 Enterprise Arch]{Enterprise Network 4-Domain Architecture (WAN, MAN, Campus \& DCN)}{End-to-End Enterprise Network Hierarchy, Domain Boundaries, Financial DCN Security Zone Partitioning \& Design Scope}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{End-to-End Enterprise 4-Domain Data Communications Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEntFourDomain}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Four Enterprise Network Domains Comparison Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Domain} & \hdrtext{Typical Topology} & \hdrtext{Primary Function \& Scale} \\
      \textbf{Campus Network} & 2- or 3-Tier (Core/Agg/Acc) & Connects internal wired/wireless/IoT terminals to apps \& egress. \\ \tabhline
      \textbf{Enterprise MAN} & Metro Core + Metro Agg & Connects multiple campuses/schools/hospitals within one city/region. \\ \tabhline
      \textbf{Enterprise WAN} & National / Prov / County & Cross-region backbone linking HQ, branches, DCs \& clouds via leased/self-built lines. \\ \tabhline
      \textbf{Enterprise DCN} & Spine-Leaf + VXLAN/EVPN & High-BW non-blocking ECMP fabric interconnecting servers, storage \& HPC/AI! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Enterprise DCN Functional Zone Partitioning (Financial Example)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DCN Security Zone} & \hdrtext{Role \& Isolation Boundary} \\
      \textbf{WAN / Campus Access} & Connects self-built enterprise WAN and internal HQ campus users into DC core. \\ \tabhline
      \textbf{Extranet / Internet} & Connects external partners/banks (Extranet) and public online-banking users (Internet) via strict \textbf{Firewall} borders! \\ \tabhline
      \textbf{Production Zone} & Carries live revenue-generating core services (VXLAN domain isolated from non-prod!). \\ \tabhline
      \textbf{Test / O\&M Zones} & \textbf{Test Zone}: dev/staging verification before prod launch. \textbf{O\&M Zone}: centralized NMS, auth, and logging servers. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [IndScen]: Four Typical Industry Network Scenarios
% ==============================================================================
\pageheader[03 Industry Scen.]{Typical Industry Network Scenarios: Education, Finance, Railway \& Power}{Education CERNET/MAN, Financial Dual-Net vs Converged Backbone, Railway Two-Layer CTC/RBC Network \& Electric Power Dual Networks}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Four Typical Enterprise Industry Network Architectures}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzIndustryScen}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Industry Network Architecture Deep-Dive Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Industry} & \hdrtext{Exact Hierarchical Design \& Service Isolation Rules} \\
      \textbf{Education} & 4 tiers: \textbf{Education Backbone (CERNET)} $\to$ \textbf{Education MAN} (Prov/Muni/County) $\to$ \textbf{Higher-Ed Campus} (Dorm/Teaching/Research) \& \textbf{K-12 Schools} (connect via MAN, not directly to backbone!). \\ \tabhline
      \textbf{Finance} & Centralized DC + National Backbone + L1/L2/Sub-branches. Two models: \textbf{Two Physical Networks} (Production vs OA/Video, cross-access via FW only!) OR \textbf{One Converged Network} (VPN/Slice isolation). \\ \tabhline
      \textbf{Railway} & 2-layer: \textbf{Backbone AS} (Regional Nodes; \textbf{HQ Node aggregates services ONLY — does NOT transit!}) + \textbf{Regional Network} (Core/Agg/Access, dual-homed routers for CTC, RBC, TCC, PIS \& GSM-R!). \\ \tabhline
      \textbf{Electric Power} & Two physically independent parallel networks: \textbf{Dispatching Network} (power grid control) + \textbf{Integrated Data Network} (OA, weather, unmanned substation monitoring: National $\to$ Prov $\to$ Muni!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Key Industry Acronyms \& Design Takeaways}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Acronym / Rule} & \hdrtext{Definition \& Exam Significance} \\
      \textbf{CERNET} & China Education \& Research Network (national education backbone). \\ \tabhline
      \textbf{CTC / RBC / PIS / TCC} & Railway mission-critical systems: Centralized Traffic Control, Radio Block Center, Passenger Info System, Track Comms Center. \\ \tabhline
      \textbf{GSM-R / GPRS} & Railway wireless signaling \& mobile data access (requires dual-homed access routers!). \\ \tabhline
      \textbf{Digital Drivers} & IDC/Gartner: 55\%+ digital enterprises, 84.9\% digital manufacturing, 86\% higher-ed CIOs rely on IT for transformation! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_NCE_CAMP = r"""% ==============================================================================
% sec_nce_camp.tex — Pages 4-5 [NCE, CampDes]: iMaster NCE & Campus Design
% ==============================================================================

% ==============================================================================
% PAGE 4 [NCE]: Huawei iMaster NCE Autonomous Driving Network Platform
% ==============================================================================
\pageheader[04 iMaster NCE]{Huawei iMaster NCE: Autonomous Driving Network Platform \& 4 Solutions}{Unified Management + Control + Analysis + AI Architecture, 5 Domain Controllers \& Full Lifecycle Automation}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Huawei iMaster NCE Autonomous Driving Platform Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNceSuite}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Four Core Capabilities of iMaster NCE}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NCE Capability} & \hdrtext{Role in Autonomous Driving Networks} \\
      \textbf{1. Management (NMS)} & Unified database, device inventory, topology visualization, alarm correlation \& batch upgrades. \\ \tabhline
      \textbf{2. Control (SDN)} & Intent-driven automated service orchestration, ZTP plug-and-play, and centralized path computation via NETCONF/YANG! \\ \tabhline
      \textbf{3. Analysis (Telemetry)} & Sub-second Telemetry + iFIT + ERSPAN ingestion, simulation/verification, and real-time SLA monitoring. \\ \tabhline
      \textbf{4. AI Intelligence} & Dynamic KPI baselines, knowledge-graph root-cause inference (30+ yrs Huawei O\&M), and predictive fault/RF optimization! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Four Huawei Enterprise Network Solutions Summary}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Huawei Solution} & \hdrtext{Controller \& Signature Technologies} \\
      \textbf{CloudCampus} & \textbf{NCE-Campus}: VXLAN multi-VN, Native AC, Free Mobility, CampusInsight AI O\&M, LAN-WAN convergence! \\ \tabhline
      \textbf{SD-WAN} & \textbf{NCE-WAN}: Hybrid links, L3--L7 App-ID, SLA steering, A-FEC, ZTP, vCPE \& IWG! \\ \tabhline
      \textbf{CloudFabric} & \textbf{NCE-Fabric}: Spine-Leaf VXLAN/EVPN, M-LAG, Digital Twin verify, iLossless AI Ethernet, FabricInsight! \\ \tabhline
      \textbf{Intelligent IP WAN} & \textbf{NCE-IP}: SRv6, FlexE hard slicing, centralized path navigation, iFIT in-band SLA! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 5 [CampDes]: Enterprise Campus Network Solution Design
% ==============================================================================
\pageheader[05 Campus Design]{Enterprise Campus Network Solution Design: Architecture, WLAN \& Security}{Modular 5-Layer Design, Small/Mid/Large Selection, 6 WLAN Architectures, MSTP+VRRP/iStack/CSS, PBR \& L2 Security Stack}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Modular 5-Layer Campus Physical Design \& Multi-VN Overlay}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdCampus}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Campus Technology Selection by Architectural Layer}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Campus Layer} & \hdrtext{Recommended Technologies (ENSD Design Rules)} \\
      \textbf{L2 Switching} & VLAN assignment (IF/MAC/IP/Proto/Policy), \textbf{Voice VLAN} (OUI vs LLDP), \textbf{RSTP/MSTP} (same Region Name + Rev + VLAN-MSTI map!). \\ \tabhline
      \textbf{L3 Routing} & \textbf{OSPFv2} (Core+Egress in Area 0, Agg as ABR filtering non-backbone areas) + \textbf{PBR} (MQC redirect for multi-egress / anti-DDoS!). \\ \tabhline
      \textbf{WLAN Access} & Fat AP (home), Fit+AC (enterprise), Leader AP (micro), Agile Dist (hotels/dorms), \textbf{Cloud AP} (SM ZTP), \textbf{Native AC} (Large CloudCampus!). \\ \tabhline
      \textbf{HA \& Monitoring} & \textbf{MSTP+VRRP+BFD} (per-VLAN LB), \textbf{Eth-Trunk + iStack/CSS}, and \textbf{NQA} (ICMP/TCP/DNS/HTTP SLA probing without dedicated probes!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Campus Access Security Defense Stack (ENSD Mandatory)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Security Control} & \hdrtext{Threat Mitigated in Campus Design} \\
      \textbf{NAC (802.1X/MAC/Prt)} & Authenticates corporate PCs (802.1X), dumb IoT/printers (MAC), and guests (Portal) at network edge! \\ \tabhline
      \textbf{Port Isolation} & Isolates users in SAME VLAN (L2-only + Proxy ARP for centralized gateway control, or L2+L3 full block!). \\ \tabhline
      \textbf{Port Security / MACsec} & \textbf{Port-Sec}: caps MACs (Sticky/Static/Dynamic) against unauthorized hubs. \textbf{MACsec (802.1AE)}: hop-by-hop L2 encryption! \\ \tabhline
      \textbf{Snooping + DAI + IPSG} & \textbf{DHCP Snooping} builds trusted binding table $\to$ \textbf{DAI} blocks ARP MITM spoofing $\to$ \textbf{IPSG} blocks forged source IP packets! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_WAN_DCN = r"""% ==============================================================================
% sec_wan_dcn.tex — Pages 6-8 [WANDes, SDWDes, DCNDes]: WAN, SD-WAN & DCN
% ==============================================================================

% ==============================================================================
% PAGE 6 [WANDes]: Enterprise Intelligent IP WAN Solution Design
% ==============================================================================
\pageheader[06 IP WAN Design]{Enterprise Intelligent IP WAN Solution Design (iMaster NCE-IP)}{5G+Cloud WAN Challenges, Automated EVPN/L3VPN Provisioning, Centralized Path Navigation, FlexE Slicing \& iFIT Closed-Loop}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Huawei Intelligent IP WAN 4-Pillar Solution Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdIpWan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Key Intelligent IP WAN Design Features (ENSD)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Feature} & \hdrtext{Architectural Mechanism \& Business Value} \\
      \textbf{Service Abstraction} & Model-driven templates for EVPN, L3VPN \& PWE3 auto-verify parameters and trigger tunnel setup in minutes (cuts OPEX!). \\ \tabhline
      \textbf{Path Navigation} & NCE-IP PCE computes global optimal MPLS TE / SRv6 paths, avoiding SPF congestion \& providing one-hop DC egress scheduling! \\ \tabhline
      \textbf{Network Slicing} & FlexE physical slicing isolates production, office, and video on one optical backbone with deterministic bandwidth \& latency! \\ \tabhline
      \textbf{iFIT + Telemetry} & In-band flow coloring measures real packet loss ($10^{-6}$) \& delay per hop; triggers automatic path self-healing on SLA breach! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Traditional WAN vs Intelligent IP WAN Targets}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Metric} & \hdrtext{Upgrade Delivered by NCE-IP} \\
      \textbf{Failover Speed} & Legacy 10\,s reconvergence $\to$ \textbf{$<1$\,s} (50\,ms TI-LFA / TE FRR)! \\ \tabhline
      \textbf{SLA Commitment} & Guarantees \textbf{$>99.99\%$} availability and $<30$\,min fault response via open RESTful/SNMP/XML/FTP northbound APIs! \\ \tabhline
      \textbf{Evolution Path} & Smooth migration from legacy MPLS LDP/RSVP-TE $\to$ SR-MPLS $\to$ native IPv6 \textbf{SRv6}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [SDWDes]: Enterprise SD-WAN Multi-Branch Interconnection Design
% ==============================================================================
\pageheader[07 SD-WAN Design]{Enterprise SD-WAN Multi-Branch Interconnection Design (iMaster NCE-WAN)}{Cloud Traffic Shift (80\% Egress), Hybrid Link Overlay, L3--L7 App-ID Steering, A-FEC Video Optimization \& Unified LAN-WAN}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Enterprise SD-WAN Multi-Branch Design Blueprint}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdSdwan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Solving the 5 Multi-Branch Interconnection Pain Points}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Branch Pain Point} & \hdrtext{Huawei SD-WAN Design Countermeasure} \\
      \textbf{1. High Line Cost} & Combines cheap Internet + 5G with MPLS (hybrid WAN); steers bulk/SaaS to Internet and VIP apps to MPLS! \\ \tabhline
      \textbf{2. Slow Rollout} & ZTP (Email / USB / DHCP) replaces weeks of onsite CLI commissioning with minute-level plug-and-play! \\ \tabhline
      \textbf{3. Poor App SLA} & L3--L7 App-ID (6,000+ apps + FPI) + SLA steering + \textbf{A-FEC} (recovers 20\% video packet loss)! \\ \tabhline
      \textbf{4. Complex O\&M} & NCE-WAN central GIS map, 45+ app/link views, and remote diagnostics eliminate onsite branch IT staff! \\ \tabhline
      \textbf{5. Siloed LAN/WAN} & Unified controller (NCE-Campus / NCE-WAN) manages both branch LAN/Wi-Fi and WAN overlays together! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{SD-WAN Key Architecture Choices (ENSD)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Decision} & \hdrtext{Best-Practice Recommendation} \\
      \textbf{Topology} & Hub-Spoke for centralized FW/POS; Full/Partial-Mesh for low-latency VoIP/Video; Multi-PoP for global 1,000+ sites! \\ \tabhline
      \textbf{Cloud Access} & Auto-deploy NFV \textbf{vCPE} for IaaS VPCs; use \textbf{Local Internet Breakout + FPI} for Office 365 / SaaS! \\ \tabhline
      \textbf{Legacy Interwork} & Deploy \textbf{IWG (SD-WAN Gateway)} to bridge new SD-WAN sites with existing MPLS branches seamlessly! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 8 [DCNDes]: Enterprise CloudFabric DCN Solution Design
% ==============================================================================
\pageheader[08 DCN Design]{Enterprise Data Center Network Design: CloudFabric \& Full-Ethernet AI}{3 IT Transformations (Distributed/RoCEv2/NVMe), 3 Full-Ethernet Challenges, CloudFabric Lifecycle \& AI Knowledge-Graph O\&M}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{3 IT Transformations $\to$ CloudFabric Full-Ethernet Lossless Fabric + AI O\&M}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEnsdDcn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Three Challenges of Full-Ethernet DCN Evolution \& Fixes}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Full-Ethernet Challenge} & \hdrtext{Huawei CloudFabric Solution} \\
      \textbf{1. HPC / AI Zero Loss} & Packet loss grows exponentially with node count on legacy Ethernet $\to$ \textbf{iLossless (AI ECN + PFC + DLB)} achieves 0 loss at 100G/400G! \\ \tabhline
      \textbf{2. Dual-Active DC ($>70$\,km)} & Long-distance intra-city fiber suffers 0.2--0.3\% loss \& flow-control lag $\to$ \textbf{Long-Distance Lossless RoCEv2 + iNoF}! \\ \tabhline
      \textbf{3. Million-Line O\&M} & 1,000+ nodes overwhelm manual CLI $\to$ \textbf{iMaster NCE-Fabric} (ZTP, Digital Twin change simulation, AI knowledge-graph O\&M)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{AI-Driven Closed-Loop DCN O\&M (Collect $\to$ Analyze $\to$ Decide)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{O\&M Phase} & \hdrtext{CloudFabric Intelligence} \\
      \textbf{1. Collect} & Multi-dimensional Telemetry ($<1$\,s) + ERSPAN + service flow stats across all Spine/Leaf/VAS nodes. \\ \tabhline
      \textbf{2. Analyze} & Combines AI anomaly detection with Huawei's \textbf{30+ years O\&M knowledge graph} for instant root-cause inference! \\ \tabhline
      \textbf{3. Decide \& Heal} & Recommends or executes optimal remediation: \textbf{Port Isolation}, \textbf{1-Click Config Rollback}, or \textbf{Capacity Expansion}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phase 2 (Pages 09-16) so 16-page build passes ----------
MACROS_ENSD_P2 = "% macros_ensd_p2.tex — Populated in Phase 2 (Pages 09-16)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in Phase 2.}}\n"
    )


SEC_CROSS_DES = "\n\\clearpage\n\n".join([
    make_stub_page(9, "E2E Security", "End-to-End Enterprise Network Security Solution Design", "Phase 2 Pending"),
    make_stub_page(10, "HA Reliability", "End-to-End High Availability (4-Layer Reliability) Design", "Phase 2 Pending"),
    make_stub_page(11, "IPv6+ Evolution", "IPv6+ Enterprise Network Evolution (Dual-Stack, SRv6 \\& Slicing)", "Phase 2 Pending"),
])

SEC_CASES = "\n\\clearpage\n\n".join([
    make_stub_page(12, "Design Method", "Enterprise Network Solution Design Methodology (Survey to Cutover)", "Phase 2 Pending"),
    make_stub_page(13, "Finance Case", "Industry Case I: Financial Two-City 3-Center Enterprise Network", "Phase 2 Pending"),
    make_stub_page(14, "Education Case", "Industry Case II: Higher-Education Smart Campus \\& Education MAN", "Phase 2 Pending"),
])

SEC_GOV_EXAM = "\n\\clearpage\n\n".join([
    make_stub_page(15, "Gov \\& Power", "Industry Case III: e-Government Extranet \\& Electric Power Grid", "Phase 2 Pending"),
    make_stub_page(16, "H12-861 Traps", "Cross-Domain Solution Selection Matrix \\& Top H12-861 Exam Traps", "Phase 2 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_ensd_p1.tex": MACROS_ENSD_P1,
    "macros_ensd_p2.tex": MACROS_ENSD_P2,
    "sec_ent_ind.tex": SEC_ENT_IND,
    "sec_nce_camp.tex": SEC_NCE_CAMP,
    "sec_wan_dcn.tex": SEC_WAN_DCN,
    "sec_cross_des.tex": SEC_CROSS_DES,
    "sec_cases.tex": SEC_CASES,
    "sec_gov_exam.tex": SEC_GOV_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-08)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
