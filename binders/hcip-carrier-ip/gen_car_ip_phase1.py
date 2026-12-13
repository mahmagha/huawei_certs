#!/usr/bin/env python3
r"""
gen_car_ip_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-08)
Huawei HCIP-Datacom-Carrier IP Bearer V1.0
16 Pages (8 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-carrier-ip
    cd ~/Projects/huawei/binders/hcip-carrier-ip
    python3 gen_car_ip_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-Carrier IP Bearer V1.0 Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-Carrier IP Bearer V1.0 Field \& Exam Reference}
\newcommand{\hwBinderRev}{HCIP-Datacom-Carrier IP Bearer V1.0 Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/WANAcc,3/CGNAT,4/Tunnl,5/SRv6,6/AdvVPN,7/EVPN,8/MCast,%
  9/FMC,10/SDN,11/5GBas,12/5GTrn,13/Clock,14/Qual1,15/Qual2,16/Traps%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom-Carrier IP Bearer V1.0
EXPECTED_PAGES := 16
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom-Carrier IP Bearer V1.0 Reference Binder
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

\input{macros_cip_p1}
\input{macros_cip_p2}

\begin{document}

\input{sec_index}       % Pg 01 [Idx] Clickable 16-sheet directory, 9-Ch map & Make
\clearpage
\input{sec_wan_access}  % Pg 02-03 [WANAcc, CGNAT] Ch 1: BNG/BRAS, PPPoE/IPoE & CGNAT
\clearpage
\input{sec_adv_tunnel}  % Pg 04-05 [Tunnl, SRv6] Ch 2: MPLS TE, SR-MPLS & SRv6
\clearpage
\input{sec_vpn_mcast}   % Pg 06-08 [AdvVPN, EVPN, MCast] Ch 3-4: Inter-AS, EVPN & BIER
\clearpage
\input{sec_fmc_sdn}     % Pg 09-10 [FMC, SDN] Ch 5-6: Converged FMC & NCE-IP SDN
\clearpage
\input{sec_5g_trans}    % Pg 11-13 [5GBas, 5GTrn, Clock] Ch 7 & 9: 5G, FlexE & 1588v2
\clearpage
\input{sec_qual_exam}   % Pg 14-16 [Qual1, Qual2, Traps] Ch 8: OAM, iFIT & Exam Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 16-Sheet Directory & Carrier IP Map
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-Carrier IP Bearer V1.0 Reference Binder}{Clickable 16-Sheet Directory, 9-Chapter Carrier IP Bearer Syllabus, Key SLA Defaults \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 16-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{7.0}{8.8}{1.48}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.25cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core Carrier IP Bearer V1.0 Topics (9 Chapters)} & \hdrtext{Chapter} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 16-sheet directory, 9-chapter map \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{WAN Access} & BNG/BRAS, PPPoE vs IPoE (Option 82), QinQ \& RADIUS/CoA & \dombadge{ceeBlue}{CH 1} & \cmd{sec\_wan\_access} \\ \dirhline
      \dirlink{3}{CGNAT \& CUPS} & NAT444, DS-Lite, IPv6 Dual-Stack \& vBRAS CUPS (CP/UP) & \dombadge{ceeBlue}{CH 1} & \cmd{sec\_wan\_access} \\ \grprule
      \dirlink{4}{Adv Tunnel} & MPLS RSVP-TE / CSPF / FRR vs SR-MPLS (SRGB/Policy/TI-LFA) & \dombadge{ceeViolet}{CH 2} & \cmd{sec\_adv\_tunnel} \\ \dirhline
      \dirlink{5}{SRv6 Tunnel} & SRv6 SRH (Type 4), 128b SIDs, G-SRv6 \& Tunnel Policy & \dombadge{ceeViolet}{CH 2} & \cmd{sec\_adv\_tunnel} \\ \grprule
      \dirlink{6}{Adv VPNs} & Inter-AS Option A/B/C, HoVPN (UPE--SPE) \& CSC (L1/L2) & \dombadge{ceeGreen}{CH 3} & \cmd{sec\_vpn\_mcast} \\ \dirhline
      \dirlink{7}{Carrier EVPN} & EVPN VPWS/ELAN/L3VPN, Multi-Homing ESI \& DF Election & \dombadge{ceeGreen}{CH 3} & \cmd{sec\_vpn\_mcast} \\ \dirhline
      \dirlink{8}{Adv Multicast} & NG-MVPN (mLDP / P2MP TE), BIER / BIERv6 \& 4K IPTV & \dombadge{ceeGreen}{CH 4} & \cmd{sec\_vpn\_mcast} \\ \grprule
      \dirlink{9}{FMC Bearer} & Converged MBB + FBB + B2B Bearer \& Seamless MPLS & \dombadge{wireOrange}{CH 5} & \cmd{sec\_fmc\_sdn} \\ \dirhline
      \dirlink{10}{SDN \& NCE-IP} & iMaster NCE-IP, BGP-LS, PCEP, NETCONF/YANG \& gRPC & \dombadge{wireOrange}{CH 6} & \cmd{sec\_fmc\_sdn} \\ \grprule
      \dirlink{11}{5G Basics} & 5G SBA (AMF/SMF/UPF), SA vs NSA \& eMBB/uRLLC/mMTC & \dombadge{fiberAqua}{CH 9} & \cmd{sec\_5g\_trans} \\ \dirhline
      \dirlink{12}{5G Transport} & Fronthaul/Midhaul/Backhaul, L3-to-Edge \& FlexE Slicing & \dombadge{fiberAqua}{CH 7} & \cmd{sec\_5g\_trans} \\ \dirhline
      \dirlink{13}{Clock Sync} & SyncE (Freq) + IEEE 1588v2 PTP (Phase/Time, $\le 1.5\,\mu$s) & \dombadge{fiberAqua}{CH 7} & \cmd{sec\_5g\_trans} \\ \grprule
      \dirlink{14}{Active OAM} & TWAMP, IEEE 802.1ag/Y.1731, NQA \& RFC 2544 Testing & \dombadge{withdrawnred}{CH 8} & \cmd{sec\_qual\_exam} \\ \dirhline
      \dirlink{15}{iFIT Quality} & In-Band Flow Telemetry (RFC 8321 $10^{-6}$) \& Fault Pinpoint & \dombadge{withdrawnred}{CH 8} & \cmd{sec\_qual\_exam} \\ \dirhline
      \dirlink{16}{Exam Traps} & Top 10 HCIP-Datacom-Carrier IP Bearer V1.0 Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_qual\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{Carrier IP Bearer V1.0 Syllabus Weights (10 Days)}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} K{1.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Curriculum Module} & \hdrtext{Days} & \hdrtext{Primary Exam Focus} \\
      \textbf{WAN Access \& Tunnels} & 2.0D & BNG/PPPoE/IPoE, MPLS TE, SRv6 \\ \tabhline
      \textbf{Adv VPN \& Multicast} & 2.0D & Inter-AS/CSC, EVPN, NG-MVPN/BIER \\ \tabhline
      \textbf{FMC \& SDN Control} & 2.5D & Seamless MPLS, NCE-IP, BGP-LS \\ \tabhline
      \textbf{5G Transport \& Quality} & 3.5D & FlexE, 1588v2, TWAMP, Y.1731, iFIT \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Target Track: \normalfont Built on \textbf{Carrier Core Technology} + \textbf{Carrier IP Bearer} for 5G, FTTH, and B2B carrier IP engineers.}

  \vspace{6pt}
  \sectitle[wireOrange]{Key Carrier IP Bearer Standards \& Benchmarks}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / Metric} & \hdrtext{Carrier Benchmark} \\
      \textbf{PPPoE vs IPoE MTU} & PPPoE = \textbf{1492\,B} (+8B PPP) $\vert$ IPoE = \textbf{1500\,B} \\ \tabhline
      \textbf{FlexE Calendar Slot} & \textbf{5\,Gbit/s} TDM slots (20 slots per 100GE PHY) \\ \tabhline
      \textbf{5G 1588v2 Phase} & $\le \pm 1.5\,\mu$s (basic TDD) / $\pm 130$\,ns (CoMP) \\ \tabhline
      \textbf{iFIT Loss Precision} & \textbf{$10^{-6}$} real-flow packet loss (RFC 8321) \\ \tabbottomrule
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

MACROS_CIP_P1 = r"""% ==============================================================================
% macros_cip_p1.tex — Shared hw_tikz Diagrams for Pages 02-08 (Ch 1-4)
% ==============================================================================

