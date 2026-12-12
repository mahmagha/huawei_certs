#!/usr/bin/env python3
"""
gen_arst_phase2.py — Phase 2 Production Sheets (Pages 07-13: IPv6 & Adv Ethernet)
Populates:
  - macros_v6_eth.tex : 7 cached hw_tikz diagrams (OSPFv3, IS-IS MT, BGP4+, VLAN/QinQ, L2 Sec)
  - sec_ipv6_rt.tex   : P07 [V6Stat], P08 [OSPFv3], P09 [ISISv6], P10 [BGP4+]
  - sec_eth_adv.tex   : P11 [VLAN+], P12 [L2Sec1], P13 [L2Sec2]

Usage:
    cd ~/Projects/huawei/binders/hcip-arst
    python3 gen_arst_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_V6_ETH = r"""% ==============================================================================
% macros_v6_eth.tex — Shared hw_tikz Diagrams for Pages 07-13 (IPv6 & Adv Eth)
% ==============================================================================

% ---- P07: OSPFv3 16-Bit LSA Type Encoding & Topology/Prefix Decoupling -------
\newcommand{\tikzOspfvThreeLsaType}{%
  \cachetikz{arst-ospfv3-lsa-type}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{OSPFv3 16-Bit LSA Type Anatomy \& Topology-Prefix Decoupling (RFC 5340)}

      % Top Strip: 16-bit LSA Type field
      \node[hw seg, hw red, minimum width=1.15cm] (u) at (0.85, 2.26) {U (1b)\hwSub{Unkwn}};
      \node[hw seg, hw blue, minimum width=1.25cm] (s2) at (2.05, 2.26) {S2 (1b)\hwSub{Scope}};
      \node[hw seg, hw blue, minimum width=1.25cm] (s1) at (3.30, 2.26) {S1 (1b)\hwSub{Scope}};
      \node[hw seg, hw violet, minimum width=3.95cm] (fc) at (5.90, 2.26) {LSA Function Code (13 Bits)\hwSub{1=Rtr, 2=Net, 3=IAP, 4=IAR, 5=ASE, 8=Link, 9=Intra}};

      % Scope legend box on right
      \node[hw box, hw aqua, minimum width=5.35cm, minimum height=0.84cm, align=left] (sc) at (10.85, 2.15)
        {\textbf{S2/S1 Flooding Scope:} \cmd{00}=Link (\cmd{0x0008})\\
         \cmd{01}=Area (\cmd{0x2001--2004, 2007, 2009})\\
         \cmd{10}=AS (\cmd{0x4005}) $\vert$ \textbf{U=0}: Link; \textbf{U=1}: Store/Flood};

      % Bottom: Topology vs Prefix Decoupling
      \node[hw box, hw blue, minimum width=4.15cm, minimum height=0.80cm] (topo) at (2.35, 1.05)
        {\textbf{Topology LSAs (NO IPv6 Prefixes!)}\hwSub{Router-LSA (\cmd{0x2001}) + Network-LSA (\cmd{0x2002})}\hwSub{Identified by 32b Router ID + Interface ID}};
      \node[hw box, hw green, minimum width=4.45cm, minimum height=0.80cm] (pref) at (7.55, 1.05)
        {\textbf{Prefix LSAs (Decoupled from SPT!)}\hwSub{Link-LSA (\cmd{0x0008}): LLA + Link Prefixes}\hwSub{Intra-Area-Prefix (\cmd{0x2009}): Area Prefixes}};
      \node[hw box, hw orange, minimum width=3.15cm, minimum height=0.80cm] (ben) at (11.95, 1.05)
        {\textbf{Key Benefit}\hwSub{Prefix changes trigger PRC}\hwSub{ONLY — zero full SPF!}};

      \draw[hw arr, ceeBlue] (topo.east) -- (pref.west);
      \draw[hw arr, ceeGreen!80!black] (pref.east) -- (ben.west);

      \hwNoteStrip[hw violet]{6.90, 0.28}{13.20cm}{\textbf{Exam Rule:} OSPFv3 runs per-link over \textbf{Link-Local (\cmd{FE80::/10})} using IPv6 Next Header \textbf{89}; subnets need NOT match!}
    \end{tikzpicture}%
  }%
}

% ---- P08: OSPFv3 Three Flooding Scopes (Link / Area / AS) --------------------
\newcommand{\tikzOspfvThreeScopes}{%
  \cachetikz{arst-ospfv3-scopes}{%
    \begin{tikzpicture}[hw pic]
      \hwZone{ceeBlue}{0.10, 0.62}{10.55, 3.05}{AS-Wide Flooding Scope (S2=1, S1=0): Type 5 AS-External LSA (0x4005)}
      \hwZone{ceeGreen}{0.32, 0.78}{6.65, 2.66}{Area Flooding Scope (S2=0, S1=1): Types 1, 2, 3, 4, 7, 9 (0x200x)}

      \node[hw dev, hw green, minimum width=1.45cm, minimum height=0.60cm] (r1) at (1.28, 1.72) {R1 (IR)\hwSub{Area 1}};
      \node[hw dev, hw violet, minimum width=1.45cm, minimum height=0.60cm] (r2) at (5.65, 1.72) {R2 (ABR)\hwSub{Area 1 / 0}};
      \node[hw dev, hw blue, minimum width=1.45cm, minimum height=0.60cm] (r3) at (9.45, 1.72) {R3 (ASBR)\hwSub{Area 0}};
      \node[hw dev, hw orange, minimum width=1.65cm, minimum height=0.60cm] (ext) at (12.65, 1.72) {External IPv6\hwSub{2001:DB8:99::/48}};

      % Link-local scope highlight
      \draw[fill=wireOrange!18, draw=wireOrange, rounded corners=2pt, line width=0.55pt] (2.22, 1.32) rectangle (4.70, 2.12);
      \draw[hw biarr, wireOrange, line width=0.85pt] (r1.east) -- (r2.west);
      \node[hw lbl, text=wireOrange, align=center] at (3.46, 1.94) {Link Scope (\cmd{0x0008})};
      \node[hw lbl, text=headerbg, align=center] at (3.46, 1.48) {Link-LSA (Never leaves link)};

      \draw[hw biarr, ceeBlue, line width=0.80pt] (r2.east) -- node[hw lbl, above=1.5pt, text=ceeBlue] {Area 0 (T3/T4/T5)} (r3.west);
      \draw[hw dasharr, wireOrange, line width=0.80pt] (ext.west) -- node[hw lbl, above=1.5pt, text=wireOrange] {Import} (r3.east);

      \hwNoteStrip[hw green]{6.90, 0.28}{13.20cm}{\textbf{Renamed LSAs:} T3 = \textbf{Inter-Area-Prefix} (\cmd{0x2003}) $\vert$ T4 = \textbf{Inter-Area-Router} (\cmd{0x2004}) $\vert$ T8 = \textbf{Link} $\vert$ T9 = \textbf{Intra-Area-Prefix}.}
    \end{tikzpicture}%
  }%
}

