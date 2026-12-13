#!/usr/bin/env python3
r"""
gen_hcie_dc_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-07)
Huawei HCIE-Datacom V1.0 (H12-891 Written / H12-892 Lab)
24 Pages (12 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcie-datacom
    cd ~/Projects/huawei/binders/hcie-datacom
    python3 gen_hcie_dc_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIE-Datacom V1.0 (H12-891 / H12-892) Expert Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIE-Datacom V1.0 Expert Written \& Lab Reference}
\newcommand{\hwBinderRev}{HCIE-Datacom V1.0 (H12-891 / H12-892) Expert Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/IGP,3/BGP,4/IPv6,5/MPLSV,6/IntAS,7/EVPN,8/VXLAN,9/Camp1,10/Camp2,11/WAN1,12/SDW1,%
  13/SDW2,14/SRM1,15/SRM2,16/TILFA,17/SRv6A,18/SRv6B,19/CldWN,20/NetAu,21/Telem,22/Arch,23/LabEx,24/Traps%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIE-Datacom V1.0 (H12-891 / H12-892)
EXPECTED_PAGES := 24
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIE-Datacom V1.0 (H12-891 / H12-892) Expert Reference Binder
% 24 Pages (12 Duplex A4 Landscape Sheets) | Shared common/ Monorepo Engine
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

\input{macros_rtg_vpn}
\input{macros_camp_sr}
\input{macros_srv6_exam}

\begin{document}

\input{sec_index}       % Pg 01 [Idx] Clickable 24-sheet directory, 10-Lab map & Make
\clearpage
\input{sec_adv_rtg}     % Pg 02-04 [IGP, BGP, IPv6] Advanced IPv4/IPv6 IGP & BGP (Labs 1 & 4)
\clearpage
\input{sec_vpn_evpn}    % Pg 05-07 [MPLSV, IntAS, EVPN] MPLS VPN, Inter-AS & EVPN (Labs 2 & 3)
\clearpage
\input{sec_campus_exp}  % Pg 08-10 [VXLAN, Camp1, Camp2] VXLAN & CloudCampus (Labs 5 & 6)
\clearpage
\input{sec_sdwan_exp}   % Pg 11-13 [WAN1, SDW1, SDW2] Enterprise WAN & SD-WAN (Lab 7)
\clearpage
\input{sec_srmpls_exp}  % Pg 14-16 [SRM1, SRM2, TILFA] SR-MPLS BE/TE/Policy & TI-LFA (Lab 8)
\clearpage
\input{sec_srv6_wan}    % Pg 17-19 [SRv6A, SRv6B, CldWN] SRv6 & CloudWAN 3.0 (Lab 9)
\clearpage
\input{sec_prog_auto}   % Pg 20-21 [NetAu, Telem] Open Programmability & Telemetry (Lab 10)
\clearpage
\input{sec_hcie_exam}   % Pg 22-24 [Arch, LabEx, Traps] Panorama, Lab Tactics & Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 24-Sheet Directory & HCIE-Datacom Map
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIE-Datacom V1.0 (H12-891 / H12-892) Expert Reference Binder}{Clickable 24-Sheet Directory, 10-Lab Expert Curriculum, Cross-Domain Architecture Scope \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 24-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.5}{8.1}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.05cm} L K{1.30cm} M{2.25cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core HCIE-Datacom V1.0 Topics \& Expert Labs} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 24-sheet directory, 10-lab map, exam scope \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Adv. IGP} & OSPF/IS-IS fast conv (I-SPF/PRC/LFA), Route Leak, Stub-Rtr & \dombadge{ceeBlue}{LAB 1} & \cmd{sec\_adv\_rtg} \\ \dirhline
      \dirlink{3}{Adv. BGP} & 13-step selection, RR/Confed, ORR/Add-Path, GTSM/BMP & \dombadge{ceeBlue}{LAB 1} & \cmd{sec\_adv\_rtg} \\ \dirhline
      \dirlink{4}{IPv6 Routing} & OSPFv3 (LSA 8/9), IS-ISv6 MT, BGP4+, Dual-Stack/NAT64 & \dombadge{ceeBlue}{LAB 4} & \cmd{sec\_adv\_rtg} \\ \grprule
      \dirlink{5}{MPLS L3VPN} & VRF/RD/RT, Hub-Spoke, HoVPN, Sham-Link, VPN FRR & \dombadge{ceeViolet}{LAB 2} & \cmd{sec\_vpn\_evpn} \\ \dirhline
      \dirlink{6}{Inter-AS VPN} & Option A (VRF-VRF), Option B (ASBR), Option C (1 \& 2) & \dombadge{ceeViolet}{LAB 2} & \cmd{sec\_vpn\_evpn} \\ \dirhline
      \dirlink{7}{EVPN Multi-H} & EVPN Type 1--5, ESI All-Active/Single-Active, DF, Aliasing & \dombadge{ceeViolet}{LAB 3} & \cmd{sec\_vpn\_evpn} \\ \grprule
      \dirlink{8}{VXLAN Expert} & Distributed GW, Symmetric IRB, Anycast VBDIF, ARP Supp. & \dombadge{ceeGreen}{LAB 5} & \cmd{sec\_campus\_exp} \\ \dirhline
      \dirlink{9}{CloudCampus I} & Virtualized Campus Fabric, Underlay/Border/Edge/Extended & \dombadge{ceeGreen}{LAB 6} & \cmd{sec\_campus\_exp} \\ \dirhline
      \dirlink{10}{CloudCampus II} & NAC (802.1X/MAC/Portal), Free Mobility, Native AC \& AI & \dombadge{ceeGreen}{LAB 6} & \cmd{sec\_campus\_exp} \\ \grprule
      \dirlink{11}{WAN Interconn} & GRE/IPsec/DSVPN, HQoS/WRED, VRRP/BFD/NQA/SPR & \dombadge{wireOrange}{LAB 7} & \cmd{sec\_sdwan\_exp} \\ \dirhline
      \dirlink{12}{SD-WAN Arch} & NCE-WAN, RR/vRR (DTLS+EVPN), TNP, ZTP \& Tenancy & \dombadge{wireOrange}{LAB 7} & \cmd{sec\_sdwan\_exp} \\ \dirhline
      \dirlink{13}{SD-WAN Exp} & Hub-Spoke/Mesh/Interlink, App-ID/FPI, A-FEC, IWG/vCPE & \dombadge{wireOrange}{LAB 7} & \cmd{sec\_sdwan\_exp} \\ \grprule
      \dirlink{14}{SR-MPLS Core} & Source Routing, SRGB/SRLB, Node/Adj SID, SR-MPLS BE & \dombadge{fiberAqua}{LAB 8} & \cmd{sec\_srmpls\_exp} \\ \dirhline
      \dirlink{15}{SR-MPLS Pol} & \cmd{<Head,Color,End>}, Cand. Paths, BSID \& DSCP Groups & \dombadge{fiberAqua}{LAB 8} & \cmd{sec\_srmpls\_exp} \\ \dirhline
      \dirlink{16}{TI-LFA FRR} & 100\% Topology Repair: P-Space, Q-Space, PQ Node ($<$50ms) & \dombadge{fiberAqua}{LAB 8} & \cmd{sec\_srmpls\_exp} \\ \grprule
      \dirlink{17}{SRv6 Core} & SRH (Type 4, SL), 128b SID, End/End.X/DT4/DT6 \& PSP & \dombadge{wireBrown}{LAB 9} & \cmd{sec\_srv6\_wan} \\ \dirhline
      \dirlink{18}{SRv6 Policy} & SRv6 BE (No SRH) vs SRv6 TE Policy, Color Steering & \dombadge{wireBrown}{LAB 9} & \cmd{sec\_srv6\_wan} \\ \dirhline
      \dirlink{19}{CloudWAN 3.0} & iMaster NCE-IP, BGP-LS, FlexE Slicing, iFIT \& Cloud-Map & \dombadge{wireBrown}{LAB 9} & \cmd{sec\_srv6\_wan} \\ \grprule
      \dirlink{20}{NetAuto API} & NETCONF (830/XML), YANG 1.1, \cmd{ncclient}, RESTCONF & \dombadge{withdrawnred}{LAB 10} & \cmd{sec\_prog\_auto} \\ \dirhline
      \dirlink{21}{Telem \& OPS} & gRPC/GPB Dial-Out Telemetry, Huawei OPS \& AOC (SSP/SND) & \dombadge{withdrawnred}{LAB 10} & \cmd{sec\_prog\_auto} \\ \grprule
      \dirlink{22}{Ent Panorama} & Cross-Domain Campus + SD-WAN + CloudWAN + DCN Synergy & \dombadge{headerbg}{ARCH} & \cmd{sec\_hcie\_exam} \\ \dirhline
      \dirlink{23}{H12-892 Lab} & 8-Hour Lab Strategy: Build, Tshoot, Design \& Verification & \dombadge{headerbg}{LAB EX} & \cmd{sec\_hcie\_exam} \\ \dirhline
      \dirlink{24}{HCIE Traps} & Top 12 High-Frequency HCIE-Datacom Written \& Lab Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_hcie\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{HCIE-Datacom V1.0 Exam Structure (H12-891 / H12-892)}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} K{1.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Exam / Module} & \hdrtext{Format} & \hdrtext{Core Evaluation Focus} \\
      \textbf{Written (H12-891)} & 90 min / 600 & Adv R\&S, CloudCampus, SD-WAN, CloudWAN, NetAuto \\ \tabhline
      \textbf{Lab (H12-892)} & \textbf{8 Hours} & Hands-on CLI + NCE GUI Deploy, Tshoot \& Solution Design \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{HCIE-Datacom 10-Lab Scope: \normalfont (1) IPv4 Rtg, (2) MPLS VPN, (3) EVPN, (4) IPv6 Rtg, (5) VXLAN, (6) Virtualized Campus, (7) WAN/SD-WAN, (8) SR-MPLS, (9) SRv6, (10) Open Programmability.}

  \vspace{6pt}
  \sectitle[wireOrange]{Expert-Level Convergence \& Protocol Benchmarks}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Technology} & \hdrtext{HCIE Expert Rule / Target} \\
      \textbf{TI-LFA / VPN FRR} & \textbf{$<50$\,ms} failover with \textbf{100\%} topology coverage (SR-MPLS/SRv6) \\ \tabhline
      \textbf{Inter-AS Option C} & ASBRs hold \textbf{ZERO VPNv4 routes}; RRs peer multi-hop EBGP VPNv4! \\ \tabhline
      \textbf{EVPN Multi-Homing} & \textbf{Type 1} (Aliasing/Mass-Withdraw) + \textbf{Type 4} (ES / DF Election)! \\ \tabhline
      \textbf{SRv6 BE vs Policy} & BE = \textbf{1 SID (\cmd{End.DT4})} no SRH $\vert$ Policy = \textbf{SRH (Type 4, SL)} \\ \tabhline
      \textbf{FlexE vs iFIT} & \textbf{FlexE} = 100\% hard BW slice $\vert$ \textbf{iFIT} = $10^{-6}$ in-band SLA \\ \tabhline
      \textbf{NETCONF vs REST} & NETCONF = stateful XML/830 $\vert$ RESTCONF = stateless JSON/443 \\ \tabbottomrule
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

MACROS_RTG_VPN = r"""% ==============================================================================
% macros_rtg_vpn.tex — Shared hw_tikz Diagrams for Pages 02-07 (Rtg/VPN/EVPN)
% ==============================================================================