% ---- P02: Carrier BNG / BRAS Broadband Access (PPPoE / IPoE + RADIUS) --------
\newcommand{\tikzCipBngAccess}{%
  \cachetikz{cip-bng-access}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Carrier WAN Access: FTTH OLT (QinQ) $\to$ BNG / BRAS (PPPoE / IPoE) $\to$ RADIUS / CoA}

      \node[hw dev, hw orange, minimum width=2.25cm, minimum height=0.66cm] (ont) at (1.50, 1.72) {Home ONT\hwSub{PPPoE / DHCP}\hwSub{IPTV / Internet}};
      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.66cm] (olt) at (4.95, 1.72) {OLT (GPON)\hwSub{Inserts QinQ}\hwSub{+ Option 82}};
      \node[hw dev, hw blue, minimum width=2.85cm, minimum height=0.66cm] (bng) at (8.75, 1.72) {BNG / BRAS (NE8000)\hwSub{BAS Sub-IF Terminates}\hwSub{QoS / IP Pool / Accounting}};
      \node[hw box, hw violet, minimum width=2.35cm, minimum height=0.66cm] (rad) at (12.30, 1.72) {\textbf{AAA / RADIUS}\hwSub{Auth / Acct}\hwSub{CoA Bandwidth}};

      \draw[hw biarr, wireOrange] (ont.east) -- (olt.west);
      \draw[hw biarr, ceeGreen!80!black] (olt.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {S+C VLAN} (bng.west);
      \draw[hw biarr, ceeViolet] (bng.east) -- node[hw lbl, above=1pt, text=ceeViolet] {UDP 1812} (rad.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{QinQ Identification:} Outer S-VLAN identifies the OLT/area; Inner C-VLAN identifies the exact subscriber port on the OLT!}
    \end{tikzpicture}%
  }%
}