% ---- P09: IS-IS Single-Topology Blackhole vs Multi-Topology (Lab 3) ----------
\newcommand{\tikzIsisMultiTopo}{%
  \cachetikz{arst-isis-mt}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Single-Topology Trap
      \hwPane{0.00, 0.00}{6.70, 3.05}{withdrawnred}{Single-Topology (ST) Trap — IPv6 Blackhole!}

      \node[hw dev, hw blue, minimum width=1.18cm, minimum height=0.56cm] (s2) at (1.02, 1.18) {R2\hwSub{v4 + v6}};
      \node[hw dev, hw blue, minimum width=1.18cm, minimum height=0.56cm] (s3) at (3.35, 2.26) {R3\hwSub{v4 + v6}};
      \node[hw dev, hw blue, minimum width=1.18cm, minimum height=0.56cm] (s4) at (5.68, 1.18) {R4\hwSub{v4 + v6}};

      \draw[hw link, ceeBlue] (s2.north) -- node[hw lbl, above=1pt, sloped, text=ceeBlue] {v4+v6 (Cost 10)} (s3.west);
      \draw[hw link, ceeBlue] (s3.east) -- node[hw lbl, above=1pt, sloped, text=ceeBlue] {v4+v6 (Cost 10)} (s4.north);
      \draw[hw dasharr, withdrawnred, line width=0.90pt] (s2.east) -- node[hw lbl, above=1pt, text=withdrawnred] {IPv4-Only Link (Cost 10)} node[hw lbl, below=1pt, text=withdrawnred] {IPv6 DROPPED ($\times$)} (s4.west);

      \hwNoteStrip[hw red]{3.35, 0.34}{6.20cm}{\textbf{ST Bug:} Shared SPT picks direct R2--R4 (Cost 10 $<$ 20) $\to$ IPv6 packets drop!}

      % Right Pane: Multi-Topology (MT) Fix
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Multi-Topology (MT: \cmd{topology ipv6}) — Independent SPTs}

      \node[hw dev, hw green, minimum width=1.18cm, minimum height=0.56cm] (m2) at (8.05, 1.18) {R2\hwSub{MT v4/v6}};
      \node[hw dev, hw green, minimum width=1.18cm, minimum height=0.56cm] (m3) at (10.40, 2.26) {R3\hwSub{MT v4/v6}};
      \node[hw dev, hw green, minimum width=1.18cm, minimum height=0.56cm] (m4) at (12.75, 1.18) {R4\hwSub{MT v4/v6}};

      \draw[hw arr, ceeViolet, line width=0.95pt] (m2.north) -- node[hw lbl, above=1pt, sloped, text=ceeViolet] {IPv6 SPT (MTID 2)} (m3.west);
      \draw[hw arr, ceeViolet, line width=0.95pt] (m3.east) -- node[hw lbl, above=1pt, sloped, text=ceeViolet] {IPv6 SPT (MTID 2)} (m4.north);
      \draw[hw arr, ceeBlue, line width=0.85pt] (m2.east) -- node[hw lbl, above=1pt, text=ceeBlue] {IPv4 SPT (MTID 0)} (m4.west);

      \hwNoteStrip[hw green]{10.40, 0.34}{6.28cm}{\textbf{MT Fix:} Separate SPF per AF (TLV 229/222/237); requires \cmd{cost-style wide}!}
    \end{tikzpicture}%
  }%
}

