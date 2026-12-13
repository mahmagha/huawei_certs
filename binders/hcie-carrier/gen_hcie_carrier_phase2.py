#!/usr/bin/env python3
r"""
gen_hcie_carrier_phase2.py — Phase 1 Hotfix + Phase 2 Production Sheets (Pages 08-13)
1. Escapes '&' in sec_carrier_arch.tex (3 lines) and sec_carrier_vpn.tex (1 line).
2. Populates Pages 08-13:
   - macros_car_p2.tex   : 6 cached hw_tikz diagrams (SR-MPLS/FlexAlgo, SRv6/G-SRv6, HA, FlexE, Clock, MCast)
   - sec_sr_ha.tex       : P08 [SRM], P09 [SRv6], P10 [HAFRR]
   - sec_slice_clock.tex : P11 [FlexE], P12 [Clock], P13 [MCast]

Usage:
    cd ~/Projects/huawei/binders/hcie-carrier
    python3 gen_hcie_carrier_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_CAR_P2 = r"""% ==============================================================================
% macros_car_p2.tex — Shared hw_tikz Diagrams for Pages 08-13 (SR/HA/Slice/Clk)
% ==============================================================================

% ---- P08: Carrier SR-MPLS Policy, BSID & Flex-Algo (FAD) ---------------------
\newcommand{\tikzCarSrMpls}{%
  \cachetikz{car-srmpls-flexalgo}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Carrier SR-MPLS: Flex-Algo (FAD 128--255) + SR Policy (\cmd{<Headend, Color, Endpoint>}) + BSID}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (fa) at (2.25, 1.72)
        {\textbf{1. Flex-Algo (RFC 9350)}\hwSub{Algo 128: Min-Delay SPF}\hwSub{Algo 129: Exclude Link}\hwSub{Zero Controller Needed!}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (sp) at (6.90, 1.72)
        {\textbf{2. SR-MPLS TE Policy}\hwSub{BGP Color Ext-Community}\hwSub{Candidate Paths (Pref)}\hwSub{WCMP Across SID-Lists}};
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=1.24cm] (bs) at (11.55, 1.72)
        {\textbf{3. BSID \& MSD Control}\hwSub{Compresses Inter-Domain}\hwSub{Label Stacks to Fit MSD}\hwSub{Domain-Independent Opt!}};

      \draw[hw biarr, ceeBlue] (fa.east) -- (sp.west);
      \draw[hw biarr, ceeViolet] (sp.east) -- (bs.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Flex-Algo Win:} Computes multiple SLA-constrained IGP slices (e.g., low-latency 5G uRLLC) using ONLY 1 Prefix-SID per Algo!}
    \end{tikzpicture}%
  }%
}

% ---- P09: SRv6 Network Programming & G-SRv6 32-Bit Compression ---------------
\newcommand{\tikzCarSrvSix}{%
  \cachetikz{car-srv6-gsrv6}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Standard 128-Bit SRv6 SRH
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeViolet}{Standard SRv6 SRH (128-Bit SIDs $\to$ High Overhead)}

      \node[hw seg, hw blue, minimum width=2.85cm] (s1) at (1.72, 2.02) {SID 1: 128 bits (16\,B)\hwSub{Common Prefix + Node1}};
      \node[hw seg, hw violet, minimum width=2.85cm] (s2) at (4.92, 2.02) {SID 2: 128 bits (16\,B)\hwSub{Common Prefix + Node2}};
      \node[hw box, hw red, minimum width=6.10cm, minimum height=0.56cm] (oh) at (3.32, 1.15)
        {\textbf{10-Hop SRH Overhead:} $8 + 10 \times 16 = \mathbf{168\text{\,Bytes}}$ (exceeds older ASIC MSD!)};

      \hwNoteStrip[hw violet]{3.32, 0.34}{6.15cm}{Behaviors: \cmd{End}, \cmd{End.X}, \cmd{End.DT4/6}, \cmd{End.B6}; Flavors: \textbf{PSP/USP/USD}.}

      % Right Pane: G-SRv6 (Generalized SRv6 32-Bit C-SID Compression)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeGreen!85!black}{G-SRv6 Compression: 4$\times$ 32-Bit C-SIDs Per 128-Bit Slot!}

      \node[hw seg, hw green, minimum width=1.48cm] (c1) at (7.92, 2.02) {\textbf{C-SID1}\hwSub{32b}};
      \node[hw seg, hw green, minimum width=1.48cm] (c2) at (9.52, 2.02) {\textbf{C-SID2}\hwSub{32b}};
      \node[hw seg, hw green, minimum width=1.48cm] (c3) at (11.12, 2.02) {\textbf{C-SID3}\hwSub{32b}};
      \node[hw seg, hw green, minimum width=1.48cm] (c4) at (12.72, 2.02) {\textbf{C-SID4}\hwSub{32b}};

      \node[hw box, hw aqua, minimum width=6.25cm, minimum height=0.56cm] (cg) at (10.38, 1.15)
        {\textbf{75\% Overhead Cut:} Shares 64/96-bit Common Prefix; carries \textbf{4 hops in 16\,B} (\cmd{COC} flavor)!};

      \hwNoteStrip[hw green]{10.38, 0.34}{6.35cm}{\textbf{Backward Compatible:} Mixes 32-bit C-SIDs \& 128-bit SIDs in one SRH!}
    \end{tikzpicture}%
  }%
}