% ---- P02: Advanced IGP Fast Convergence (I-SPF / PRC / BFD / LFA) ------------
\newcommand{\tikzAdvIgp}{%
  \cachetikz{hcie-adv-igp}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Advanced IGP Fast Convergence Pipeline (OSPF \& IS-IS): Detect $\to$ Flood $\to$ Compute $\to$ Protect}

      \node[hw step, hw red, minimum width=2.85cm, minimum height=1.22cm] (i1) at (1.72, 1.72)
        {\textbf{1. Fault Detect}\hwSub{BFD for OSPF/IS-IS}\hwSub{(10--50ms vs 40s/30s)}\hwSub{Link Down Immediate}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.22cm] (i2) at (5.16, 1.72)
        {\textbf{2. Fast Flood}\hwSub{Smart-Timer (50ms)}\hwSub{IS-IS Flash-Flood}\hwSub{P2P (Skip DR/DIS)}};
      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.22cm] (i3) at (8.60, 1.72)
        {\textbf{3. Fast Compute}\hwSub{\textbf{I-SPF} (Topo Delta)}\hwSub{\textbf{PRC} (Leaf Prefix Only)}\hwSub{Prefix-Priority (High)}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.22cm] (i4) at (12.04, 1.72)
        {\textbf{4. Pre-Backup}\hwSub{IP FRR / LFA / RLFA}\hwSub{\textbf{TI-LFA} (100\% Cover)}\hwSub{OSPF Stub-Router}};

      \draw[hw arr, withdrawnred] (i1.east) -- (i2.west);
      \draw[hw arr, wireOrange] (i2.east) -- (i3.west);
      \draw[hw arr, ceeBlue] (i3.east) -- (i4.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{IS-IS Leak Rule:} L2$\to$L1 route leaking sets the \textbf{Up/Down Bit} so leaked prefixes are NEVER re-advertised back into L2 (loop-free)!}
    \end{tikzpicture}%
  }%
}