% ---- P10: BGP4+ MP_REACH_NLRI & Dual-Stack Lab 3 Topology --------------------
\newcommand{\tikzBgpFourPlusDual}{%
  \cachetikz{arst-bgp4plus-dual}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{BGP4+ \cmd{MP\_REACH\_NLRI} (Attr 14) \& Dual-Stack AS 65100 Architecture (Lab 3)}

      % Top Strip: MP_REACH_NLRI TLV Anatomy
      \node[hw lbl, text=headerbg, anchor=west] at (0.15, 2.30) {\cmd{MP\_REACH\_NLRI}:};
      \node[hw seg, hw blue, minimum width=1.55cm] (afi) at (3.20, 2.30) {AFI = 2\hwSub{IPv6 (2B)}};
      \node[hw seg, hw aqua, minimum width=1.65cm] (safi) at (4.85, 2.30) {SAFI = 1\hwSub{Unicast (1B)}};
      \node[hw seg, hw orange, minimum width=1.55cm] (nhl) at (6.50, 2.30) {NH Len\hwSub{16B or 32B}};
      \node[hw seg, hw green, minimum width=2.75cm] (nh) at (8.70, 2.30) {Next-Hop Address\hwSub{GUA (+ LLA if shared link)}};
      \node[hw seg, hw violet, minimum width=3.20cm] (nlri) at (11.72, 2.30) {IPv6 NLRI Prefixes\hwSub{Len (1B) + Prefix (var)}};

      % Bottom: Dual-Stack Lab 3 Topology
      \node[hw dev, hw orange, minimum width=1.42cm, minimum height=0.58cm] (s1) at (0.95, 1.18) {S1 (AS 65001)\hwSub{2001:DB8::1}};
      \node[hw dev, hw blue, minimum width=1.36cm, minimum height=0.58cm] (r1) at (3.35, 1.18) {R1 (Edge)\hwSub{OSPF/v3 + NH-L}};
      \node[hw dev, hw green, minimum width=1.50cm, minimum height=0.58cm] (r2) at (5.75, 1.18) {R2 (ASBR)\hwSub{Redist v4+v6}};
      \node[hw dev, hw violet, minimum width=1.62cm, minimum height=0.58cm] (r3) at (8.20, 1.18) {R3 (Dual RR)\hwSub{10.10.10.3 / 3::3}};
      \node[hw dev, hw green, minimum width=1.50cm, minimum height=0.58cm] (r4) at (10.65, 1.18) {R4 (ASBR)\hwSub{Redist v4+v6}};
      \node[hw dev, hw orange, minimum width=1.45cm, minimum height=0.58cm] (r5) at (12.88, 1.18) {R5 $\leftrightarrow$ S2\hwSub{AS 65002}};

      \draw[hw biarr, wireOrange] (s1.east) -- node[hw lbl, above=1pt, text=wireOrange] {EBGP} (r1.west);
      \draw[hw link, ceeBlue] (r1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {OSPFv3} (r2.west);
      \draw[hw link, ceeGreen!80!black] (r2.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {IS-IS MT} (r3.west);
      \draw[hw link, ceeGreen!80!black] (r3.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {IS-IS MT} (r4.west);
      \draw[hw link, ceeBlue] (r4.east) -- node[hw lbl, above=1pt, text=ceeBlue] {OSPFv3} (r5.west);

      \hwNoteStrip[hw violet]{6.90, 0.30}{13.20cm}{\textbf{BGP4+ Rule:} Always enable \cmd{ipv6-family unicast} $\to$ \cmd{peer <v6> enable}; set \cmd{router-id} manually on IPv6-only routers!}
    \end{tikzpicture}%
  }%
}

% ---- P11: Super-VLAN, MUX VLAN & QinQ Double-Tag Frame -----------------------
\newcommand{\tikzAdvVlanQinq}{%
  \cachetikz{arst-adv-vlan-qinq}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: VLAN Aggregation (Super/Sub-VLAN + Proxy ARP)
      \hwPane{0.00, 0.00}{6.65, 3.05}{wireOrange}{VLAN Aggregation (Super-VLAN) \& MUX VLAN Matrix}

      \node[hw box, hw orange, minimum width=2.85cm, minimum height=0.52cm] (sup) at (1.68, 2.28) {\textbf{Super-VLAN 100}\hwSub{Vlanif100: 10.1.1.254/24 (No Phys IF)}};
      \node[hw box, hw blue, minimum width=1.30cm, minimum height=0.52cm] (sub1) at (0.90, 1.32) {\textbf{Sub-V10}\hwSub{10.1.1.1}};
      \node[hw box, hw blue, minimum width=1.30cm, minimum height=0.52cm] (sub2) at (2.46, 1.32) {\textbf{Sub-V20}\hwSub{10.1.1.2}};
      \draw[hw link, wireOrange] (sup.south) -- (sub1.north);
      \draw[hw link, wireOrange] (sup.south) -- (sub2.north);
      \draw[hw dasharr, ceeGreen!80!black] (sub1.east) -- node[hw lbl, below=2pt, text=ceeGreen!80!black] {Proxy ARP} (sub2.west);

      % MUX VLAN Mini-Hierarchy
      \node[hw box, hw violet, minimum width=2.65cm, minimum height=0.52cm] (muxp) at (5.10, 2.28) {\textbf{Principal VLAN}\hwSub{Talks to ALL}};
      \node[hw box, hw green, minimum width=1.22cm, minimum height=0.52cm] (muxg) at (4.38, 1.32) {\textbf{Group}\hwSub{Intra OK}};
      \node[hw box, hw red, minimum width=1.22cm, minimum height=0.52cm] (muxs) at (5.82, 1.32) {\textbf{Separate}\hwSub{Isolated}};
      \draw[hw biarr, ceeViolet] (muxp.south) -- (muxg.north);
      \draw[hw biarr, ceeViolet] (muxp.south) -- (muxs.north);
      \draw[withdrawnred, dashed, line width=0.7pt] (muxg.east) -- node[hw lbl, below=2pt, text=withdrawnred] {$\times$} (muxs.west);

      \hwNoteStrip[hw orange]{3.32, 0.36}{6.15cm}{\textbf{Rules:} Super-VLAN saves IPs (Sub-VLANs share 1 GW); MUX Separate = 1 per Principal.}

      % Right Pane: QinQ (802.1ad) Double-Tagged Ethernet Frame
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeBlue}{QinQ (802.1Q-in-802.1Q) Double-Tagged Frame (+4 Bytes)}

      \node[hw seg, hw muted, minimum width=1.08cm] (q1) at (7.68, 1.98) {DMAC\hwSub{6B}};
      \node[hw seg, hw muted, minimum width=1.08cm] (q2) at (8.76, 1.98) {SMAC\hwSub{6B}};
      \node[hw seg, hw blue, minimum width=1.48cm] (q3) at (10.04, 1.98) {S-Tag (ISP)\hwSub{TPID+4B}};
      \node[hw seg, hw green, minimum width=1.48cm] (q4) at (11.52, 1.98) {C-Tag (Cust)\hwSub{0x8100 4B}};
      \node[hw seg, hw muted, minimum width=1.35cm] (q5) at (12.94, 1.98) {Payload\hwSub{+ FCS}};

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=0.56cm] (qb) at (8.62, 1.10) {\textbf{Basic QinQ (Port)}\hwSub{1 Outer S-Tag per Port}};
      \node[hw box, hw violet, minimum width=3.15cm, minimum height=0.56cm] (qs) at (11.98, 1.10) {\textbf{Selective QinQ (MQC/VLAN)}\hwSub{Diff S-Tags by C-VLAN/802.1p}};

      \hwNoteStrip[hw blue]{10.38, 0.36}{6.35cm}{\textbf{Scale:} $4094 \times 4094 \approx \mathbf{16.7\text{M}}$ VLANs $\vert$ Outer TPID: \cmd{0x8100} (def) or \cmd{0x88A8} / \cmd{0x9100}.}
    \end{tikzpicture}%
  }%
}

% ---- P12: Port Isolation, Port Security Actions & MAC Flapping ---------------
\newcommand{\tikzLtwoSecMatrix}{%
  \cachetikz{arst-l2-sec-matrix}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Port Security Violation Actions
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeBlue}{Port Security Violation Actions (When MAC Count $>$ Max)}

      \node[hw box, hw orange, minimum width=1.90cm, minimum height=1.22cm] (p1) at (1.16, 1.72) {\textbf{Protect}\hwSub{Drop excess}\hwSub{NO Trap/Log}\hwSub{Port stays Up}};
      \node[hw box, hw blue, minimum width=1.95cm, minimum height=1.22cm] (p2) at (3.32, 1.72) {\textbf{Restrict (Def)}\hwSub{Drop excess}\hwSub{Send SNMP Trap}\hwSub{Port stays Up}};
      \node[hw box, hw red, minimum width=1.90cm, minimum height=1.22cm] (p3) at (5.48, 1.72) {\textbf{Shutdown}\hwSub{Err-Down Port!}\hwSub{Send SNMP Trap}\hwSub{Manual/Auto Rec}};

      \hwNoteStrip[hw blue]{3.32, 0.38}{6.15cm}{\textbf{Sticky MAC:} Dynamic MACs converted to sticky (\cmd{save}d across reboot; no aging!).}

      % Right Pane: MAC Flapping Detection & Loop Mitigation
      \hwPane{6.95, 0.00}{13.80, 3.05}{withdrawnred}{MAC Address Flapping Detection (L2 Loop / Spoof Guard)}

      \node[hw dev, hw blue, minimum width=1.65cm, minimum height=0.60cm] (sw) at (8.05, 1.78) {SW1 (Detect)\hwSub{MAC Moves P1$\leftrightarrow$P2}};
      \node[hw dec, minimum width=2.05cm, minimum height=0.60cm] (thr) at (10.35, 1.78) {Flap Priority\hwSub{Equal vs Higher}};
      \node[hw box, hw red, minimum width=2.10cm, minimum height=0.92cm] (act) at (12.58, 1.78) {\textbf{Block Action}\hwSub{\cmd{error-down} (Port)}\hwSub{or \cmd{quit-vlan} (VLAN)}};

      \draw[hw arr] (sw.east) -- (thr.west);
      \draw[hw arr, withdrawnred] (thr.east) -- (act.west);

      \hwNoteStrip[hw red]{10.38, 0.38}{6.35cm}{\textbf{Priority Rule:} Higher learn-priority (def 0) overrides lower without alarm; equal triggers block!}
    \end{tikzpicture}%
  }%
}