% ---- P10: Carrier High Availability (<50ms TI-LFA, S-BFD, GR & NSR) ----------
\newcommand{\tikzCarHaFrr}{%
  \cachetikz{car-ha-frr}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Carrier-Grade $<$50\,ms High Availability: TI-LFA (100\%) + S-BFD + VPN FRR + GR / NSR}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (h1) at (1.82, 1.72)
        {\textbf{1. TI-LFA (100\%)}\hwSub{P/Q/PQ Repair List}\hwSub{Exact Post-Conv Path}\hwSub{Anti-Microloop}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (h2) at (5.20, 1.72)
        {\textbf{2. S-BFD (RFC 7880)}\hwSub{Stateless Reflector}\hwSub{Zero Handshake!}\hwSub{Scales to 10k+ Policies}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (h3) at (8.60, 1.72)
        {\textbf{3. VPN / BGP PIC}\hwSub{Dual-Homed Egress PE}\hwSub{Pre-Installed Backup}\hwSub{Sub-50ms Failover}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (h4) at (11.98, 1.72)
        {\textbf{4. GR vs NSR}\hwSub{\textbf{GR:} Needs Peer Helper}\hwSub{\textbf{NSR:} Standby MPU}\hwSub{Zero Peer Impact!}};

      \draw[hw arr, ceeBlue] (h1.east) -- (h2.west);
      \draw[hw arr, wireOrange] (h2.east) -- (h3.west);
      \draw[hw arr, ceeViolet] (h3.east) -- (h4.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{S-BFD Advantage:} Ingress PE sends S-BFD probes to egress PE's static Discriminator without building stateful sessions on egress!}
    \end{tikzpicture}%
  }%
}

% ---- P11: FlexE 2.0/2.1 Hard TDM Slicing (5G Slots & Sub-Interfaces) ---------
\newcommand{\tikzCarFlexE}{%
  \cachetikz{car-flexe-slice}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{FlexE 2.0/2.1 L1.5 Hard Network Slicing: 64B/66B TDM 5\,Gbit/s Calendar Slots \& Slice-ID}

      \node[hw box, hw red, minimum width=2.75cm, minimum height=0.52cm] (s1) at (1.72, 2.26) {\textbf{Slice 1: 5G uRLLC}\hwSub{20G Hard (4$\times$5G Slots)}};
      \node[hw box, hw blue, minimum width=2.75cm, minimum height=0.52cm] (s2) at (1.72, 1.62) {\textbf{Slice 2: Finance B2B}\hwSub{30G Hard (6$\times$5G Slots)}};
      \node[hw box, hw green, minimum width=2.75cm, minimum height=0.52cm] (s3) at (1.72, 0.98) {\textbf{Slice 3: 5G eMBB}\hwSub{50G (10$\times$5G Slots)}};

      \node[hw box, hw orange, minimum width=4.25cm, minimum height=1.68cm] (sh) at (6.75, 1.62)
        {\textbf{FlexE Shim (L1.5 TDM Calendar)}\hwSub{20 $\times$ 5\,Gbit/s Slots per 100GE PHY}\hwSub{Strict 64B/66B Block Isolation}\hwSub{\textbf{100\% Zero Congestion Cross-Talk!}}\hwSub{Supports Bonding / Sub-Rate / Channel}};

      \node[hw box, hw violet, minimum width=3.45cm, minimum height=1.68cm] (sr) at (11.78, 1.62)
        {\textbf{E2E Slice-ID + SRv6}\hwSub{1. FlexE Sub-IF (Data)}\hwSub{2. Flex-Algo / SRv6 Policy}\hwSub{3. iMaster NCE-IP Lifecycle}\hwSub{Deterministic Delay \& BW!}};

      \draw[hw arr, withdrawnred] (s1.east) -- (sh.west |- s1.east);
      \draw[hw arr, ceeBlue] (s2.east) -- (sh.west |- s2.east);
      \draw[hw arr, ceeGreen!80!black] (s3.east) -- (sh.west |- s3.east);
      \draw[hw biarr, ceeViolet, line width=0.95pt] (sh.east) -- (sr.west);

      \hwNoteStrip[hw orange]{6.90, 0.24}{13.20cm}{\textbf{Hard vs Soft Slicing:} HQoS = Soft (statistical sharing); \textbf{FlexE} = Hard physical TDM isolation (zero burst interference)!}
    \end{tikzpicture}%
  }%
}

% ---- P12: Carrier Clock Sync (SyncE Frequency + IEEE 1588v2 PTP Phase) -------
\newcommand{\tikzCarClockSync}{%
  \cachetikz{car-clock-sync}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Carrier 5G Clock Synchronization: SyncE (Physical Frequency) + IEEE 1588v2 PTP (Phase / Time $\le \pm 1.5\,\mu$s)}

      \node[hw dev, hw red, minimum width=2.25cm, minimum height=0.66cm] (gm) at (1.50, 1.72) {Grandmaster\hwSub{GNSS / GPS / BeiDou}\hwSub{PRC Primary Ref}};
      \node[hw dev, hw blue, minimum width=2.65cm, minimum height=0.66cm] (bc1) at (5.15, 1.72) {Core / Agg (BC)\hwSub{Boundary Clock}\hwSub{Hardware Timestamp}};
      \node[hw dev, hw green, minimum width=2.65cm, minimum height=0.66cm] (bc2) at (8.95, 1.72) {Cell-Site ATN (BC)\hwSub{SyncE + 1588v2}\hwSub{BMCA Best Master}};
      \node[hw dev, hw orange, minimum width=2.15cm, minimum height=0.66cm] (gn) at (12.40, 1.72) {5G gNodeB\hwSub{TDD Air Sync}\hwSub{$\le \pm 1.5\,\mu$s}};

      \draw[hw arr, withdrawnred, line width=0.90pt] (gm.east) -- node[hw lbl, above=1pt, text=withdrawnred] {Sync + Announce} (bc1.west);
      \draw[hw arr, ceeBlue, line width=0.90pt] (bc1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Delay\_Req/Resp} (bc2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (bc2.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {1PPS + ToD} (gn.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{SyncE vs 1588v2:} \textbf{SyncE} (ITU-T G.8261) syncs \textbf{Frequency ONLY} via L1 bits; \textbf{1588v2 PTP} syncs \textbf{Frequency + Phase + Time} via L2/L3 packets!}
    \end{tikzpicture}%
  }%
}

% ---- P13: Carrier Multicast — NG-MVPN vs BIER / BIERv6 -----------------------
\newcommand{\tikzCarMcast}{%
  \cachetikz{car-mcast-bier}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Carrier Multicast Evolution: Legacy NG-MVPN (Stateful Trees) $\to$ Stateless BIER / BIERv6}

      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.68cm] (bfir) at (1.50, 1.72) {BFIR (Ingress)\hwSub{Encaps BitString}\hwSub{\cmd{BitString: 1101}}};
      \node[hw dev, hw violet, minimum width=3.45cm, minimum height=0.68cm] (bfr) at (6.05, 1.72) {Transit BFRs (Stateless Core!)\hwSub{\textbf{ZERO} per-flow $(S,G)$ state!}\hwSub{Forwards via BIFT Bitmask AND}};
      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.68cm] (bfer) at (10.65, 1.72) {BFERs (Egress)\hwSub{Matches own BFR-id}\hwSub{Decaps $\to$ IPTV / VPN}};

      \draw[hw arr, ceeBlue, line width=0.90pt] (bfir.east) -- node[hw lbl, above=1pt, text=ceeBlue] {BitString} (bfr.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (bfr.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Replicate} (bfer.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{BIERv6 Advantage:} Carries BIER BitString natively inside IPv6 Destination Options Header — eliminates PIM, mLDP \& P2MP RSVP-TE!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SR_HA = r"""% ==============================================================================
% sec_sr_ha.tex — Pages 8-10 [SRM, SRv6, HAFRR]: SR-MPLS, SRv6 & Carrier HA
% ==============================================================================

% ==============================================================================
% PAGE 8 [SRM]: Carrier SR-MPLS — SR Policy, BSID & Flex-Algo (FAD)
% ==============================================================================
\pageheader[08 SR-MPLS Exp]{Carrier SR-MPLS: SR Policy, Binding SID \& Flex-Algo (RFC 9350)}{Stateless Source Routing, Flex-Algo Definition (FAD 128--255), SR Policy WCMP, BSID Stack Compression \& BGP Color Steering}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Carrier SR-MPLS: Flex-Algo + SR Policy + BSID Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarSrMpls}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Flex-Algo vs SR-TE Policy Selection in Carrier Networks}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Flex-Algo (Algo 128--255)} & \hdrtext{SR-MPLS TE Policy} \\
      \textbf{Path Engine} & Distributed IGP SPF (IS-IS / OSPF) & Centralized PCE (iMaster NCE-IP) \\ \tabhline
      \textbf{SID Depth} & \textbf{Single Prefix-SID!} (Zero MSD risk) & Multi-SID explicit stack (needs BSID) \\ \tabhline
      \textbf{Constraints} & Min-Delay / TE-Metric / Exclude Affinity & Full BW reservation, disjointness, exact hops \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{SR-MPLS Carrier Scaling Essentials}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Carrier Deployment Rule} \\
      \textbf{Uniform SRGB} & Configure identical SRGB (e.g., 16000--23999) across all metro/backbone routers for predictable Node-SID labels! \\ \tabhline
      \textbf{BSID Stitching} & Bind an inter-domain SR Policy to a local BSID on ABRs/ASBRs so headend stacks stay within hardware MSD! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 9 [SRv6]: Carrier SRv6 Network Programming & G-SRv6 Compression
% ==============================================================================
\pageheader[09 SRv6 \& G-SRv6]{Carrier SRv6 Network Programming \& G-SRv6 32-Bit Compression}{128-Bit SRv6 SRH Overhead Challenge, G-SRv6 32-Bit C-SID Compression (75\% Less OH), COC Flavor \& SRv6 BE vs Policy}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Standard 128-Bit SRv6 SRH vs G-SRv6 32-Bit C-SID Compression}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarSrvSix}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SRv6 vs G-SRv6 Overhead & Hardware Efficiency}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Metric} & \hdrtext{Standard SRv6 (128-Bit)} & \hdrtext{G-SRv6 (32-Bit C-SID)} \\
      \textbf{SID Size} & 16 Bytes per hop & \textbf{4 Bytes per hop} (4 C-SIDs per 128b slot!) \\ \tabhline
      \textbf{10-Hop SRH Size} & 168 Bytes & \textbf{56 Bytes} (67--75\% overhead reduction!) \\ \tabhline
      \textbf{Compatibility} & Native RFC 8754 & Fully compatible with standard SRv6 in same SRH! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{SRv6 Deployment Checklist on Carrier Backbones}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Item} & \hdrtext{Key Carrier Rule} \\
      \textbf{Locator Plan} & Assign contiguous \cmd{/64} or \cmd{/96} Locator per router; summarize per metro area at ABRs (no BGP-LU needed!). \\ \tabhline
      \textbf{PSP / USD} & Enable \textbf{PSP} (strip SRH at penultimate hop) or \textbf{USD} (strip outer IPv6+SRH at egress) for optimal MTU! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [HAFRR]: Carrier High Availability (TI-LFA, S-BFD, GR & NSR)
% ==============================================================================
\pageheader[10 Carrier HA]{Carrier High Availability: TI-LFA (100\%), S-BFD, VPN FRR, GR \& NSR}{Sub-50\,ms Data-Plane Protection (TI-LFA + VPN FRR + BGP PIC), Stateless S-BFD Scaling \& Control-Plane GR vs NSR}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Carrier-Grade $<$50\,ms High Availability 4-Pillar Stack}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarHaFrr}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Control-Plane Protection: GR (Graceful Restart) vs NSR}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{GR (Graceful Restart)} & \hdrtext{NSR (Non-Stop Routing)} \\
      \textbf{Peer Dependency} & \textbf{Requires Helper support} on all neighbors & \textbf{ZERO peer dependency} (neighbors unaware!) \\ \tabhline
      \textbf{Mechanism} & Preserves FIB while rebuilding sessions post-switchover & Real-time state sync to standby MPU (hitless!) \\ \tabhline
      \textbf{Carrier Fit} & Inter-AS / multi-vendor boundaries & \textbf{Preferred} on dual-MPU NE8000 / NE9000! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{S-BFD vs Classic BFD for SR Policy Monitoring}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Aspect} & \hdrtext{Why Carriers Use S-BFD (RFC 7880)} \\
      \textbf{Zero Handshake} & Classic BFD requires 3-way session negotiation on BOTH ends (overloads egress PE!). \\ \tabhline
      \textbf{Stateless Reflector} & Egress PE simply reflects S-BFD packets matching its static Discriminator $\to$ scales to 10,000+ SR Policies! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SLICE_CLOCK = r"""% ==============================================================================
% sec_slice_clock.tex — Pages 11-13 [FlexE, Clock, MCast]: Slicing, Clock & MC
% ==============================================================================

% ==============================================================================
% PAGE 11 [FlexE]: Carrier Network Slicing — FlexE 2.0/2.1 & Slice-ID
% ==============================================================================
\pageheader[11 FlexE Slicing]{Carrier Network Slicing: FlexE 2.0/2.1 TDM 5G Slots \& Slice-ID}{L1.5 FlexE Shim (64B/66B Blocks), Bonding/Sub-Rating/Channelization, Hard vs Soft Slicing \& E2E SRv6 Slice-ID}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{FlexE 2.0/2.1 L1.5 Hard TDM Slicing \& E2E SRv6 Slice-ID}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarFlexE}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Three Core FlexE Interface Capabilities}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{FlexE Function} & \hdrtext{Carrier Transport Application} \\
      \textbf{1. Bonding} & Combines multiple PHYs (e.g., 2$\times$100GE $\to$ 200GE logical pipe) without L2 LAG hash polarization! \\ \tabhline
      \textbf{2. Sub-Rating} & Allocates fractional rate (e.g., 150GE over 2$\times$100GE) to match optical WDM wavelength capacity! \\ \tabhline
      \textbf{3. Channelization} & Carves 100GE PHY into isolated \textbf{5\,Gbit/s} (or 1G sub-slot) TDM channels for hard 5G uRLLC / Finance slicing! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{End-to-End 5G Network Slicing Architecture}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Slice Layer} & \hdrtext{Technology Binding} \\
      \textbf{Data Plane} & FlexE Sub-Interfaces (hard isolation) + HQoS (soft isolation) + IPv6 \textbf{Slice-ID} HBH header! \\ \tabhline
      \textbf{Control Plane} & Flex-Algo / SRv6 TE Policy steering each tenant VPN strictly into its assigned FlexE slice! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [Clock]: Carrier Clock Synchronization (SyncE & IEEE 1588v2 PTP)
