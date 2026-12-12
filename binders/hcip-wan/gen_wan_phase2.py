#!/usr/bin/env python3
r"""
gen_wan_phase2.py — Phase 1 Hotfix + Phase 2 Production Sheets (Pages 08-13)
1. Fixes unescaped '&' on line 91 of sec_wan_arch.tex.
2. Populates Pages 08-13 (SR-MPLS Labs 1.1-1.3 & SRv6 Labs 2.1-2.2):
   - macros_sr_srv6.tex : 6 cached hw_tikz diagrams (SR-MPLS BE/TE/Policy, SRv6 SRH/BE/Policy)
   - sec_sr_mpls.tex    : P08 [SRM1], P09 [SRM2], P10 [SRMPol]
   - sec_srv6.tex       : P11 [SRv6A], P12 [SRv6BE], P13 [SRv6Pol]

Usage:
    cd ~/Projects/huawei/binders/hcip-wan
    python3 gen_wan_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_SR_SRV6 = r"""% ==============================================================================
% macros_sr_srv6.tex — Shared hw_tikz Diagrams for Pages 08-13 (SR-MPLS & SRv6)
% ==============================================================================

% ---- P08: SR-MPLS Source Routing, SRGB & L3VPNv4 over SR-MPLS BE (Lab 1.1) ---
\newcommand{\tikzSrMplsBe}{%
  \cachetikz{wan-srmpls-be}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{L3VPNv4 over SR-MPLS BE: Uniform SRGB (16000--17000) \& 2-Label Stack (Lab 1.1)}

      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.66cm] (pe2) at (1.55, 1.66)
        {PE2 (1.0.0.2)\hwSub{Index 2 $\to$ SID \textbf{16002}}\hwSub{Loop1: 10.2.2.2 (vpna)}};
      \node[hw dev, hw violet, minimum width=2.45cm, minimum height=0.66cm] (p2) at (6.90, 1.66)
        {P2 (1.0.0.6 — RR)\hwSub{Index 6 $\to$ SID \textbf{16006}}\hwSub{Swap 16004 $\to$ PHP Pop (3)}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.66cm] (pe4) at (12.25, 1.66)
        {PE4 (1.0.0.4)\hwSub{Index 4 $\to$ SID \textbf{16004}}\hwSub{Loop1: 10.4.4.4 (L=48155)}};

      % Control Plane: IS-IS Prefix-SID + MP-BGP VPNv4
      \draw[hw dasharr, ceeViolet, line width=0.80pt] (pe4.north) -- (12.25, 2.48) -- (1.55, 2.48) -- (pe2.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (6.90, 2.48) {IS-IS Floods Node SID 16004 + MP-BGP VPNv4 (Inner Label 48155)};

      % Data Plane: PE2 -> P2 -> PE4
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (pe2.east) --
        node[hw lbl, above=1.5pt, text=ceeBlue] {Outer: \textbf{16004} (Node SID)}
        node[hw lbl, below=1.5pt, text=ceeViolet] {Inner: \textbf{48155} (VPNv4)} (p2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (p2.east) --
        node[hw lbl, above=1.5pt, text=wireOrange] {Outer Popped (PHP)}
        node[hw lbl, below=1.5pt, text=ceeViolet] {Inner: \textbf{48155} (VPNv4)} (pe4.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{SRGB Math:} $\text{Label} = \text{SRGB Base} + \text{Index}$ ($16000 + 4 = 16004$). With identical SRGB across all nodes, the outer label stays \textbf{16004} end-to-end!}
    \end{tikzpicture}%
  }%
}

% ---- P09: EVPN L3VPNv4 over SR-MPLS TE Explicit Label Stack (Lab 1.2) --------
\newcommand{\tikzSrMplsTe}{%
  \cachetikz{wan-srmpls-te}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{EVPN L3VPNv4 over SR-MPLS TE: Strict Explicit Prefix + Adjacency SID Stack (Lab 1.2)}

      \node[hw dev, hw blue, minimum width=2.30cm, minimum height=0.68cm] (pe2) at (1.58, 1.88)
        {PE2 (Ingress)\hwSub{Tunnel10 $\to$ 1.0.0.4}\hwSub{Push [16006, 145537, 48156]}};
      \node[hw dev, hw orange, minimum width=2.65cm, minimum height=0.68cm] (p2) at (6.90, 1.88)
        {P2 (Transit LSR)\hwSub{Node SID: \textbf{16006} (Popped!)}\hwSub{Adj SID GE0/3/2: \textbf{145537}}};
      \node[hw dev, hw green, minimum width=2.30cm, minimum height=0.68cm] (pe4) at (12.22, 1.88)
        {PE4 (Egress)\hwSub{EVPN T5 Label: \textbf{48156}}\hwSub{Pop 48156 $\to$ VRF vpna}};

      \draw[hw arr, ceeBlue, line width=0.95pt] (pe2.east) --
        node[hw lbl, above=1.2pt, text=ceeBlue] {[145537 $\vert$ 48156]}
        node[hw lbl, below=1.2pt, text=wireOrange] {(16006 PHP by PE2!)} (p2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (p2.east) --
        node[hw lbl, above=1.2pt, text=ceeGreen!80!black] {Pop 145537 $\to$ GE0/3/2}
        node[hw lbl, below=1.2pt, text=ceeViolet] {[48156 $\vert$ IPv4]} (pe4.west);

      % Bottom Label Stack Breakdown
      \node[hw seg, hw blue, minimum width=2.45cm] (l1) at (2.85, 0.90) {Top: 16006 (Prefix)\hwSub{Steer to P2}};
      \node[hw seg, hw orange, minimum width=2.65cm] (l2) at (5.40, 0.90) {Mid: 145537 (Adj SID)\hwSub{Force P2 GE0/3/2}};
      \node[hw seg, hw violet, minimum width=2.55cm] (l3) at (8.00, 0.90) {BoS: 48156 (EVPN T5)\hwSub{PE4 VRF vpna}};
      \node[hw seg, hw muted, minimum width=2.40cm] (l4) at (10.48, 0.90) {Inner IPv4\hwSub{10.2.2.2 $\to$ 10.4.4.4}};

      \hwNoteStrip[hw blue]{6.90, 0.28}{13.20cm}{\textbf{Lab 1.2 Exam Key:} Static \textbf{Adjacency SID} forces traffic out a specific interface; \cmd{tnl-policy p1 evpn} binds EVPN routes to \cmd{Tunnel10}!}
    \end{tikzpicture}%
  }%
}