% ---- P13: DHCP Snooping + DAI + IPSG Unified Access Defense Pipeline ---------
\newcommand{\tikzDhcpDaiIpsg}{%
  \cachetikz{arst-dhcp-dai-ipsg}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Unified L2 Access Defense: DHCP Snooping $\to$ Binding Table $\to$ DAI \& IPSG}

      \node[hw dev, hw orange, minimum width=1.62cm, minimum height=0.62cm] (cli) at (1.05, 1.85) {Client / Rogue\hwSub{Untrusted Port}};
      \node[hw dev, hw blue, minimum width=2.15cm, minimum height=0.68cm] (sw) at (4.15, 1.85) {Access Switch\hwSub{DHCP Snooping Enabled}};
      \node[hw dev, hw green, minimum width=1.78cm, minimum height=0.62cm] (srv) at (7.35, 1.85) {Valid DHCP Srv\hwSub{Trusted Uplink}};

      % Binding Table Core
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=0.82cm] (bind) at (11.45, 2.08)
        {\textbf{DHCP Snooping Binding Table}\hwSub{IP $\vert$ MAC $\vert$ VLAN $\vert$ Port $\vert$ Lease}\hwSub{(+ Static \cmd{user-bind static} entries)}};

      % Consumers: DAI & IPSG
      \node[hw box, hw red, minimum width=2.75cm, minimum height=0.62cm] (dai) at (9.80, 0.92)
        {\textbf{DAI (ARP Inspect)}\hwSub{Drops spoofed ARP pkts}};
      \node[hw box, hw aqua, minimum width=2.75cm, minimum height=0.62cm] (ipsg) at (12.22, 0.92)
        {\textbf{IPSG (Source Guard)}\hwSub{Drops spoofed IP/MAC data}};

      \draw[hw biarr, wireOrange] (cli.east) -- node[hw lbl, above=1pt, text=wireOrange] {Discover/Req} node[hw lbl, below=1pt, text=withdrawnred] {Drop Offer!} (sw.west);
      \draw[hw biarr, ceeGreen!80!black] (sw.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Trusted} (srv.west);
      \draw[hw dasharr, ceeViolet, line width=0.80pt] (sw.south) -- (4.15, 0.92) -- node[hw lbl, above=1pt, text=ceeViolet] {Snoops ACK $\to$ Builds Table} (dai.west);
      \draw[hw arr, ceeViolet] (bind.south) -- (dai.north);
      \draw[hw arr, ceeViolet] (bind.south) -- (ipsg.north);

      \hwNoteStrip[hw green]{3.85, 0.34}{7.15cm}{\textbf{Golden Rule:} Untrusted ports DROP DHCP Offer/ACK/NAK; DAI validates ARP; IPSG validates IPv4/v6 data!}
    \end{tikzpicture}%
  }%
}
"""

SEC_IPV6_RT = r"""% ==============================================================================
% sec_ipv6_rt.tex — Pages 7-10 [V6Stat, OSPFv3, ISISv6, BGP4+]: IPv6 Routing
% ==============================================================================

