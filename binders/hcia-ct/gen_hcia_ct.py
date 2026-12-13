#!/usr/bin/env python3
r"""
gen_hcia_ct.py — Complete 12-Page Reference Binder Generator (Single-Shot)
Huawei HCIA-CT V1.0 (Communication Technology: Datacom + Optical + Enterprise Wireless)
12 Pages (6 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcia-ct
    cd ~/Projects/huawei/binders/hcia-ct
    python3 gen_hcia_ct.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIA-CT V1.0 Communication Technology Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIA-CT V1.0 Datacom, Optical \& Enterprise Wireless Reference}
\newcommand{\hwBinderRev}{HCIA-CT V1.0 Reference Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/CTOv,3/DCNet,4/OptAc,5/OptTr,6/F5G,7/5GPrv,8/Micro,9/DIS,10/NCECT,11/Cases,12/Traps%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIA-CT V1.0
EXPECTED_PAGES := 12
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIA-CT V1.0 Communication Technology Reference Binder
% 12 Pages (6 Duplex A4 Landscape Sheets) | Shared common/ Monorepo Engine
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

\input{macros_ct}

\begin{document}

\input{sec_index}        % Pg 01 [Idx] Clickable 12-sheet directory, 3-Pillar CT & Make
\clearpage
\input{sec_ct_datacom}   % Pg 02-03 [CTOv, DCNet] CT Overview & Datacom Solutions
\clearpage
\input{sec_ct_optical}   % Pg 04-06 [OptAc, OptTr, F5G] PON, OTN/DWDM & F5G-A
\clearpage
\input{sec_ct_wireless}  % Pg 07-09 [5GPrv, Micro, DIS] 5G Private, Microwave & DIS
\clearpage
\input{sec_ct_exam}      % Pg 10-12 [NCECT, Cases, Traps] NCE, Industry Cases & Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 12-Sheet Directory & CT Stack
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIA-CT V1.0 Communication Technology Reference Binder}{Clickable 12-Sheet Directory, 3-Pillar CT Infrastructure (Datacom + Optical + Wireless), 5.5G / F5G-A \& Make}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 12-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{7.2}{9.2}{1.55}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.25cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core HCIA-CT V1.0 Topics (3 CT Domains)} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 12-sheet directory, 3-pillar CT map \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{CT Overview} & Intelligent-Era CT Infrastructure (5.5G, F5G-A, AI) & \dombadge{ceeBlue}{CT OV} & \cmd{sec\_ct\_datacom} \\ \dirhline
      \dirlink{3}{Datacom Net} & CloudCampus (Wi-Fi 7), SD-WAN, CloudWAN \& CloudFabric & \dombadge{ceeBlue}{DATACOM} & \cmd{sec\_ct\_datacom} \\ \grprule
      \dirlink{4}{Optical Access} & Passive Optical Network (GPON / 10G PON / 50G PON / POL) & \dombadge{ceeGreen}{OPTICAL} & \cmd{sec\_ct\_optical} \\ \dirhline
      \dirlink{5}{Optical Trans} & DWDM, OTN, fgOTN Hard Pipes \& OptiX OSN Series & \dombadge{ceeGreen}{OPTICAL} & \cmd{sec\_ct\_optical} \\ \dirhline
      \dirlink{6}{F5G-A \& Sense} & F5G-Advanced Evolution, FTTO/FTTR \& Optical Sensing & \dombadge{ceeGreen}{F5G-A} & \cmd{sec\_ct\_optical} \\ \grprule
      \dirlink{7}{5G Private} & Enterprise 5G / 5.5G Private Networks, UPF Sink \& Slices & \dombadge{wireOrange}{WIRELESS} & \cmd{sec\_ct\_wireless} \\ \dirhline
      \dirlink{8}{Micro \& eLTE} & Enterprise Microwave Backhaul \& eLTE Private Wireless & \dombadge{wireOrange}{WIRELESS} & \cmd{sec\_ct\_wireless} \\ \dirhline
      \dirlink{9}{Indoor DIS} & Digital Indoor System (LampSite) \& 5G Indoor Coverage & \dombadge{wireOrange}{WIRELESS} & \cmd{sec\_ct\_wireless} \\ \grprule
      \dirlink{10}{Unified NCE} & iMaster NCE Cross-Domain CT Management, Control \& AI & \dombadge{ceeViolet}{NCE AI} & \cmd{sec\_ct\_exam} \\ \dirhline
      \dirlink{11}{CT Cases} & Converged Industry Cases: Power Grid, Smart Airport \& Port & \dombadge{fiberAqua}{CASES} & \cmd{sec\_ct\_exam} \\ \dirhline
      \dirlink{12}{Exam Traps} & Top 10 High-Frequency HCIA-CT V1.0 Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_ct\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{Three Pillars of Huawei CT Infrastructure}
  {%
    \hwTabStyle{7.2}{9.2}{1.42}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CT Pillar} & \hdrtext{Core Technologies \& Product Families} \\
      \textbf{1. Datacom} & CloudEngine, AirEngine Wi-Fi 7, NetEngine AR/NE \\ \tabhline
      \textbf{2. Optical} & OptiXaccess (PON/POL), OptiXtrans (OTN/DWDM) \\ \tabhline
      \textbf{3. Ent Wireless} & 5G/5.5G Private, LampSite DIS, RTN Microwave, eLTE \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{CT + IT Synergy: \normalfont \textbf{Communication Technology (CT)} provides ubiquitous connectivity, partnering with \textbf{Kunpeng/Ascend} compute and storage.}

  \vspace{6pt}
  \sectitle[wireOrange]{Key 5.5G \& F5G-A Target Benchmarks}
  {%
    \hwTabStyle{7.2}{9.2}{1.40}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Evolution Target} & \hdrtext{Headline Specification} \\
      \textbf{5.5G (5G-A)} & \textbf{10\,Gbps} downlink, \textbf{1\,Gbps} uplink, 100B connections! \\ \tabhline
      \textbf{F5G-A (Optical)} & \textbf{50G PON} access + \textbf{800G/1.6T} DWDM + \textbf{fgOTN} (10\,Mbps)! \\ \tabhline
      \textbf{POL (FTTO)} & Passive ODN (zero power), \textbf{20\,km} reach, 1:64 split! \\ \tabbottomrule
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

MACROS_CT = r"""% ==============================================================================
% macros_ct.tex — Shared hw_tikz Diagrams for Pages 02-11 (HCIA-CT V1.0)
% ==============================================================================