% ---- P03: CGNAT (NAT444 / DS-Lite) & vBRAS CUPS ------------------------------
\newcommand{\tikzCipCgnat}{%
  \cachetikz{cip-cgnat-cups}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: CGNAT (NAT444) vs DS-Lite
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeBlue}{Carrier IPv4 Exhaustion: CGNAT (NAT444) vs DS-Lite}

      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.24cm] (n4) at (1.68, 1.72)
        {\textbf{CGNAT (NAT444)}\hwSub{RFC 6598 \cmd{100.64/10}}\hwSub{CPE NAT $\to$ BNG NAT}\hwSub{Port-Block Logging!}};
      \node[hw box, hw violet, minimum width=2.85cm, minimum height=1.24cm] (ds) at (4.98, 1.72)
        {\textbf{DS-Lite (IPv6 Core)}\hwSub{IPv4-in-IPv6 Tunnel}\hwSub{B4 (CPE) $\to$ AFTR}\hwSub{Zero IPv4 in Access!}};
      \draw[hw biarr, headerbg] (n4.east) -- (ds.west);

      \hwNoteStrip[hw blue]{3.32, 0.34}{6.15cm}{CGNAT shares 1 public IPv4 across 64--256 subscribers via port blocks!}

      % Right Pane: vBRAS CUPS
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{vBRAS CUPS: Control / User Plane Separation}

      \node[hw box, hw violet, minimum width=5.85cm, minimum height=0.52cm] (cp) at (10.38, 2.26) {\textbf{vBRAS-CP (Cloud):} Auth, IP Pool, Policy (Central)};
      \node[hw box, hw green, minimum width=2.75cm, minimum height=0.56cm] (u1) at (8.82, 1.16) {\textbf{vBRAS-UP 1}\hwSub{Fast Forward / QoS}};
      \node[hw box, hw aqua, minimum width=2.75cm, minimum height=0.56cm] (u2) at (11.94, 1.16) {\textbf{vBRAS-UP 2}\hwSub{1:N Pool Backup}};

      \draw[hw dasharr, ceeViolet] (cp.south) -- node[hw lbl, left=1pt, text=ceeViolet] {NETCONF/CUSP} (u1.north);
      \draw[hw dasharr, ceeViolet] (cp.south) -- node[hw lbl, right=1pt, text=ceeViolet] {VXLAN} (u2.north);

      \hwNoteStrip[hw violet]{10.38, 0.34}{6.35cm}{Lifts IPv4 pool efficiency from 40\% $\to$ 80\%+ across metro UPs!}
    \end{tikzpicture}%
  }%
}