% ==============================================================================
% PAGE 7 [V6Stat]: IPv6 Static Routing + BFD & OSPFv3 Core Architecture
% ==============================================================================
\pageheader[07 IPv6 Static \& v3]{IPv6 Routing I: IPv6 Static Routing \& OSPFv3 Core Architecture}{IPv6 Static + BFD/LLA Traps, OSPFv3 vs OSPFv2 Architectural Upgrades, 16-Bit LSA Type Encoding \& Prefix Decoupling}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{OSPFv3 16-Bit LSA Type Anatomy \& Topology-Prefix Decoupling}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzOspfvThreeLsaType}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IPv6 Static Routing Rules, Link-Local Trap \& BFD Linkage}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Static IPv6 Aspect} & \hdrtext{Exact Rule \& Huawei VRP CLI} \\
      \textbf{Global Enable} & \textbf{Mandatory first:} \cmd{[sys] ipv6} + \cmd{[IF] ipv6 enable} before any IPv6 routing! \\ \tabhline
      \textbf{Base Syntax} & \cmd{ipv6 route-static <dst> <plen> \{<out-if> [<nh>] | <nh>\} [preference <P>] [tag <T>]}. Default Pref = \textbf{60} (Default route: \cmd{:: 0}). \\ \tabhline
      \textbf{Link-Local Trap} & \trap{If Next-Hop is Link-Local (\cmd{FE80::...}), you MUST specify the outbound interface!} (LLA is ambiguous across links). \\ \tabhline
      \textbf{Broadcast vs P2P} & On Ethernet (broadcast), specifying \cmd{out-if} alone fails—must specify \cmd{next-hop} (or both). On P2P, \cmd{out-if} alone works. \\ \tabhline
      \textbf{Static + BFD} & \cmd{ipv6 route-static 2001:DB8:2:: 64 2001:DB8:12::2 track bfd-session V6S1} (sub-second failover on indirect next-hop loss). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{OSPFv3 (RFC 5340) vs OSPFv2 — Exam Comparison Matrix}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{2.75cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{OSPFv2 (IPv4)} & \hdrtext{OSPFv3 (IPv6)} \\
      \textbf{Link Model} & Per-Subnet (masks must match on broadcast) & \textbf{Per-Link} (runs on LLA; global prefixes need NOT match!) \\ \tabhline
      \textbf{Packet Src / Mcast} & Interface IPv4 / \cmd{224.0.0.5/.6} & \textbf{Link-Local (\cmd{FE80::})} / \cmd{FF02::5} \& \cmd{FF02::6} \\ \tabhline
      \textbf{Header Size} & 24 Bytes (includes AuType + Auth) & \textbf{16 Bytes} (Auth removed; adds \textbf{Instance ID}!) \\ \tabhline
      \textbf{Authentication} & Built-in Simple / MD5 / HMAC & Delegated to \textbf{IPv6 IPsec (AH/ESP)} ext header! \\ \tabhline
      \textbf{Router ID} & 32-bit IPv4 (auto-elected) & Still \textbf{32-bit} — \textbf{MUST configure manually} on IPv6-only routers! \\ \tabhline
      \textbf{Multi-Instance} & 1 process per IF & Multiple instances on \textbf{1 link} via \textbf{Instance ID} (0--255, def 0) \\ \tabhline
      \textbf{Neighbor ID} & IP address (Bcast) or RID (P2P) & \textbf{ALWAYS 32-bit Router ID} on ALL network types! \\ \tabhline
      \textbf{T1/T2 LSAs} & Carry IPv4 subnet + topology & Carry \textbf{Topology ONLY} (zero IPv6 prefixes!) \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Instance ID Rule: \normalfont Two OSPFv3 peers on the same link form an adjacency ONLY if their \textbf{Instance ID} matches (default 0; e.g., \cmd{ospfv3 1 area 0 instance 1} in Lab 3).}
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 8 [OSPFv3]: OSPFv3 Flooding Scopes, LSA 1-9 Matrix & VRP CLI
% ==============================================================================
\pageheader[08 OSPFv3 Deep Dive]{IPv6 Routing II: OSPFv3 Flooding Scopes, Complete LSA Matrix \& VRP CLI}{Link/Area/AS Flooding Scopes, Router/Network/Link/Intra-Area-Prefix LSAs, IPsec Auth \& Huawei VRP OSPFv3 Commands}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{OSPFv3 Three Flooding Scopes (Link-Local, Area-Wide \& AS-Wide)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzOspfvThreeScopes}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Complete OSPFv3 LSA Taxonomy (Types 1--5, 7, 8 \& 9)}
  {%
    \hwTabStyle{7.0}{8.9}{1.30}{2.5pt}
    \begin{tabularx}{\linewidth}{K{1.10cm} M{2.45cm} K{1.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Hex Code} & \hdrtext{OSPFv3 LSA Name} & \hdrtext{Scope} & \hdrtext{Originator \& Exact Payload} \\
      \cmd{0x2001} & \textbf{Router-LSA (T1)} & Area & Every router: interface state/metric/neighbor RID + \textbf{Interface ID} (NO IPv6 prefixes!). \\ \tabhline
      \cmd{0x2002} & \textbf{Network-LSA (T2)} & Area & DR on Broadcast/NBMA: lists attached Router IDs only (NO mask/prefix!). \\ \tabhline
      \cmd{0x2003} & \textbf{Inter-Area-Prefix (T3)} & Area & ABR: advertises IPv6 prefixes from other areas (replaces v2 Summary-LSA). \\ \tabhline
      \cmd{0x2004} & \textbf{Inter-Area-Router (T4)} & Area & ABR: advertises path to ASBR's Router ID (replaces v2 ASBR-Summary). \\ \tabhline
      \cmd{0x4005} & \textbf{AS-External (T5)} & \textbf{AS} & ASBR: imported external IPv6 prefixes (E1/E2, optional 128b Forwarding Addr). \\ \tabhline
      \cmd{0x2007} & \textbf{NSSA-LSA (T7)} & Area & NSSA ASBR: external IPv6 routes inside NSSA (translated to \cmd{0x4005} by ABR). \\ \tabhline
      \cmd{0x0008} & \textbf{Link-LSA (T8)} & \textbf{Link} & Every router per link: advertises own \textbf{Link-Local addr}, all link IPv6 prefixes, and Options to DR. \\ \tabhline
      \cmd{0x2009} & \textbf{Intra-Area-Prefix (T9)} & Area & Router (for Stub/P2P/Loopback) or DR (for Transit, built from T8 Link-LSAs): carries intra-area IPv6 prefixes! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{OSPFv3 Special Mechanics (DR, Options, Unknown LSAs)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{OSPFv3 Detail} & \hdrtext{Exact Protocol Behavior} \\
      \textbf{Hello / Options} & Options expanded to \textbf{24 bits} (adds \textbf{V6-bit}: if 0, router excluded from IPv6 unicast SPF; \textbf{R-bit}: if 0, router acts as host—no transit forwarding!). \\ \tabhline
      \textbf{U-Bit Handling} & If a router receives an unknown LSA type: \textbf{U=0} $\to$ treat as Link-local scope only; \textbf{U=1} $\to$ store and flood per S2/S1 bits! \\ \tabhline
      \textbf{DR Role Change} & DR collects all peers' \textbf{Link-LSAs (T8)} on the segment and generates ONE \textbf{Intra-Area-Prefix-LSA (T9)} referencing the Network-LSA. \\ \tabhline
      \textbf{Next-Hop Source} & Data-plane IPv6 next-hop for intra-area routes is taken from the neighbor's \textbf{Link-LSA (T8)} Link-Local address! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Huawei VRP OSPFv3 Configuration \& Verification CLI}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Task} & \hdrtext{VRP Commands (Interface-Only Activation!)} \\
      \textbf{1. Process \& RID} & \cmd{[sys] ipv6} $\to$ \cmd{ospfv3 1} $\to$ \cmd{router-id 10.10.10.1}\\
      & (\trap{NO \cmd{network} command in OSPFv3!}) \\ \tabhline
      \textbf{2. Bind Interface} & \cmd{[GE0/0/2] ipv6 enable} $\to$ \cmd{ipv6 address 2001:DB8:12::1/64}\\
      & \cmd{ospfv3 1 area 0 [instance 1]} \\ \tabhline
      \textbf{3. Summarization / Import} & \cmd{[ospfv3-1-area-0] abr-summary 2001:DB8:: 48}\\
      & \cmd{[ospfv3-1] import-route isis 1} $\vert$ \cmd{default-route-advertise always} \\ \tabhline
      \textbf{4. Verify} & \cmd{display ospfv3 peer} $\vert$ \cmd{display ospfv3 lsdb [link | intra-prefix]} $\vert$ \cmd{display ospfv3 routing} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 9 [ISISv6]: IS-IS for IPv6 & Multi-Topology (MT)
% ==============================================================================
\pageheader[09 IS-IS IPv6 \& MT]{IPv6 Routing III: IS-IS for IPv6 \& Multi-Topology (MT) Architecture}{NLPID 0x8E, IPv6 TLVs (232/236), Multi-Topology TLVs (229/222/237), Single vs Multi-Topology Traps \& VRP Dual-Stack CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Single-Topology (ST) IPv6 Blackhole vs Multi-Topology (MT) Fix}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzIsisMultiTopo}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IS-IS IPv6 Extensions: NLPID \& New TLVs (RFC 5308 / RFC 5120)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{K{1.15cm} M{2.70cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{ID / TLV} & \hdrtext{Extension Name} & \hdrtext{Exact Purpose in IPv6 / MT IS-IS} \\
      \cmd{0x8E} & \textbf{NLPID for IPv6} & Carried in TLV 129 (Protocols Supported) inside IIH \& LSPs (IPv4 = \cmd{0xCC}). \\ \tabhline
      \textbf{TLV 232} & \textbf{IPv6 Interface Address} & Carries LLA in IIH packets (for next-hop) and GUA in LSPs (IPv6 equiv of TLV 132). \\ \tabhline
      \textbf{TLV 236} & \textbf{IPv6 Reachability} & Carries IPv6 prefix, 32-bit metric, U/X/S bits (Up/Down, External, Sub-TLV). Used in \textbf{Single-Topology}. \\ \tabhline
      \textbf{TLV 229} & \textbf{Multi-Topology (MT)} & Advertises supported MTIDs in IIH \& LSPs: \textbf{MTID 0} = IPv4 Unicast, \textbf{MTID 2} = IPv6 Unicast! \\ \tabhline
      \textbf{TLV 222} & \textbf{MT Intermediate Systems} & Carries MTID + neighbor System ID + wide metric (builds separate per-AF SPT!). \\ \tabhline
      \textbf{TLV 237} & \textbf{MT IPv6 Reachability} & Identical to TLV 236 + 12-bit \textbf{MTID} prefix (replaces TLV 236 in MT mode!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Single-Topology (ST) vs Multi-Topology (MT) Matrix}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Criterion} & \hdrtext{Single-Topology (ST)} & \hdrtext{Multi-Topology (MT)} \\
      \textbf{SPT Calculation} & \textbf{1 shared SPT} for both IPv4 \& IPv6 & \textbf{Independent SPTs} (MTID 0 vs MTID 2) \\ \tabhline
      \textbf{Topology Req.} & Physical IPv4 \& IPv6 topologies MUST be identical! & Supports \textbf{incongruent} topologies (IPv4-only links OK!) \\ \tabhline
      \textbf{Cost Style} & Narrow or Wide & \textbf{MUST use \cmd{cost-style wide}} (or \cmd{wide-compatible})! \\ \tabhline
      \textbf{VRP Command} & \cmd{ipv6 enable topology standard} (Default) & \cmd{ipv6 enable topology ipv6} (or \cmd{compatible}) \\ \tabhline
      \textbf{IF Metrics} & Shared cost across AFs & Independent \cmd{isis ipv6 cost <C>} supported \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Huawei VRP Dual-Stack IS-IS MT Playbook (Lab 3)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact VRP Configuration (Core R2/R3/R4)} \\
      \textbf{1. Process \& MT} & \cmd{isis 1} $\to$ \cmd{is-level level-2} $\to$ \cmd{cost-style wide}\\
      & \cmd{network-entity 49.0001.0100.1001.0002.00} $\vert$ \cmd{is-name R2}\\
      & \cmd{ipv6 enable topology ipv6} \\ \tabhline
      \textbf{2. Interfaces} & Dual-stack IF: \cmd{isis enable 1} + \cmd{isis ipv6 enable 1}\\
      & IPv4-only IF (R2--R4): \cmd{isis enable 1} ONLY (no v6 blackhole!) \\ \tabhline
      \textbf{3. Dual Import} & \cmd{[isis-1] import-route ospf 1} $\vert$ \cmd{ipv6 import-route ospfv3 1} \\ \tabhline
      \textbf{4. Verify} & \cmd{display isis interface} (shows \cmd{IPV4.State} \& \cmd{IPV6.State}) $\vert$ \cmd{display isis route} (shows LLA next-hops for IPv6!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [BGP4+]: BGP4+ (MP-BGP for IPv6) & Dual-Stack Lab 3 Playbook
% ==============================================================================
\pageheader[10 BGP4+ Dual-Stack]{IPv6 Routing IV: BGP4+ (MP-BGP for IPv6) \& Dual-Stack Backbone (Lab 3)}{MP\_REACH\_NLRI \& MP\_UNREACH\_NLRI Attributes, GUA + LLA Next-Hop Rules, Dual-Stack RR \& Redistribution Design}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{BGP4+ \cmd{MP\_REACH\_NLRI} Anatomy \& Dual-Stack Lab 3 Topology}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzBgpFourPlusDual}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{MP-BGP (RFC 4760) Extensions for BGP4+ (IPv6 Unicast)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{MP-BGP Element} & \hdrtext{Exact Encoding \& Operational Behavior} \\
      \textbf{\cmd{MP\_REACH\_NLRI}} & Optional Non-Transitive (\textbf{Attr Type 14}): carries \textbf{AFI=2 (IPv6)}, \textbf{SAFI=1 (Unicast)}, Next-Hop length \& address(es), and reachable IPv6 NLRI prefixes. \\ \tabhline
      \textbf{\cmd{MP\_UNREACH\_NLRI}} & Optional Non-Transitive (\textbf{Attr Type 15}): carries AFI=2, SAFI=1, and withdrawn IPv6 prefixes (no Next-Hop field!). \\ \tabhline
      \textbf{16B vs 32B Next-Hop} & \textbf{16 Bytes}: Global Unicast (GUA) only (typical IBGP/multi-hop). \textbf{32 Bytes}: \textbf{GUA + Link-Local (LLA)} when EBGP peers share a directly connected link (avoids recursive LLA lookup!). \\ \tabhline
      \textbf{Transport Independence} & IPv6 prefixes can be carried over an \textbf{IPv6 TCP 179} session (standard) OR even an \textbf{IPv4 TCP 179} session (with IPv6 next-hop override via route-policy). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{BGP4+ Configuration Traps \& Lab 3 Dual-Stack Rules}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{BGP4+ Trap} & \hdrtext{Huawei VRP Requirement \& Fix} \\
      \textbf{Explicit AF Enable} & Unlike IPv4 unicast (auto-enabled by default on classic VRP), IPv6 peers are \textbf{NOT active} until \cmd{peer <v6> enable} is configured under \cmd{ipv6-family unicast}! \\ \tabhline
      \textbf{Router ID Required} & BGP4+ still uses a \textbf{32-bit Router ID}. If no IPv4 address exists on the router, you \textbf{MUST} configure \cmd{router-id x.x.x.x} manually or BGP won't start! \\ \tabhline
      \textbf{IBGP Next-Hop} & Just like IPv4 BGP, EBGP-learned IPv6 routes keep the external Next-Hop inside IBGP $\to$ configure \cmd{peer <RR> next-hop-local} under \cmd{ipv6-family unicast}! \\ \tabhline
      \textbf{Dual-Stack Peer Group} & One \cmd{group IBGP internal} can hold BOTH IPv4 (\cmd{10.10.10.x}) and IPv6 (\cmd{x::x}) LoopBack0 peers—enable & set \cmd{reflect-client} inside \textbf{each} address family! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Huawei VRP BGP4+ Dual-Stack RR Playbook (Lab 3)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Node} & \hdrtext{Core VRP Commands (\cmd{[bgp-65100]})} \\
      \textbf{R1 (Edge)} & \cmd{peer 3::3 as-number 65100} $\vert$ \cmd{peer 3::3 connect-interface LoopBack0}\\
      & \cmd{peer 2001:DB8:11::1 as-number 65001}\\
      & \cmd{ipv6-family unicast} $\to$ \cmd{peer 3::3 enable} $\vert$ \cmd{peer 3::3 next-hop-local}\\
      & \cmd{peer 2001:DB8:11::1 enable} \\ \tabhline
      \textbf{R3 (RR)} & \cmd{ipv6-family unicast} $\to$ \cmd{peer IBGP enable} $\vert$ \cmd{peer IBGP reflect-client} \\ \tabhline
      \textbf{Verify} & \cmd{display bgp ipv6 peer} $\vert$ \cmd{display bgp ipv6 routing-table} $\vert$ \cmd{ping ipv6 -a 2001:DB8::1 2001:DB8::2} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_ETH_ADV = r"""% ==============================================================================
% sec_eth_adv.tex — Pages 11-13 [VLAN+, L2Sec1, L2Sec2]: Adv VLAN & L2 Security
% ==============================================================================

% ==============================================================================
% PAGE 11 [VLAN+]: Super-VLAN, MUX VLAN & QinQ (Basic & Selective)
% ==============================================================================
\pageheader[11 Adv VLAN \& QinQ]{Advanced Ethernet I: VLAN Aggregation (Super-VLAN), MUX VLAN \& QinQ}{Sub-VLAN Proxy ARP, Principal/Group/Separate Access Matrix, Basic vs Selective QinQ (802.1ad) \& Huawei VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Super-VLAN, MUX VLAN Hierarchy \& QinQ Double-Tag Frame}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzAdvVlanQinq}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{VLAN Aggregation (Super-VLAN / Sub-VLAN) Mechanics}
  {%
    \hwTabStyle{7.2}{9.2}{1.34}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Component} & \hdrtext{Rules, Proxy ARP \& Huawei VRP CLI} \\
      \textbf{Purpose} & Saves IPv4 addresses (no wasted subnet ID / broadcast / gateway per VLAN) while keeping L2 broadcast domains isolated per Sub-VLAN! \\ \tabhline
      \textbf{Super-VLAN} & Has a \cmd{Vlanif} L3 gateway IP, but \textbf{CANNOT contain physical interfaces}. Status = Up as long as $\ge 1$ Sub-VLAN has an Up port. \\ \tabhline
      \textbf{Sub-VLAN} & Contains physical ports only (\textbf{CANNOT create \cmd{Vlanif}}). Isolated at L2 from other Sub-VLANs; all share the Super-VLAN subnet \& gateway. \\ \tabhline
      \textbf{Inter-Sub Comms} & Because hosts share the same subnet, they send ARP directly $\to$ \textbf{MUST enable} \cmd{[Vlanif100] arp-proxy inter-sub-vlan-proxy enable}! \\ \tabhline
      \textbf{VRP CLI} & \cmd{vlan 100} $\to$ \cmd{aggregate-vlan} $\to$ \cmd{access-vlan 10 20} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{MUX VLAN (Multiplex VLAN) Access Control Matrix}
  {%
    \hwTabStyle{7.2}{9.2}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} K{1.35cm} K{1.45cm} K{1.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{From $\downarrow$ / To $\to$} & \hdrtext{Principal} & \hdrtext{Same Grp} & \hdrtext{Diff Grp} & \hdrtext{Separate} \\
      \textbf{Principal} & Yes & \textbf{Yes} & \textbf{Yes} & \textbf{Yes} \\ \tabhline
      \textbf{Sub Group} & \textbf{Yes} & \textbf{Yes} & No & No \\ \tabhline
      \textbf{Sub Separate} & \textbf{Yes} & No & No & \textbf{No (Even intra!)} \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{MUX VLAN Constraints: \normalfont Max \textbf{1 Separate VLAN} per Principal (up to 128 Group VLANs). \textbf{MUST enable} \cmd{[IF] port mux-vlan enable} on EVERY access port! Cannot enable \cmd{Vlanif} on Subordinate VLANs.}

  \vspace{6pt}
  \sectitle[ceeGreen]{QinQ (802.1Q-in-802.1Q) — Basic vs Selective \& CLI}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{QinQ Mode} & \hdrtext{Encapsulation Scope \& VRP Configuration} \\
      \textbf{Basic QinQ} & Port-based: ALL frames entering the port receive the SAME outer S-VLAN tag (ignores inner C-VLAN).\\
      & \cmd{[IF] port link-type dot1q-tunnel} $\to$ \cmd{port default vlan 100} \\ \tabhline
      \textbf{Selective QinQ} & Flexible: assigns DIFFERENT outer S-VLAN tags based on inner C-VLAN ID, 802.1p, MAC, or IP (via \cmd{qinq vlan-translation} or MQC).\\
      & \cmd{[IF] port link-type hybrid} $\to$ \cmd{qinq vlan-translation enable}\\
      & \cmd{port vlan-stacking vlan 10 to 20 stack-vlan 100} \\ \tabhline
      \textbf{TPID \& MTU} & Default outer TPID = \cmd{0x8100}; interoperate via \cmd{[IF] qinq protocol 88a8}. Increase carrier MTU by \textbf{+4\,B} (1526\,B). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [L2Sec1]: L2 Security I — Port Isolation, MAC/Port Sec, Flap & MACsec
% ==============================================================================
\pageheader[12 L2 Security I]{Advanced Ethernet II: Port Isolation, MAC/Port Security, MAC Flapping \& MACsec}{L2 vs All Isolation, MAC Table Limit/Blackhole, Sticky Port Security, Flapping Priority/Actions \& IEEE 802.1AE MACsec}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Port Security Violation Actions \& MAC Address Flapping Guard}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzLtwoSecMatrix}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Port Isolation \& MAC Address Table Hardening}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Security Feature} & \hdrtext{Operational Scope \& Huawei VRP CLI} \\
      \textbf{Port Isolation} & Isolates ports in the \textbf{SAME VLAN} without wasting VLAN IDs. Same group = isolated; different groups or non-isolated ports = communicate!\\
      & Modes: \cmd{port-isolate mode l2} (def: L2 isolated, L3 via Vlanif OK) vs \cmd{all} (L2+L3 blocked!).\\
      & CLI: \cmd{[IF] port-isolate enable group 1} $\vert$ Unidirectional: \cmd{am isolate <target-if>}. \\ \tabhline
      \textbf{MAC Table Types} & \textbf{Dynamic} (aged 300\,s, lost on reboot); \textbf{Static} (\cmd{mac-address static}, never ages, survives reboot); \textbf{Blackhole} (\cmd{mac-address blackhole}, drops Src OR Dst MAC!). \\ \tabhline
      \textbf{MAC Limit} & Stops MAC table overflow (CAM flood attacks): \cmd{[IF/VLAN] mac-limit maximum <N> [action discard|forward] [alarm enable]}. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Port Security (Dynamic, Static \& Sticky MAC)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Port-Sec Option} & \hdrtext{Behavior \& Huawei VRP CLI (\cmd{[IF]})} \\
      \textbf{Enable \& Max} & \cmd{port-security enable} $\to$ \cmd{port-security max-mac-num <N>} (def \textbf{1}!). Converts dynamic MACs into \textbf{Secure Dynamic MACs}. \\ \tabhline
      \textbf{Sticky MAC} & \cmd{port-security mac-address sticky}: converts learned MACs into Sticky MACs (do NOT age; persist after \cmd{save}!). \\ \tabhline
      \textbf{Action \& Aging} & \cmd{port-security protect-action \{protect | restrict | shutdown\}} (def \textbf{restrict}).\\
      & Aging: \cmd{port-security aging-time <min> type \{absolute | inactivity\}}. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[withdrawnred]{MAC Flapping Detection \& IEEE 802.1AE MACsec}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{Detection Rules \& VRP CLI} \\
      \textbf{MAC Flapping} & Detects L2 loops or MAC spoofing when the same MAC jumps between ports in a VLAN:\\
      & \cmd{[sys] mac-address flapping detection}\\
      & \cmd{[IF] mac-address flapping action \{error-down | quit-vlan\}} \\ \tabhline
      \textbf{Learn Priority} & \cmd{[IF] mac-learning priority <0-3>} (def 0). High-priority port overrides low without flapping; equal-priority triggers flap action! \\ \tabhline
      \textbf{MACsec (802.1AE)} & Hop-by-hop \textbf{Layer 2 encryption} (AES-GCM-128/256 + integrity check) using \textbf{MKA} (MACsec Key Agreement, 802.1X-2010) with CKN/CAK keys; protects against wiretapping \& MITM on campus links. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [L2Sec2]: L2 Security II — Storm Control, DHCP Snooping, DAI & IPSG
% ==============================================================================
\pageheader[13 L2 Security II]{Advanced Ethernet III: Storm Control, DHCP Snooping, DAI \& IPSG}{Traffic Suppression vs Storm Control (BUM), DHCP Snooping Attacks/Binding Table, Dynamic ARP Inspection \& IP Source Guard CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Unified L2 Access Defense Pipeline (DHCP Snooping $\to$ DAI \& IPSG)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzDhcpDaiIpsg}
    \vspace{-4pt}
  \end{center}

  \sectitle[wireOrange]{Traffic Suppression vs Storm Control (BUM Flood Defense)}
  {%
    \hwTabStyle{7.2}{9.2}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{4.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Traffic Suppression (Rate-Limit)} & \hdrtext{Storm Control (Detect \& Block)} \\
      \textbf{Traffic Scope} & Broadcast, Multicast, Unknown Unicast (\textbf{BUM}) + Known Unicast (in/out) & \textbf{BUM} on \textbf{inbound} interface only (Broadcast, Multicast, Unknown Unicast) \\ \tabhline
      \textbf{Action on Exceed} & \textbf{Drops excess packets only} (normal traffic below limit still passes!) & \textbf{Blocks all traffic} (\cmd{block}) OR shuts port (\cmd{error-down}) until rate drops below lower threshold! \\ \tabhline
      \textbf{VRP CLI (\cmd{[IF]})} & \cmd{broadcast-suppression \{pct | pps | cir\}} & \cmd{storm-control whitelist} $\vert$ \cmd{storm-control action \{block | error-down\}} $\vert$ \cmd{storm-control min-rate/max-rate} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{6pt}
  \sectitle[ceeBlue]{DHCP Snooping Attacks Mitigated (Untrusted vs Trusted)}
  {%
    \hwTabStyle{7.1}{9.1}{1.33}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DHCP Attack} & \hdrtext{Exact DHCP Snooping Countermeasure} \\
      \textbf{Bogus DHCP Server} & All ports default \textbf{Untrusted} (drop Offer/ACK/NAK). Configure \cmd{[Uplink] dhcp snooping trusted}. \\ \tabhline
      \textbf{DHCP Starvation} & \cmd{dhcp snooping check dhcp-chaddr enable} (verifies L2 SMAC == DHCP CHADDR) + \cmd{dhcp snooping max-user-number <N>}. \\ \tabhline
      \textbf{DHCP DoS / Spoof} & \cmd{dhcp snooping check dhcp-rate enable} (rate-limits Discover/Request) + \cmd{check dhcp-request enable} (validates Release/Renewal against binding table!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{DAI (Dynamic ARP Inspection) \& ARP Spoofing Defense}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{ARP Defense} & \hdrtext{Mechanism \& Huawei VRP CLI} \\
      \textbf{DAI Operation} & Inspects incoming ARP packets on access ports against the \textbf{DHCP Snooping Binding Table} (+ static \cmd{user-bind} entries): mismatches of \textbf{IP + MAC + VLAN + IF} are silently dropped! \\ \tabhline
      \textbf{VRP DAI CLI} & \cmd{[IF or VLAN] arp anti-attack check user-bind enable}\\
      & Optional strict tuple: \cmd{arp anti-attack check user-bind check-item ip-address mac-address vlan} \\ \tabhline
      \textbf{Gateway Guard} & \cmd{arp anti-attack gateway-duplicate enable} + \cmd{arp speed-limit source-ip} protect gateways from ARP spoofing \& CPU exhaustion. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{IPSG (IP Source Guard) Configuration Playbook (Lab 5)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact VRP Commands (Dynamic \& Static)} \\
      \textbf{1. Snooping Base} & \cmd{[sys] dhcp enable} $\to$ \cmd{dhcp snooping enable}\\
      & \cmd{[vlan10] dhcp snooping enable} $\vert$ \cmd{[Uplink] dhcp snooping trusted} \\ \tabhline
      \textbf{2. Static Binding} & For servers/static IPs (no DHCP):\\
      & \cmd{[sys] user-bind static ip-address 10.1.1.10 mac-address 00e0-fc01-0101 interface GE0/0/1 vlan 10} \\ \tabhline
      \textbf{3. Enable IPSG} & \cmd{[IF or VLAN] ip source check user-bind enable}\\
      & \cmd{ip source check user-bind alarm enable} (IPv6 equiv: \cmd{ipv6 source check user-bind enable}) \\ \tabhline
      \textbf{4. Verify} & \cmd{display dhcp snooping user-bind all} $\vert$ \cmd{display user-bind static} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

FILES = {
    "macros_v6_eth.tex": MACROS_V6_ETH,
    "sec_ipv6_rt.tex": SEC_IPV6_RT,
    "sec_eth_adv.tex": SEC_ETH_ADV,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 07-13)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