% ---- P02: CT Logical Block Diagram (Datacom + Optical + Wireless) ------------
\newcommand{\tikzCtOverview}{%
  \cachetikz{ct-overview}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Huawei CT Communication Network Logical Architecture (Datacom + Optical + Enterprise Wireless)}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (c1) at (2.25, 1.72)
        {\textbf{1. Data Communication}\hwSub{Campus (Wi-Fi 7 / VXLAN)}\hwSub{WAN (SD-WAN / SRv6)}\hwSub{DCN (CloudFabric AI)}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (c2) at (6.90, 1.72)
        {\textbf{2. Optical Network}\hwSub{Optical Access (PON / POL)}\hwSub{Optical Transport (OTN/DWDM)}\hwSub{Optical Sensing (F5G-A)}};
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=1.24cm] (c3) at (11.55, 1.72)
        {\textbf{3. Enterprise Wireless}\hwSub{5G / 5.5G Private Network}\hwSub{Microwave \& eLTE}\hwSub{Digital Indoor System (DIS)}};

      \draw[hw biarr, ceeBlue] (c1.east) -- (c2.west);
      \draw[hw biarr, ceeGreen!80!black] (c2.east) -- (c3.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Unified Brain:} All 3 CT domains converge under \textbf{iMaster NCE} (Management, Control \& Analysis) to serve Cloud Compute \& Storage!}
    \end{tikzpicture}%
  }%
}

% ---- P03: Datacom 4-Domain Enterprise Portfolio ------------------------------
\newcommand{\tikzCtDatacom}{%
  \cachetikz{ct-datacom}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Data Communication Network Pillar: CloudCampus, SD-WAN, CloudWAN \& CloudFabric DCN}

      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (d1) at (1.82, 1.72)
        {\textbf{CloudCampus}\hwSub{AirEngine Wi-Fi 7}\hwSub{S-Series Switches}\hwSub{NAC + Free Mobility}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (d2) at (5.20, 1.72)
        {\textbf{SD-WAN}\hwSub{NetEngine AR6000}\hwSub{Hybrid MPLS/Inet/5G}\hwSub{App-ID + A-FEC}};
      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (d3) at (8.60, 1.72)
        {\textbf{CloudWAN}\hwSub{NetEngine 8000}\hwSub{SRv6 + FlexE Slice}\hwSub{iFIT ($10^{-6}$) SLA}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (d4) at (11.98, 1.72)
        {\textbf{CloudFabric DCN}\hwSub{CloudEngine 16800}\hwSub{VXLAN/EVPN + M-LAG}\hwSub{iLossless AI Eth}};

      \draw[hw biarr, headerbg] (d1.east) -- (d2.west);
      \draw[hw biarr, headerbg] (d2.east) -- (d3.west);
      \draw[hw biarr, headerbg] (d3.east) -- (d4.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Datacom Role:} Provides intelligent IP packet switching, routing, and security across campuses, branches, WANs, and DCs!}
    \end{tikzpicture}%
  }%
}

% ---- P04: Optical Access Network (PON / OLT / ODN / ONU / POL) ---------------
\newcommand{\tikzCtOptAccess}{%
  \cachetikz{ct-opt-access}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Optical Access Network (PON / POL): OLT $\to$ Passive ODN Splitter (Zero Power!) $\to$ ONU / ONT}

      \node[hw dev, hw blue, minimum width=2.45cm, minimum height=0.68cm] (olt) at (1.58, 1.72) {OLT (OptiXaccess)\hwSub{Central Office / Core}\hwSub{GPON / 10G / 50G PON}};
      \node[hw box, hw green, minimum width=3.35cm, minimum height=0.88cm] (odn) at (6.05, 1.72) {\textbf{Passive ODN (Splitter)}\hwSub{1:32 / 1:64 Optical Split}\hwSub{\textbf{Zero Power / Zero Cooling!}}\hwSub{Reach up to \textbf{20\,km}}};
      \node[hw dev, hw orange, minimum width=2.65cm, minimum height=0.52cm] (on1) at (11.35, 2.20) {ONU / ONT (FTTH/FTTO)\hwSub{Office / Room / AP}};
      \node[hw dev, hw violet, minimum width=2.65cm, minimum height=0.52cm] (on2) at (11.35, 1.24) {Industrial ONU\hwSub{Power Grid / Camera}};

      \draw[hw biarr, ceeBlue, line width=0.95pt] (olt.east) -- node[hw lbl, above=1pt, text=ceeBlue] {1 Fiber (WDM)} (odn.west);
      \draw[hw biarr, wireOrange] (odn.east) -- (on1.west);
      \draw[hw biarr, ceeViolet] (odn.east) -- (on2.west);

      \hwNoteStrip[hw green]{6.90, 0.30}{13.20cm}{\textbf{PON Multiplexing:} Downstream = \textbf{Broadcast} (AES encrypted); Upstream = \textbf{TDMA} (time-division slots per ONU)!}
    \end{tikzpicture}%
  }%
}

