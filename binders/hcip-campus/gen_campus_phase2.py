#!/usr/bin/env python3
"""
gen_campus_phase2.py — Phase 1 Hotfix + Phase 2 Production Sheets (Pages 07-13)
1. Fixes sec_campus_core.tex (\\ -> \newline in Scale cell, & -> \& in table header).
2. Populates Pages 07-13:
   - macros_vxlan_virt.tex : 7 cached hw_tikz diagrams (VXLAN, Gateways, EVPN, IRB, Virt Campus, Lab 4)
   - sec_vxlan_evpn.tex    : P07 [VXLAN1], P08 [VXLAN2], P09 [EVPN1], P10 [EVPN2]
   - sec_virt_campus.tex   : P11 [Virt1], P12 [Virt2], P13 [LMCamp]

Usage:
    cd ~/Projects/huawei/binders/hcip-campus
    python3 gen_campus_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_VXLAN_VIRT = r"""% ==============================================================================
% macros_vxlan_virt.tex — Shared hw_tikz Diagrams for Pages 07-13 (VXLAN & Virt)
% ==============================================================================

% ---- P07: VXLAN RFC 7348 Frame (+50B) & Static Tunnel Topology (Lab 2.1) -----
\newcommand{\tikzVxlanStatic}{%
  \cachetikz{camp-vxlan-static}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{VXLAN MAC-in-UDP Encapsulation (+50 Bytes, UDP 4789) \& Static Tunnel (Lab 2.1)}

      % Top Strip: VXLAN +50B Encapsulation Header
      \node[hw seg, hw blue, minimum width=1.42cm] (h1) at (0.88, 2.28) {Outer Eth\hwSub{14 B}};
      \node[hw seg, hw blue, minimum width=1.42cm] (h2) at (2.30, 2.28) {Outer IP\hwSub{20 B (VTEP)}};
      \node[hw seg, hw aqua, minimum width=1.55cm] (h3) at (3.78, 2.28) {Outer UDP\hwSub{8 B (Dst 4789)}};
      \node[hw seg, hw violet, minimum width=2.45cm] (h4) at (5.78, 2.28) {VXLAN Hdr (8 B)\hwSub{Flags(8b) $\vert$ 24-bit VNI}};
      \node[hw seg, hw green, minimum width=1.65cm] (h5) at (7.83, 2.28) {Inner Eth\hwSub{Orig L2 Frame}};
      \node[hw seg, hw orange, minimum width=2.45cm] (h6) at (9.88, 2.28) {Inner IP + Payload\hwSub{Original User Data}};
      \node[hw seg, hw muted, minimum width=1.35cm] (h7) at (11.78, 2.28) {Outer FCS\hwSub{4 B}};
      \node[hw lbl, text=withdrawnred, anchor=west] at (12.52, 2.28) {+50B!};

      % Bottom: Lab 2.1 Static VXLAN L2 Tunnel
      \node[hw dev, hw muted, minimum width=1.20cm, minimum height=0.54cm] (pc1) at (0.85, 1.15) {PC1\hwSub{VLAN 100}};
      \node[hw dev, hw orange, minimum width=1.22cm, minimum height=0.54cm] (ac1) at (2.55, 1.15) {ACC1\hwSub{Trunk V100}};
      \node[hw dev, hw blue, minimum width=1.78cm, minimum height=0.58cm] (ag1) at (4.70, 1.15) {AGG1 (VTEP1)\hwSub{Nve1: 10.0.1.1}\hwSub{BD 20 $\leftrightarrow$ VNI 1000}};
      \node[hw dev, hw muted, minimum width=1.42cm, minimum height=0.54cm] (cr1) at (6.95, 1.15) {CORE1\hwSub{OSPF Underlay}};
      \node[hw dev, hw blue, minimum width=1.78cm, minimum height=0.58cm] (ag2) at (9.20, 1.15) {AGG2 (VTEP2)\hwSub{Nve1: 10.0.3.3}\hwSub{BD 20 $\leftrightarrow$ VNI 1000}};
      \node[hw dev, hw orange, minimum width=1.22cm, minimum height=0.54cm] (ac2) at (11.35, 1.15) {ACC2\hwSub{Trunk V100}};
      \node[hw dev, hw muted, minimum width=1.18cm, minimum height=0.54cm] (pc2) at (13.00, 1.15) {PC2\hwSub{VLAN 100}};

      \draw[hw link] (pc1.east) -- (ac1.west);
      \draw[hw link, wireOrange] (ac1.east) -- (ag1.west);
      \draw[hw link, ceeBlue] (ag1.east) -- (cr1.west);
      \draw[hw link, ceeBlue] (cr1.east) -- (ag2.west);
      \draw[hw link, wireOrange] (ag2.east) -- (ac2.west);
      \draw[hw link] (ac2.east) -- (pc2.west);

      \draw[hw biarr, ceeViolet, dashed, line width=0.90pt] (ag1.north) -- (4.70, 1.72) -- (9.20, 1.72) -- (ag2.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (6.95, 1.72) {Static VXLAN Tunnel (Head-End Replication)};

      \hwNoteStrip[hw violet]{6.90, 0.30}{13.20cm}{\textbf{Key Rule:} CORE1 needs ONLY IP reachability between VTEP LoopBack0s (no VXLAN awareness); L2 sub-IF requires \cmd{vcmp role silent}!}
    \end{tikzpicture}%
  }%
}