% ==============================================================================
\pageheader[12 Clock Sync]{Carrier Clock Synchronization: SyncE \& IEEE 1588v2 PTP ($\le \pm 1.5\,\mu$s)}{5G TDD Air-Interface Sync Demands, SyncE Physical Frequency vs 1588v2 Phase/Time, OC/BC/TC Clocks \& BMCA}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{5G Carrier Clock Synchronization Pipeline (SyncE + IEEE 1588v2)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarClockSync}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IEEE 1588v2 PTP Clock Types \& 4-Message Delay Calculation}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{PTP Node / Msg} & \hdrtext{Exact Synchronization Function} \\
      \textbf{OC / BC / TC} & \textbf{OC} (Ordinary: Grandmaster/Slave), \textbf{BC} (Boundary: terminates \& regenerates PTP hop-by-hop — carrier std!), \textbf{TC} (Transparent: updates residence time!). \\ \tabhline
      \textbf{BMCA Election} & Best Master Clock Algorithm elects best clock source via \cmd{Priority1 $\to$ ClockClass $\to$ Accuracy $\to$ Priority2}! \\ \tabhline
      \textbf{Offset Formula} & Exchanges \cmd{Sync} ($t_1, t_2$) + \cmd{Delay\_Req/Resp} ($t_3, t_4$) $\Rightarrow$ $\text{Offset} = \frac{(t_2 - t_1) - (t_4 - t_3)}{2}$! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{SyncE + 1588v2 Hybrid Deployment Best Practice}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Best Practice} & \hdrtext{Why Carriers Combine Both} \\
      \textbf{SyncE + 1588v2} & \textbf{SyncE} locks physical frequency stably immune to packet jitter; \textbf{1588v2} delivers exact phase/time ($\le \pm 1.5\,\mu$s) on top! \\ \tabhline
      \textbf{Fiber Asymmetry} & Requires symmetric Tx/Rx optical fiber lengths (1\,m fiber mismatch $\approx 5$\,ns phase error — compensate manually if needed!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [MCast]: Carrier Multicast — NG-MVPN & BIER / BIERv6
% ==============================================================================
\pageheader[13 Carrier MCast]{Carrier Multicast Evolution: NG-MVPN, BIER / BIERv6 \& 4K IPTV}{Legacy PIM/mLDP/P2MP TE Stateful Trees vs Stateless BIER BitString Replication, BIFT Forwarding \& BIERv6}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Stateless BIER / BIERv6 Multicast Replication Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCarMcast}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{NG-MVPN vs BIER / BIERv6 Comparison Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{NG-MVPN (mLDP / P2MP TE)} & \hdrtext{BIER / BIERv6 (RFC 8279)} \\
      \textbf{Core State} & Per-tree stateful $(S,G)$ on every P router & \textbf{ZERO per-flow state} on transit BFRs! \\ \tabhline
      \textbf{Control Plane} & BGP MVPN (Type 1--7) + PIM/mLDP & IGP (IS-IS/OSPF) floods \textbf{BFR-id} only! \\ \tabhline
      \textbf{Convergence} & Slow tree rebuild on link failure & \textbf{Instant $<50$\,ms} via IGP / TI-LFA! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{BIER Forwarding Mechanics (BFIR / BFR / BFER)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{BIER Term} & \hdrtext{Exact Function} \\
      \textbf{BitString (BS)} & Bitmask where each bit represents a unique egress \textbf{BFR-id} (e.g., 256-bit BSL = 256 egress PEs per Set!). \\ \tabhline
      \textbf{BIFT Lookup} & Transit BFR performs bitwise \cmd{AND} between packet BitString \& neighbor F-BM to replicate without duplicates! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase1() -> None:
    patches = [
        ("sec_carrier_arch.tex", "Base station (gNodeB) & B2B private line",
         r"Base station (gNodeB) \& B2B private line"),
        ("sec_carrier_arch.tex", "for flexible Xn East-West & MEC!",
         r"for flexible Xn East-West \& MEC!"),
        ("sec_carrier_arch.tex", "static configuration & resource templates",
         r"static configuration \& resource templates"),
        ("sec_carrier_vpn.tex", "unifies L2 & L3 in ONE family!",
         r"unifies L2 \& L3 in ONE family!"),
    ]
    for fname, old, new in patches:
        p = ROOT / fname
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        if old in txt:
            p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
            print(f" [OK] Patched {fname}: {old[:34]}...")


def main() -> None:
    patch_phase1()
    files = {
        "macros_car_p2.tex": MACROS_CAR_P2,
        "sec_sr_ha.tex": SEC_SR_HA,
        "sec_slice_clock.tex": SEC_SLICE_CLOCK,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 08-13)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