% ---- P03: Advanced BGP Scaling (RR / Add-Path / ORR / Security) --------------
\newcommand{\tikzAdvBgp}{%
  \cachetikz{hcie-adv-bgp}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Advanced BGP Expert Architecture: RR Scaling, Add-Path, Optimal Route Reflection (ORR) \& Security}

      \node[hw box, hw violet, minimum width=3.95cm, minimum height=1.24cm] (rr) at (2.25, 1.72)
        {\textbf{RR Loop Prevention}\hwSub{\cmd{Originator\_ID} (1st RR sets)}\hwSub{\cmd{Cluster\_List} (Appends ID)}\hwSub{Drop if own ID seen!}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (op) at (6.90, 1.72)
        {\textbf{Path Diversity \& Optimal}\hwSub{\textbf{Add-Path:} Reflects $N$ paths}\hwSub{\textbf{ORR:} RR computes IGP SPF}\hwSub{from Client's perspective!}};
      \node[hw box, hw red, minimum width=3.95cm, minimum height=1.24cm] (sc) at (11.55, 1.72)
        {\textbf{BGP Hardening \& Ops}\hwSub{\textbf{GTSM} (TTL=255 EBGP)}\hwSub{MD5 / Keychain Auth}\hwSub{\textbf{RPKI} + \textbf{BMP} Monitor}};

      \draw[hw biarr, ceeViolet] (rr.east) -- (op.west);
      \draw[hw biarr, ceeGreen!80!black] (op.east) -- (sc.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Best-Path Mnemonic:} \cmd{PrefVal} (HW) $\to$ \cmd{LocPref} $\to$ \cmd{Local} $\to$ \cmd{AIGP} $\to$ \cmd{AS\_Path} $\to$ \cmd{Origin} $\to$ \cmd{MED} $\to$ \cmd{EBGP$>$IBGP} $\to$ \cmd{IGP Cost}!}
    \end{tikzpicture}%
  }%
}