% ---- P04: Advanced Tunneling — MPLS RSVP-TE vs SR-MPLS -----------------------
\newcommand{\tikzCipTunnel}{%
  \cachetikz{cip-adv-tunnel}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Carrier Tunneling Evolution: Stateful MPLS RSVP-TE $\to$ Stateless SR-MPLS Policy + TI-LFA}

      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (t1) at (2.28, 1.72)
        {\textbf{MPLS RSVP-TE (Legacy)}\hwSub{CSPF + Path/Resv Signaling}\hwSub{Soft-State Refresh on P!}\hwSub{TE FRR ($<$50\,ms)}};
      \node[hw box, hw blue, minimum width=4.05cm, minimum height=1.24cm] (t2) at (6.90, 1.72)
        {\textbf{SR-MPLS BE \& Policy}\hwSub{Uniform SRGB + Node/Adj SID}\hwSub{\textbf{ZERO} Transit P State!}\hwSub{\cmd{<Head, Color, End>} + BSID}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (t3) at (11.52, 1.72)
        {\textbf{TI-LFA 100\% Protection}\hwSub{P-Space / Q-Space / PQ}\hwSub{Exact Post-Conv Path}\hwSub{Anti-Microloop}};

      \draw[hw arr, wireOrange] (t1.east) -- (t2.west);
      \draw[hw arr, ceeBlue] (t2.east) -- (t3.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{Why Carriers Migrate:} RSVP-TE requires $O(N^2)$ refresh state on core P routers; \textbf{SR-MPLS} encodes the path in the packet header!}
    \end{tikzpicture}%
  }%
}

% ---- P05: SRv6 & G-SRv6 Tunneling Architecture -------------------------------
\newcommand{\tikzCipSrvSix}{%
  \cachetikz{cip-srv6-tun}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{SRv6 Network Programming (RFC 8754 / 8986) \& G-SRv6 32-Bit Compression}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (s1) at (2.25, 1.72)
        {\textbf{128-Bit SRv6 SID}\hwSub{\cmd{Locator : Function : Args}}\hwSub{Native IPv6 LPM Transit}\hwSub{\cmd{End}, \cmd{End.X}, \cmd{End.DT4/6}}};
      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (s2) at (6.90, 1.72)
        {\textbf{SRv6 BE vs TE Policy}\hwSub{\textbf{BE:} 1 SID in DA (No SRH!)}\hwSub{\textbf{Policy:} SRH (NH 43, Type 4)}\hwSub{PSP / USP / USD Flavors}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (s3) at (11.55, 1.72)
        {\textbf{G-SRv6 Compression}\hwSub{4$\times$ 32-Bit C-SIDs / Slot}\hwSub{Up to 75\% Less SRH OH!}\hwSub{Fits Hardware MSD}};

      \draw[hw arr, ceeBlue] (s1.east) -- (s2.west);
      \draw[hw arr, wireOrange] (s2.east) -- (s3.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{Tunnel Policy Recursion:} Bind VRF via \cmd{tunnel select-seq ipv6 srv6-te-policy srv6-be load-balance-number 1}!}
    \end{tikzpicture}%
  }%
}

% ---- P06: Advanced VPNs (Inter-AS Option A/B/C, HoVPN & CSC) -----------------
\newcommand{\tikzCipAdvVpn}{%
  \cachetikz{cip-adv-vpn}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Carrier Advanced VPNs: Inter-AS Option A/B/C, HoVPN (UPE--SPE) \& Carrier's Carrier (CSC)}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (v1) at (2.25, 1.72)
        {\textbf{Inter-AS Option A/B/C}\hwSub{Opt A: Back-to-Back VRF}\hwSub{Opt B: ASBR EBGP VPNv4}\hwSub{Opt C: RR--RR + BGP-LU!}};
      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (v2) at (6.90, 1.72)
        {\textbf{HoVPN Scaling}\hwSub{\textbf{UPE} (Edge): Default Route}\hwSub{\textbf{SPE} (Core): Full VPNv4}\hwSub{Cuts Edge Memory 90\%!}};
      \node[hw box, hw violet, minimum width=3.95cm, minimum height=1.24cm] (v3) at (11.55, 1.72)
        {\textbf{Carrier's Carrier (CSC)}\hwSub{L1 Backbone $\leftrightarrow$ L2 ISP}\hwSub{L1 Holds L2 PEs ONLY}\hwSub{3-Label MPLS Stack}};

      \draw[hw biarr, ceeBlue] (v1.east) -- (v2.west);
      \draw[hw biarr, wireOrange] (v2.east) -- (v3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Option C1 vs C2:} C1 = 3 labels (BGP-LU not in IGP); C2 = 2 labels (remote PE /32 imported into IGP/LDP)!}
    \end{tikzpicture}%
  }%
}