% ---- P08: Centralized VXLAN GW vs Distributed VXLAN GW (Lab 2.2 vs 2.3) ------
\newcommand{\tikzVxlanGw}{%
  \cachetikz{camp-vxlan-gw}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Centralized VXLAN Gateway
      \hwPane{0.00, 0.00}{6.70, 3.05}{wireOrange}{Centralized VXLAN Gateway (L3 Vbdif on CORE1 Only)}

      \node[hw dev, hw orange, minimum width=2.20cm, minimum height=0.60cm] (cc) at (3.35, 2.24) {CORE1 (L3 GW)\hwSub{Vbdif10 + Vbdif20}\hwSub{All Inter-Subnet Hairpin}};
      \node[hw dev, hw blue, minimum width=1.65cm, minimum height=0.56cm] (ca1) at (1.35, 1.18) {AGG1 (L2 VTEP)\hwSub{BD 10 / VNI 1000}};
      \node[hw dev, hw blue, minimum width=1.65cm, minimum height=0.56cm] (ca2) at (5.35, 1.18) {AGG2 (L2 VTEP)\hwSub{BD 20 / VNI 2000}};

      \draw[hw arr, wireOrange, line width=0.85pt] (ca1.north) -- node[hw lbl, left=1pt, text=wireOrange] {VNI 1000} (cc.south west);
      \draw[hw arr, wireOrange, line width=0.85pt] (cc.south east) -- node[hw lbl, right=1pt, text=wireOrange] {VNI 2000} (ca2.north);

      \hwNoteStrip[hw orange]{3.35, 0.36}{6.20cm}{\textbf{Pros:} Central policy/mgmt. \textbf{Cons:} Suboptimal hairpin path + Core ARP bottleneck!}

      % Right Pane: Distributed VXLAN Gateway
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Distributed VXLAN Gateway (Anycast Vbdif on Every Edge)}

      \node[hw dev, hw muted, minimum width=1.95cm, minimum height=0.52cm] (dc) at (10.40, 2.30) {CORE1 (Transit Spine)\hwSub{Pure L3 IP Forwarding}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.60cm] (da1) at (8.45, 1.20) {AGG1 (L2+L3 GW)\hwSub{Vbdif10/20 (Anycast MAC)}\hwSub{L3 VNI 1020}};
      \node[hw dev, hw green, minimum width=2.25cm, minimum height=0.60cm] (da2) at (12.35, 1.20) {AGG2 (L2+L3 GW)\hwSub{Vbdif10/20 (Anycast MAC)}\hwSub{L3 VNI 1020}};

      \draw[hw link, shellline] (da1.north) -- (dc.south west);
      \draw[hw link, shellline] (da2.north) -- (dc.south east);
      \draw[hw biarr, ceeGreen!80!black, dashed, line width=0.95pt] (da1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Direct L3} node[hw lbl, below=1pt, text=ceeViolet] {EVPN IRB} (da2.west);

      \hwNoteStrip[hw green]{10.40, 0.36}{6.28cm}{\textbf{Pros:} Optimal East-West routing, distributed ARP scale, seamless roaming!}
    \end{tikzpicture}%
  }%
}

% ---- P09: BGP EVPN Control Plane — EVPN Instance <-> IP VPN Instance RT Map --
\newcommand{\tikzEvpnRoutes}{%
  \cachetikz{camp-evpn-rt}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{BGP EVPN Control Plane: L2 EVPN Instance $\leftrightarrow$ L3 IP VPN Instance RT Binding (Lab 2.3)}

      % Left: AGG1 Instances
      \node[hw box, hw blue, minimum width=2.65cm, minimum height=0.68cm] (e1) at (1.68, 2.15)
        {\textbf{AGG1 EVPN (BD 10)}\hwSub{RD \cmd{21:10} $\vert$ L2VNI 1000}\hwSub{Exp: \cmd{213:10, 313:12}}};
      \node[hw box, hw green, minimum width=2.65cm, minimum height=0.68cm] (v1) at (1.68, 1.12)
        {\textbf{AGG1 IP VPN (VRF)}\hwSub{RD \cmd{31:12} $\vert$ L3VNI 1020}\hwSub{Imp EVPN: \cmd{313:12}}};

      % Center: MP-IBGP EVPN Route Exchange
      \node[hw box, hw violet, minimum width=4.35cm, minimum height=1.55cm] (bgp) at (6.90, 1.64)
        {\textbf{MP-IBGP \cmd{l2vpn-family evpn}}\hwSub{\textbf{Type 3 (IMET):} Auto VXLAN Tunnel + BUM List}\hwSub{\textbf{Type 2 (MAC):} Remote MAC Table (RT \cmd{213:10})}\hwSub{\textbf{Type 2 (IRB):} MAC+IP+/32 Host Route (RT \cmd{313:12})}\hwSub{\textbf{Type 5 (IP Prefix):} External Subnet Routes}};

      % Right: AGG2 Instances
      \node[hw box, hw blue, minimum width=2.65cm, minimum height=0.68cm] (e2) at (12.12, 2.15)
        {\textbf{AGG2 EVPN (BD 20)}\hwSub{RD \cmd{23:20} $\vert$ L2VNI 2000}\hwSub{Exp: \cmd{213:20, 313:12}}};
      \node[hw box, hw green, minimum width=2.65cm, minimum height=0.68cm] (v2) at (12.12, 1.12)
        {\textbf{AGG2 IP VPN (VRF)}\hwSub{RD \cmd{33:12} $\vert$ L3VNI 1020}\hwSub{Imp EVPN: \cmd{313:12}}};

      \draw[hw biarr, ceeBlue] (e1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {T2/T3} (bgp.west |- e1.east);
      \draw[hw biarr, ceeGreen!80!black] (v1.east) -- node[hw lbl, below=1pt, text=ceeGreen!80!black] {RT 313:12} (bgp.west |- v1.east);
      \draw[hw biarr, ceeBlue] (bgp.east |- e2.west) -- node[hw lbl, above=1pt, text=ceeBlue] {T2/T3} (e2.west);
      \draw[hw biarr, ceeGreen!80!black] (bgp.east |- v2.west) -- node[hw lbl, below=1pt, text=ceeGreen!80!black] {RT 313:12} (v2.west);

      \hwNoteStrip[hw violet]{6.90, 0.30}{13.20cm}{\textbf{Mandatory Lab 2.3 Rule:} EVPN \cmd{export-extcommunity} (\cmd{313:12}) MUST match IP VPN \cmd{import-extcommunity evpn} (\cmd{313:12})!}
    \end{tikzpicture}%
  }%
}