% ---- P05: Optical Transport Network (DWDM / OTN / fgOTN) ---------------------
\newcommand{\tikzCtOptTrans}{%
  \cachetikz{ct-opt-trans}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Optical Transport Network: DWDM (Multi-Wavelength) + OTN / fgOTN Hard Pipes (OptiXtrans OSN)}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (o1) at (2.25, 1.72)
        {\textbf{1. DWDM (Wavelengths)}\hwSub{80--120 $\lambda$ on 1 Fiber}\hwSub{400G / 800G per $\lambda$}\hwSub{Ultra-Long Haul (1000km+)}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (o2) at (6.90, 1.72)
        {\textbf{2. OTN (ITU G.709)}\hwSub{ODUflex Hard TDM Pipes}\hwSub{Optical + Electrical Cross}\hwSub{ASON Mesh $<$50ms!}};
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=1.24cm] (o3) at (11.55, 1.72)
        {\textbf{3. fgOTN (Fine-Grain)}\hwSub{10\,Mbps Hard Slices!}\hwSub{Replaces Legacy SDH}\hwSub{Power / Rail Control}};

      \draw[hw arr, ceeBlue] (o1.east) -- (o2.west);
      \draw[hw arr, ceeGreen!80!black] (o2.east) -- (o3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{OTN vs IP Routing:} OTN provides deterministic L1 optical hard pipes (ultra-low jitter, 100\% isolation) underneath IP backbones!}
    \end{tikzpicture}%
  }%
}

% ---- P06: F5G-Advanced (F5G-A) & Optical Sensing -----------------------------
\newcommand{\tikzCtFfiveG}{%
  \cachetikz{ct-f5g-sense}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{F5G-Advanced (F5G-A): 10G Everywhere (50G PON / FTTR / FTTO) \& Optical Fiber Sensing}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (f1) at (2.25, 1.72)
        {\textbf{FTTR / FTTO (All-Opt)}\hwSub{Fiber to the Room/Office}\hwSub{Replaces Copper Cat6}\hwSub{30-Yr Fiber Lifespan!}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (f2) at (6.90, 1.72)
        {\textbf{Green \& Deterministic}\hwSub{Passive ODN Cuts Power}\hwSub{Microsecond fgOTN}\hwSub{800G/1.6T Backbone}};
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=1.24cm] (f3) at (11.55, 1.72)
        {\textbf{Optical Sensing (oDSP)}\hwSub{Fiber = Vibration Sensor}\hwSub{Oil Pipeline / Perimeter}\hwSub{AI Intrusion Detect!}};

      \draw[hw biarr, ceeBlue] (f1.east) -- (f2.west);
      \draw[hw biarr, ceeViolet] (f2.east) -- (f3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Optical Sensing:} Uses existing optical fiber backscattering to detect pipeline leaks, rail hazards, and perimeter intrusions!}
    \end{tikzpicture}%
  }%
}

% ---- P07: Enterprise 5G / 5.5G Private Network Architecture ------------------
\newcommand{\tikzCtFiveGPriv}{%
  \cachetikz{ct-5g-private}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Enterprise 5G / 5.5G Private Network: Local UPF Sinking (Data Stays On-Campus!) \& Network Slicing}

      \node[hw dev, hw orange, minimum width=2.45cm, minimum height=0.66cm] (ue) at (1.58, 1.72) {Industrial 5G CPE\hwSub{AGV / Drone / PLC}\hwSub{uRLLC / eMBB}};
      \node[hw dev, hw blue, minimum width=2.55cm, minimum height=0.66cm] (gn) at (5.15, 1.72) {Campus gNodeB\hwSub{5G / 5.5G Base}\hwSub{10G DL / 1G UL}};
      \node[hw dev, hw green, minimum width=2.85cm, minimum height=0.66cm] (up) at (8.95, 1.72) {Local Edge UPF\hwSub{\textbf{Local Breakout!}}\hwSub{Data Never Leaves!}};
      \node[hw box, hw violet, minimum width=2.35cm, minimum height=0.66cm] (ap) at (12.35, 1.72) {\textbf{Factory MEC}\hwSub{AI Vision / PLC}\hwSub{$<$10ms Latency}};

      \draw[hw biarr, wireOrange] (ue.east) -- (gn.west);
      \draw[hw biarr, ceeBlue] (gn.east) -- node[hw lbl, above=1pt, text=ceeBlue] {N3} (up.west);
      \draw[hw biarr, ceeGreen!80!black] (up.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {N6} (ap.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{3 Deployment Models:} \textbf{Shared} (Slice), \textbf{Hybrid} (Local UPF Sink — most popular!), \textbf{Standalone} (Dedicated 5GC + Spectrum)!}
    \end{tikzpicture}%
  }%
}

