#!/usr/bin/env python3
r"""
gen_sa_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-08)
Huawei HCIP-Datacom Solution Architect V1.0
16 Pages (8 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-sa
    cd ~/Projects/huawei/binders/hcip-sa
    python3 gen_sa_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom Solution Architect V1.0 Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom Solution Architect V1.0 Presales \& Design Reference}
\newcommand{\hwBinderRev}{HCIP-Datacom Solution Architect V1.0 Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/NetOv,3/IndMap,4/CampSA,5/WiFi7,6/WANSA,7/SDWSA,8/DCNSA,%
  9/SecSA,10/ProdHW,11/NCEAI,12/Survey,13/HLDLLD,14/BoQ,15/Cases,16/Traps%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom Solution Architect V1.0
EXPECTED_PAGES := 16
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom Solution Architect V1.0 Reference Binder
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

\input{macros_sa_p1}
\input{macros_sa_p2}

\begin{document}

\input{sec_index}        % Pg 01 [Idx] Clickable 16-sheet directory, Portfolio & Make
\clearpage
\input{sec_sa_overview}  % Pg 02-03 [NetOv, IndMap] Enterprise Overview & Industry Map
\clearpage
\input{sec_sa_campus}    % Pg 04-05 [CampSA, WiFi7] CloudCampus 10G & Wi-Fi 7 Design
\clearpage
\input{sec_sa_wandcn}    % Pg 06-08 [WANSA, SDWSA, DCNSA] WAN, SD-WAN & DCN Solutions
\clearpage
\input{sec_sa_port}      % Pg 09-11 [SecSA, ProdHW, NCEAI] Security, Portfolio & NCE AI
\clearpage
\input{sec_sa_method}    % Pg 12-14 [Survey, HLDLLD, BoQ] Presales Method, HLD/LLD & BoQ
\clearpage
\input{sec_sa_exam}      % Pg 15-16 [Cases, Traps] Integrated Cases & SA Exam Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 16-Sheet Directory & SA Portfolio
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom Solution Architect V1.0 Reference Binder}{Clickable 16-Sheet Directory, Xinghe Intelligent Network Portfolio, Presales Architecture Scope \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 16-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{7.0}{8.8}{1.48}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.25cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core HCIP-Datacom Solution Architect V1.0 Topics} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 16-sheet directory, 4-solution map \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Net Overview} & Digital "Power Grid": Campus, DCN, WAN \& WAN-Interconn & \dombadge{ceeBlue}{ARCH} & \cmd{sec\_sa\_overview} \\ \dirhline
      \dirlink{3}{Industry Map} & Education, Finance, Gov, Healthcare, Mfg \& Retail Scenarios & \dombadge{ceeBlue}{IND} & \cmd{sec\_sa\_overview} \\ \grprule
      \dirlink{4}{CloudCampus} & High-Quality 10\,Gbps Campus, Multi-VN VXLAN \& Simplified Arch & \dombadge{ceeGreen}{CAMPUS} & \cmd{sec\_sa\_campus} \\ \dirhline
      \dirlink{5}{Wi-Fi 7 Design} & 320\,MHz, 4K-QAM, MLO, Wi-Fi Shield \& AirEngine Selection & \dombadge{ceeGreen}{WLAN} & \cmd{sec\_sa\_campus} \\ \grprule
      \dirlink{6}{IP WAN Sol.} & Xinghe Intelligent WAN: SRv6, FlexE Slicing, iFIT \& NE8000 & \dombadge{wireOrange}{IP WAN} & \cmd{sec\_sa\_wandcn} \\ \dirhline
      \dirlink{7}{SD-WAN Sol.} & Hybrid WAN, App-ID, A-FEC, SaaS Breakout \& AR6000 Sizing & \dombadge{wireOrange}{SD-WAN} & \cmd{sec\_sa\_wandcn} \\ \dirhline
      \dirlink{8}{CloudFabric} & Spine-Leaf VXLAN/EVPN, iLossless AI Ethernet \& CloudEngine & \dombadge{fiberAqua}{DCN} & \cmd{sec\_sa\_wandcn} \\ \grprule
      \dirlink{9}{E2E Security} & Xinghe SASE, HiSec Insight, USG6000 NGFW \& Zero-Trust NAC & \dombadge{withdrawnred}{SEC} & \cmd{sec\_sa\_port} \\ \dirhline
      \dirlink{10}{HW Portfolio} & Switch (S/CE), AP (AirEngine), Router (AR/NE) \& FW Sizing & \dombadge{ceeViolet}{PROD} & \cmd{sec\_sa\_port} \\ \dirhline
      \dirlink{11}{NCE \& AI} & iMaster NCE 4-in-1 Platform, NetMaster AI \& Digital Map & \dombadge{ceeViolet}{NCE AI} & \cmd{sec\_sa\_port} \\ \grprule
      \dirlink{12}{Survey \& Val} & Customer Discovery, Pain-Point-to-Value \& Competitive Pitch & \dombadge{wireBrown}{SALES} & \cmd{sec\_sa\_method} \\ \dirhline
      \dirlink{13}{HLD \& LLD} & Architecture Blueprinting, Redundancy, IP/VLAN \& Migration & \dombadge{wireBrown}{DESIGN} & \cmd{sec\_sa\_method} \\ \dirhline
      \dirlink{14}{BoQ \& Lic.} & Throughput/Port Sizing, PoE/Optics, N1 Licensing \& TCO/ROI & \dombadge{wireBrown}{BOQ} & \cmd{sec\_sa\_method} \\ \grprule
      \dirlink{15}{SA Cases} & End-to-End Multi-Domain Enterprise Solution Architecture Cases & \dombadge{headerbg}{CASES} & \cmd{sec\_sa\_exam} \\ \dirhline
      \dirlink{16}{SA Traps} & Top 10 HCIP-Datacom Solution Architect V1.0 Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_sa\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{Huawei Xinghe Intelligent Network 4-Domain Portfolio}
  {%
    \hwTabStyle{7.2}{9.2}{1.40}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Solution} & \hdrtext{Flagship Products \& Value Proposition} \\
      \textbf{CloudCampus} & AirEngine Wi-Fi 7 + CloudEngine S-Series + NCE-Campus \\ \tabhline
      \textbf{SD-WAN} & NetEngine AR6000 + NCE-WAN + App-ID / A-FEC \\ \tabhline
      \textbf{CloudWAN} & NetEngine 8000 + NCE-IP + SRv6 / FlexE / iFIT \\ \tabhline
      \textbf{CloudFabric} & CloudEngine 16800/6800 + NCE-Fabric + iLossless AI \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Solution Architect Role: \normalfont Translates customer business goals into an \textbf{end-to-end technical architecture, hardware BoQ, and TCO/ROI business case}.}

  \vspace{6pt}
  \sectitle[wireOrange]{Key Solution Architect Sizing Benchmarks}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Metric} & \hdrtext{Standard Architecture Rule} \\
      \textbf{Port Growth Buffer} & Reserve \textbf{20\%--30\%} spare ports \& PoE budget for 3--5 yr growth \\ \tabhline
      \textbf{Wi-Fi 7 Peak} & 320\,MHz + 4K-QAM + MLO $\to$ 10\,Gbps wireless experience! \\ \tabhline
      \textbf{DC Oversubscription} & General Cloud = \textbf{3:1} $\vert$ AI Training / HPC = \textbf{1:1} non-blocking \\ \tabhline
      \textbf{SASE / Security} & Size NGFW for \textbf{IPS + AV + IPsec} enabled throughput (not raw L3!) \\ \tabbottomrule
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

MACROS_SA_P1 = r"""% ==============================================================================
% macros_sa_p1.tex — Shared hw_tikz Diagrams for Pages 02-08 (SA Phase 1)
% ==============================================================================