% ---- P04: IPv6 Routing Protocol Suite (OSPFv3 / IS-ISv6 / BGP4+) -------------
\newcommand{\tikzIpvSixRtg}{%
  \cachetikz{hcie-ipv6-rtg}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{IPv6 Dynamic Routing Suite: OSPFv3 (Link-Local), IS-ISv6 Multi-Topology \& MP-BGP (BGP4+)}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (o3) at (2.25, 1.72)
        {\textbf{OSPFv3 (RFC 5340)}\hwSub{Runs on \textbf{Link-Local} (\cmd{FE80::})}\hwSub{\textbf{LSA 8} (Link) + \textbf{LSA 9} (Intra-Area)}\hwSub{32-bit Router-ID still required!}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (i6) at (6.90, 1.72)
        {\textbf{IS-ISv6 (RFC 5308 / 5120)}\hwSub{\textbf{TLV 232} (IF IPv6) + \textbf{TLV 236} (Reach)}\hwSub{\cmd{ipv6 enable topology ipv6} (MT!)}\hwSub{Foundation for SRv6 Locators!}};
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=1.24cm] (b6) at (11.55, 1.72)
        {\textbf{BGP4+ (MP-BGP IPv6)}\hwSub{\cmd{MP\_REACH\_NLRI} (AFI 2/SAFI 1)}\hwSub{Carries Global + Link-Local NH}\hwSub{Supports IPv4 or IPv6 TCP Peer!}};

      \draw[hw biarr, ceeBlue] (o3.east) -- (i6.west);
      \draw[hw biarr, ceeGreen!80!black] (i6.east) -- (b6.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{OSPFv3 Key Change:} Topology (Type 1/2 LSAs) is decoupled from IPv6 prefixes (Type 8/9 LSAs) $\Rightarrow$ prefix change does NOT trigger full SPF!}
    \end{tikzpicture}%
  }%
}

% ---- P05: MPLS L3VPN Hub-Spoke, Sham-Link & VPN FRR --------------------------
\newcommand{\tikzMplsVpnAdv}{%
  \cachetikz{hcie-mpls-vpn}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Advanced MPLS L3VPN: Hub-Spoke RT Asymmetry, OSPF Sham-Link \& Dual-Homed VPN FRR}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (hs) at (2.25, 1.72)
        {\textbf{Hub-Spoke VPN}\hwSub{Spoke: Exp \cmd{100:1}, Imp \cmd{100:2}}\hwSub{Hub-PE: 2 VRFs (\cmd{IN} / \cmd{OUT})}\hwSub{All Spoke$\leftrightarrow$Spoke via Hub FW!}};
      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (sh) at (6.90, 1.72)
        {\textbf{OSPF Sham-Link}\hwSub{Backdoor link = Intra-Area (Wins!)}\hwSub{Sham-Link makes MPLS backbone}\hwSub{appear as \textbf{Intra-Area} (Type 1)!}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (fr) at (11.55, 1.72)
        {\textbf{VPN FRR ($<$50ms)}\hwSub{Dual-Homed CE $\to$ PE1 \& PE2}\hwSub{Ingress PE pre-installs PE2}\hwSub{backup label in FIB + BFD!}};

      \draw[hw biarr, ceeBlue] (hs.east) -- (sh.west);
      \draw[hw biarr, wireOrange] (sh.east) -- (fr.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{OSPF-BGP Loop Prevention:} PE sets \textbf{DN Bit} on Type 3/5/7 LSAs + \textbf{Route-Tag} so peer PE never re-imports VPN routes back into BGP!}
    \end{tikzpicture}%
  }%
}

% ---- P06: Inter-AS MPLS L3VPN Option A vs Option B vs Option C ---------------
\newcommand{\tikzInterAsVpn}{%
  \cachetikz{hcie-interas-vpn}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Inter-AS MPLS L3VPN Comparison: Option A (Back-to-Back VRF) vs Option B (ASBR) vs Option C (Multi-Hop RR)}

      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.26cm] (oa) at (2.28, 1.72)
        {\textbf{Option A (VRF-to-VRF)}\hwSub{ASBRs treat each other as CE}\hwSub{Plain IPv4 between ASBRs}\hwSub{High security, poor scaling!}};
      \node[hw box, hw blue, minimum width=4.05cm, minimum height=1.26cm] (ob) at (6.90, 1.72)
        {\textbf{Option B (EBGP VPNv4)}\hwSub{ASBRs swap VPN labels directly}\hwSub{NO VRFs on ASBRs}\hwSub{ASBR holds ALL VPNv4 routes!}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.26cm] (oc) at (11.52, 1.72)
        {\textbf{Option C (End-to-End LSP)}\hwSub{\textbf{Multi-Hop EBGP VPNv4} on RRs}\hwSub{BGP-LU distributes PE /32 labels}\hwSub{\textbf{3 Labels} (Opt C1) / \textbf{2} (Opt C2)!}};

      \draw[hw arr, wireOrange] (oa.east) -- (ob.west);
      \draw[hw arr, ceeBlue] (ob.east) -- (oc.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{Scaling Order:} Option A (Small) $\to$ Option B (Mid/Large) $\to$ \textbf{Option C (Carrier / Ultra-Large: ZERO VPN state on ASBRs!)}!}
    \end{tikzpicture}%
  }%
}