% ---- P08: Enterprise Microwave Backhaul & eLTE Private Wireless --------------
\newcommand{\tikzCtMicroElte}{%
  \cachetikz{ct-micro-elte}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Enterprise Microwave (OptiX RTN)
      \hwPane{0.00, 0.00}{6.65, 3.05}{wireOrange}{Enterprise Microwave Backhaul (OptiX RTN)}

      \node[hw box, hw orange, minimum width=6.10cm, minimum height=1.24cm] (mw) at (3.32, 1.72)
        {\textbf{Line-of-Sight Wireless Fiber (E-Band / Traditional)}\hwSub{10--25\,Gbps Long-Distance Links (No Trenching!)}\hwSub{Ideal for Oil/Gas, Remote Mines, Islands \& Bridges}};

      \hwNoteStrip[hw orange]{3.32, 0.34}{6.15cm}{Fastest backhaul rollout where fiber trenching is impossible!}

      % Right Pane: eLTE Private Broadband Trunking
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{eLTE Enterprise Private Wireless Network}

      \node[hw box, hw violet, minimum width=6.25cm, minimum height=1.24cm] (el) at (10.38, 1.72)
        {\textbf{Dedicated Spectrum Broadband Trunking (4G/eLTE)}\hwSub{Mission-Critical Voice (PTT) + HD Video + IoT Data}\hwSub{Used in Smart Grids, Metro Rail, Ports \& Public Safety}};

      \hwNoteStrip[hw violet]{10.38, 0.34}{6.35cm}{One private network unifies voice dispatch, video \& telemetry!}
    \end{tikzpicture}%
  }%
}

% ---- P09: Digital Indoor System (DIS / LampSite) -----------------------------
\newcommand{\tikzCtDis}{%
  \cachetikz{ct-indoor-dis}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Digital Indoor System (Huawei LampSite DIS): BBU $\to$ RHUB $\to$ pRRU (Multi-Band 5G Indoor)}

      \node[hw dev, hw blue, minimum width=2.55cm, minimum height=0.66cm] (bbu) at (1.65, 1.72) {BBU (Baseband)\hwSub{Central Equipment}\hwSub{Room (CPRI/eCPRI)}};
      \node[hw dev, hw green, minimum width=2.85cm, minimum height=0.66cm] (rh) at (6.05, 1.72) {RHUB (Hub Unit)\hwSub{Optical $\to$ Cat6A/Hybrid}\hwSub{PoE Power + Sync}};
      \node[hw dev, hw orange, minimum width=2.85cm, minimum height=0.66cm] (pr) at (11.05, 1.72) {pRRU (Pico RRU)\hwSub{Ceiling-Mounted}\hwSub{Multi-Band 4G/5G}};

      \draw[hw biarr, ceeBlue, line width=0.95pt] (bbu.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Fiber} (rh.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.95pt] (rh.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Cat6A / Hybrid} (pr.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{Why DIS Beats Legacy DAS:} Legacy coaxial DAS is passive, hard to upgrade to 5G MIMO \& unmonitored; \textbf{DIS} is digital \& visualized!}
    \end{tikzpicture}%
  }%
}

% ---- P10: Unified iMaster NCE Cross-Domain CT Platform -----------------------
\newcommand{\tikzCtNce}{%
  \cachetikz{ct-nce-unified}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{iMaster NCE: Unified Management, Control \& Analysis Across Datacom, Optical \& Wireless}

      \node[hw box, hw dark, minimum width=7.65cm, minimum height=0.58cm] (nce) at (6.90, 2.28)
        {\textbf{iMaster NCE (Intent-Driven Cross-Domain CT Brain)}\hwSub{Auto Provisioning $\vert$ Digital Map $\vert$ Telemetry AI $\vert$ Open Northbound APIs}};

      \node[hw box, hw blue, minimum width=3.85cm, minimum height=0.58cm] (d1) at (2.35, 1.06) {\textbf{NCE-Campus / WAN / Fabric}\hwSub{Datacom IP / VXLAN / SRv6}};
      \node[hw box, hw green, minimum width=3.85cm, minimum height=0.58cm] (d2) at (6.90, 1.06) {\textbf{NCE-T (Transport) / NCE-FAN}\hwSub{Optical OTN / DWDM / PON}};
      \node[hw box, hw orange, minimum width=3.85cm, minimum height=0.58cm] (d3) at (11.45, 1.06) {\textbf{MAE / Wireless Mgmt}\hwSub{5G Private / Microwave / DIS}};

      \draw[hw biarr, ceeBlue] (nce.south) -- (d1.north);
      \draw[hw biarr, ceeGreen!80!black] (nce.south) -- (d2.north);
      \draw[hw biarr, wireOrange] (nce.south) -- (d3.north);

      \hwNoteStrip[hw violet]{6.90, 0.28}{13.20cm}{\textbf{Cross-Domain Synergy:} Coordinates IP + Optical (IPoWDM) and Campus + Wireless for end-to-end SLA assurance!}
    \end{tikzpicture}%
  }%
}