% ---- P02: Digital "Power Grid" — 4 Enterprise Network Types ------------------
\newcommand{\tikzSaNetOv}{%
  \cachetikz{sa-net-overview}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{The "Power Grid" of the Digital World: Connecting Computing Power to Every Enterprise Endpoint}

      \node[hw box, hw violet, minimum width=2.85cm, minimum height=1.24cm] (dc) at (1.72, 1.72)
        {\textbf{1. Data Center (DCN)}\hwSub{Private / Public Cloud}\hwSub{Compute + Storage}\hwSub{Spine-Leaf + AI}};
      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.24cm] (wn) at (5.16, 1.72)
        {\textbf{2. WAN Backbone}\hwSub{Cross-City / Global}\hwSub{SRv6 / FlexE / MPLS}\hwSub{High-SLA Bearer}};
      \node[hw box, hw aqua, minimum width=2.85cm, minimum height=1.24cm] (wi) at (8.60, 1.72)
        {\textbf{3. WAN Interconn}\hwSub{HQ $\leftrightarrow$ Branches}\hwSub{SD-WAN Hybrid Links}\hwSub{Cloud Access}};
      \node[hw box, hw green, minimum width=2.85cm, minimum height=1.24cm] (cm) at (12.04, 1.72)
        {\textbf{4. Campus Network}\hwSub{90\% City Activity!}\hwSub{Office / Mfg / Edu}\hwSub{Wi-Fi 7 + IoT}};

      \draw[hw biarr, ceeViolet, line width=0.90pt] (dc.east) -- (wn.west);
      \draw[hw biarr, wireOrange, line width=0.90pt] (wn.east) -- (wi.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (wi.east) -- (cm.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Analogy:} Electricity flows over the Power Grid; \textbf{Cloud Computing Power} flows over the Data Communications Network!}
    \end{tikzpicture}%
  }%
}