% ---- P10: SR-MPLS Policy Hierarchy & DSCP-to-Color Group Mapping (Lab 1.3) ---
\newcommand{\tikzSrMplsPolicy}{%
  \cachetikz{wan-srmpls-pol}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: SR Policy Hierarchical Data Model
      \hwPane{0.00, 0.00}{6.75, 3.05}{ceeViolet}{SR Policy Model: \cmd{<Headend, Color, Endpoint>}}

      \node[hw box, hw dark, minimum width=2.05cm, minimum height=0.62cm] (pol) at (1.28, 1.72)
        {\textbf{SR Policy}\hwSub{\cmd{<PE2, 100, PE4>}}};
      \node[hw box, hw green, minimum width=1.80cm, minimum height=0.56cm] (cp1) at (3.62, 2.22)
        {\textbf{Cand. Path 1}\hwSub{Pref 200 (Active)}};
      \node[hw box, hw muted, minimum width=1.80cm, minimum height=0.56cm] (cp2) at (3.62, 1.18)
        {\textbf{Cand. Path 2}\hwSub{Pref 100 (Backup)}};
      \node[hw box, hw blue, minimum width=1.60cm, minimum height=0.46cm] (sl1) at (5.72, 2.40) {\textbf{SID-List 1}\hwSub{Weight $W_1$}};
      \node[hw box, hw aqua, minimum width=1.60cm, minimum height=0.46cm] (sl2) at (5.72, 1.80) {\textbf{SID-List 2}\hwSub{Weight $W_2$}};
      \node[hw box, hw muted, minimum width=1.60cm, minimum height=0.46cm] (sl3) at (5.72, 1.18) {\textbf{SID-List 3}\hwSub{Backup}};

      \draw[hw arr, ceeGreen!80!black] (pol.east) -- (cp1.west);
      \draw[hw dasharr, shellline] (pol.east) -- (cp2.west);
      \draw[hw arr, ceeBlue] (cp1.east) -- (sl1.west);
      \draw[hw arr, fiberAqua!85!black] (cp1.east) -- (sl2.west);
      \draw[hw dasharr, shellline] (cp2.east) -- (sl3.west);

      \hwNoteStrip[hw violet]{3.38, 0.36}{6.25cm}{Highest \textbf{Preference} wins (Primary/Backup); SID-Lists do \textbf{WCMP}!}

      % Right Pane: DSCP -> Color -> SR-MPLS Policy Group (Lab 1.3)
      \hwPane{7.05, 0.00}{13.80, 3.05}{wireOrange}{DSCP-Based SR-MPLS Policy Group Mapping (Lab 1.3)}

      \node[hw box, hw orange, minimum width=1.72cm, minimum height=1.22cm] (vpn) at (8.10, 1.72)
        {\textbf{Same VRF}\hwSub{\cmd{vpnb}}\hwSub{DSCP 41 (Crit)}\hwSub{DSCP 0 (Bulk)}};
      \node[hw box, hw blue, minimum width=1.95cm, minimum height=1.22cm] (grp) at (10.42, 1.72)
        {\textbf{Policy Group 1}\hwSub{Endpoint 1.0.0.4}\hwSub{DSCP 41 $\to$ C100}\hwSub{Default $\to$ C200}};
      \node[hw box, hw green, minimum width=1.80cm, minimum height=0.52cm] (p1) at (12.72, 2.08) {\textbf{Policy p1}\hwSub{Color 100 (Low Dly)}};
      \node[hw box, hw aqua, minimum width=1.80cm, minimum height=0.52cm] (p2) at (12.72, 1.34) {\textbf{Policy p2}\hwSub{Color 200 (High BW)}};

      \draw[hw arr, wireOrange] (vpn.east) -- (grp.west);
      \draw[hw arr, ceeGreen!80!black] (grp.east |- p1.west) -- (p1.west);
      \draw[hw arr, fiberAqua!85!black] (grp.east |- p2.west) -- (p2.west);

      \hwNoteStrip[hw orange]{10.42, 0.36}{6.25cm}{Bind via \cmd{tunnel binding destination 1.0.0.4 sr-te-policy group 1}!}
    \end{tikzpicture}%
  }%
}