% ---- P10: Distributed GW Symmetric IRB Packet Forwarding Flow ----------------
\newcommand{\tikzEvpnIrb}{%
  \cachetikz{camp-evpn-irb}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Symmetric IRB Inter-Subnet Forwarding: PC1 (BD 10, 172.16.1.1) $\to$ PC3 (BD 20, 172.16.2.2)}

      \node[hw box, hw orange, minimum width=1.80cm, minimum height=1.18cm] (s1) at (1.12, 1.72) {\textbf{1. PC1 Tx}\hwSub{Dst IP: .2.2}\hwSub{DMAC: Vbdif10}\hwSub{(Anycast GW)}};
      \node[hw box, hw blue, minimum width=2.45cm, minimum height=1.18cm] (s2) at (3.72, 1.72) {\textbf{2. AGG1 Ingress}\hwSub{L3 Lookup in VRF}\hwSub{Hit /32 IRB Route}\hwSub{DMAC$\to$AGG2 SysMAC}};
      \node[hw box, hw violet, minimum width=2.35cm, minimum height=1.18cm] (s3) at (6.65, 1.72) {\textbf{3. VXLAN Transit}\hwSub{Encap \textbf{L3 VNI 1020}}\hwSub{Outer IP: .1.1$\to$.3.3}\hwSub{CORE1 Routes IP}};
      \node[hw box, hw green, minimum width=2.45cm, minimum height=1.18cm] (s4) at (9.58, 1.72) {\textbf{4. AGG2 Egress}\hwSub{Decap L3 VNI 1020}\hwSub{L3 Lookup in VRF}\hwSub{ARP$\to$DMAC PC3}};
      \node[hw box, hw aqua, minimum width=1.85cm, minimum height=1.18cm] (s5) at (12.48, 1.72) {\textbf{5. PC3 Rx}\hwSub{SMAC: Vbdif20}\hwSub{DMAC: PC3 MAC}\hwSub{TTL $-$ 2}};

      \draw[hw arr, wireOrange] (s1.east) -- (s2.west);
      \draw[hw arr, ceeBlue] (s2.east) -- (s3.west);
      \draw[hw arr, ceeViolet] (s3.east) -- (s4.west);
      \draw[hw arr, ceeGreen!80!black] (s4.east) -- (s5.west);

      \hwNoteStrip[hw blue]{6.90, 0.38}{13.20cm}{\textbf{Symmetric IRB Key:} BOTH Ingress \& Egress VTEPs perform L3 routing using a shared \textbf{L3 VNI (1020)} + \textbf{Router's MAC} ext-community!}
    \end{tikzpicture}%
  }%
}

% ---- P11: Virtualized Campus 3-Layer Fabric & Device Roles -------------------
\newcommand{\tikzVirtFabric}{%
  \cachetikz{camp-virt-fabric}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Huawei Virtualized Campus Fabric: Underlay + VXLAN Fabric + Multi-VN Overlay Roles}

      % Top: Virtual Overlay VNs
      \node[hw box, hw blue, minimum width=3.55cm, minimum height=0.50cm] (vn1) at (2.25, 2.34) {\textbf{VN 1: Office (OA)}\hwSub{L3VNI + VBDIF + SG Matrix}};
      \node[hw box, hw green, minimum width=3.55cm, minimum height=0.50cm] (vn2) at (6.90, 2.34) {\textbf{VN 2: R\&D / Finance}\hwSub{Isolated VRF + Strict NAC}};
      \node[hw box, hw orange, minimum width=3.55cm, minimum height=0.50cm] (vn3) at (11.55, 2.34) {\textbf{VN 3: IoT / Guest}\hwSub{Portal / MAC Auth + DMZ}};

      % Bottom: Physical Fabric Roles
      \node[hw dev, hw red, minimum width=2.25cm, minimum height=0.66cm] (bd) at (1.55, 1.15) {Border Node (Core)\hwSub{VXLAN$\leftrightarrow$WAN/DC/FW}\hwSub{BGP EVPN RR}};
      \node[hw dev, hw muted, minimum width=2.10cm, minimum height=0.66cm] (tr) at (4.55, 1.15) {Transparent Node\hwSub{Pure L3 IP Underlay}\hwSub{Zero VXLAN State}};
      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.66cm] (ed) at (7.65, 1.15) {Edge Node (Agg/Acc)\hwSub{VTEP + Dist GW}\hwSub{Auth Point + PEP}};
      \node[hw dev, hw aqua, minimum width=2.25cm, minimum height=0.66cm] (ex) at (10.75, 1.15) {Extended Node (Acc)\hwSub{L2 Extension / PoE}\hwSub{Trunk to Edge}};
      \node[hw dev, hw violet, minimum width=1.45cm, minimum height=0.66cm] (ap) at (12.90, 1.15) {Fit AP\hwSub{Native AC}};

      \draw[hw biarr, headerbg] (bd.east) -- (tr.west);
      \draw[hw biarr, headerbg] (tr.east) -- (ed.west);
      \draw[hw link, fiberAqua!85!black] (ed.east) -- (ex.west);
      \draw[hw link, ceeViolet] (ex.east) -- (ap.west);

      \draw[hw dasharr, ceeViolet] (bd.north) -- (1.55, 1.82) -- (7.65, 1.82) -- (ed.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (4.60, 1.82) {VXLAN Fabric Overlay (BGP EVPN)};

      \hwNoteStrip[hw green]{6.90, 0.28}{13.20cm}{\textbf{One Physical Network, Multiple Virtual Networks (VNs):} Each VN maps 1:1 to a VRF + L3 VNI with independent routing \& security!}
    \end{tikzpicture}%
  }%
}

% ---- P12: Device PnP Onboarding (Option 148) & Auto-Underlay / Overlay Flow --
\newcommand{\tikzVirtDeploy}{%
  \cachetikz{camp-virt-deploy}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{iMaster NCE-Campus Automated Provisioning: PnP Onboarding $\to$ Underlay $\to$ Fabric $\to$ VN}

      \node[hw step, hw orange, minimum width=2.28cm, minimum height=0.95cm] (p1) at (1.42, 1.76)
        {\textbf{1. Site \& PnP}\hwSub{DHCP Opt 148 / RQC}\hwSub{Device Connects}\hwSub{NETCONF (TCP 10020)}};
      \node[hw step, hw blue, minimum width=2.28cm, minimum height=0.95cm] (p2) at (4.16, 1.76)
        {\textbf{2. Auto-Underlay}\hwSub{LLDP Topology}\hwSub{Auto Vlanif + Loop0}\hwSub{Auto OSPF Area 0}};
      \node[hw step, hw violet, minimum width=2.28cm, minimum height=0.95cm] (p3) at (6.90, 1.76)
        {\textbf{3. Fabric Roles}\hwSub{Assign Border / Edge}\hwSub{Auto IBGP EVPN}\hwSub{Auto NVE Tunnels}};
      \node[hw step, hw green, minimum width=2.28cm, minimum height=0.95cm] (p4) at (9.64, 1.76)
        {\textbf{4. Overlay VNs}\hwSub{Create VNs + Subnets}\hwSub{External GW / FW}\hwSub{Bind Access Ports}};
      \node[hw step, hw aqua, minimum width=2.28cm, minimum height=0.95cm] (p5) at (12.38, 1.76)
        {\textbf{5. Auth \& WLAN}\hwSub{Free Mobility Matrix}\hwSub{802.1X/MAC/Portal}\hwSub{Native AC + SSID}};

      \draw[hw arr, wireOrange] (p1.east) -- (p2.west);
      \draw[hw arr, ceeBlue] (p2.east) -- (p3.west);
      \draw[hw arr, ceeViolet] (p3.east) -- (p4.west);
      \draw[hw arr, ceeGreen!80!black] (p4.east) -- (p5.west);

      \hwNoteStrip[hw blue]{6.90, 0.42}{13.20cm}{\textbf{Zero-Touch Rule:} Switches boot with factory config $\to$ pull IP + Option 148 (\cmd{agilemode=tradition-fit} / NCE IP) $\to$ auto-register via ESN!}
    \end{tikzpicture}%
  }%
}