% ---- P03: Vertical Industry Solution Mapping (6 Core Industries) -------------
\newcommand{\tikzSaIndMap}{%
  \cachetikz{sa-ind-map}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Vertical Industry Pain Points $\to$ Huawei Datacom Solution Mapping (6 Core Industries)}

      \node[hw box, hw blue, minimum width=4.15cm, minimum height=0.86cm] (i1) at (2.35, 2.12)
        {\textbf{Education:} CERNET + Dorm RUs\hwSub{Wi-Fi 7 Classrooms + Multi-VN}};
      \node[hw box, hw green, minimum width=4.15cm, minimum height=0.86cm] (i2) at (6.90, 2.12)
        {\textbf{Finance:} Two-City 3-Center\hwSub{Zero-Loss DCN + Dual-Plane WAN}};
      \node[hw box, hw orange, minimum width=4.15cm, minimum height=0.86cm] (i3) at (11.45, 2.12)
        {\textbf{Government:} e-Gov Cloud\hwSub{SRv6 One-Hop + Strict Isolation}};

      \node[hw box, hw aqua, minimum width=4.15cm, minimum height=0.86cm] (i4) at (2.35, 1.06)
        {\textbf{Healthcare:} Mobile Ward\hwSub{Zero-Roaming Wi-Fi + IoT Converg.}};
      \node[hw box, hw red, minimum width=4.15cm, minimum height=0.86cm] (i5) at (6.90, 1.06)
        {\textbf{Manufacturing:} Smart Factory\hwSub{Industrial PoE + Low-Latency AGV}};
      \node[hw box, hw violet, minimum width=4.15cm, minimum height=0.86cm] (i6) at (11.45, 1.06)
        {\textbf{Retail / Branch:} 1,000+ Stores\hwSub{Cloud-Managed AP + SD-WAN ZTP}};

      \hwNoteStrip[hw violet]{6.90, 0.30}{13.20cm}{\textbf{SA Rule:} Always lead with the customer's \textbf{industry business outcome} (uptime, roaming, rollout speed) before naming protocols!}
    \end{tikzpicture}%
  }%
}

% ---- P04: High-Quality 10 Gbps CloudCampus Solution Architecture -------------
\newcommand{\tikzSaCampus}{%
  \cachetikz{sa-campus-10g}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Huawei High-Quality 10\,Gbps CloudCampus: Experience-Centric Architecture (3 Core Upgrades)}

      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (c1) at (2.25, 1.72)
        {\textbf{1. Wireless Experience}\hwSub{AirEngine \textbf{Wi-Fi 7} (10G)}\hwSub{Converged Scheduling}\hwSub{\textbf{Wi-Fi Shield} Anti-Eavesdrop}};
      \node[hw box, hw blue, minimum width=4.05cm, minimum height=1.24cm] (c2) at (6.90, 1.72)
        {\textbf{2. App Experience}\hwSub{VIP Fast-Track (Video/Voice)}\hwSub{Multi-VN VXLAN + Native AC}\hwSub{Free Mobility SG Matrix}};
      \node[hw box, hw violet, minimum width=3.95cm, minimum height=1.24cm] (c3) at (11.55, 1.72)
        {\textbf{3. O\&M Experience}\hwSub{iMaster NCE-Campus}\hwSub{\textbf{Digital Map} (4-Layer)}\hwSub{1-Person Manages 10k Users!}};

      \draw[hw biarr, ceeGreen!80!black] (c1.east) -- (c2.west);
      \draw[hw biarr, ceeBlue] (c2.east) -- (c3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Simplified Architecture:} Optical-Electrical PoE (Hybrid Cable) powers remote RUs/APs up to \textbf{300\,m+} with zero ELV room!}
    \end{tikzpicture}%
  }%
}