% ---- P11: Converged CT Industry Cases (Power Grid & Smart Airport) -----------
\newcommand{\tikzCtCases}{%
  \cachetikz{ct-ind-cases}{%
    \begin{tikzpicture}[hw pic]
      % Left: Electric Power Distribution (Optical + Wireless)
      \hwPane{0.00, 0.00}{6.65, 3.05}{fiberAqua!85!black}{Case 1: Power Distribution (Optical + Wireless + HPLC)}

      \node[hw box, hw green, minimum width=6.10cm, minimum height=1.24cm] (pw) at (3.32, 1.72)
        {\textbf{10\,kV Upstream:} Industrial PON Fiber (full coverage)\hwSub{OR Private/Public Wireless (no fiber) $\to$ Substation}\hwSub{\textbf{400\,V Downstream:} HPLC (Power Line) to Smart Meters!}};

      \hwNoteStrip[hw aqua]{3.32, 0.34}{6.15cm}{Combines PON + Wireless + HPLC for 100\% grid telemetry!}

      % Right: Smart Airport (Optical + Datacom + Wireless)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeBlue}{Case 2: Smart Airport (POL + Datacom + 5G/Wi-Fi 7)}

      \node[hw box, hw blue, minimum width=6.25cm, minimum height=1.24cm] (ap) at (10.38, 1.72)
        {\textbf{Terminal:} IP + GPON POL (Retail/Gates/Cameras)\hwSub{\textbf{Core:} MPLS/SRv6 + Dual-ISP + VXLAN Multi-VN}\hwSub{\textbf{Airfield:} 5G Private / eLTE for Baggage \& Tugs!}};

      \hwNoteStrip[hw blue]{10.38, 0.34}{6.35cm}{Single converged CT architecture serves airlines, retail \& ATC!}
    \end{tikzpicture}%
  }%
}
"""

SEC_CT_DATACOM = r"""% ==============================================================================
% sec_ct_datacom.tex — Pages 2-3 [CTOv, DCNet]: CT Overview & Datacom Pillar
% ==============================================================================

% ==============================================================================
% PAGE 2 [CTOv]: Intelligent-Era CT Infrastructure Overview
% ==============================================================================
\pageheader[02 CT Overview]{Communication Technology (CT) Infrastructure Overview}{Connectivity + Computing + Storage Foundation, 3 CT Domains (Datacom / Optical / Enterprise Wireless) \& 5.5G / F5G-A}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Huawei CT Logical Block Diagram (Datacom + Optical + Wireless)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtOverview}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{CT Technology Trends in the Intelligent Era}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Trend} & \hdrtext{Industry-Wide Impact} \\
      \textbf{Striding to 5.5G} & 10$\times$ network capability: \textbf{10\,Gbps} downlink, \textbf{1\,Gbps} uplink, 100 billion connections, and native AI! \\ \tabhline
      \textbf{All-Optical F5G-A} & 50G PON + 800G/1.6T DWDM + fgOTN (10\,Mbps hard slices) + Optical Sensing! \\ \tabhline
      \textbf{AI-Native Networks} & Custom industry AI models + iMaster NCE autonomous driving (L4) across all CT domains! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{How the 3 CT Domains Complement Each Other}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Domain} & \hdrtext{Primary Strength} \\
      \textbf{Datacom (IP)} & Flexible packet routing, multi-service VPNs, security \& AI DCNs. \\ \tabhline
      \textbf{Optical (L0/L1)} & Massive fiber capacity, ultra-low latency, passive ODN \& hard TDM isolation. \\ \tabhline
      \textbf{Ent Wireless} & Ubiquitous mobility, rapid deployment without cabling \& industrial IoT reach! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [DCNet]: Data Communication Network Pillar Overview