% ---- P07: Carrier EVPN Unified Control Plane & ESI Multi-Homing --------------
\newcommand{\tikzCipEvpn}{%
  \cachetikz{cip-evpn-mh}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Carrier Unified EVPN (VPWS / ELAN / L3VPN) \& All-Active ESI Multi-Homing}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (e1) at (2.25, 1.72)
        {\textbf{Unified Control Plane}\hwSub{Type 1: A-D (VPWS/Alias)}\hwSub{Type 2: MAC/IP (ELAN)}\hwSub{Type 5: IP Prefix (L3VPN)}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (e2) at (6.90, 1.72)
        {\textbf{All-Active Multi-Homing}\hwSub{Shared 10-Byte \textbf{ESI}}\hwSub{Type 4 $\to$ \textbf{DF Election}}\hwSub{Split-Horizon ESI Label}};
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=1.24cm] (e3) at (11.55, 1.72)
        {\textbf{Fast Failover}\hwSub{Type 1 Per-ES}\hwSub{\textbf{Mass-Withdraw} ($<$50ms)}\hwSub{Type 1 Per-EVI Aliasing}};

      \draw[hw biarr, ceeBlue] (e1.east) -- (e2.west);
      \draw[hw biarr, ceeViolet] (e2.east) -- (e3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Carrier Migration:} EVPN replaces legacy LDP PWE3, VPLS, and BGP VPNv4 with one unified MP-BGP address family!}
    \end{tikzpicture}%
  }%
}

% ---- P08: Advanced Multicast (NG-MVPN vs BIER / BIERv6) ----------------------
\newcommand{\tikzCipMcast}{%
  \cachetikz{cip-mcast-bier}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Carrier Multicast: NG-MVPN (mLDP / P2MP TE) vs Stateless BIER / BIERv6}

      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (m1) at (2.28, 1.72)
        {\textbf{NG-MVPN (RFC 6513)}\hwSub{BGP MVPN Type 1--7}\hwSub{I-PMSI / S-PMSI Trees}\hwSub{mLDP or P2MP RSVP-TE}};
      \node[hw box, hw blue, minimum width=4.05cm, minimum height=1.24cm] (m2) at (6.90, 1.72)
        {\textbf{Stateless BIER (8279)}\hwSub{BFIR $\to$ BFR $\to$ BFER}\hwSub{BitString + BIFT AND}\hwSub{\textbf{ZERO} Transit $(S,G)$!}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (m3) at (11.52, 1.72)
        {\textbf{BIERv6 (IPv6+ Native)}\hwSub{BitString in IPv6 DOH}\hwSub{Zero MPLS / PIM Needed}\hwSub{$<$50ms IGP/TI-LFA}};

      \draw[hw arr, wireOrange] (m1.east) -- (m2.west);
      \draw[hw arr, ceeBlue] (m2.east) -- (m3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{4K IPTV Scale:} BIERv6 eliminates per-channel tree signaling on core routers, enabling instant channel zapping \& fast failover!}
    \end{tikzpicture}%
  }%
}
"""

SEC_WAN_ACCESS = r"""% ==============================================================================
% sec_wan_access.tex — Pages 2-3 [WANAcc, CGNAT]: Ch 1 WAN Access & CGNAT
% ==============================================================================