% ---- P05: Wi-Fi 7 (802.11be) Key Innovations & AirEngine Selection -----------
\newcommand{\tikzSaWifiSeven}{%
  \cachetikz{sa-wifi7-tech}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Wi-Fi 7 (IEEE 802.11be) Core Innovations: 320\,MHz, 4K-QAM, MLO \& Multi-RU}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (w1) at (1.82, 1.72)
        {\textbf{320\,MHz Channel}\hwSub{2$\times$ Wi-Fi 6 (160\,MHz)}\hwSub{6\,GHz Spectrum}\hwSub{Doubles Peak Rate!}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (w2) at (5.20, 1.72)
        {\textbf{4K-QAM (4096)}\hwSub{12 bits/symbol}\hwSub{+20\% over 1024-QAM}\hwSub{Higher Short-Range BW}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (w3) at (8.60, 1.72)
        {\textbf{MLO (Multi-Link)}\hwSub{2.4+5+6\,GHz Parallel}\hwSub{Aggregates BW +}\hwSub{Ultra-Low Latency!}};
      \node[hw box, hw red, minimum width=2.95cm, minimum height=1.24cm] (w4) at (11.98, 1.72)
        {\textbf{Wi-Fi Shield}\hwSub{Huawei Physical-Layer}\hwSub{Scrambles Signal Outside}\hwSub{Target User Angle!}};

      \draw[hw arr, ceeBlue] (w1.east) -- (w2.west);
      \draw[hw arr, ceeViolet] (w2.east) -- (w3.west);
      \draw[hw arr, wireOrange] (w3.east) -- (w4.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Uplink Sizing Trap:} Wi-Fi 7 APs require \textbf{Multi-GE (2.5G / 5G / 10GE)} PoE++ switch ports to avoid bottlenecking air throughput!}
    \end{tikzpicture}%
  }%
}

% ---- P06: Converged Intelligent IP WAN Solution (Xinghe WAN) -----------------
\newcommand{\tikzSaIpWan}{%
  \cachetikz{sa-ipwan-sol}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Huawei Intelligent IP WAN Solution (NetEngine 8000 + iMaster NCE-IP): SRv6 + FlexE + iFIT}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (w1) at (1.82, 1.72)
        {\textbf{SRv6 / G-SRv6}\hwSub{One-Hop Multi-Cloud}\hwSub{Simplifies MPLS}\hwSub{32b C-SID Ready}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (w2) at (5.20, 1.72)
        {\textbf{FlexE Hard Slice}\hwSub{5G TDM Calendar Slots}\hwSub{100\% Isolated BW}\hwSub{Finance / Power SLA}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (w3) at (8.60, 1.72)
        {\textbf{PCE Path Nav}\hwSub{BGP-LS + SR Policy}\hwSub{Global Load Balance}\hwSub{TI-LFA $<$50\,ms}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (w4) at (11.98, 1.72)
        {\textbf{iFIT Closed-Loop}\hwSub{$10^{-6}$ Real-Flow Loss}\hwSub{Hop-by-Hop Pinpoint}\hwSub{Auto Self-Healing}};

      \draw[hw arr, ceeBlue] (w1.east) -- (w2.west);
      \draw[hw arr, wireOrange] (w2.east) -- (w3.west);
      \draw[hw arr, ceeViolet] (w3.east) -- (w4.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{Value Pitch:} Cuts WAN OPEX via multi-service convergence (1 backbone for Prod + OA + Video) while guaranteeing 99.99\%+ SLA!}
    \end{tikzpicture}%
  }%
}

% ---- P07: Enterprise SD-WAN Multi-Branch Solution ----------------------------
\newcommand{\tikzSaSdwan}{%
  \cachetikz{sa-sdwan-sol}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Huawei SD-WAN Solution (NetEngine AR6000 + NCE-WAN): Hybrid Links, App-ID \& SASE Security}

      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.66cm] (b) at (1.60, 1.72) {Branch AR6000\hwSub{CPU+NP Acceleration}\hwSub{ZTP Plug-and-Play}};
      \node[hw box, hw blue, minimum width=3.85cm, minimum height=1.24cm] (o) at (5.85, 1.72)
        {\textbf{Hybrid EVPN IPsec Overlay}\hwSub{MPLS + Internet + 5G Active-Active}\hwSub{6,000+ App-ID + SLA Steering}\hwSub{A-FEC (20\% Video Loss Recovery)}};
      \node[hw dev, hw violet, minimum width=2.35cm, minimum height=0.66cm] (h) at (9.95, 1.72) {HQ Hub / RR\hwSub{Dual-CPE Interlink}\hwSub{IWG $\to$ Legacy}};
      \node[hw dev, hw aqua, minimum width=2.05cm, minimum height=0.66cm] (c) at (12.65, 1.72) {Multi-Cloud\hwSub{Auto vCPE}\hwSub{SaaS Local}};

      \draw[hw biarr, ceeGreen!80!black] (b.east) -- (o.west);
      \draw[hw biarr, ceeViolet] (o.east) -- (h.west);
      \draw[hw biarr, fiberAqua!85!black] (h.east) -- (c.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{Business Value:} Slashes expensive MPLS private-line costs by up to 50\%+ while deploying new branches in minutes via ZTP!}
    \end{tikzpicture}%
  }%
}