% ---- P07: EVPN Multi-Homing ESI (All-Active, DF Election, Aliasing) ----------
\newcommand{\tikzEvpnMultiHome}{%
  \cachetikz{hcie-evpn-mh}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{EVPN Multi-Homing Architecture (RFC 7432): Shared 10-Byte ESI, Type 1 Aliasing \& Type 4 DF Election}

      \node[hw dev, hw blue, minimum width=2.35cm, minimum height=0.66cm] (pe1) at (2.15, 2.08)
        {PE1 (DF — Active)\hwSub{Shared ESI: \cmd{0001.0001...}}\hwSub{Forwards BUM to CE1}};
      \node[hw dev, hw aqua, minimum width=2.35cm, minimum height=0.66cm] (pe2) at (2.15, 1.04)
        {PE2 (Non-DF — Active)\hwSub{Same ESI (All-Active)}\hwSub{Drops BUM to CE1!}};
      \node[hw dev, hw orange, minimum width=1.65cm, minimum height=0.80cm] (ce1) at (5.45, 1.56)
        {CE1\hwSub{LACP Bond}\hwSub{Dual-Homed}};

      \node[hw box, hw violet, minimum width=6.15cm, minimum height=1.52cm, align=left] (rt) at (10.35, 1.62)
        {\textbf{4 EVPN Multi-Homing Mechanisms:}\\
         1. \textbf{Type 4 (ES Route):} PE1/PE2 auto-discover ESI $\to$ elect \textbf{DF}\\
         2. \textbf{Split-Horizon (ESI Label):} Blocks BUM echo back to CE1\\
         3. \textbf{Type 1 (EAD per-EVI):} Enables \textbf{Aliasing} (remote PE ECMPs!)\\
         4. \textbf{Type 1 (EAD per-ES):} \textbf{Mass-Withdraw} on CE link fail!};

      \draw[hw link, ceeBlue, line width=0.90pt] (pe1.east) -- (ce1.north west);
      \draw[hw link, fiberAqua!85!black, line width=0.90pt] (pe2.east) -- (ce1.south west);
      \draw[hw biarr, ceeViolet, dashed] (pe1.south) -- node[hw lbl, left=1pt, text=ceeViolet] {Type 4} (pe2.north);

      \hwNoteStrip[hw green]{6.90, 0.26}{13.20cm}{\textbf{Why EVPN Beats VPLS:} Native \textbf{All-Active} multi-homing + control-plane MAC learning + unified L2/L3 (Type 2 + Type 5)!}
    \end{tikzpicture}%
  }%
}
"""

SEC_ADV_RTG = r"""% ==============================================================================
% sec_adv_rtg.tex — Pages 2-4 [IGP, BGP, IPv6]: Advanced IPv4 & IPv6 Routing
% ==============================================================================