% ==============================================================================
% PAGE 2 [WANAcc]: Carrier WAN Access — BNG / BRAS, PPPoE / IPoE & QinQ
% ==============================================================================
\pageheader[02 WAN Access]{Ch 1: Carrier WAN Access — BNG / BRAS, PPPoE / IPoE \& QinQ}{FTTH Access Chain (ONT $\to$ OLT $\to$ BNG), PPPoE vs IPoE (Option 82), Double-Tag QinQ Identification \& RADIUS / CoA}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Carrier Broadband Access Chain: ONT $\to$ OLT (QinQ) $\to$ BNG $\to$ RADIUS}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipBngAccess}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{PPPoE vs IPoE Subscriber Access Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{PPPoE (RFC 2516)} & \hdrtext{IPoE (DHCP / Option 82)} \\
      \textbf{Header / MTU} & +8B PPPoE/PPP (MTU \textbf{1492\,B}) & Native Ethernet/IP (MTU \textbf{1500\,B}) \\ \tabhline
      \textbf{Session Auth} & PADI/PADO/PADR/PADS + PAP/CHAP & \textbf{DHCP Option 82} (Line ID) / Web Portal \\ \tabhline
      \textbf{IPTV / Multicast} & Inefficient (unicast per session) & \textbf{Native IGMP / Multicast} (4K IPTV!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{BNG Core Functions \& RADIUS CoA}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{BNG Function} & \hdrtext{Carrier Operation} \\
      \textbf{BAS Interface} & Terminates subscriber QinQ VLANs, assigns IPv4/IPv6 PD prefixes, and enforces per-user HQoS! \\ \tabhline
      \textbf{RADIUS / CoA} & UDP 1812 (Auth), 1813 (Acct), \textbf{3799 (CoA)}: dynamically boosts user bandwidth or disconnects sessions! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [CGNAT]: CGNAT (NAT444 / DS-Lite) & vBRAS CUPS
% ==============================================================================
\pageheader[03 CGNAT \& CUPS]{Ch 1: CGNAT (NAT444 / DS-Lite) \& vBRAS CUPS Architecture}{Solving Carrier IPv4 Exhaustion, RFC 6598 Shared Space, Port-Block Logging, DS-Lite (B4/AFTR) \& vBRAS CUPS Interfaces}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{CGNAT (NAT444 vs DS-Lite) \& vBRAS CUPS Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipCgnat}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Carrier IPv4 Exhaustion Solutions Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Solution} & \hdrtext{Mechanism} & \hdrtext{Carrier Benefit} \\
      \textbf{CGNAT (NAT444)} & Home NAT + Carrier NAT (\cmd{100.64.0.0/10}) & Extends IPv4 lifespan; requires legal port-block Syslog! \\ \tabhline
      \textbf{DS-Lite} & IPv4-in-IPv6 tunnel (CPE B4 $\to$ BNG AFTR) & Eliminates IPv4 from metro/access; pure IPv6 access! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{vBRAS CUPS Standardized Control Interfaces}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Interface} & \hdrtext{Protocol \& Purpose} \\
      \textbf{Mgmt / Control} & \textbf{NETCONF} (static config) + \textbf{CUSP} (dynamic subscriber session tables & routes)! \\ \tabhline
      \textbf{Service Punt} & \textbf{VXLAN} tunnel carries PPPoE/DHCP auth packets from distributed UP $\to$ central CP! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_ADV_TUNNEL = r"""% ==============================================================================
% sec_adv_tunnel.tex — Pages 4-5 [Tunnl, SRv6]: Ch 2 Advanced Tunneling
% ==============================================================================

% ==============================================================================
% PAGE 4 [Tunnl]: Advanced Tunneling — MPLS RSVP-TE vs SR-MPLS
% ==============================================================================
\pageheader[04 Adv Tunnel]{Ch 2: Advanced Tunneling — MPLS RSVP-TE vs SR-MPLS \& TI-LFA}{RSVP-TE CSPF/FRR Soft-State Limitations, SR-MPLS Source Routing, Uniform SRGB, SR Policy, BSID \& 100\% TI-LFA}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Carrier Tunneling Evolution: MPLS RSVP-TE $\to$ SR-MPLS + TI-LFA}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipTunnel}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{MPLS RSVP-TE vs SR-MPLS Architectural Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{MPLS RSVP-TE} & \hdrtext{SR-MPLS (BE / Policy)} \\
      \textbf{Transit P State} & High ($O(N^2)$ soft-state refresh) & \textbf{ZERO} per-tunnel state on P routers! \\ \tabhline
      \textbf{Signaling} & RSVP Path/Resv + CSPF & IGP (IS-IS/OSPF) + BGP SR Policy / PCEP \\ \tabhline
      \textbf{Fast Reroute} & Bypass TE FRR (manual/complex) & \textbf{TI-LFA} (automatic 100\% coverage, $<50$\,ms!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Key SR-MPLS Carrier Mechanisms}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Operational Role} \\
      \textbf{SRGB vs SRLB} & \textbf{SRGB} = global Prefix/Node SIDs; \textbf{SRLB} = local static Adj-SIDs \& Binding SIDs (BSID)! \\ \tabhline
      \textbf{Flex-Algo (128+)} & Computes delay- or affinity-constrained IGP slices using only 1 Prefix-SID! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 5 [SRv6]: SRv6 Network Programming & G-SRv6 Tunneling
% ==============================================================================
\pageheader[05 SRv6 Tunnel]{Ch 2: SRv6 Network Programming, G-SRv6 \& Tunnel Policy}{128-Bit SRv6 SIDs, SRH Header (NH 43 / Type 4), SRv6 BE vs Policy, G-SRv6 32-Bit Compression \& Tunnel Recursion}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{SRv6 Network Programming \& G-SRv6 32-Bit Compression}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipSrvSix}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core SRv6 Behaviors \& Penultimate Flavors}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Behavior / Flavor} & \hdrtext{Forwarding Action on Carrier Router} \\
      \textbf{\cmd{End} / \cmd{End.X}} & Decrement \cmd{SL}, copy next SID to IPv6 DA, forward via IGP FIB (\cmd{End}) or specific link (\cmd{End.X})! \\ \tabhline
      \textbf{\cmd{End.DT4 / DT6}} & Decapsulate outer IPv6+SRH and perform IPv4/IPv6 VRF lookup (L3VPN egress!). \\ \tabhline
      \textbf{PSP / USP / USD} & \textbf{PSP}: penultimate hop pops SRH at \cmd{SL=0}; \textbf{USD}: egress pops outer IPv6+SRH! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{SRv6 Deployment Advantages in Carrier Networks}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Advantage} & \hdrtext{Why Carriers Standardize on SRv6} \\
      \textbf{Zero MPLS Core} & Legacy IPv6 P routers forward SRv6 natively via standard IPv6 LPM (incremental rollout!). \\ \tabhline
      \textbf{G-SRv6 Efficiency} & Packs 4 $\times$ 32-bit C-SIDs per 128-bit slot (cuts SRH overhead by up to 75\%)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_VPN_MCAST = r"""% ==============================================================================