% ---- P13: Lab 4 End-to-End Virtualized Campus Topology & Roles ---------------
\newcommand{\tikzLabFourFlow}{%
  \cachetikz{camp-lab4-topo}{%
    \begin{tikzpicture}[hw pic]
      \hwZone{ceeGreen}{0.15, 0.62}{10.55, 3.05}{Lab 4 VXLAN Campus Fabric (CORE1 = Border + Native AC + RR $\vert$ AGG1/2 = Edge)}

      \node[hw dev, hw blue, minimum width=2.25cm, minimum height=0.62cm] (nce) at (12.35, 2.38) {iMaster NCE\hwSub{172.21.4.253 (NAT)}\hwSub{NETCONF + RADIUS}};
      \node[hw dev, hw red, minimum width=2.25cm, minimum height=0.62cm] (ar1) at (12.35, 1.15) {AR1 (Egress)\hwSub{External GW / NAT}\hwSub{OSPF / BGP to Core}};

      \node[hw dev, hw violet, minimum width=2.65cm, minimum height=0.64cm] (core) at (5.35, 2.28) {CORE1 (Border + RR + AC)\hwSub{Underlay OSPF + EVPN RR}\hwSub{External Net $\to$ AR1}};
      \node[hw dev, hw green, minimum width=2.10cm, minimum height=0.60cm] (agg1) at (2.45, 1.24) {AGG1 (Edge VTEP)\hwSub{Dist GW + Auth + PEP}};
      \node[hw dev, hw green, minimum width=2.10cm, minimum height=0.60cm] (agg2) at (8.25, 1.24) {AGG2 (Edge VTEP)\hwSub{Dist GW + Auth + PEP}};
      \node[hw box, hw aqua, minimum width=2.10cm, minimum height=0.40cm] (acc1) at (2.45, 0.24) {\textbf{ACC1} (Ext) $\to$ Wired PC};
      \node[hw box, hw aqua, minimum width=2.10cm, minimum height=0.40cm] (acc2) at (8.25, 0.24) {\textbf{ACC2} (PoE) $\to$ AP + STA};

      \draw[hw biarr, ceeViolet] (core.south west) -- node[hw lbl, left=2pt, text=ceeViolet] {EVPN} (agg1.north);
      \draw[hw biarr, ceeViolet] (core.south east) -- node[hw lbl, right=2pt, text=ceeViolet] {EVPN} (agg2.north);
      \draw[hw link, fiberAqua!85!black] (agg1.south) -- (acc1.north);
      \draw[hw link, fiberAqua!85!black] (agg2.south) -- (acc2.north);
      \draw[hw biarr, withdrawnred] (core.east) -- (ar1.west);
      \draw[hw dasharr, ceeBlue] (nce.south) -- (ar1.north);
    \end{tikzpicture}%
  }%
}
"""

SEC_VXLAN_EVPN = r"""% ==============================================================================
% sec_vxlan_evpn.tex — Pages 7-10 [VXLAN1-2, EVPN1-2]: VXLAN & BGP EVPN
% ==============================================================================