% ==============================================================================
\pageheader[03 Datacom Net]{Data Communication Network Pillar: Campus, WAN, SD-WAN \& DCN}{Four Enterprise Datacom Scenarios, Huawei Xinghe Intelligent Network Solutions \& Key Technologies}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Data Communication 4-Domain Enterprise Solution Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtDatacom}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Four Datacom Scenarios \& Huawei Flagship Solutions}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Scenario} & \hdrtext{Huawei Solution} & \hdrtext{Core Technology Highlights} \\
      \textbf{Campus} & CloudCampus & AirEngine Wi-Fi 7 (10G), VXLAN Multi-VN, Free Mobility \\ \tabhline
      \textbf{Branch WAN} & SD-WAN & AR6000 (CPU+NP), Hybrid Links, App-ID \& A-FEC \\ \tabhline
      \textbf{Bearer WAN} & CloudWAN & NetEngine 8000, SRv6, FlexE Hard Slicing \& iFIT \\ \tabhline
      \textbf{Data Center} & CloudFabric & CloudEngine Spine-Leaf, M-LAG, VXLAN \& iLossless AI \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Key Datacom Value Drivers}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Driver} & \hdrtext{Enterprise Outcome} \\
      \textbf{Experience-Centric} & Wi-Fi 7 + VIP Fast-Track + A-FEC guarantee zero-freeze video \& cloud apps! \\ \tabhline
      \textbf{Zero-Loss AI} & iLossless Ethernet replaces InfiniBand \& Fibre Channel for AI training \& storage! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_CT_OPTICAL = r"""% ==============================================================================
% sec_ct_optical.tex — Pages 4-6 [OptAc, OptTr, F5G]: Optical Communication
% ==============================================================================

% ==============================================================================
% PAGE 4 [OptAc]: Optical Access Network (PON / POL)
% ==============================================================================
\pageheader[04 Optical Access]{Optical Access Network: GPON / 10G PON / 50G PON \& Campus POL}{Passive Optical Network (OLT / ODN / ONU), Downstream Broadcast vs Upstream TDMA, POL Advantages \& Applications}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Passive Optical Network (PON / POL) Architecture (OLT $\to$ ODN $\to$ ONU)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtOptAccess}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{PON Standards Evolution (GPON $\to$ 10G PON $\to$ 50G PON)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{PON Standard} & \hdrtext{Down / Up Rate} & \hdrtext{Primary Application} \\
      \textbf{GPON} & 2.5\,Gbps / 1.25\,Gbps & Standard FTTH broadband, legacy hotel/campus POL \\ \tabhline
      \textbf{XGS-PON (10G)} & \textbf{10\,Gbps / 10\,Gbps} & Symmetric Wi-Fi 6/7 campus POL, 5G small-cell, B2B! \\ \tabhline
      \textbf{50G PON} & \textbf{50\,Gbps / 25--50\,Gbps} & Next-gen F5G-A 10G-everywhere campus \& industrial! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Why Enterprise Campuses Adopt POL (FTTO)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{POL Advantage} & \hdrtext{Compared to Traditional Copper LAN} \\
      \textbf{Passive ODN} & Optical splitters need \textbf{zero power \& zero cooling} — eliminates floor ELV closets! \\ \tabhline
      \textbf{20\,km Reach} & Beats the 100\,m Cat6 Ethernet limit by 200$\times$; immune to EMI (ideal for hospitals/factories)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 5 [OptTr]: Optical Transport Network (DWDM / OTN / fgOTN)
% ==============================================================================
\pageheader[05 Optical Trans]{Optical Transport Network: DWDM, OTN, fgOTN \& ASON Protection}{Dense Wavelength Division Multiplexing (DWDM), OTN Hard TDM Pipes (ITU G.709), Fine-Grain fgOTN \& ASON $<$50\,ms}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Optical Transport Evolution: DWDM + OTN + Fine-Grain fgOTN}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtOptTrans}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{OTN / fgOTN vs Legacy SDH / MSTP Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Legacy SDH / MSTP} & \hdrtext{OTN + fgOTN (OptiXtrans OSN)} \\
      \textbf{Capacity} & Max 10\,Gbps (STM-64) & \textbf{400G / 800G per $\lambda$} (Tbps per fiber!) \\ \tabhline
      \textbf{Min Hard Pipe} & 2\,Mbps (E1/VC-12) & \textbf{10\,Mbps (fgOTN)} — replaces SDH cleanly! \\ \tabhline
      \textbf{Protection} & Ring MSP ($<$50\,ms) & \textbf{ASON Mesh} (survives multiple fiber cuts!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Key Optical Transport Use Cases}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Use Case} & \hdrtext{Why Optical Transport Is Mandatory} \\
      \textbf{DC Interconnect} & Financial active-active DCs use DWDM/OTN for ultra-low-latency, Tbps encrypted fiber links! \\ \tabhline
      \textbf{Power / Rail Grid} & Uses \textbf{fgOTN} 10\,Mbps hard pipes for relay protection \& train signaling (zero packet jitter)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [F5G]: F5G-Advanced (F5G-A) & Optical Fiber Sensing
% ==============================================================================
\pageheader[06 F5G-A \& Sense]{F5G-Advanced (F5G-A): All-Optical Evolution \& Optical Sensing}{ETSI F5G-A 6 Dimensions, FTTR/FTTO All-Optical Access, Green Fiber Savings \& Optical Fiber Sensing (oDSP)}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{F5G-Advanced Pillars: FTTR/FTTO, Green Determinism \& Optical Sensing}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtFfiveG}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Optical Sensing (OptiXsense) Industry Applications}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Industry Scenario} & \hdrtext{How Optical Fiber Sensing Works} \\
      \textbf{Oil \& Gas Pipelines} & Detects third-party excavation vibrations along 100\,km+ pipelines with meter-level accuracy! \\ \tabhline
      \textbf{Perimeter Security} & Buried/fence optical fiber replaces cameras in fog/darkness with AI false-alarm filtering! \\ \tabhline
      \textbf{Smart Railways} & Monitors rail track anomalies \& landslides continuously along fiber routes! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{F5G-A Green & Sustainability Value}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Green Factor} & \hdrtext{Operational Benefit} \\
      \textbf{Fiber vs Copper} & Fiber consumes far less power per Gbps, weighs 80\% less, and lasts \textbf{30+ years} without recabling! \\ \tabhline
      \textbf{Passive ODN} & Eliminates active aggregation switches on every floor, cutting campus power bills by 30\%+! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_CT_WIRELESS = r"""% ==============================================================================
% sec_ct_wireless.tex — Pages 7-9 [5GPrv, Micro, DIS]: Enterprise Wireless
% ==============================================================================