% sec_vpn_mcast.tex — Pages 6-8 [AdvVPN, EVPN, MCast]: Ch 3-4 VPN & Multicast
% ==============================================================================

% ==============================================================================
% PAGE 6 [AdvVPN]: Ch 3 Advanced VPNs — Inter-AS, HoVPN & CSC
% ==============================================================================
\pageheader[06 Adv VPNs]{Ch 3: Advanced VPNs — Inter-AS Option A/B/C, HoVPN \& CSC}{Inter-AS Scaling Trade-Offs (Option A/B/C1/C2), HoVPN (UPE--SPE) Edge Memory Optimization \& Carrier's Carrier (CSC)}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Carrier Multi-Domain VPNs: Inter-AS, HoVPN \& Carrier's Carrier}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipAdvVpn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Inter-AS Option A vs B vs C Comparison}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} M{2.55cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Aspect} & \hdrtext{Option A} & \hdrtext{Option B} & \hdrtext{Option C (C1 / C2)} \\
      \textbf{ASBR State} & Full VRF per VPN & All VPNv4 routes & \textbf{ZERO VPNv4 routes!} \\ \tabhline
      \textbf{ASBR Link} & Plain IPv4 sub-IFs & EBGP VPNv4 & \textbf{BGP-LU} (PE /32 labels) \\ \tabhline
      \textbf{Label Stack} & 2 per AS & 2 (swapped) & \textbf{3 (C1)} / \textbf{2 (C2)} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{HoVPN \& CSC Scaling Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Model} & \hdrtext{Key Carrier Rule} \\
      \textbf{HoVPN} & UPEs hold only a default route to SPE; SPEs hold the full VPNv4 table (scales to 100k+ cell sites!). \\ \tabhline
      \textbf{CSC (L1/L2)} & Level-1 backbone exchanges ONLY Level-2 PE Loopbacks via BGP-LU/LDP (zero L2 customer routes!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 7 [EVPN]: Ch 3 Carrier EVPN (VPWS / ELAN / L3VPN & Multi-Homing)
% ==============================================================================
\pageheader[07 Carrier EVPN]{Ch 3: Carrier EVPN — Unified L2/L3 Control Plane \& Multi-Homing}{EVPN Route Types 1--5, EVPN VPWS/ELAN/L3VPN, 10-Byte ESI All-Active Homing, Type 4 DF Election \& Mass-Withdraw}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Carrier Unified EVPN \& All-Active ESI Multi-Homing}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipEvpn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{EVPN Route Types 1--5 Quick Reference}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{K{0.95cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Type} & \hdrtext{Route Name} & \hdrtext{Carrier Control-Plane Role} \\
      \textbf{Type 1} & \textbf{Ethernet A-D} & Per-ES: Split-Horizon + Mass-Withdraw; Per-EVI: Aliasing \& VPWS! \\ \tabhline
      \textbf{Type 2} & \textbf{MAC / IP Adv} & Control-plane MAC/IP learning + ARP Suppression! \\ \tabhline
      \textbf{Type 3} & \textbf{IMET} & Auto-discovers PEs for Ingress Replication BUM lists! \\ \tabhline
      \textbf{Type 4} & \textbf{Ethernet Segment} & Auto-discovers shared-ESI PEs for \textbf{DF Election}! \\ \tabhline
      \textbf{Type 5} & \textbf{IP Prefix Route} & Pure IPv4/IPv6 subnet routing for \textbf{EVPN L3VPN}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Why Carriers Replace VPLS/PWE3 with EVPN}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Advantage} & \hdrtext{Operational Impact} \\
      \textbf{All-Active ECMP} & Legacy VPLS blocks backup links (Active-Standby); EVPN forwards active-active on both links! \\ \tabhline
      \textbf{Single Family} & Unifies P2P (VPWS), MP2MP (ELAN), and L3VPN under one MP-BGP EVPN family! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 8 [MCast]: Ch 4 Advanced Multicast — NG-MVPN & BIER / BIERv6