% ==============================================================================
% PAGE 7 [VXLAN1]: VXLAN Encapsulation, Core Concepts & Static Tunnel (Lab 2.1)
% ==============================================================================
\pageheader[07 VXLAN Basics]{VXLAN Technology I: Encapsulation, Core Entities \& Static Tunnel (Lab 2.1)}{RFC 7348 MAC-in-UDP (+50B Overhead), 24-Bit VNI, BD/NVE/VTEP Roles, Service Access Points \& Lab 2.1 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{VXLAN MAC-in-UDP Frame (+50 B) \& Lab 2.1 Static Tunnel}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzVxlanStatic}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core VXLAN Entities \& Encapsulation Details (RFC 7348)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{VXLAN Term} & \hdrtext{Definition, Scale \& Operational Behavior} \\
      \textbf{NVE / VTEP} & \textbf{Network Virtualization Edge} (\cmd{interface Nve1}) is the logical tunnel endpoint; \textbf{VTEP} IP (LoopBack0 \cmd{/32}) performs MAC-in-UDP encap/decap! \\ \tabhline
      \textbf{VNI (24-Bit)} & Virtual Network Identifier: supports \textbf{16.7 million} isolated L2/L3 segments (vs 4,094 VLANs). \textbf{L2 VNI} maps 1:1 to a BD; \textbf{L3 VNI} maps 1:1 to a VRF! \\ \tabhline
      \textbf{Bridge Domain (BD)} & Local L2 broadcast domain inside a switch (like a VLAN); binds to a VNI (\cmd{vxlan vni 1000}) and service access L2 sub-interfaces. \\ \tabhline
      \textbf{UDP Ports \& ECMP} & \textbf{Dst UDP 4789} (IANA standard). \textbf{Src UDP Port} = hash of inner L2/L3/L4 headers $\Rightarrow$ enables underlay Spine-Leaf ECMP load balancing! \\ \tabhline
      \textbf{BUM Handling} & Broadcast, Unknown Unicast, Multicast frames are replicated via \textbf{Head-End (Ingress) Replication} to every peer VTEP in the VNI peer-list (split-horizon drops VXLAN$\to$VXLAN echo!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{VXLAN Service Access Points (L2 Sub-Interface Encap Types)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Encapsulation Mode} & \hdrtext{Matched Frames \& Tag Behavior} \\
      \textbf{\cmd{dot1q vid <id>}} & Matches single-tagged frames with VLAN \cmd{<id>}; \textbf{strips} outer 802.1Q tag before entering BD (most common in Lab 2!). \\ \tabhline
      \textbf{\cmd{untagged}} & Matches untagged frames only (keeps untagged into BD). \\ \tabhline
      \textbf{\cmd{qinq vid X ce-vid Y}} & Matches double-tagged QinQ frames. \\ \tabhline
      \textbf{\cmd{default}} & Catch-all: accepts ALL frames not matched by other sub-IFs on the physical port (keeps original tags intact!). \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{VCMP Trap (Lab 2.1): \normalfont If switch VCMP role is \textbf{Client}, L2 sub-interfaces CANNOT be configured! Run \cmd{vcmp role silent} first.}

  \vspace{6pt}
  \sectitle[ceeGreen]{Static VXLAN L2 Tunnel VRP CLI (Lab 2.1)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact Huawei VRP Commands (AGG1)} \\
      \textbf{1. BD $\leftrightarrow$ VNI} & \cmd{bridge-domain 20} $\to$ \cmd{vxlan vni 1000} \\ \tabhline
      \textbf{2. L2 Sub-IF} & \cmd{vcmp role silent} $\vert$ \cmd{[GE0/0/2] port link-type trunk}\newline
        \cmd{interface GE0/0/2.100 mode l2} $\to$ \cmd{encapsulation dot1q vid 100} $\to$ \cmd{bridge-domain 20} \\ \tabhline
      \textbf{3. Static NVE} & \cmd{interface Nve1} $\to$ \cmd{source 10.0.1.1}\newline
        \cmd{vni 1000 head-end peer-list 10.0.3.3} \\ \tabhline
      \textbf{4. Verify} & \cmd{display vxlan tunnel} $\vert$ \cmd{display mac-address bridge-domain 20} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 8 [VXLAN2]: VXLAN Gateways — Centralized vs Distributed (Lab 2.2)
% ==============================================================================
\pageheader[08 VXLAN Gateways]{VXLAN Technology II: Centralized vs Distributed Gateways (Lab 2.2)}{VBDIF Layer 3 Gateways, Hairpin Bottlenecks, Anycast Gateway MAC/IP, L2 VNI vs L3 VNI \& Lab 2.2 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Centralized VXLAN Gateway vs Distributed VXLAN Gateway}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzVxlanGw}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Centralized vs Distributed VXLAN Gateway Comparison}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{4.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Centralized GW (Lab 2.2)} & \hdrtext{Distributed GW (Lab 2.3 / CloudCampus)} \\
      \textbf{L3 GW Location} & Single Core / Border device (\cmd{Vbdif} on CORE1 only) & \textbf{Every Edge / Leaf VTEP} acts as both L2 \& L3 GW! \\ \tabhline
      \textbf{Inter-Subnet Path} & \textbf{Suboptimal hairpin}: Leaf1 $\to$ Core $\to$ Leaf1/Leaf2 & \textbf{Optimal shortest path}: routed directly at ingress Leaf! \\ \tabhline
      \textbf{ARP / Host Scale} & Limited by Core switch ARP table capacity (bottleneck!) & \textbf{Linearly scalable}: each Leaf holds local hosts only! \\ \tabhline
      \textbf{Control Plane} & Static tunnels or basic EVPN (L2 VNI only) & \textbf{BGP EVPN} (L2 VNI + L3 VNI Symmetric IRB) \\ \tabhline
      \textbf{Best Scenario} & Small/mid campus needing simple centralized policy & \textbf{Large virtualized campus \& DCN} (Huawei default!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{L2 VNI vs L3 VNI \& Anycast Gateway Mechanics}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Gateway Concept} & \hdrtext{Exact Function in VXLAN Fabric} \\
      \textbf{VBDIF Interface} & Virtual L3 gateway interface bound 1:1 to a Bridge Domain (\cmd{interface Vbdif 10} for \cmd{bridge-domain 10})—VXLAN equivalent of \cmd{Vlanif}! \\ \tabhline
      \textbf{L2 VNI (BD-Bound)} & Identifies an intra-subnet L2 broadcast domain (\cmd{[bd10] vxlan vni 1000}); forwards same-subnet L2 traffic across VTEPs. \\ \tabhline
      \textbf{L3 VNI (VRF-Bound)} & Identifies a tenant's L3 routing context (\cmd{[vpn-inst] vxlan vni 1020}); encapsulates \textbf{inter-subnet} routed packets between Distributed GWs! \\ \tabhline
      \textbf{Anycast GW MAC} & All Distributed GWs share the \textbf{SAME \cmd{Vbdif} IP AND manual \cmd{mac-address}} (e.g., \cmd{0000-5e00-0110}) so roaming hosts never need to re-ARP! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Centralized VXLAN Gateway CLI (CORE1 — Lab 2.2)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Block} & \hdrtext{Huawei VRP Configuration on CORE1} \\
      \textbf{1. BDs \& VNIs} & \cmd{bridge-domain 10} $\to$ \cmd{vxlan vni 1000}\newline
        \cmd{bridge-domain 20} $\to$ \cmd{vxlan vni 2000} \\ \tabhline
      \textbf{2. NVE Tunnels} & \cmd{interface Nve1} $\to$ \cmd{source 10.0.2.2}\newline
        \cmd{vni 1000 head-end peer-list 10.0.1.1}\newline
        \cmd{vni 2000 head-end peer-list 10.0.3.3} \\ \tabhline
      \textbf{3. L3 VBDIF GWs} & \cmd{interface Vbdif10} $\to$ \cmd{ip address 172.16.1.254 24}\newline
        \cmd{interface Vbdif20} $\to$ \cmd{ip address 172.16.2.254 24} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 9 [EVPN1]: BGP EVPN Control Plane, Route Types 2/3/5 & RD/RT Binding