% ---- P11: SRv6 SRH Extension Header & 128-Bit SID Anatomy --------------------
\newcommand{\tikzSrvSixSrhSid}{%
  \cachetikz{wan-srv6-srh-sid}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: 128-Bit SRv6 SID Structure
      \hwPane{0.00, 0.00}{6.65, 3.05}{fiberAqua!85!black}{128-Bit SRv6 SID Anatomy (\cmd{Locator : Function : Args})}

      \node[hw seg, hw blue, minimum width=2.45cm, minimum height=0.66cm] (loc) at (1.52, 2.02) {\textbf{Locator} ($L$ bits)\hwSub{Routable Prefix}\hwSub{e.g., \cmd{FC00:2::/96}}};
      \node[hw seg, hw violet, minimum width=2.05cm, minimum height=0.66cm] (fnc) at (3.77, 2.02) {\textbf{Function} ($F$ bits)\hwSub{Local Opcode}\hwSub{e.g., \cmd{::22} (End.DT4)}};
      \node[hw seg, hw orange, minimum width=1.55cm, minimum height=0.66cm] (arg) at (5.57, 2.02) {\textbf{Args} ($A$ bits)\hwSub{Optional}\hwSub{Params}};

      \node[hw box, hw green, minimum width=6.10cm, minimum height=0.58cm] (ex) at (3.32, 1.12)
        {\textbf{Example SID (\cmd{FC00:2::22/128}):} IGP advertises ONLY \cmd{FC00:2::/96} (Locator)!\\
         Transit IPv6 routers route natively via Longest Prefix Match — zero per-SID IGP bloat!};

      \hwNoteStrip[hw aqua]{3.32, 0.34}{6.15cm}{Total $L + F + A = \mathbf{128\text{ bits}}$ (standard IPv6 address format!).}

      % Right Pane: IPv6 SRH (Next Header = 43, Routing Type = 4)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{IPv6 Segment Routing Header (SRH — RFC 8754)}

      \node[hw seg, hw muted, minimum width=1.45cm] (nh) at (7.85, 2.26) {Next Hdr\hwSub{4 (IPIP)}};
      \node[hw seg, hw muted, minimum width=1.45cm] (hl) at (9.30, 2.26) {Hdr Ext Len\hwSub{8B units}};
      \node[hw seg, hw red, minimum width=1.55cm] (rt) at (10.80, 2.26) {Routing Type\hwSub{\textbf{4 (SRH)}}};
      \node[hw seg, hw orange, minimum width=1.80cm] (sl) at (12.48, 2.26) {Segments Left\hwSub{SL Pointer $\downarrow$}};

      \node[hw seg, hw green, minimum width=2.05cm] (s0) at (8.18, 1.48) {\textbf{Seg List[0]}\hwSub{Last SID (DT4)}};
      \node[hw seg, hw blue, minimum width=2.05cm] (s1) at (10.30, 1.48) {\textbf{Seg List[1]}\hwSub{Mid SID (End)}};
      \node[hw seg, hw violet, minimum width=2.05cm] (s2) at (12.42, 1.48) {\textbf{Seg List[2]}\hwSub{1st Hop SID}};

      \draw[hw arr, wireOrange, line width=0.80pt] (12.42, 1.02) -- node[hw lbl, below=1pt, text=wireOrange] {SL decrements $2 \to 1 \to 0$ (copied into IPv6 DA!)} (8.18, 1.02);

      \hwNoteStrip[hw violet]{10.38, 0.34}{6.35cm}{\textbf{Order Trap:} \cmd{Segment List[0]} is the \textbf{LAST} hop; \cmd{Segment List[Last Entry]} is 1st!}
    \end{tikzpicture}%
  }%
}