% ==============================================================================
\pageheader[08 Adv Multicast]{Ch 4: Advanced Multicast — NG-MVPN, BIER / BIERv6 \& 4K IPTV}{NG-MVPN BGP Type 1--7 & I-PMSI/S-PMSI Trees vs Stateless BIER BitString Replication, BIFT \& IPv6 Native BIERv6}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Carrier Multicast Evolution: NG-MVPN $\to$ Stateless BIER / BIERv6}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCipMcast}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{NG-MVPN vs BIER / BIERv6 Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{NG-MVPN (mLDP / P2MP TE)} & \hdrtext{BIER / BIERv6 (RFC 8279)} \\
      \textbf{Core P State} & Per-tree $(S,G)$ state on every P router & \textbf{ZERO} per-flow state on transit BFRs! \\ \tabhline
      \textbf{Signaling} & BGP MVPN Type 1--7 + PIM/mLDP & IGP floods \textbf{BFR-id} only! \\ \tabhline
      \textbf{Failover} & Slow tree rebuild & \textbf{$<$50\,ms} via IGP / TI-LFA! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{I-PMSI vs S-PMSI in NG-MVPN}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Tunnel Type} & \hdrtext{Carrier Multicast Usage} \\
      \textbf{I-PMSI (Inclusive)} & Default multicast tree connecting ALL PEs in a VPN (carries low-rate/control traffic). \\ \tabhline
      \textbf{S-PMSI (Selective)} & Dedicated high-bandwidth tree triggered ONLY for PEs with active 4K IPTV receivers (saves core BW)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phase 2 (Pages 09-16) so 16-page build passes ----------
MACROS_CIP_P2 = "% macros_cip_p2.tex — Populated in Phase 2 (Pages 09-16)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in Phase 2.}}\n"
    )


SEC_FMC_SDN = "\n\\clearpage\n\n".join([
    make_stub_page(9, "FMC Bearer", "Ch 5: Converged Service Bearer (FMC) \\& Seamless MPLS", "Phase 2 Pending"),
    make_stub_page(10, "SDN \\& NCE-IP", "Ch 6: Carrier SDN Technologies — iMaster NCE-IP, BGP-LS \\& PCEP", "Phase 2 Pending"),
])

SEC_5G_TRANS = "\n\\clearpage\n\n".join([
    make_stub_page(11, "5G Basics", "Ch 9: 5G Core Architecture (SBA), SA/NSA \\& 3 Service Slices", "Phase 2 Pending"),
    make_stub_page(12, "5G Transport", "Ch 7: 5G Transport Technologies — L3-to-Edge \\& FlexE Slicing", "Phase 2 Pending"),
    make_stub_page(13, "Clock Sync", "Ch 7: Carrier Clock Synchronization — SyncE \\& IEEE 1588v2 PTP", "Phase 2 Pending"),
])

SEC_QUAL_EXAM = "\n\\clearpage\n\n".join([
    make_stub_page(14, "Active OAM", "Ch 8: Active Service Quality Measurement (TWAMP, Y.1731 \\& RFC 2544)", "Phase 2 Pending"),
    make_stub_page(15, "iFIT Quality", "Ch 8: In-Band Flow Telemetry — iFIT (RFC 8321) \\& gRPC Push", "Phase 2 Pending"),
    make_stub_page(16, "Exam Traps", "Top 10 HCIP-Datacom-Carrier IP Bearer V1.0 Exam Traps", "Phase 2 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_cip_p1.tex": MACROS_CIP_P1,
    "macros_cip_p2.tex": MACROS_CIP_P2,
    "sec_wan_access.tex": SEC_WAN_ACCESS,
    "sec_adv_tunnel.tex": SEC_ADV_TUNNEL,
    "sec_vpn_mcast.tex": SEC_VPN_MCAST,
    "sec_fmc_sdn.tex": SEC_FMC_SDN,
    "sec_5g_trans.tex": SEC_5G_TRANS,
    "sec_qual_exam.tex": SEC_QUAL_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-08)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