% ==============================================================================
\pageheader[09 BGP EVPN Ctrl]{BGP EVPN I: Control Plane, Route Types (2 / 3 / 5) \& RD / RT Planning}{MP-BGP L2VPN EVPN (AFI 25 / SAFI 70), IMET Auto-Discovery, MAC/IP IRB Routes, IP Prefix Routes \& EVPN-to-VRF RT Rules}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{EVPN Instance $\leftrightarrow$ IP VPN Instance RT Binding (Lab 2.3)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEvpnRoutes}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{BGP EVPN Key Route Types (RFC 7432 / RFC 9136)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{K{1.05cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Type} & \hdrtext{EVPN Route Name} & \hdrtext{Key NLRI Fields \& Exact Control-Plane Role} \\
      \textbf{Type 2} & \textbf{MAC / IP Adv Route} & Carries \textbf{MAC + L2 VNI} (builds remote MAC table) AND optionally \textbf{Host IP (/32) + L3 VNI + Router's MAC} (\textbf{IRB route} $\to$ builds remote ARP \& L3 host routes!). \\ \tabhline
      \textbf{Type 3} & \textbf{Inclusive Multicast (IMET)} & Carries \textbf{Originating VTEP IP + L2 VNI + PMSI Tunnel Attr}: \textbf{automatically discovers VTEP peers} \& builds Ingress Replication BUM lists (zero manual peer-lists!). \\ \tabhline
      \textbf{Type 5} & \textbf{IP Prefix Route} & Carries \textbf{IP Subnet Prefix (/24, 0/0) + L3 VNI + GW IP}: advertises external/campus-to-WAN network segments across VXLAN fabric! \\ \tabhline
      \textbf{Type 1 / 4} & \textbf{Ethernet A-D / ES} & Used for multi-homed ESI active-active aliasing, fast convergence, and DF election (advanced DCN/Carrier). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Why BGP EVPN Replaces Static VXLAN (4 Wins)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{EVPN Capability} & \hdrtext{Operational Improvement Over Data-Plane Flood-Learn} \\
      \textbf{1. Auto Tunnel} & Type 3 (IMET) routes automatically establish full-mesh VXLAN tunnels (\cmd{vni <id> head-end peer-list protocol bgp}). \\ \tabhline
      \textbf{2. Control-Plane MAC} & Type 2 routes distribute MACs via MP-BGP instead of flooding unknown unicast across the entire campus! \\ \tabhline
      \textbf{3. Host Mobility} & MAC Mobility Extended Community (Sequence Number) tracks roaming terminals—higher sequence wins immediately! \\ \tabhline
      \textbf{4. ARP Suppression} & Local VTEP caches remote IP$\leftrightarrow$MAC from Type 2 routes and answers local ARP requests locally (eliminates ARP storms!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{EVPN vs IP VPN Instance RT Planning Matrix (Lab 2.3)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{1.45cm} M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Instance} & \hdrtext{VNI} & \hdrtext{Export RT} & \hdrtext{Import RT} \\
      \textbf{EVPN BD10} & L2 \cmd{1000} & \cmd{213:10}, \textbf{\cmd{313:12}} & \cmd{213:10} (L2 sync) \\ \tabhline
      \textbf{EVPN BD20} & L2 \cmd{2000} & \cmd{213:20}, \textbf{\cmd{313:12}} & \cmd{213:20} (L2 sync) \\ \tabhline
      \textbf{IP VPN VRF} & L3 \cmd{1020} & (Optional for T5) & \textbf{\cmd{313:12 evpn}} (L3 IRB!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [EVPN2]: Symmetric IRB Forwarding, ARP Suppression & Lab 2.3 CLI
% ==============================================================================
\pageheader[10 EVPN Forward]{BGP EVPN II: Symmetric IRB Forwarding, ARP Suppression \& Lab 2.3 CLI}{Intra-Subnet vs Inter-Subnet Distributed Forwarding, ARP Broadcast Suppression, Host Route Collection \& Complete Lab 2.3 VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Distributed GW Symmetric IRB Inter-Subnet Forwarding Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzEvpnIrb}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Intra-Subnet (L2) vs Inter-Subnet (L3 Symmetric IRB) Forwarding}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Traffic Flow} & \hdrtext{Exact Encapsulation \& Lookup Sequence} \\
      \textbf{Same Subnet (L2)} & PC1 $\to$ AGG1 (BD 10): looks up BD 10 MAC table (learned via EVPN Type 2) $\to$ encapsulates with \textbf{L2 VNI 1000} + Outer IP (\cmd{10.0.1.1 $\to$ 10.0.3.3}) $\to$ AGG2 strips VXLAN \& forwards out GE0/0/2.100! \\ \tabhline
      \textbf{Diff Subnet (L3 IRB)} & PC1 sends to Anycast GW MAC (\cmd{Vbdif10}) $\to$ AGG1 routes in VRF (\cmd{172.16.2.2/32} learned via IRB) $\to$ rewrites inner DMAC to \textbf{AGG2's Router MAC} $\to$ encapsulates with \textbf{L3 VNI 1020} $\to$ AGG2 strips VXLAN, routes in VRF, swaps DMAC to PC3 MAC \& delivers via BD 20! \\ \tabhline
      \textbf{ARP Suppression} & Enable \cmd{[bd10] arp broadcast-suppress enable} + \cmd{[Vbdif10] arp collect host enable}: AGG1 intercepts ARP Requests and replies directly if remote host IP-MAC exists in EVPN Type 2 cache! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Complete Distributed GW BGP EVPN CLI (Lab 2.3 — AGG1)}
  {%
    \hwTabStyle{7.0}{8.9}{1.31}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei VRP Configuration Commands} \\
      \textbf{1. NVE Dynamic} & \cmd{interface Nve1} $\to$ \cmd{source 10.0.1.1}\newline
        \cmd{vni 1000 head-end peer-list protocol bgp}\newline
        \cmd{vni 2000 head-end peer-list protocol bgp} \\ \tabhline
      \textbf{2. EVPN Inst} & \cmd{evpn vpn-instance AGG1\_BD\_10 bd-mode}\newline
        \cmd{route-distinguisher 21:10} $\vert$ \cmd{vpn-target 213:10 both}\newline
        \cmd{vpn-target 313:12 export-extcommunity}\newline
        \cmd{[bd10] evpn binding vpn-instance AGG1\_BD\_10} \\ \tabhline
      \textbf{3. L3 VRF + VNI} & \cmd{ip vpn-instance AGG1\_VPN\_10\_20} $\to$ \cmd{vxlan vni 1020}\newline
        \cmd{ipv4-family} $\to$ \cmd{route-distinguisher 31:12}\newline
        \cmd{vpn-target 313:12 import-extcommunity evpn} \\ \tabhline
      \textbf{4. Anycast VBDIF} & \cmd{interface Vbdif 10} $\to$ \cmd{ip binding vpn-instance AGG1\_VPN\_10\_20}\newline
        \cmd{ip address 172.16.1.254 24} $\vert$ \cmd{mac-address 0000-5e00-0110}\newline
        \cmd{arp collect host enable} \\ \tabhline
      \textbf{5. BGP EVPN} & \cmd{bgp 100} $\to$ \cmd{peer 10.0.3.3 connect-interface LoopBack0}\newline
        \cmd{l2vpn-family evpn} $\to$ \cmd{policy vpn-target}\newline
        \cmd{peer 10.0.3.3 enable} $\vert$ \cmd{peer 10.0.3.3 advertise irb} \\ \tabhline
      \textbf{6. Verify} & \cmd{display bgp evpn all routing-table [mac-route | imet-route]}\newline
        \cmd{display ip routing-table vpn-instance AGG1\_VPN\_10\_20} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_VIRT_CAMPUS = r"""% ==============================================================================
% sec_virt_campus.tex — Pages 11-13 [Virt1, Virt2, LMCamp]: Campus Virtualization
% ==============================================================================

% ==============================================================================
% PAGE 11 [Virt1]: Campus Virtualization Architecture & Device Roles
% ==============================================================================
\pageheader[11 Virt Campus Arch]{Campus Virtualization I: Underlay, VXLAN Fabric, Overlay VNs \& Device Roles}{Multi-Purpose Campus Network Architecture, Border / Edge / Transparent / Extended Node Roles \& Gateway Placement Models}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Virtualized Campus Fabric: Underlay + Fabric + Multi-VN Overlay}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzVirtFabric}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Virtualized Campus Device Roles Matrix (Exam Favorite!)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Fabric Role} & \hdrtext{Typical Hardware} & \hdrtext{Exact Responsibilities in CloudCampus} \\
      \textbf{Border Node} & Core Switch (S12700E / S5731) & VXLAN Fabric gateway to \textbf{external WAN / DC / Firewall}; typically acts as \textbf{BGP EVPN RR} and \textbf{Native AC} for Fit APs! \\ \tabhline
      \textbf{Edge Node} & Agg or Access SW (VXLAN-capable) & \textbf{VTEP + Distributed L2/L3 Gateway}; serves as \textbf{NAC Authentication Point} \& \textbf{Free Mobility PEP} (terminates user subnets). \\ \tabhline
      \textbf{Transparent Node} & Intermediate Core / Agg SW & Pure L3 IP underlay transit router between Border \& Edge; \textbf{zero VXLAN/EVPN state} (needs IP reachability + jumbo MTU only!). \\ \tabhline
      \textbf{Extended Node} & Access SW (Non-VXLAN / PoE) & Connects downstream of an Edge Node via L2 Trunk (transparent VLAN pass-through + PoE for APs/cameras/PCs). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Fabric Deployment Models: Edge at Access vs Edge at Aggregation}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{2.85cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Aspect} & \hdrtext{Edge at Aggregation (Lab 4)} & \hdrtext{Edge at Access (Full Fabric)} \\
      \textbf{Access Switch} & \textbf{Extended Node} (legacy/low-cost L2 switches OK!) & Full VXLAN-capable \textbf{Edge Node} (higher hardware spec) \\ \tabhline
      \textbf{L2 Loop Scope} & Small L2 access domain (STP/Eth-Trunk between Acc \& Agg) & \textbf{Zero STP} above Access port (full L3 ECMP everywhere!) \\ \tabhline
      \textbf{Auth / PEP Point} & Centralized on Agg Edge (or Auth on Acc, GW on Agg) & Closest to user at Access port (earliest threat blocking!) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Underlay vs Overlay Design Requirements}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Layer} & \hdrtext{Mandatory Planning Rules} \\
      \textbf{Underlay (Physical)} & L3 routed OSPF (Area 0) or IS-IS; \textbf{MTU $\ge 1550$ B} (recommend 1600+ / Jumbo) to carry +50B VXLAN without fragmentation; LoopBack0 \cmd{/32} for VTEP & EVPN peering! \\ \tabhline
      \textbf{Overlay (Virtual)} & Each business service = 1 \textbf{Virtual Network (VN)} (VRF + L3 VNI + BDs + Subnets); completely isolated by default (inter-VN traffic MUST pass through Firewall or Border!). \\ \tabhline
      \textbf{Default VN} & Reserved for \textbf{device management} (switches, APs, NCE-Campus communication) — isolated from user service VNs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [Virt2]: Automated Deployment — PnP, Underlay & VN Interworking
% ==============================================================================
\pageheader[12 Auto Deploy]{Campus Virtualization II: PnP Onboarding, Auto-Underlay \& VN Interworking}{Option 148 / RQC / CLI Onboarding, Auto-Underlay Resource Pools, Fabric Automation, VN-to-External \& Inter-VN Firewall Steering}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{iMaster NCE-Campus Automated Provisioning Pipeline (Day 1--2)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzVirtDeploy}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Three Ways Campus Devices Discover iMaster NCE-Campus (PnP)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Onboarding Method} & \hdrtext{Mechanism \& Exact Configuration Details} \\
      \textbf{1. DHCP Option 148} & Most common in enterprise campuses: DHCP server delivers ASCII string \cmd{agilemode=tradition-fit;agilemanage-mode=ip;agilemanage-domain=172.21.4.253;agilemanage-port=10020;} to enable NETCONF \& point switch to NCE! \\ \tabhline
      \textbf{2. Registration Query Center (RQC)} & For cloud/Internet-connected devices: device queries Huawei RQC URL via DNS $\to$ RQC maps device \textbf{ESN} to tenant's NCE-Campus IP/port! \\ \tabhline
      \textbf{3. Manual CLI / Web} & Pre-configure management IP, default route, and \cmd{netconf} $\to$ \cmd{source ip} + \cmd{callhome} controller IP/port 10020 (used in Lab 4 pre-config!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Auto-Underlay Resource Pools \& Fabric Automation}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Automation Pool} & \hdrtext{What iMaster NCE-Campus Auto-Allocates} \\
      \textbf{Fabric Global Pool} & Reserves VLAN IDs, BD IDs, L2/L3 VNI ranges, RD/RT pools, and BGP AS number (e.g., AS 65001) for all Overlay VNs. \\ \tabhline
      \textbf{Underlay Auto Pool} & Reserves interconnect \textbf{VLANs} (e.g., 4000--4090), \textbf{P2P \cmd{/30} subnets}, and \textbf{LoopBack0 \cmd{/32} IPs}; reads LLDP topology to push OSPF Area 0 + Vlanifs automatically! \\ \tabhline
      \textbf{Management VLAN} & Dedicated PnP management VLAN (e.g., VLAN 4094/100) kept untouched during underlay automation so NCE never loses NETCONF control! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{External Network Access \& Inter-VN Communication Models}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Interworking Mode} & \hdrtext{Routing Path \& Security Enforcement} \\
      \textbf{VN $\to$ External (WAN/DC)} & Border Node peers with egress AR/Firewall per VN (dedicated sub-IF / VLANIF bound to each VRF) using Static, OSPF, or EBGP; advertises \cmd{0/0} into Fabric via \textbf{EVPN Type 5}! \\ \tabhline
      \textbf{Inter-VN via Firewall} & \textbf{Recommended (Secure):} VN-A and VN-B remain isolated inside Fabric; Border sends traffic to external USG Firewall (separate security zones) for L4--L7 inspection! \\ \tabhline
      \textbf{Inter-VN Direct (Border)} & \textbf{VN Interworking Policy} on NCE-Campus leaks routes between VN-A and VN-B VRFs via RT import/export on Border (fast, no FW inspection). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [LMCamp]: Large & Medium Virtualized Campus Playbook (Lab 4)
% ==============================================================================
\pageheader[13 Large/Mid Lab 4]{Large \& Medium Virtualized Campus End-to-End Playbook (Lab 4)}{Complete Lab 4 Deployment Sequence: Pre-Config, Onboarding, Fabric/Underlay Auto, Overlay VNs, Free Mobility, WLAN \& Verification}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Lab 4 Virtualized Campus Topology (Border + Edge + Extended + AC)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzLabFourFlow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Lab 4 End-to-End 7-Stage Deployment Checklist (NCE-Campus GUI)}
  {%
    \hwTabStyle{7.1}{9.0}{1.32}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.85cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{NCE-Campus Stage} & \hdrtext{Key Actions Performed (Lab 4.2.2--4.2.8)} \\
      \textbf{1} & \textbf{Pre-Config \& Site} & Pre-configure management VLAN/IP + NETCONF callhome on CORE1, AGG1/2, ACC1/2; create Site \& onboard devices by ESN/model. \\ \tabhline
      \textbf{2} & \textbf{Fabric \& Underlay} & Configure Fabric Global Pool + Underlay Auto Pool; create VXLAN Fabric (CORE1 = Border/RR, AGG1/2 = Edge, ACC1/2 = Extended); run \textbf{Underlay Automation} (OSPF + LoopBack0). \\ \tabhline
      \textbf{3} & \textbf{External Network} & Bind CORE1 egress interface to AR1; configure shared/dedicated external network (OSPF/Static + DHCP Relay for user pools). \\ \tabhline
      \textbf{4} & \textbf{Overlay VNs} & Create VNs (e.g., \cmd{VN\_Office}, \cmd{VN\_Guest}), user subnets (auto-generates BD + L2/L3 VNI + Anycast \cmd{Vbdif} + EVPN), and bind ACC access ports! \\ \tabhline
      \textbf{5} & \textbf{Free Mobility} & Create Security Groups, Policy Control Matrix rules, and deploy Policy Enforcement on Edge/Border nodes. \\ \tabhline
      \textbf{6} & \textbf{Access Auth (NAC)} & Configure RADIUS/Portal templates, users, Auth/Authorization Rules (return SG + VN), and bind Auth Templates to Edge/Access ports. \\ \tabhline
      \textbf{7} & \textbf{Native AC WLAN} & Enable Native AC on CORE1, onboard Fit AP on ACC2 PoE, bind SSID to VN + Security Group + CAPWAP management VLAN! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{What NCE-Campus Auto-Delivers to Switches (Lab 4.5 Audit)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Switch Role} & \hdrtext{Auto-Generated VRP Config Blocks} \\
      \textbf{CORE1 (Border)} & OSPF underlay, \cmd{interface Nve1}, BGP EVPN RR (\cmd{reflect-client}), VRF + L3 VNI, external \cmd{Vlanif} to AR1, and \cmd{wlan} AC profiles + CAPWAP source! \\ \tabhline
      \textbf{AGG1 / AGG2 (Edge)} & OSPF underlay, \cmd{bridge-domain} + L2 VNI, \cmd{evpn vpn-instance}, \cmd{ip vpn-instance} + L3 VNI, Anycast \cmd{Vbdif} + \cmd{dhcp select relay}, \cmd{ucl-group} + RADIUS/Portal! \\ \tabhline
      \textbf{ACC1 / ACC2 (Ext)} & Access/Trunk VLANs, PoE power to AP, LLDP enabled, and optional Edge-port NAC auth pass-through / authentication profile! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[withdrawnred]{Lab 4 Verification \& Clean Teardown Order (Exam Trap!)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Check / Order} & \hdrtext{Mandatory Commands \& Dependency Sequence} \\
      \textbf{Verify Auth} & \cmd{display access-user} (check Dynamic VN / Security Group) + NCE \textbf{Terminal Authentication Logs}. \\ \tabhline
      \textbf{Verify Fabric} & \cmd{display vxlan tunnel} (State: \cmd{up}, Type: \cmd{dynamic}) $\vert$ \cmd{display bgp evpn all peer} $\vert$ \cmd{display ip routing-table vpn-instance <VN>}. \\ \tabhline
      \textbf{Reverse Teardown} & \trap{NCE enforces strict reverse dependency order when deleting:} Auth Rules $\to$ Log out Users $\to$ Policy Matrix/SGs $\to$ VN Interwork/VNs $\to$ Access Mgmt $\to$ External Net $\to$ Fabric $\to$ Resource Pools $\to$ Devices $\to$ Site! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase1() -> None:
    p = ROOT / "sec_campus_core.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    patches = [
        (
            "\\textbf{Scale (Users / NEs)} & \\textbf{Small}: $<200$ / $<25$ NEs\\\\\n"
            "      & \\textbf{Midsize}: $200$--$2000$ / $25$--$100$\\\\\n"
            "      & \\textbf{Large}: $>2000$ / $>100$ NEs",
            "\\textbf{Scale (Users / NEs)} & \\textbf{Small}: $<200$ / $<25$ NEs\\newline "
            "\\textbf{Midsize}: $200$--$2000$ / $25$--$100$\\newline "
            "\\textbf{Large}: $>2000$ / $>100$ NEs",
            "Fix Scale cell \\\\ -> \\newline (3-col tabularx)",
        ),
        (
            "Role in Campus & CloudCampus Integration",
            r"Role in Campus \& CloudCampus Integration",
            "Escape '&' in table header",
        ),
    ]
    for old, new, desc in patches:
        if old in txt:
            txt = txt.replace(old, new, 1)
            print(f" [OK] sec_campus_core.tex: {desc}")
        else:
            print(f" [SKIP] sec_campus_core.tex: already patched ({desc})")
    p.write_text(txt, encoding="utf-8", newline="\n")


def main() -> None:
    patch_phase1()
    files = {
        "macros_vxlan_virt.tex": MACROS_VXLAN_VIRT,
        "sec_vxlan_evpn.tex": SEC_VXLAN_EVPN,
        "sec_virt_campus.tex": SEC_VIRT_CAMPUS,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 07-13)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