% ---- P08: CloudFabric Intelligent DCN Solution -------------------------------
\newcommand{\tikzSaDcn}{%
  \cachetikz{sa-dcn-sol}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{Huawei CloudFabric DCN Solution: Spine-Leaf VXLAN/EVPN, iLossless AI Ethernet \& Digital Twin}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (d1) at (2.25, 1.72)
        {\textbf{1. Ultra-Broadband}\hwSub{CloudEngine 16800 / 6800}\hwSub{100G / 400G / 800G Clos}\hwSub{M-LAG Hitless ISSU}};
      \node[hw box, hw red, minimum width=4.05cm, minimum height=1.24cm] (d2) at (6.90, 1.72)
        {\textbf{2. Zero-Loss AI / SAN}\hwSub{iLossless (PFC + AI ECN)}\hwSub{RoCEv2 Replaces FC / IB}\hwSub{+20\% AI Training Eff.!}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (d3) at (11.55, 1.72)
        {\textbf{3. Autonomous O\&M}\hwSub{NCE-Fabric + MDC}\hwSub{Digital Twin Pre-Verify}\hwSub{FabricInsight 1-3-5 AI}};

      \draw[hw biarr, ceeBlue] (d1.east) -- (d2.west);
      \draw[hw biarr, withdrawnred] (d2.east) -- (d3.west);

      \hwNoteStrip[hw aqua]{6.90, 0.34}{13.20cm}{\textbf{Key Pitch:} Converges General Cloud, AI/HPC Training, and All-Flash Storage onto one Full-Ethernet architecture!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SA_OVERVIEW = r"""% ==============================================================================
% sec_sa_overview.tex — Pages 2-3 [NetOv, IndMap]: Overview & Industry Map
% ==============================================================================

% ==============================================================================
% PAGE 2 [NetOv]: Enterprise Network Overview — Digital "Power Grid"
% ==============================================================================
\pageheader[02 Net Overview]{Enterprise Network Overview: The Digital "Power Grid" \& 4 Domains}{Cloudification Drivers, 4 Enterprise Network Types (Campus, DCN, WAN, WAN Interconnection) \& Architect Responsibilities}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{The Digital "Power Grid": Connecting Cloud Compute to Endpoints}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaNetOv}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Four Enterprise Network Domains Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Network Type} & \hdrtext{Scope, Characteristics \& Solution Focus} \\
      \textbf{Campus Network} & Internal enterprise LAN/WLAN where 90\% of daily work happens; prioritizes wireless experience, NAC security \& easy O\&M. \\ \tabhline
      \textbf{Data Center (DCN)} & Interconnects servers, storage \& AI clusters inside DC and to external networks; prioritizes non-blocking BW, VXLAN \& zero loss! \\ \tabhline
      \textbf{WAN Backbone} & Carrier or large-enterprise long-distance backbone (city/country/global); prioritizes deterministic SLA, FlexE slicing \& $<50$\,ms HA. \\ \tabhline
      \textbf{WAN Interconn} & Private enterprise network linking HQ, DCs, branches \& mobile offices over leased/Internet links (SD-WAN target!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Solution Architect Core Value Proposition}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SA Pillar} & \hdrtext{What Distinguishes an Architect from an Installer} \\
      \textbf{Business Alignment} & Maps CIO goals (TCO reduction, AI readiness, zero downtime) directly to network capabilities! \\ \tabhline
      \textbf{E2E Architecture} & Designs cohesive Campus + WAN + DCN + Security blueprints without domain silos or hidden SPOFs! \\ \tabhline
      \textbf{Commercial Fit} & Balances performance, future 5-year scalability, licensing, and budget into a winning BoQ! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [IndMap]: Vertical Industry Scenarios & Solution Mapping
% ==============================================================================
\pageheader[03 Industry Map]{Vertical Industry Scenarios: Pain Points to Huawei Solution Mapping}{Education, Finance, Government, Healthcare, Manufacturing \& Retail Requirements, Compliance Constraints \& Winning Designs}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Six Core Vertical Industries: Pain Points $\to$ Huawei Solutions}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaIndMap}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Industry-Specific Mandatory Technical Requirements}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Industry} & \hdrtext{Non-Negotiable Architecture Requirement} \\
      \textbf{Education} & High-density auditorium Wi-Fi 6/7, dorm Agile Distributed RUs, CERNET+ISP dual egress, Teaching vs Student VN isolation! \\ \tabhline
      \textbf{Finance} & Two-City 3-Center DCN (RPO=0 intra-city), strict Prod vs OA isolation, NGFW cross-zone inspection, dual-plane WAN! \\ \tabhline
      \textbf{Healthcare} & Zero-packet-loss Wi-Fi roaming for mobile nursing carts, IoT RFID/infusion pump convergence, PACS high-BW imaging! \\ \tabhline
      \textbf{Manufacturing} & Industrial switches (wide temp/IP40), low-latency AGV wireless roaming, IT/OT security isolation! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Government \& Retail / Multi-Branch Highlights}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Vertical} & \hdrtext{Winning Huawei Pitch} \\
      \textbf{e-Government} & SRv6 One-Hop Multi-Cloud cuts agency cloud onboarding from weeks to hours; strict Intranet vs Extranet isolation! \\ \tabhline
      \textbf{Retail / Chain} & Cloud-managed APs + SD-WAN ZTP deploy 1,000+ stores with zero onsite IT staff and centralized cloud O\&M! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SA_CAMPUS = r"""% ==============================================================================
% sec_sa_campus.tex — Pages 4-5 [CampSA, WiFi7]: CloudCampus & Wi-Fi 7 Design
% ==============================================================================

% ==============================================================================
% PAGE 4 [CampSA]: High-Quality 10 Gbps CloudCampus Solution Design
% ==============================================================================
\pageheader[04 CloudCampus]{High-Quality 10\,Gbps CloudCampus Solution Architecture}{Experience-Centric Campus Evolution, Multi-VN VXLAN + Native AC, Simplified Optical-Electrical PoE \& Campus Digital Map}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{High-Quality 10\,Gbps CloudCampus: 3 Experience Upgrades}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaCampus}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Campus Architecture Selection by Scale \& Complexity}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Campus Tier} & \hdrtext{Scale} & \hdrtext{Recommended Architecture} \\
      \textbf{Small / Branch} & $<200$ users & Cloud-Managed AP + L2/L3 PoE Switch + NCE Cloud ZTP! \\ \tabhline
      \textbf{Midsize} & 200--2,000 users & 2-Tier Core+Access (CSS/iStack) + Native AC + NAC! \\ \tabhline
      \textbf{Large Multi-Svc} & $>2,000$ users & \textbf{VXLAN Virtualized Fabric} (Border/Edge/Ext) + Free Mobility + Digital Map! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Key CloudCampus Differentiators (Presales Pitch)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Differentiator} & \hdrtext{Customer Value} \\
      \textbf{VIP Fast-Track} & Dedicated air-interface slices + QoS guarantee zero-freeze Teams/Zoom/WeLink for executives! \\ \tabhline
      \textbf{Optical-Elec PoE} & Hybrid fiber-copper cable delivers 10G data + PoE power over 300\,m+ (eliminates floor ELV closets!). \\ \tabhline
      \textbf{Campus Digital Map} & 4-layer visual O\&M (Network/User/App/Device) enables 1 engineer to manage 10,000+ users! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 5 [WiFi7]: Wi-Fi 7 (802.11be) Design & AirEngine Selection