% ==============================================================================
% PAGE 7 [5GPrv]: Enterprise 5G / 5.5G Private Networks
% ==============================================================================
\pageheader[07 5G Private]{Enterprise 5G / 5.5G Private Networks \& Local UPF Sinking}{Three 5G Private Deployment Models (Shared / Hybrid / Standalone), Local Edge UPF Breakout, MEC \& Industrial Use Cases}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Enterprise 5G / 5.5G Private Network with Local Edge UPF Sinking}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtFiveGPriv}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Three Enterprise 5G Private Network Deployment Models}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Deploy Model} & \hdrtext{Dedicated Assets} & \hdrtext{Security, Latency \& Cost Fit} \\
      \textbf{1. Shared Slice} & Virtual E2E Slice & Lowest CAPEX; carrier public 5G + QoS slicing. \\ \tabhline
      \textbf{2. Hybrid (UPF)} & \textbf{Local UPF + MEC} & \textbf{Most Popular!} Data stays on-campus; $<10$\,ms! \\ \tabhline
      \textbf{3. Standalone} & Full 5GC + gNodeB & Air-gapped security (mines, ports, defense)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{5G Private vs Wi-Fi 7 in Industrial Campuses}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Scenario Fit} & \hdrtext{Best Wireless Choice} \\
      \textbf{Office / Indoor} & \textbf{Wi-Fi 7}: lowest cost per Gbps, unlicensed spectrum, massive laptop/phone ecosystem! \\ \tabhline
      \textbf{Wide Outdoor / AGV} & \textbf{5G Private}: licensed interference-free spectrum, seamless high-speed handover (ports/mines)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 8 [Micro]: Enterprise Microwave Backhaul & eLTE Private Wireless
% ==============================================================================
\pageheader[08 Micro \& eLTE]{Enterprise Microwave Backhaul (OptiX RTN) \& eLTE Private Wireless}{Line-of-Sight E-Band / Traditional Microwave Wireless Fiber, eLTE Broadband Trunking (Voice+Video+Data) \& Use Cases}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Enterprise Microwave Backhaul (OptiX RTN) \& eLTE Private Wireless}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtMicroElte}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Microwave vs Fiber vs eLTE Selection Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Wireless Tech} & \hdrtext{Primary Role} & \hdrtext{Key Advantage} \\
      \textbf{Microwave (RTN)} & P2P Long-Haul Backhaul & 10--25\,Gbps wireless fiber; zero trenching across rivers/deserts! \\ \tabhline
      \textbf{eLTE Private} & Wide-Area Trunking & Dedicated spectrum unifying PTT voice, HD video \& IoT telemetry! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Key Microwave Design Considerations}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Factor} & \hdrtext{Engineering Requirement} \\
      \textbf{Line-of-Sight} & Requires clear Fresnel zone between antennas; rain fade impacts E-band ($>$60\,GHz) more than 6--23\,GHz! \\ \tabhline
      \textbf{Super Dual-Band} & Combines E-band (high BW) + traditional band (long range) for 99.999\% all-weather backhaul! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 9 [DIS]: Digital Indoor System (LampSite DIS)