% ---- P12: L3VPNv4 over SRv6 BE — Single-SID Forwarding (Lab 2.1) -------------
\newcommand{\tikzSrvSixBeVpn}{%
  \cachetikz{wan-srv6-be}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{L3VPNv4 over SRv6 BE: Single-SID Forwarding (NO SRH Needed!) (Lab 2.1)}

      \node[hw dev, hw blue, minimum width=2.35cm, minimum height=0.66cm] (pe4) at (1.60, 1.66)
        {PE4 (Ingress — FC01::4)\hwSub{Encap IPv6 Src: \cmd{FC01::4}}\hwSub{Dst: \cmd{FC00:2::1:9D}}};
      \node[hw dev, hw muted, minimum width=2.55cm, minimum height=0.66cm] (p2) at (6.90, 1.66)
        {P2 (Standard IPv6 Core)\hwSub{No SRv6 Config Needed!}\hwSub{Routes \cmd{FC00:2::/96} via IS-IS}};
      \node[hw dev, hw green, minimum width=2.35cm, minimum height=0.66cm] (pe2) at (12.20, 1.66)
        {PE2 (Egress — FC01::2)\hwSub{Hit Local \cmd{End.DT4}}\hwSub{Decap $\to$ Lookup \cmd{vpna}}};

      % Control plane arc
      \draw[hw dasharr, ceeViolet, line width=0.80pt] (pe2.north) -- (12.20, 2.48) -- (1.60, 2.48) -- (pe4.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (6.90, 2.48) {IS-IS Floods \cmd{FC00:2::/96} + MP-BGP VPNv4 carries \cmd{Prefix-SID: FC00:2::1:9D}};

      % Data plane
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (pe4.east) --
        node[hw lbl, above=1.2pt, text=ceeBlue] {IPv6 [FC01::4 $\to$ FC00:2::1:9D]}
        node[hw lbl, below=1.2pt, text=wireOrange] {Inner IPv4 [10.4.4.4 $\to$ 10.2.2.2]} (p2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (p2.east) --
        node[hw lbl, above=1.2pt, text=ceeGreen!80!black] {Pure IPv6 LPM Forward}
        node[hw lbl, below=1.2pt, text=ceeViolet] {Zero SRH Overhead!} (pe2.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{SRv6 BE Superpower:} ONE 128-bit \cmd{End.DT4} SID simultaneously routes across the IPv6 backbone AND selects VRF \cmd{vpna} on PE2!}
    \end{tikzpicture}%
  }%
}

% ---- P13: L3VPNv4 over SRv6 TE Policy — SRH Hop-by-Hop SL Decrement (Lab 2.2)
\newcommand{\tikzSrvSixPolicy}{%
  \cachetikz{wan-srv6-pol}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{L3VPNv4 over SRv6 TE Policy: Color \cmd{0:100} Steering \& SRH \cmd{SL} Decrement with PSP (Lab 2.2)}

      \node[hw dev, hw blue, minimum width=2.45cm, minimum height=0.66cm] (pe2) at (1.65, 1.88)
        {PE2 (Headend — FC01::2)\hwSub{Match Color \cmd{0:100} $\to$ \cmd{p1}}\hwSub{H.Encaps SRH (SL=2)}};
      \node[hw dev, hw orange, minimum width=2.65cm, minimum height=0.66cm] (p2) at (6.90, 1.88)
        {P2 (Midpoint — FC00:6::1)\hwSub{Hit \cmd{End} SID (PSP)}\hwSub{SL: $2 \to 1$, DA $\to$ \cmd{FC00:4::1}}};
      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.66cm] (pe4) at (12.15, 1.88)
        {PE4 (Endpoint — FC01::4)\hwSub{End (\cmd{::1}) $\to$ SL=0 (PSP Pop)}\hwSub{End.DT4 (\cmd{::44}) $\to$ \cmd{vpna}}};

      \draw[hw arr, ceeBlue, line width=0.95pt] (pe2.east) --
        node[hw lbl, above=1.2pt, text=ceeBlue] {DA=\cmd{FC00:6::1}, SL=2}
        node[hw lbl, below=1.2pt, text=ceeViolet] {SRH: [::44, ::1, 6::1]} (p2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (p2.east) --
        node[hw lbl, above=1.2pt, text=ceeGreen!80!black] {DA=\cmd{FC00:4::1}, SL=1}
        node[hw lbl, below=1.2pt, text=wireOrange] {Next SID: \cmd{FC00:4::44}} (pe4.west);

      % Bottom packet trace strip
      \node[hw box, hw blue, minimum width=4.00cm, minimum height=0.52cm] (c1) at (2.40, 0.90)
        {\textbf{Outer IPv6:} Src \cmd{FC01::2} $\vert$ NH \cmd{43 (SRH)}};
      \node[hw box, hw violet, minimum width=4.45cm, minimum height=0.52cm] (c2) at (6.90, 0.90)
        {\textbf{SRH (Type 4):} [0]=\cmd{4::44}, [1]=\cmd{4::1}, [2]=\cmd{6::1}};
      \node[hw box, hw orange, minimum width=3.95cm, minimum height=0.52cm] (c3) at (11.38, 0.90)
        {\textbf{Inner IPv4 (NH 4):} \cmd{10.2.2.2} $\to$ \cmd{10.4.4.4}};

      \hwNoteStrip[hw violet]{6.90, 0.28}{13.20cm}{\textbf{Lab 2.2 Capture Proof:} At P2 ingress, DA=\cmd{FC00:6::1}, \cmd{Type=4}, \cmd{Segments Left=2}, \cmd{Last Entry=2}, \cmd{Next Header=4 (IPIP)}!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SR_MPLS = r"""% ==============================================================================
% sec_sr_mpls.tex — Pages 8-10 [SRM1, SRM2, SRMPol]: SR-MPLS (Lab 1.1-1.3)
% ==============================================================================

% ==============================================================================
% PAGE 8 [SRM1]: SR-MPLS Fundamentals, SIDs, SRGB & SR-MPLS BE (Lab 1.1)
% ==============================================================================
\pageheader[08 SR-MPLS Core]{SR-MPLS I: Source Routing, SRGB / SRLB, SID Types \& SR-MPLS BE (Lab 1.1)}{Segment Routing Principles, Prefix/Node vs Adjacency SIDs, SRGB Label Math, PHP \& L3VPNv4 over SR-MPLS BE CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{L3VPNv4 over SR-MPLS BE: Uniform SRGB \& 2-Label Stack (Lab 1.1)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSrMplsBe}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SR-MPLS Core Concepts: SRGB, SRLB \& Segment ID (SID) Types}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SR-MPLS Concept} & \hdrtext{Scope, Allocation \& Operational Function} \\
      \textbf{Source Routing} & Ingress node encodes the complete forwarding path as an ordered \textbf{label stack}; transit nodes hold \textbf{ZERO per-tunnel state} (replaces LDP + RSVP-TE!). \\ \tabhline
      \textbf{SRGB (Global Block)} & Label range reserved for \textbf{Global SIDs} (e.g., \cmd{16000--17000}). Best practice: configure \textbf{identical SRGB} on all nodes so global labels never change hop-by-hop! \\ \tabhline
      \textbf{Prefix / Node SID} & \textbf{Global} SID identifying a prefix or LoopBack0 \cmd{/32} (Node SID). Advertised by IGP as an \textbf{Index} $\Rightarrow$ $\text{Label} = \text{SRGB Base} + \text{Index}$ (ECMP-capable!). \\ \tabhline
      \textbf{Adjacency SID} & \textbf{Local} SID identifying a specific outgoing link/neighbor (dynamic outside SRGB, or static from \textbf{SRLB}). Used in SR-TE to force exact interface hops! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{SR-MPLS BE vs MPLS LDP (Why SR-MPLS Wins)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.75cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{MPLS LDP} & \hdrtext{SR-MPLS BE} \\
      \textbf{Control Plane} & IGP + separate LDP (UDP/TCP 646) & \textbf{IGP ONLY} (IS-IS / OSPF SR ext!) \\ \tabhline
      \textbf{IGP Sync Bug} & Needs LDP-IGP Sync to avoid blackholes & \textbf{Zero sync issue} (SIDs flooded inside IGP!) \\ \tabhline
      \textbf{Interface MPLS} & Must enable \cmd{mpls} + \cmd{mpls ldp} per IF & \textbf{NO \cmd{mpls} needed on interfaces!} \\ \tabhline
      \textbf{DR Role} & Standalone SPF LSP & Also acts as \textbf{DR fallback} for SR-TE! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{L3VPNv4 over SR-MPLS BE CLI Playbook (Lab 1.1 — NE8000)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei NE8000 Commands (PE2)} \\
      \textbf{1. MPLS \& SR} & \cmd{mpls lsr-id 1.0.0.2} $\vert$ \cmd{mpls} $\vert$ \cmd{segment-routing} \\ \tabhline
      \textbf{2. IS-IS SRGB} & \cmd{isis 1} $\to$ \cmd{cost-style wide} $\vert$ \cmd{segment-routing mpls}\newline
        \cmd{segment-routing global-block 16000 17000} \\ \tabhline
      \textbf{3. Node SID} & \cmd{[LoopBack0] isis prefix-sid index 2} (Label = \cmd{16002}) \\ \tabhline
      \textbf{4. Verify SR} & \cmd{display segment-routing prefix mpls forwarding}\newline
        \cmd{ping lsp segment-routing ip 1.0.0.4 32 version draft2} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 9 [SRM2]: SR-MPLS TE & EVPN L3VPNv4 over SR-TE (Lab 1.2)
% ==============================================================================
\pageheader[09 SR-MPLS TE]{SR-MPLS II: Explicit SID Stacks \& EVPN L3VPNv4 over SR-MPLS TE (Lab 1.2)}{Prefix + Adjacency SID Stacking, Static Adj SIDs, SR-MPLS TE Tunnel Interface, EVPN Type 5 Recursion \& Label Capture}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{EVPN L3VPNv4 over SR-MPLS TE Explicit Label Stack (Lab 1.2)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSrMplsTe}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Prefix SID vs Adjacency SID in SR-MPLS TE Path Steering}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Path Design Mode} & \hdrtext{Behavior, Stack Depth (MSD) \& Trade-Offs} \\
      \textbf{Strict Adj-SID Only} & Every hop uses an Adjacency SID: 100\% deterministic link path, NO ECMP, highest label stack depth (may hit hardware \textbf{MSD} limit!). \\ \tabhline
      \textbf{Loose Node-SID Only} & Steers through key midpoint routers via Node SIDs: minimal labels, follows IGP ECMP between midpoints. \\ \tabhline
      \textbf{Hybrid (Lab 1.2)} & Combine \textbf{Node SID (\cmd{16006})} to reach P2 + \textbf{Static Adj SID (\cmd{145537})} to force exact egress link \cmd{GE0/3/2} on P2! \\ \tabhline
      \textbf{Why Static Adj-SID?} & Dynamic Adj-SIDs change after router reboot—manual static Adj-SIDs persist so explicit paths never break! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{SR-MPLS TE Explicit Path \& Tunnel CLI (Lab 1.2 — NE8000)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact Huawei NE8000 Commands} \\
      \textbf{1. Enable TE} & \cmd{mpls} $\to$ \cmd{mpls te} (on all SR-TE nodes) \\ \tabhline
      \textbf{2. Static Adj} & On P2: \cmd{segment-routing}\newline
        \cmd{ipv4 adjacency local-ip-addr 10.0.0.18 remote-ip-addr 10.0.0.17 sid 145537} \\ \tabhline
      \textbf{3. Explicit Path} & On PE2: \cmd{explicit-path PE2\_PE4\_Manual}\newline
        \cmd{next sid label 16006 type prefix}\newline
        \cmd{next sid label 145537 type adjacency} \\ \tabhline
      \textbf{4. SR-TE Tunnel} & \cmd{int Tunnel10} $\to$ \cmd{ip address unnumbered interface LoopBack0}\newline
        \cmd{tunnel-protocol mpls te} $\vert$ \cmd{destination 1.0.0.4}\newline
        \cmd{mpls te signal-protocol segment-routing} $\vert$ \cmd{mpls te tunnel-id 10}\newline
        \cmd{mpls te path explicit-path PE2\_PE4\_Manual} \\ \tabhline
      \textbf{5. Bind EVPN} & \cmd{tunnel-policy p1} $\to$ \cmd{tunnel select-seq sr-te load-balance-number 1}\newline
        \cmd{[vpn-vpna-ipv4] tnl-policy p1 evpn} \\ \tabhline
      \textbf{6. Verify} & \cmd{ping lsp segment-routing te Tunnel 10} $\vert$ \cmd{display tunnel-info all} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [SRMPol]: SR-MPLS Policy, Candidate Paths & DSCP Groups (Lab 1.3)
% ==============================================================================
\pageheader[10 SR-MPLS Policy]{SR-MPLS III: SR-MPLS Policy, Candidate Paths \& DSCP-Color Groups (Lab 1.3)}{SR Policy 3-Tuple, Candidate Path Preference, Weighted ECMP SID-Lists, DSCP-to-Color Differentiated Steering \& Lab 1.3 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{SR Policy 3-Tuple Model \& DSCP-to-Color Policy Group (Lab 1.3)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSrMplsPolicy}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SR-MPLS Policy vs Legacy SR-MPLS TE Tunnel Interface}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{SR-MPLS TE Tunnel IF} & \hdrtext{SR-MPLS Policy (Mainstream!)} \\
      \textbf{Identifier} & \cmd{Tunnel<id>} interface & \textbf{3-Tuple: \cmd{<Headend, Color, Endpoint>}} \\ \tabhline
      \textbf{Load Balancing} & Single active path per tunnel & Multiple \textbf{Segment Lists} per Candidate Path (\textbf{WCMP} by weight!) \\ \tabhline
      \textbf{Resilience} & Hot-Standby tunnel config & Multiple \textbf{Candidate Paths} (highest \textbf{Preference} = active, lower = backup!) \\ \tabhline
      \textbf{Controller Push} & PCEP / NETCONF & Standardized \textbf{BGP SR Policy} (interoperable across vendors!) \\ \tabhline
      \textbf{Traffic Steering} & Requires \cmd{tnl-policy} & Native \textbf{Color}, \textbf{DSCP Policy Group}, or \textbf{BSID}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Static SR-MPLS Policy \& DSCP Group CLI (Lab 1.3 — PE2)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei NE8000 Commands} \\
      \textbf{1. Segment List} & \cmd{segment-routing} $\to$ \cmd{segment-list PE2\_PE4}\newline
        \cmd{index 10 sid label 16006} $\vert$ \cmd{index 20 sid label 145537} \\ \tabhline
      \textbf{2. SR Policy} & \cmd{sr-te policy p1 endpoint 1.0.0.4 color 100}\newline
        \cmd{candidate-path preference 100} $\to$ \cmd{segment-list PE2\_PE4} \\ \tabhline
      \textbf{3. DSCP Group} & \cmd{sr-te-policy group 1} $\to$ \cmd{endpoint 1.0.0.4}\newline
        \cmd{color 100 match dscp ipv4 41} \\ \tabhline
      \textbf{4. Bind to VRF} & \cmd{tunnel-policy p1}\newline
        \cmd{tunnel binding destination 1.0.0.4 sr-te-policy group 1}\newline
        \cmd{[vpn-vpnb-ipv4] tnl-policy p1} \\ \tabhline
      \textbf{5. Verify} & \cmd{display tunnel-info all} (\cmd{srtepolicygroup})\newline
        \cmd{ping lsp sr-te policy policy-name p1} \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Exam Quiz Answer (Lab 1.3): \normalfont An SR Policy is uniquely identified by the 3-tuple \textbf{\cmd{<Headend, Color, Endpoint>}}; Candidate Path origin priority = BGP/PCEP/Local + Discriminator.}
\end{minipage}
"""

SEC_SRV6 = r"""% ==============================================================================
% sec_srv6.tex — Pages 11-13 [SRv6A, SRv6BE, SRv6Pol]: SRv6 (Lab 2.1-2.2)
% ==============================================================================

% ==============================================================================
% PAGE 11 [SRv6A]: SRv6 Architecture, SRH Extension Header & SID Functions
% ==============================================================================
\pageheader[11 SRv6 Header/SID]{SRv6 I: SRH Extension Header, 128-Bit SID Anatomy \& Network Programming}{RFC 8754 SRH (NH 43 / Type 4 / SL), Locator:Function:Args Encoding, Core End/End.X/DT4/DT6 Behaviors \& PSP/USP/USD Flavors}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{128-Bit SRv6 SID Anatomy \& IPv6 SRH Extension Header (RFC 8754)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSrvSixSrhSid}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core SRv6 Endpoint Behaviors (Network Programming — RFC 8986)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SRv6 Behavior} & \hdrtext{MPLS Equivalent} & \hdrtext{Exact Forwarding Action on Receiving Node} \\
      \textbf{\cmd{End}} & Node SID & Decrement \cmd{SL}, copy \cmd{Segment List[SL]} into IPv6 DA, lookup IPv6 FIB \& forward! \\ \tabhline
      \textbf{\cmd{End.X}} & Adjacency SID & Decrement \cmd{SL}, update IPv6 DA, and forward out a \textbf{specific Layer 3 adjacency link}! \\ \tabhline
      \textbf{\cmd{End.DT4} / \cmd{DT6}} & L3VPNv4/v6 Label & \textbf{Decapsulate} outer IPv6+SRH and perform IPv4 (\cmd{DT4}) or IPv6 (\cmd{DT6}) lookup in target \textbf{VRF}! \\ \tabhline
      \textbf{\cmd{End.DT2U} / \cmd{M}} & EVPN L2 Label & Decapsulate and forward in L2 Bridge Domain (Unicast / BUM Multicast). \\ \tabhline
      \textbf{\cmd{End.B6.Encaps}} & Binding SID & Encapsulates packet into a new SRv6 Policy (cross-domain / H-Encaps!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{SRv6 Headend Modes (H.Encaps vs H.Insert) \& Flavors}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mode / Flavor} & \hdrtext{Packet Transformation \& Huawei Default} \\
      \textbf{\cmd{H.Encaps} (Standard)} & Adds a \textbf{NEW outer IPv6 header + SRH} around original IPv4/IPv6/L2 packet (preserves original packet intact — used in VPNs!). \\ \tabhline
      \textbf{\cmd{H.Insert}} & Inserts SRH directly inside an existing IPv6 packet (saves 40B outer IPv6 header, used only in native IPv6 domains). \\ \tabhline
      \textbf{PSP (Default!)} & \textbf{Penultimate Segment Pop}: when \cmd{SL} decrements from $1 \to 0$ on penultimate SRv6 node, removes SRH before sending to egress (SRv6 equiv of MPLS PHP!). \\ \tabhline
      \textbf{USP / USD} & \textbf{USP}: Ultimate Segment Pop (egress removes SRH when \cmd{SL=0}). \textbf{USD}: Ultimate Segment Decapsulation (strips outer IPv6+SRH). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Why SRv6 Beats SR-MPLS on Next-Gen CloudWAN}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Advantage} & \hdrtext{Operational Impact} \\
      \textbf{Native IPv6 Core} & Legacy IPv6-only P routers forward SRv6 packets natively without SRv6 upgrades (incremental deployment!). \\ \tabhline
      \textbf{Zero MPLS State} & Eliminates MPLS forwarding plane, LDP, RSVP-TE, and cross-AS Option B/C stitching! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [SRv6BE]: L3VPNv4 over SRv6 BE (Lab 2.1)
% ==============================================================================
\pageheader[12 SRv6 BE VPN]{SRv6 II: L3VPNv4 over SRv6 BE, Locator Routing \& End.DT4 (Lab 2.1)}{SRv6 Locator Planning (/96 + Static 16), IS-IS Locator Flooding, Auto End.DT4 SID Allocation, 1-SID Packet Proof \& Lab 2.1 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{L3VPNv4 over SRv6 BE: Single-SID Forwarding Without SRH (Lab 2.1)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSrvSixBeVpn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SRv6 BE Control Plane \& Forwarding Mechanics (Lab 2.1)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SRv6 BE Mechanism} & \hdrtext{Exact Behavior on Huawei NE8000} \\
      \textbf{Locator Planning} & \cmd{locator SRv6 ipv6-prefix FC00:2:: 96 static 16}: first \textbf{96 bits} = routable Locator, next \textbf{16 bits} = static opcode block, last \textbf{16 bits} = dynamic auto-allocated SIDs (e.g., \cmd{FC00:2::1:9D})! \\ \tabhline
      \textbf{IS-IS Locator Adv} & \cmd{[isis-1] segment-routing ipv6 locator SRv6} floods \cmd{FC00:2::/96} into IS-IS IPv6 MT so P2 builds standard IPv6 routes to ALL SIDs under that locator! \\ \tabhline
      \textbf{BGP Prefix-SID} & Enable \cmd{peer FC01::6 prefix-sid} under \cmd{ipv4-family vpnv4} on PE2, RR (P2), and PE4 so BGP Update messages carry the \cmd{End.DT4} SID! \\ \tabhline
      \textbf{Zero SRH Overhead} & In SRv6 BE, ONLY 1 SID (\cmd{End.DT4}) is needed $\to$ placed directly in outer IPv6 DA (\cmd{Next Header = 4 (IPIP)}, NO SRH header added!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{L3VPNv4 over SRv6 BE Configuration Playbook (Lab 2.1 — PE2)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei NE8000 Commands} \\
      \textbf{1. IS-IS IPv6 MT} & \cmd{isis 1} $\to$ \cmd{is-level level-2} $\vert$ \cmd{cost-style wide}\newline
        \cmd{ipv6 enable topology ipv6} $\vert$ \cmd{segment-routing ipv6 locator SRv6} \\ \tabhline
      \textbf{2. SRv6 Locator} & \cmd{segment-routing ipv6}\newline
        \cmd{encapsulation source-address FC01::2}\newline
        \cmd{locator SRv6 ipv6-prefix FC00:2:: 96 static 16} \\ \tabhline
      \textbf{3. BGP VPNv4} & \cmd{bgp 65001} $\to$ \cmd{ipv4-family vpnv4} $\to$ \cmd{peer FC01::6 prefix-sid}\newline
        (\textbf{MUST enable} \cmd{prefix-sid} on RR P2 too!) \\ \tabhline
      \textbf{4. Bind VRF BE} & \cmd{ipv4-family vpn-instance vpna}\newline
        \cmd{segment-routing ipv6 best-effort}\newline
        \cmd{segment-routing ipv6 locator SRv6} \\ \tabhline
      \textbf{5. Verify} & \cmd{display segment-routing ipv6 local-sid end-dt4 forwarding}\newline
        \cmd{display bgp vpnv4 all routing-table 10.2.2.2} (check \cmd{Prefix-sid}) \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Lab 2.1 Quiz Answer: \normalfont For \textbf{L3VPNv4} over SRv6 BE, BGP allocates \textbf{\cmd{End.DT4}}; for \textbf{L3VPNv6} over SRv6 BE, BGP allocates \textbf{\cmd{End.DT6}}!}
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [SRv6Pol]: L3VPNv4 over SRv6 TE Policy (Lab 2.2)
% ==============================================================================
\pageheader[13 SRv6 TE Policy]{SRv6 III: L3VPNv4 over SRv6 TE Policy, Color Steering \& SRH Flow (Lab 2.2)}{Manual End/End.DT4 SIDs, BGP Color Extended Community, SRv6 Candidate Paths, Tunnel Policy Recursion \& SRH Packet Capture}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{SRv6 TE Policy Color Steering \& SRH \cmd{SL} Decrement (Lab 2.2)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSrvSixPolicy}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Step-by-Step SRv6 TE Policy Packet Processing (Lab 2.2 Trace)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Router Hop} & \hdrtext{Outer IPv6 DA, SRH \cmd{SL} Value \& Local Action} \\
      \textbf{1. PE2 (Headend)} & VPN route \cmd{10.4.4.4/32} carries \cmd{Color 0:100} + \cmd{End.DT4 FC00:4::44} $\to$ matches Policy \cmd{p1} (\cmd{endpoint FC01::4 color 100}). Encapsulates IPv6 (\cmd{DA=FC00:6::1}) + SRH (\cmd{SL=2}, List: \cmd{[4::44, 4::1, 6::1]}). \\ \tabhline
      \textbf{2. P2 (Midpoint)} & DA matches local \cmd{End} SID \cmd{FC00:6::1} $\to$ decrements \cmd{SL} ($2 \to 1$), copies \cmd{List[1]} (\cmd{FC00:4::1}) into DA, forwards to PE4! \\ \tabhline
      \textbf{3. PE4 (Endpoint)} & DA hits local \cmd{End} (\cmd{4::1}, PSP) $\to$ \cmd{SL} ($1 \to 0$), updates DA to \cmd{4::44}, strips SRH $\to$ hits local \cmd{End.DT4} (\cmd{4::44}) $\to$ strips IPv6 \& forwards IPv4 in \cmd{vpna}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{L3VPNv4 over SRv6 TE Policy CLI Playbook (Lab 2.2 — PE2)}
  {%
    \hwTabStyle{7.0}{8.9}{1.31}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei NE8000 Commands} \\
      \textbf{1. Color Policy} & \cmd{route-policy Color permit node 10} $\to$ \cmd{apply extcommunity color 0:100}\newline
        \cmd{[bgp-af-vpnv4] peer FC01::6 route-policy Color export} \\ \tabhline
      \textbf{2. Static SIDs} & \cmd{segment-routing ipv6} $\to$ \cmd{locator SRv6 ipv6-prefix FC00:2:: 96 static 16}\newline
        \cmd{opcode ::1 end} $\vert$ \cmd{opcode ::22 end-dt4 vpn-instance vpna} \\ \tabhline
      \textbf{3. Disable Auto} & \cmd{[isis-1] segment-routing ipv6 locator SRv6 auto-sid-disable}\newline
        \cmd{[bgp-vpna] segment-routing ipv6 traffic-engineer best-effort}\newline
        \cmd{[bgp-vpna] segment-routing ipv6 locator SRv6 auto-sid-disable} \\ \tabhline
      \textbf{4. SRv6 Policy} & \cmd{segment-routing ipv6} $\to$ \cmd{segment-list PE2\_PE4}\newline
        \cmd{index 5 sid ipv6 FC00:6::1} $\vert$ \cmd{index 10 sid ipv6 FC00:4::1}\newline
        \cmd{srv6-te policy p1 endpoint FC01::4 color 100}\newline
        \cmd{candidate-path preference 100} $\to$ \cmd{segment-list PE2\_PE4} \\ \tabhline
      \textbf{5. Tunnel Policy} & \cmd{tunnel-policy p1} $\to$ \cmd{tunnel select-seq ipv6 srv6-te-policy load-balance-number 1}\newline
        \cmd{[vpn-vpna] tnl-policy p1} \\ \tabhline
      \textbf{6. Verify} & \cmd{display tunnel-info all} (\cmd{srv6tepolicy}) $\vert$ \cmd{display segment-routing ipv6 local-sid end forwarding} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase1() -> None:
    p = ROOT / "sec_wan_arch.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    old = r"\sectitle[ceeViolet]{iMaster NCE-IP Platform & Huawei Router Portfolio}"
    new = r"\sectitle[ceeViolet]{iMaster NCE-IP Platform \& Huawei Router Portfolio}"
    if old in txt:
        p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
        print(" [OK] Patched unescaped '&' in sec_wan_arch.tex")
    else:
        print(" [SKIP] sec_wan_arch.tex already patched")


def main() -> None:
    patch_phase1()
    files = {
        "macros_sr_srv6.tex": MACROS_SR_SRV6,
        "sec_sr_mpls.tex": SEC_SR_MPLS,
        "sec_srv6.tex": SEC_SRV6,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 08-13)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