% ==============================================================================
% PAGE 2 [IGP]: Advanced IGP (OSPF & IS-IS Fast Convergence & Tuning — Lab 1)
% ==============================================================================
\pageheader[02 Adv. IGP]{Advanced IPv4 IGP: OSPF \& IS-IS Fast Convergence, Tuning \& Loop Control (Lab 1)}{I-SPF / PRC / Smart-Timer / BFD, OSPF LSA Filtering \& Stub-Router, IS-IS Route Leaking (Up/Down Bit) \& Overload Bit}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{IGP Fast Convergence 4-Stage Pipeline (OSPF \& IS-IS)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzAdvIgp}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{OSPF vs IS-IS Expert Tuning & Loop-Prevention Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{OSPFv2} & \hdrtext{IS-IS (L1/L2)} \\
      \textbf{Fast Compute} & \cmd{spf-schedule-interval intelligent-timer} + I-SPF/PRC & \cmd{timer spf} + I-SPF + PRC + \cmd{flash-flood} \\ \tabhline
      \textbf{Graceful Hold} & \cmd{stub-router on-startup} (sets max metric 65535 on boot!) & \cmd{set-overload on-startup} (sets OL bit in LSP!) \\ \tabhline
      \textbf{Route Filtering} & \cmd{filter-policy import/export} (local FIB) $\vert$ ABR \cmd{filter import/export} (LSA 3) & \cmd{filter-policy} (FIB) $\vert$ \cmd{import-route isis level-2 into level-1} (sets Up/Down bit!) \\ \tabhline
      \textbf{Prefix Priority} & \cmd{prefix-priority critical} (converges /32 Loopbacks first!) & \cmd{prefix-priority critical} (converges VTEP/BGP NH first!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Key HCIE IGP Troubleshooting & Design Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Rule} & \hdrtext{Expert Impact in Lab 1 \& Production} \\
      \textbf{OSPF vLink / NSSA} & Virtual-Link traverses a non-stub transit area; NSSA converts Type 7 $\to$ Type 5 on ABR with \textbf{highest Router-ID}! \\ \tabhline
      \textbf{IS-IS Wide Metric} & \cmd{cost-style wide} is \textbf{mandatory} for MPLS TE, SR-MPLS, SRv6, and BGP-LS (narrow max link cost = 63!). \\ \tabhline
      \textbf{LDP-IGP Sync} & Holds OSPF/IS-IS link at max-cost until LDP session converges (prevents MPLS blackholes on link recovery!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [BGP]: Advanced BGP Scaling, Path Selection, ORR & Security (Lab 1)
% ==============================================================================
\pageheader[03 Adv. BGP]{Advanced BGP: 13-Step Selection, RR Scaling, Add-Path, ORR \& Security (Lab 1)}{BGP Best-Path Rules, Route Reflection vs Confederation, Add-Path \& ORR, Route-Policy Manipulation, GTSM, RPKI \& BMP}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Advanced BGP Scaling (RR / Add-Path / ORR) \& Security Hardening}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzAdvBgp}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{BGP Traffic Engineering Attributes (Outbound vs Inbound Control)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Attribute} & \hdrtext{Direction} & \hdrtext{Scope \& Exact Manipulation Rule} \\
      \textbf{PrefVal} (Huawei) & Outbound & Local router only (def 0, \textbf{higher wins}); never advertised! \\ \tabhline
      \textbf{Local\_Pref} & Outbound & Entire local AS (def 100, \textbf{higher wins}); IBGP only! \\ \tabhline
      \textbf{AS\_Path Prepend} & Inbound & Global transitive (\textbf{shorter wins}); prepend own AS on backup EBGP! \\ \tabhline
      \textbf{MED} & Inbound & Between adjacent ASes (def 0, \textbf{lower wins}); compare same-AS only unless \cmd{compare-different-as-med}! \\ \tabhline
      \textbf{Community} & Both & Tag routes (\cmd{no-export}, \cmd{no-advertise}, custom \cmd{AA:NN}) for policy automation! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{HCIE BGP Expert Features (Add-Path, ORR, RPKI, BMP)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Expert Feature} & \hdrtext{Problem Solved on Large Networks} \\
      \textbf{BGP Add-Path} & Standard RR reflects ONLY 1 best path (breaks ECMP/FRR) $\to$ Add-Path advertises multiple paths with unique Path IDs! \\ \tabhline
      \textbf{BGP ORR} & \textbf{Optimal Route Reflection}: RR computes best IGP next-hop from the \textbf{client's} topology location instead of the RR's own! \\ \tabhline
      \textbf{GTSM \& RPKI} & \textbf{GTSM} checks IP TTL=255 (blocks remote EBGP spoof); \textbf{RPKI ROA} validates origin AS to block BGP prefix hijacks! \\ \tabhline
      \textbf{BGP Graceful Rest.} & \cmd{graceful-restart} preserves FIB forwarding during MPU switchover while peers re-sync RIB! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 4 [IPv6]: IPv6 Routing Protocols & Transition Technologies (Lab 4)
% ==============================================================================
\pageheader[04 IPv6 Routing]{IPv6 Routing Suite: OSPFv3, IS-ISv6 Multi-Topology, BGP4+ \& Transition (Lab 4)}{OSPFv3 Link-Local \& LSA 8/9, IS-ISv6 MT TLVs, BGP4+ MP-BGP IPv6, Dual-Stack/6PE/6VPE/NAT64 \& Huawei VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{IPv6 Dynamic Routing Suite (OSPFv3, IS-ISv6 MT \& BGP4+)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzIpvSixRtg}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IPv6 Routing Protocols Quick VRP CLI Reference (Lab 4)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol} & \hdrtext{Core Huawei VRP IPv6 Configuration} \\
      \textbf{OSPFv3} & \cmd{ospfv3 1} $\to$ \cmd{router-id 1.1.1.1} (mandatory 32-bit RID!)\newline
        \cmd{[GE0/0/1] ipv6 enable} $\vert$ \cmd{ospfv3 1 area 0.0.0.0} \\ \tabhline
      \textbf{IS-ISv6 MT} & \cmd{isis 1} $\to$ \cmd{cost-style wide} $\vert$ \cmd{ipv6 enable topology ipv6}\newline
        \cmd{[GE0/0/1] isis ipv6 enable 1} (separate IPv6 SPF tree!) \\ \tabhline
      \textbf{BGP4+} & \cmd{bgp 65001} $\to$ \cmd{peer 2001:db8::2 as-number 65002}\newline
        \cmd{ipv6-family unicast} $\to$ \cmd{peer 2001:db8::2 enable} $\vert$ \cmd{network ...} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{IPv6 Transition Technologies (Enterprise & Carrier)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Transition Tech} & \hdrtext{Mechanism \& Target Scenario} \\
      \textbf{Dual-Stack} & Runs IPv4 + IPv6 natively in parallel (preferred long-term campus/DCN/WAN model!). \\ \tabhline
      \textbf{6PE / 6VPE} & Carries IPv6 global (6PE) or VPNv6 (6VPE) traffic across an \textbf{IPv4-only MPLS backbone} using MP-BGP labels! \\ \tabhline
      \textbf{NAT64 + DNS64} & Translates IPv6-only clients to legacy IPv4 servers at egress (\cmd{64:ff9b::/96} well-known prefix!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_VPN_EVPN = r"""% ==============================================================================
% sec_vpn_evpn.tex — Pages 5-7 [MPLSV, IntAS, EVPN]: MPLS VPN & EVPN (Labs 2-3)
% ==============================================================================

% ==============================================================================
% PAGE 5 [MPLSV]: Advanced MPLS L3VPN (Hub-Spoke, HoVPN, Sham-Link & FRR)
% ==============================================================================
\pageheader[05 MPLS L3VPN]{MPLS VPN I: Hub-Spoke, HoVPN, OSPF Sham-Link \& VPN FRR (Lab 2)}{BGP/MPLS L3VPN Control/Data Recap, Hub-Spoke Dual-VRF RT Design, OSPF Super-Backbone \& Sham-Link, HoVPN \& VPN FRR}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Advanced MPLS L3VPN: Hub-Spoke, OSPF Sham-Link \& VPN FRR}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMplsVpnAdv}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Expert MPLS L3VPN Topologies \& OSPF Interworking}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{MPLS VPN Feature} & \hdrtext{Expert Design Mechanics (Lab 2)} \\
      \textbf{Hub-Spoke VPN} & Spoke PEs export \cmd{RT\_Spoke} and import \cmd{RT\_Hub} ONLY. Hub-PE uses \cmd{VRF\_IN} (imports \cmd{RT\_Spoke} $\to$ Hub-CE FW) and \cmd{VRF\_OUT} (exports \cmd{RT\_Hub} to Spokes)! \\ \tabhline
      \textbf{OSPF Domain-ID} & Matching Domain-ID across PEs advertises VPN routes as \textbf{Type 3} (Inter-Area); mismatched Domain-ID advertises as \textbf{Type 5} (External)! \\ \tabhline
      \textbf{Sham-Link} & Unnumbered P2P OSPF tunnel across MPLS backbone between PE VRFs so MPLS path beats a slow OSPF Intra-Area backdoor link! \\ \tabhline
      \textbf{HoVPN} & \textbf{Hierarchy of VPN}: splits PE into low-end \textbf{UPE} (default route only) + high-end \textbf{SPE} (full VPNv4 RIB) for massive access scaling! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{MPLS L3VPN Loop Prevention & Fast Failover}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Exact Purpose in Multi-Homed Sites} \\
      \textbf{SoO (Site of Origin)} & BGP extended community blocking a PE from advertising a site's own route back to that same dual-homed CE! \\ \tabhline
      \textbf{OSPF DN Bit / Tag} & Prevents PE2 from re-importing OSPF Type 3/5/7 LSAs generated by PE1 back into MP-BGP VPNv4! \\ \tabhline
      \textbf{allow-as-loop} & Required on Hub-CE (or Hub-PE) when EBGP is used between Hub-PE and Hub-CE so routes pass AS\_Path check! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [IntAS]: Inter-AS MPLS L3VPN (Option A, Option B, Option C1 & C2)
% ==============================================================================
\pageheader[06 Inter-AS VPN]{MPLS VPN II: Inter-AS Option A, Option B \& Option C1 / C2 (Lab 2)}{Inter-AS Scaling Trade-Offs, ASBR Behavior, BGP-LU Labeled Unicast, 2-Label vs 3-Label Data Plane \& Key CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Inter-AS MPLS L3VPN Architecture Comparison (Option A / B / C)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzInterAsVpn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Inter-AS Option A vs Option B vs Option C1 / C2 Matrix}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} M{2.55cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Option A} & \hdrtext{Option B} & \hdrtext{Option C (C1 / C2)} \\
      \textbf{ASBR State} & Full VRF per VPN & All VPNv4 routes (no VRF) & \textbf{ZERO VPNv4 routes!} \\ \tabhline
      \textbf{ASBR--ASBR} & Plain IPv4 sub-IFs & Single-hop EBGP VPNv4 & \textbf{BGP-LU} (Labeled IPv4) \\ \tabhline
      \textbf{VPNv4 Peer} & Intra-AS only & PE--ASBR--ASBR--PE & \textbf{Multi-Hop EBGP} (RR--RR!) \\ \tabhline
      \textbf{Label Stack} & 2 (inner/outer per AS) & 2 (swapped at ASBR) & \textbf{3 Labels (C1)} / \textbf{2 Labels (C2)} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Option C1 vs Option C2 \& Critical Huawei CLI}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Key Concept} & \hdrtext{Exact Rule \& VRP Command} \\
      \textbf{Option C1 (3 Labels)} & ASBRs do NOT import BGP-LU into IGP $\Rightarrow$ outer LDP label + middle BGP-LU label + inner VPNv4 label! \\ \tabhline
      \textbf{Option C2 (2 Labels)} & ASBR imports remote PE \cmd{/32} into IGP (triggers LDP) $\Rightarrow$ only 2 labels (LDP + VPNv4)! \\ \tabhline
      \textbf{Option B/C CLI} & ASBR: \cmd{undo policy vpn-target} (Opt B) $\vert$ \cmd{peer <x> label-route-capability} (Opt C BGP-LU) $\vert$ \cmd{apply mpls-label}! \\ \tabhline
      \textbf{RR Next-Hop} & On Option C RRs: \cmd{peer <RR2> next-hop-invariable} (keeps originating PE IP as Next-Hop!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [EVPN]: EVPN Expert — Route Types 1-5 & Multi-Homing ESI (Lab 3)
% ==============================================================================
\pageheader[07 EVPN Multi-H]{EVPN Expert: Route Types 1--5, Multi-Homing ESI, DF Election \& Aliasing (Lab 3)}{RFC 7432 / 8214 Unified Control Plane, 10-Byte ESI, Type 1/2/3/4/5 NLRI Roles, All-Active Multi-Homing, Split-Horizon \& Mass-Withdraw}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{EVPN All-Active Multi-Homing: Shared ESI, DF Election \& Aliasing}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEvpnMultiHome}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Complete EVPN Route Type 1--5 Reference (HCIE Exam Core!)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{K{0.95cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Type} & \hdrtext{Route Name} & \hdrtext{Exact Function in EVPN L2 / L3 / Multi-Homing} \\
      \textbf{Type 1} & \textbf{Ethernet A-D} & \textbf{Per-ES}: Split-Horizon ESI label + \textbf{Fast Mass-Withdraw} on CE fail! \textbf{Per-EVI}: \textbf{Aliasing} (ECMP to both PEs)! \\ \tabhline
      \textbf{Type 2} & \textbf{MAC / IP Adv} & Advertises host MAC (L2) and MAC+IP+/32 (IRB L3) + ARP Suppression + MAC Mobility seq! \\ \tabhline
      \textbf{Type 3} & \textbf{IMET} & Auto-discovers peer PEs/VTEPs \& builds Ingress Replication BUM lists! \\ \tabhline
      \textbf{Type 4} & \textbf{Ethernet Segment} & Auto-discovers PEs sharing the same 10-byte \textbf{ESI} to run \textbf{DF Election} (prevents duplicate BUM)! \\ \tabhline
      \textbf{Type 5} & \textbf{IP Prefix Route} & Advertises IPv4/IPv6 subnet prefixes for \textbf{EVPN L3VPN} (replaces VPNv4/v6)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{All-Active vs Single-Active Multi-Homing & EVPN VPWS}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{EVPN Concept} & \hdrtext{Operational Behavior} \\
      \textbf{All-Active vs Single} & \textbf{All-Active}: BOTH PEs forward unicast (LACP LAG on CE); only DF forwards BUM! \textbf{Single-Active}: only DF forwards both unicast \& BUM! \\ \tabhline
      \textbf{DF Election} & Uses \cmd{V mod N} (or HRW) across PEs sharing the same ESI (via Type 4 routes) so only 1 PE sends BUM to CE! \\ \tabhline
      \textbf{EVPN VPWS (8214)} & P2P L2VPN using ONLY \textbf{Type 1 (Per-EVI)} routes — zero MAC learning, native All-Active redundancy! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 08-24) so 24-page build passes -----
MACROS_CAMP_SR = "% macros_camp_sr.tex — Populated in Phase 2 (Pages 08-16)\n"
MACROS_SRV6_EXAM = "% macros_srv6_exam.tex — Populated in Phase 3 (Pages 17-24)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_CAMPUS_EXP = "\n\\clearpage\n\n".join([
    make_stub_page(8, "VXLAN Expert", "VXLAN Expert: Distributed GW, Symmetric IRB \\& ARP Suppression (Lab 5)", "Phase 2 Pending"),
    make_stub_page(9, "CloudCampus I", "CloudCampus Expert I: Virtualized Campus Fabric \\& Underlay/Overlay (Lab 6)", "Phase 2 Pending"),
    make_stub_page(10, "CloudCampus II", "CloudCampus Expert II: NAC, Free Mobility, Native AC \\& CampusInsight (Lab 6)", "Phase 2 Pending"),
])

SEC_SDWAN_EXP = "\n\\clearpage\n\n".join([
    make_stub_page(11, "WAN Interconn", "Enterprise WAN Interconnection: GRE/IPsec/DSVPN, HQoS \\& SPR (Lab 7)", "Phase 2 Pending"),
    make_stub_page(12, "SD-WAN Arch", "SD-WAN Expert I: NCE-WAN, RR/vRR (DTLS+EVPN), TNP \\& ZTP (Lab 7)", "Phase 2 Pending"),
    make_stub_page(13, "SD-WAN Exp", "SD-WAN Expert II: Overlay Topologies, App-ID/A-FEC, IWG \\& vCPE (Lab 7)", "Phase 2 Pending"),
])

SEC_SRMPLS_EXP = "\n\\clearpage\n\n".join([
    make_stub_page(14, "SR-MPLS Core", "SR-MPLS Expert I: Source Routing, SRGB/SRLB, SIDs \\& SR-MPLS BE (Lab 8)", "Phase 2 Pending"),
    make_stub_page(15, "SR-MPLS Pol", "SR-MPLS Expert II: SR-MPLS TE, SR Policy, BSID \\& DSCP Groups (Lab 8)", "Phase 2 Pending"),
    make_stub_page(16, "TI-LFA FRR", "SR-MPLS Expert III: TI-LFA 100\\% Topology Protection (P/Q/PQ Space)", "Phase 2 Pending"),
])

SEC_SRV6_WAN = "\n\\clearpage\n\n".join([
    make_stub_page(17, "SRv6 Core", "SRv6 Expert I: SRH (Type 4/SL), 128-Bit SIDs \\& Behaviors (Lab 9)", "Phase 3 Pending"),
    make_stub_page(18, "SRv6 Policy", "SRv6 Expert II: SRv6 BE vs SRv6 TE Policy \\& Color Steering (Lab 9)", "Phase 3 Pending"),
    make_stub_page(19, "CloudWAN 3.0", "CloudWAN 3.0 Expert: iMaster NCE-IP, BGP-LS, FlexE Slicing \\& iFIT", "Phase 3 Pending"),
])

SEC_PROG_AUTO = "\n\\clearpage\n\n".join([
    make_stub_page(20, "NetAuto API", "Open Programmability I: NETCONF, YANG 1.1, ncclient \\& RESTCONF (Lab 10)", "Phase 3 Pending"),
    make_stub_page(21, "Telem \\& OPS", "Open Programmability II: gRPC/GPB Telemetry, Huawei OPS \\& AOC (Lab 10)", "Phase 3 Pending"),
])

SEC_HCIE_EXAM = "\n\\clearpage\n\n".join([
    make_stub_page(22, "Ent Panorama", "Enterprise Network Panorama: Cross-Domain Architecture Synergy", "Phase 3 Pending"),
    make_stub_page(23, "H12-892 Lab", "HCIE-Datacom H12-892 8-Hour Lab Exam Strategy \\& Verification", "Phase 3 Pending"),
    make_stub_page(24, "HCIE Traps", "Top 12 High-Frequency HCIE-Datacom Written \\& Lab Exam Traps", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_rtg_vpn.tex": MACROS_RTG_VPN,
    "macros_camp_sr.tex": MACROS_CAMP_SR,
    "macros_srv6_exam.tex": MACROS_SRV6_EXAM,
    "sec_adv_rtg.tex": SEC_ADV_RTG,
    "sec_vpn_evpn.tex": SEC_VPN_EVPN,
    "sec_campus_exp.tex": SEC_CAMPUS_EXP,
    "sec_sdwan_exp.tex": SEC_SDWAN_EXP,
    "sec_srmpls_exp.tex": SEC_SRMPLS_EXP,
    "sec_srv6_wan.tex": SEC_SRV6_WAN,
    "sec_prog_auto.tex": SEC_PROG_AUTO,
    "sec_hcie_exam.tex": SEC_HCIE_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-07)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