% ==============================================================================
\pageheader[09 Indoor DIS]{Digital Indoor System (Huawei LampSite DIS) for 5G Indoor Coverage}{Why 80\%+ Mobile Traffic Is Indoor, BBU $\to$ RHUB $\to$ pRRU Digital Architecture \& DIS vs Legacy Coaxial DAS}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Huawei LampSite Digital Indoor System (BBU $\to$ RHUB $\to$ pRRU)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtDis}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Digital Indoor System (DIS) vs Legacy Coaxial DAS}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Legacy Coaxial DAS} & \hdrtext{Digital Indoor System (DIS)} \\
      \textbf{Cabling} & Thick RF coaxial cable (high loss) & \textbf{Fiber + Cat6A / Hybrid} (PoE powered!) \\ \tabhline
      \textbf{5G / MIMO} & Poor (requires full recabling) & \textbf{Native 4T4R 5G + Multi-Band!} \\ \tabhline
      \textbf{O\&M Visibility} & Blind (passive RF components) & \textbf{Fully visualized} down to every pRRU! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Target Venues for LampSite DIS}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Venue Type} & \hdrtext{DIS Value} \\
      \textbf{Airports / Stadiums} & High-density multi-operator 5G coverage with seamless cell splitting! \\ \tabhline
      \textbf{Smart Factories} & Ultra-reliable indoor 5G positioning \& low-latency AGV/robot control! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_CT_EXAM = r"""% ==============================================================================
% sec_ct_exam.tex — Pages 10-12 [NCECT, Cases, Traps]: NCE, Cases & Traps
% ==============================================================================

% ==============================================================================
% PAGE 10 [NCECT]: Unified iMaster NCE Cross-Domain CT Platform
% ==============================================================================
\pageheader[10 Unified NCE]{iMaster NCE: Unified Cross-Domain CT Management, Control \& Analysis}{4-in-1 Autonomous Driving Platform Across Datacom (Campus/WAN/DCN), Optical (NCE-T/FAN) \& Enterprise Wireless}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{iMaster NCE Cross-Domain CT Management, Control \& Analysis}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtNce}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{iMaster NCE Domain Modules Quick Mapping}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NCE Module} & \hdrtext{Managed CT Domain} \\
      \textbf{NCE-Campus / WAN / IP} & Enterprise Campus, SD-WAN Branches \& IP Bearer WANs \\ \tabhline
      \textbf{NCE-Fabric} & CloudFabric Data Center Networks (Spine-Leaf VXLAN/AI) \\ \tabhline
      \textbf{NCE-T \& NCE-FAN} & \textbf{NCE-T}: Optical Transport (OTN/DWDM); \textbf{NCE-FAN}: Fixed Access (PON/POL)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Four Core Capabilities of iMaster NCE}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Capability} & \hdrtext{Operational Outcome} \\
      \textbf{1. Automation} & ZTP onboarding \& intent-driven provisioning across IP + Optical! \\ \tabhline
      \textbf{2. Intelligence} & Sub-second telemetry + AI fault prediction (1-3-5 O\&M)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 11 [Cases]: Converged CT Industry Cases (Power Grid & Smart Airport)
% ==============================================================================
\pageheader[11 CT Cases]{Converged CT Industry Cases: Electric Power Grid \& Smart Airport}{Real-World Combinations of Optical (PON/OTN), Datacom (IP/MPLS/VXLAN) \& Wireless (5G/eLTE/HPLC) Solutions}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{Converged CT Industry Blueprints (Power Distribution \& Smart Airport)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCtCases}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{CT Combination Matrix Across Four Key Verticals}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Industry} & \hdrtext{CT Domains Combined} & \hdrtext{Core Business Outcome} \\
      \textbf{Electric Power} & PON + Wireless + HPLC & 100\% distribution transformer \& smart meter visibility! \\ \tabhline
      \textbf{Smart Airport} & POL + Datacom + 5G & Unified terminal Wi-Fi/retail + airfield 5G vehicle dispatch! \\ \tabhline
      \textbf{Smart Port/Mine} & 5G Private + OTN + DCN & Remote unmanned crane/truck control ($<$20\,ms)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{CT Solution Selection Golden Rule}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Rule} & \hdrtext{How to Combine CT Domains} \\
      \textbf{Right Tool per Hop} & Use \textbf{Optical} for long-haul/passive access, \textbf{Datacom} for IP routing/DCN, and \textbf{Wireless} for mobile/remote endpoints! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [Traps]: Top 10 High-Frequency HCIA-CT V1.0 Exam Traps
% ==============================================================================
\pageheader[12 Exam Traps]{Top 10 High-Frequency HCIA-CT V1.0 Exam Traps}{Rapid-Fire Distinctions Across CT Pillars, 5.5G / F5G-A, PON/POL, OTN/fgOTN, Optical Sensing, 5G Private, Microwave \& DIS}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[withdrawnred]{Traps 1--5: CT Pillars, Datacom \& Optical}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical HCIA-CT Distinction} \\
      \textbf{1} & \textbf{3 CT Domains:} Communication Technology (CT) consists of \textbf{Data Communication}, \textbf{Optical Communication}, and \textbf{Enterprise Wireless}! \\ \tabhline
      \textbf{2} & \textbf{5.5G Targets:} \textbf{10\,Gbps} downlink, \textbf{1\,Gbps} uplink, 100 billion connections, and native AI! \\ \tabhline
      \textbf{3} & \textbf{PON Multiplexing:} Downstream uses \textbf{Broadcast}; Upstream uses \textbf{TDMA}; ODN splitters require \textbf{zero power}! \\ \tabhline
      \textbf{4} & \textbf{fgOTN Hard Pipes:} Provides \textbf{10\,Mbps} fine-grain optical TDM slices to replace legacy SDH/MSTP in power \& rail! \\ \tabhline
      \textbf{5} & \textbf{Optical Sensing:} Uses fiber backscattering (oDSP) to detect pipeline excavations \& perimeter intrusions without cameras! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeBlue]{Traps 6--10: Wireless, NCE \& Industry Cases}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical HCIA-CT Distinction} \\
      \textbf{6} & \textbf{5G Local UPF Sink:} Keeps enterprise production data strictly on-campus with $<10$\,ms MEC latency! \\ \tabhline
      \textbf{7} & \textbf{Microwave Backhaul:} Delivers 10--25\,Gbps line-of-sight wireless fiber where trenching is impossible (islands/deserts/oil)! \\ \tabhline
      \textbf{8} & \textbf{DIS vs Legacy DAS:} LampSite \textbf{DIS} (BBU$\to$RHUB$\to$pRRU) uses Fiber/Cat6A, supports 5G MIMO \& is fully visualized! \\ \tabhline
      \textbf{9} & \textbf{NCE-T vs NCE-FAN:} \textbf{NCE-T} manages Optical Transport (OTN/DWDM); \textbf{NCE-FAN} manages Fixed Optical Access (PON/POL)! \\ \tabhline
      \textbf{10} & \textbf{Power Distribution CT:} Uses \textbf{PON / Wireless} for 10\,kV upstream backhaul and \textbf{HPLC} for 400\,V smart meter downstream! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_ct.tex": MACROS_CT,
    "sec_ct_datacom.tex": SEC_CT_DATACOM,
    "sec_ct_optical.tex": SEC_CT_OPTICAL,
    "sec_ct_wireless.tex": SEC_CT_WIRELESS,
    "sec_ct_exam.tex": SEC_CT_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nHCIA-CT V1.0 complete (all 12 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