% ==============================================================================
\pageheader[05 Wi-Fi 7 Design]{Wi-Fi 7 (802.11be) Architecture \& AirEngine AP Selection Guide}{320\,MHz Channels, 4K-QAM, MLO Multi-Link, Wi-Fi Shield Security, Multi-GE PoE++ Uplink Sizing \& AirEngine Portfolio}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Wi-Fi 7 (IEEE 802.11be) Core Innovations \& Wi-Fi Shield}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaWifiSeven}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Wi-Fi 6 vs Wi-Fi 6E vs Wi-Fi 7 Architectural Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.55cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{Wi-Fi 6 (11ax)} & \hdrtext{Wi-Fi 6E} & \hdrtext{Wi-Fi 7 (11be)} \\
      \textbf{Max Channel} & 160\,MHz & 160\,MHz (6\,GHz) & \textbf{320\,MHz} \\ \tabhline
      \textbf{Modulation} & 1024-QAM & 1024-QAM & \textbf{4096-QAM (4K)} \\ \tabhline
      \textbf{Multi-Band} & Single link at a time & Single link & \textbf{MLO} (Simultaneous!) \\ \tabhline
      \textbf{RU Allocation} & 1 RU per user & 1 RU per user & \textbf{Multi-RU} + Puncturing \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{AirEngine AP Scenario Selection Guide}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Scenario} & \hdrtext{Recommended Huawei AirEngine Family} \\
      \textbf{High-Density / Office} & \textbf{AirEngine 8771 / 6776} (Flagship Wi-Fi 7, 10GE PoE++ uplink, Smart Antennas!). \\ \tabhline
      \textbf{Dorm / Hotel Rooms} & \textbf{AirEngine 5776 / Agile Distributed RUs} (wall-plate in-room coverage, zero wall loss!). \\ \tabhline
      \textbf{Outdoor / Stadium} & \textbf{AirEngine 6776-57T / 8760R} (IP68 weatherproof, directional high-gain antennas!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SA_WANDCN = r"""% ==============================================================================
% sec_sa_wandcn.tex — Pages 6-8 [WANSA, SDWSA, DCNSA]: WAN, SD-WAN & DCN
% ==============================================================================

% ==============================================================================
% PAGE 6 [WANSA]: Intelligent IP WAN Solution (CloudWAN / Xinghe WAN)
% ==============================================================================
\pageheader[06 IP WAN Sol.]{Intelligent IP WAN Solution: SRv6, FlexE Slicing, iFIT \& NetEngine}{Converged Multi-Service Backbone, SRv6/G-SRv6 One-Hop Cloud, FlexE 5G Hard Slicing, iFIT ($10^{-6}$) \& NE8000 Sizing}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Huawei Intelligent IP WAN 4-Pillar Architecture (NetEngine + NCE-IP)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaIpWan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IP WAN Solution Value Mapping (Presales Architecture)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Customer Pain Point} & \hdrtext{Huawei Intelligent IP WAN Fix} \\
      \textbf{Multiple Siloed WANs} & \textbf{FlexE Hard Slicing} merges Prod, OA \& Video onto 1 optical backbone with 100\% TDM isolation! \\ \tabhline
      \textbf{Slow Cloud Access} & \textbf{SRv6 One-Hop Cloud} replaces complex MPLS LDP/RSVP-TE with native IPv6 service programming! \\ \tabhline
      \textbf{Blind SLA Outages} & \textbf{iFIT} measures real customer flows ($10^{-6}$ loss) and pinpoints faulty hops in seconds! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{NetEngine 8000 Series Positioning}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Router Tier} & \hdrtext{Typical Enterprise WAN Role} \\
      \textbf{NE8000 M1/M4/M8} & Compact access / metro PE / branch aggregation (SRv6 + FlexE ready!). \\ \tabhline
      \textbf{NE8000 F1A / X4 / X8} & High-capacity provincial / national core P \& DC-PE routers (400G/800G)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [SDWSA]: Enterprise SD-WAN Multi-Branch Solution Design
% ==============================================================================
\pageheader[07 SD-WAN Sol.]{Enterprise SD-WAN Multi-Branch Solution Design (AR6000 + NCE-WAN)}{Hybrid Link Cost Reduction, ZTP Rollout, L3--L7 App-ID + A-FEC Video Assurance, Dual-CPE Interlink \& AR6000 Sizing}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Huawei SD-WAN Multi-Branch Solution Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaSdwan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SD-WAN Architecture & CPE Sizing Rules}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Factor} & \hdrtext{Solution Architect Rule} \\
      \textbf{Throughput Sizing} & Always size AR6000 CPEs by \textbf{SD-WAN IPsec + App-ID + Security} throughput (NOT raw forwarding rate!). \\ \tabhline
      \textbf{Hardware Offload} & Huawei \textbf{AR6000 (CPU+NP)} offloads IPsec/DPI to NP ASICs (prevents 80\% L7 performance collapse on x86 CPEs!). \\ \tabhline
      \textbf{Topology Fit} & Hub-Spoke (central FW/POS), Full-Mesh (low-latency voice), Multi-PoP (global 1,000+ branches), IWG (legacy MPLS)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{NetEngine AR6000 CPE Positioning}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{AR6000 Series} & \hdrtext{Target Branch Scale} \\
      \textbf{AR651 / AR6121} & Small branch / retail store (5G/LTE + dual GE/10GE, desktop/1U). \\ \tabhline
      \textbf{AR6280 / AR6300} & Mid/Large branch & HQ Hub (modular SIC/WSIC slots, dual PSU, multi-Gbps IPsec!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 8 [DCNSA]: CloudFabric Intelligent Data Center Network Solution
% ==============================================================================
\pageheader[08 CloudFabric]{CloudFabric Intelligent DCN Solution: Spine-Leaf, iLossless AI \& MDC}{Full-Ethernet Convergence (Cloud + AI + Storage), iLossless Zero-Loss RoCEv2, Digital Twin Pre-Verify \& CloudEngine Sizing}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{Huawei CloudFabric Intelligent DCN 3-Pillar Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaDcn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{DCN Solution Positioning by Workload Type}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DC Workload} & \hdrtext{Oversub / Speed} & \hdrtext{Recommended CloudFabric Stack} \\
      \textbf{General Cloud} & 3:1 (25G / 100G) & Spine-Leaf VXLAN/EVPN + M-LAG + NCE-Fabric + USG \cmd{vsys} \\ \tabhline
      \textbf{AI / HPC Cluster} & \textbf{1:1 (100G / 400G)} & Dedicated \textbf{iLossless} Clos (PFC + AI ECN + DLB + INC)! \\ \tabhline
      \textbf{All-Flash SAN} & 1:1 / 2:1 (RoCEv2) & \textbf{iNoF} Lossless NVMe-oF replacing 32G Fibre Channel! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{CloudEngine Data Center Switch Portfolio}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Switch Series} & \hdrtext{DC Fabric Role} \\
      \textbf{CE16800 / CE12800} & Modular Spine / Core (400G/800G line cards, embedded AI chips!). \\ \tabhline
      \textbf{CE6866 / CE6885} & High-density 25G/100G Server Leaf ToRs (M-LAG + VXLAN + iLossless!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phase 2 (Pages 09-16) so 16-page build passes ----------
MACROS_SA_P2 = "% macros_sa_p2.tex — Populated in Phase 2 (Pages 09-16)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in Phase 2.}}\n"
    )


SEC_SA_PORT = "\n\\clearpage\n\n".join([
    make_stub_page(9, "E2E Security", "Xinghe Intelligent SASE \\& End-to-End Enterprise Security Design", "Phase 2 Pending"),
    make_stub_page(10, "HW Portfolio", "Huawei Datacom Hardware Portfolio \\& Product Selection Matrix", "Phase 2 Pending"),
    make_stub_page(11, "NCE \\& AI", "iMaster NCE Autonomous Driving Platform \\& NetMaster AI O\\&M", "Phase 2 Pending"),
])

SEC_SA_METHOD = "\n\\clearpage\n\n".join([
    make_stub_page(12, "Survey \\& Val", "Presales Discovery: Requirement Survey \\& Pain-Point-to-Value Mapping", "Phase 2 Pending"),
    make_stub_page(13, "HLD \\& LLD", "Architecture Blueprinting: HLD vs LLD, Redundancy \\& Cutover", "Phase 2 Pending"),
    make_stub_page(14, "BoQ \\& Lic.", "Commercial Sizing: BoQ, Optics/PoE, N1 Licensing \\& TCO/ROI", "Phase 2 Pending"),
])

SEC_SA_EXAM = "\n\\clearpage\n\n".join([
    make_stub_page(15, "SA Cases", "Integrated Multi-Domain Enterprise Solution Architecture Cases", "Phase 2 Pending"),
    make_stub_page(16, "SA Traps", "Top 10 HCIP-Datacom Solution Architect V1.0 Exam Traps", "Phase 2 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_sa_p1.tex": MACROS_SA_P1,
    "macros_sa_p2.tex": MACROS_SA_P2,
    "sec_sa_overview.tex": SEC_SA_OVERVIEW,
    "sec_sa_campus.tex": SEC_SA_CAMPUS,
    "sec_sa_wandcn.tex": SEC_SA_WANDCN,
    "sec_sa_port.tex": SEC_SA_PORT,
    "sec_sa_method.tex": SEC_SA_METHOD,
    "sec_sa_exam.tex": SEC_SA_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-08)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
