#!/usr/bin/env python3
"""
gen_arst_phase3.py — Phase 2 Hotfix + Phase 3 Final Production Sheets (Pages 14-20)
1. Fixes sec_ipv6_rt.tex:224 unescaped '&' and widens DAI/IPSG separation in macros_v6_eth.tex.
2. Populates final 7 sheets (Pages 14-20):
   - macros_mpls_ops.tex : 7 cached hw_tikz vector diagrams (MPLS, LDP, VPN, Ops, Cutover)
   - sec_mpls_vpn.tex    : P14 [MPLS], P15 [LDP], P16 [VPN1], P17 [VPN2]
   - sec_ops_mig.tex     : P18 [NetOM], P19 [Tshoot], P20 [Cutover]

Usage:
    cd ~/Projects/huawei/binders/hcip-arst
    python3 gen_arst_phase3.py
    make verify && make png-audit
"""

from pathlib import Path
import re

ROOT = Path.cwd()

NEW_DHCP_DAI_IPSG = r"""% ---- P13: DHCP Snooping + DAI + IPSG Unified Access Defense Pipeline ---------
\newcommand{\tikzDhcpDaiIpsg}{%
  \cachetikz{arst-dhcp-dai-ipsg}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Unified L2 Access Defense: DHCP Snooping $\to$ Binding Table $\to$ DAI \& IPSG}

      \node[hw dev, hw orange, minimum width=1.60cm, minimum height=0.62cm] (cli) at (1.02, 1.92) {Client / Rogue\hwSub{Untrusted Port}};
      \node[hw dev, hw blue, minimum width=2.05cm, minimum height=0.66cm] (sw) at (3.95, 1.92) {Access Switch\hwSub{DHCP Snooping}};
      \node[hw dev, hw green, minimum width=1.70cm, minimum height=0.62cm] (srv) at (6.90, 1.92) {Valid DHCP Srv\hwSub{Trusted Uplink}};

      % Binding Table Core (x = 8.70 .. 13.50)
      \node[hw box, hw violet, minimum width=4.70cm, minimum height=0.80cm] (bind) at (11.10, 2.12)
        {\textbf{DHCP Snooping Binding Table}\hwSub{IP $\vert$ MAC $\vert$ VLAN $\vert$ Port $\vert$ Lease}\hwSub{(+ Static \cmd{user-bind static} entries)}};

      % Consumers: DAI & IPSG (clean 0.30 cm separation)
      \node[hw box, hw red, minimum width=2.22cm, minimum height=0.62cm] (dai) at (9.86, 0.92)
        {\textbf{DAI (ARP Inspect)}\hwSub{Drops spoofed ARP}};
      \node[hw box, hw aqua, minimum width=2.22cm, minimum height=0.62cm] (ipsg) at (12.34, 0.92)
        {\textbf{IPSG (Source Guard)}\hwSub{Drops spoofed IP/MAC}};

      \draw[hw biarr, wireOrange] (cli.east) -- node[hw lbl, above=1pt, text=wireOrange] {Disc/Req} node[hw lbl, below=1pt, text=withdrawnred] {Drop Offer!} (sw.west);
      \draw[hw biarr, ceeGreen!80!black] (sw.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Trusted} (srv.west);
      \draw[hw dasharr, ceeViolet, line width=0.80pt] (sw.south) -- (3.95, 0.92) -- node[hw lbl, above=1pt, text=ceeViolet] {Snoops ACK $\to$ Builds Table} (dai.west);
      \draw[hw arr, ceeViolet] ([xshift=-1.24cm]bind.south) -- (dai.north);
      \draw[hw arr, ceeViolet] ([xshift=1.24cm]bind.south) -- (ipsg.north);

      \hwNoteStrip[hw green]{4.10, 0.34}{7.70cm}{\textbf{Golden Rule:} Untrusted ports DROP DHCP Offer/ACK/NAK; DAI validates ARP; IPSG validates IPv4/v6 data!}
    \end{tikzpicture}%
  }%
}"""

MACROS_MPLS_OPS = r"""% ==============================================================================
% macros_mpls_ops.tex — Shared hw_tikz Diagrams for Pages 14-20 (MPLS & Ops)
% ==============================================================================

% ---- P14: MPLS 32-Bit Shim Header & Push/Swap/Pop LSP Forwarding -------------
\newcommand{\tikzMplsShimLsp}{%
  \cachetikz{arst-mpls-shim-lsp}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: 32-Bit MPLS Shim Header
      \hwPane{0.00, 0.00}{6.75, 3.05}{wireBrown}{MPLS 32-Bit Shim Header (Layer 2.5: EtherType \cmd{0x8847})}

      \node[hw seg, hw blue, minimum width=2.45cm] (lb) at (1.42, 2.18) {Label (20 bits)\hwSub{0--1,048,575}};
      \node[hw seg, hw orange, minimum width=1.18cm] (ex) at (3.24, 2.18) {EXP (3b)\hwSub{QoS/TC}};
      \node[hw seg, hw red, minimum width=0.98cm] (sb) at (4.32, 2.18) {S (1b)\hwSub{BoS}};
      \node[hw seg, hw green, minimum width=1.55cm] (tl) at (5.58, 2.18) {TTL (8 bits)\hwSub{Loop Guard}};

      % Encapsulation placement strip
      \node[hw seg, hw muted, minimum width=1.40cm] (e1) at (1.02, 1.24) {L2 Header\hwSub{0x8847}};
      \node[hw seg, hw violet, minimum width=1.60cm] (e2) at (2.52, 1.24) {Outer Label\hwSub{S = 0 (LDP)}};
      \node[hw seg, hw aqua, minimum width=1.60cm] (e3) at (4.12, 1.24) {Inner Label\hwSub{S = 1 (VPN)}};
      \node[hw seg, hw blue, minimum width=1.50cm] (e4) at (5.67, 1.24) {IPv4/IPv6\hwSub{Payload}};

      \hwNoteStrip[hw yellow]{3.38, 0.38}{6.25cm}{\textbf{BoS Flag:} \cmd{S=1} marks bottom label (closest to IP); \cmd{S=0} means more labels follow.}

      % Right Pane: LSP Forwarding Operations (Push -> Swap -> Pop)
      \hwPane{7.05, 0.00}{13.80, 3.05}{ceeBlue}{MPLS Label Switched Path (LSP) Forwarding Operations}

      \node[hw dev, hw blue, minimum width=1.68cm, minimum height=0.66cm] (ing) at (8.10, 1.88) {Ingress LER\hwSub{FTN $\to$ NHLFE}\hwSub{\textbf{PUSH} Label}};
      \node[hw dev, hw violet, minimum width=1.68cm, minimum height=0.66cm] (trn) at (10.42, 1.88) {Transit LSR\hwSub{ILM $\to$ NHLFE}\hwSub{\textbf{SWAP} Label}};
      \node[hw dev, hw green, minimum width=1.68cm, minimum height=0.66cm] (egr) at (12.75, 1.88) {Egress LER\hwSub{ILM $\to$ IP FIB}\hwSub{\textbf{POP} Label}};

      \draw[hw arr, ceeBlue, line width=0.85pt] (ing.east) -- node[hw lbl, above=1pt, text=ceeBlue] {L=100} (trn.west);
      \draw[hw arr, ceeViolet, line width=0.85pt] (trn.east) -- node[hw lbl, above=1pt, text=ceeViolet] {L=200} (egr.west);

      \hwNoteStrip[hw blue]{10.42, 0.56}{6.25cm}{\textbf{Unidirectional LSP:} Return traffic needs a separate reverse LSP!\\Upstream \cmd{out-label} MUST match downstream \cmd{in-label}.}
    \end{tikzpicture}%
  }%
}

% ---- P15: LDP Label Mapping (DU) & Penultimate Hop Popping (PHP) -------------
\newcommand{\tikzLdpPhpFlow}{%
  \cachetikz{arst-ldp-php}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{MPLS LDP Downstream Unsolicited (DU) Label Distribution \& PHP (Label 3)}

      \node[hw dev, hw blue, minimum width=1.72cm, minimum height=0.62cm] (r1) at (1.18, 1.56) {R1 (Ingress)\hwSub{Push 1024}};
      \node[hw dev, hw violet, minimum width=1.72cm, minimum height=0.62cm] (r2) at (5.00, 1.56) {R2 (Transit)\hwSub{1024 $\to$ 1025}};
      \node[hw dev, hw orange, minimum width=1.82cm, minimum height=0.62cm] (r3) at (8.82, 1.56) {R3 (Penult.)\hwSub{1025 $\to$ \textbf{PHP Pop!}}};
      \node[hw dev, hw green, minimum width=1.78cm, minimum height=0.62cm] (r4) at (12.60, 1.56) {R4 (Egress)\hwSub{4.4.4.4/32 (IP)}};

      % Top: Control Plane LDP Label Mapping (Right -> Left)
      \draw[hw dasharr, ceeBlue, line width=0.80pt] ([yshift=0.18cm]r4.west) --
        node[hw lbl, above=1.5pt, text=withdrawnred] {LDP Map: \textbf{Label 3} (Imp-Null)} ([yshift=0.18cm]r3.east);
      \draw[hw dasharr, ceeBlue, line width=0.80pt] ([yshift=0.18cm]r3.west) --
        node[hw lbl, above=1.5pt, text=ceeBlue] {LDP Map: \textbf{Label 1025}} ([yshift=0.18cm]r2.east);
      \draw[hw dasharr, ceeBlue, line width=0.80pt] ([yshift=0.18cm]r2.west) --
        node[hw lbl, above=1.5pt, text=ceeBlue] {LDP Map: \textbf{Label 1024}} ([yshift=0.18cm]r1.east);

      % Bottom: Data Plane Forwarding (Left -> Right)
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] ([yshift=-0.18cm]r1.east) --
        node[hw lbl, below=1.5pt, text=ceeGreen!80!black] {[1024 $\vert$ IP]} ([yshift=-0.18cm]r2.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] ([yshift=-0.18cm]r2.east) --
        node[hw lbl, below=1.5pt, text=ceeGreen!80!black] {[1025 $\vert$ IP]} ([yshift=-0.18cm]r3.west);
      \draw[hw arr, wireOrange, line width=0.95pt] ([yshift=-0.18cm]r3.east) --
        node[hw lbl, below=1.5pt, text=wireOrange] {Pure IP (Popped!)} ([yshift=-0.18cm]r4.west);

      \hwNoteStrip[hw yellow]{6.90, 0.34}{13.20cm}{\textbf{PHP Benefit:} Egress R4 performs only \textbf{1 IP FIB lookup} (instead of LFIB + FIB). Use \textbf{Label 0 (Explicit Null)} to preserve QoS EXP bits!}
    \end{tikzpicture}%
  }%
}

% ---- P16: BGP/MPLS IP VPN Control Plane (VPNv4) & 2-Label Data Plane ---------
\newcommand{\tikzMplsVpnStack}{%
  \cachetikz{arst-mpls-vpn-stack}{%
    \begin{tikzpicture}[hw pic]
      \hwZone{ceeBlue}{2.42, 0.62}{11.38, 3.05}{ISP MPLS Backbone (IGP + LDP Outer LSP + MP-IBGP VPNv4 Between PEs)}

      \node[hw dev, hw orange, minimum width=1.48cm, minimum height=0.62cm] (ce1) at (1.02, 1.48) {CE1 (Site 1)\hwSub{10.1.1.0/24}};
      \node[hw dev, hw blue, minimum width=1.58cm, minimum height=0.66cm] (pe1) at (3.55, 1.48) {PE1 (VRF A)\hwSub{RD+RT+Push 2L}};
      \node[hw dev, hw muted, minimum width=1.55cm, minimum height=0.62cm] (p1) at (6.90, 1.48) {P (Core LSR)\hwSub{BGP-Free / PHP}};
      \node[hw dev, hw blue, minimum width=1.58cm, minimum height=0.66cm] (pe2) at (10.25, 1.48) {PE2 (VRF A)\hwSub{Pop Inner$\to$CE2}};
      \node[hw dev, hw orange, minimum width=1.48cm, minimum height=0.62cm] (ce2) at (12.78, 1.48) {CE2 (Site 2)\hwSub{10.1.2.0/24}};

      % Control Plane: MP-IBGP VPNv4 arc
      \draw[hw dasharr, ceeViolet, line width=0.85pt] (pe2.north) -- (10.25, 2.46) -- (3.55, 2.46) -- (pe1.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (6.90, 2.46) {MP-IBGP VPNv4: RD + Export RT + Inner Label 1027};

      % Data Plane: Left -> Right (2-label stack)
      \draw[hw arr, wireOrange, line width=0.85pt] (ce1.east) -- node[hw lbl, above=1pt, text=wireOrange] {IPv4} (pe1.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (pe1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {LDP 1024} node[hw lbl, below=1pt, text=ceeViolet] {VPN 1027} (p1.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (p1.east) -- node[hw lbl, above=1pt, text=wireOrange] {PHP Pop} node[hw lbl, below=1pt, text=ceeViolet] {VPN 1027} (pe2.west);
      \draw[hw arr, wireOrange, line width=0.85pt] (pe2.east) -- node[hw lbl, above=1pt, text=wireOrange] {IPv4} (ce2.west);

      \hwNoteStrip[hw violet]{6.90, 0.24}{13.20cm}{\textbf{Two-Label Stack:} \textbf{Outer Label (LDP)} tunnels across BGP-free P core $\vert$ \textbf{Inner Label (MP-BGP)} identifies egress VRF on PE2!}
    \end{tikzpicture}%
  }%
}

% ---- P17: Hub & Spoke RT Topology + OSPF Sham-Link Backdoor Fix --------------
\newcommand{\tikzVpnHubSpokeOspf}{%
  \cachetikz{arst-vpn-hub-sham}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Hub & Spoke 2-VRF RT Flow
      \hwPane{0.00, 0.00}{6.75, 3.05}{ceeViolet}{Hub \& Spoke VPN (2-VRF Hub-PE Forces Spoke$\to$Hub$\to$Spoke)}

      \node[hw dev, hw orange, minimum width=1.40cm, minimum height=0.52cm] (sp1) at (0.95, 2.24) {Spoke-1 PE\hwSub{Exp 1:1 / Imp 2:2}};
      \node[hw dev, hw orange, minimum width=1.40cm, minimum height=0.52cm] (sp2) at (0.95, 1.16) {Spoke-2 PE\hwSub{Exp 1:1 / Imp 2:2}};
      \node[hw box, hw blue, minimum width=1.72cm, minimum height=0.54cm] (hin) at (3.45, 2.24) {\textbf{Hub VRF\_in}\hwSub{Imp RT 1:1}};
      \node[hw box, hw green, minimum width=1.72cm, minimum height=0.54cm] (hout) at (3.45, 1.16) {\textbf{Hub VRF\_out}\hwSub{Exp RT 2:2}};
      \node[hw dev, hw red, minimum width=1.35cm, minimum height=0.88cm] (hce) at (5.80, 1.70) {Hub-CE\hwSub{Firewall /}\hwSub{Inspect}};

      \draw[hw arr, ceeBlue] (sp1.east) -- (hin.west);
      \draw[hw arr, ceeBlue] (sp2.north east) -- (hin.south west);
      \draw[hw arr, ceeBlue] (hin.east) -- (hce.north west);
      \draw[hw arr, ceeGreen!80!black] (hce.south west) -- (hout.east);
      \draw[hw arr, ceeGreen!80!black] (hout.west) -- (sp2.east);

      \hwNoteStrip[hw violet]{3.38, 0.34}{6.25cm}{Spokes NEVER import \cmd{1:1} $\Rightarrow$ all inter-spoke traffic hits Hub-CE!}

      % Right Pane: OSPF Sham-Link Over MPLS Backbone
      \hwPane{7.05, 0.00}{13.80, 3.05}{ceeGreen!85!black}{OSPF Sham-Link (Prefers MPLS Backbone Over CE Backdoor)}

      \node[hw dev, hw blue, minimum width=1.36cm, minimum height=0.56cm] (ope1) at (8.25, 2.22) {PE1\hwSub{Loop /32}};
      \node[hw dev, hw blue, minimum width=1.36cm, minimum height=0.56cm] (ope2) at (12.60, 2.22) {PE2\hwSub{Loop /32}};
      \node[hw dev, hw orange, minimum width=1.36cm, minimum height=0.56cm] (oce1) at (8.25, 1.08) {CE1\hwSub{Area 0}};
      \node[hw dev, hw orange, minimum width=1.36cm, minimum height=0.56cm] (oce2) at (12.60, 1.08) {CE2\hwSub{Area 0}};

      \draw[hw biarr, ceeGreen!80!black, line width=1.0pt] (ope1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {OSPF Sham-Link (Intra-Area!)} (ope2.west);
      \draw[hw link, ceeBlue] (ope1.south) -- (oce1.north);
      \draw[hw link, ceeBlue] (ope2.south) -- (oce2.north);
      \draw[hw dasharr, withdrawnred] (oce1.east) -- node[hw lbl, below=1pt, text=withdrawnred] {Slow Backdoor (Backup Only)} (oce2.west);

      \hwNoteStrip[hw green]{10.42, 0.34}{6.25cm}{Without Sham-Link, OSPF T1 (Backdoor) beats T3 (MPLS)! Sham-Link creates T1 across MPLS.}
    \end{tikzpicture}%
  }%
}

% ---- P18: Huawei Info-Center Pipeline (Sources -> Channels -> Targets) -------
\newcommand{\tikzInfoCenterFlow}{%
  \cachetikz{arst-infocenter-flow}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Huawei Info-Center Architecture: Sources $\to$ Severity Filter (0--7) $\to$ 10 Channels $\to$ Outputs}

      \node[hw box, hw blue, minimum width=2.45cm, minimum height=1.35cm] (src) at (1.55, 1.72)
        {\textbf{Info Sources}\hwSub{OSPF / BGP / LDP}\hwSub{IFNET / DEV / SEC}\hwSub{Logs, Traps, Debug}};
      \node[hw box, hw orange, minimum width=2.35cm, minimum height=1.35cm] (sev) at (4.85, 1.72)
        {\textbf{Severity Filter}\hwSub{0 Emerg $\to$ 3 Err}\hwSub{4 Warn $\to$ 5 Notif}\hwSub{6 Info $\to$ 7 Debug}};
      \node[hw box, hw violet, minimum width=2.65cm, minimum height=1.35cm] (ch) at (8.35, 1.72)
        {\textbf{10 Channels (0--9)}\hwSub{Ch 0: Console $\vert$ Ch 1: VTY}\hwSub{Ch 2: Loghost $\vert$ Ch 3: Trapbuf}\hwSub{Ch 4: Logbuf $\vert$ Ch 5: SNMP}};
      \node[hw box, hw green, minimum width=2.75cm, minimum height=1.35cm] (dst) at (12.10, 1.72)
        {\textbf{Output Targets}\hwSub{Syslog Server (UDP 514)}\hwSub{NMS Traps (UDP 162)}\hwSub{Flash \cmd{logfile} / Terminal}};

      \draw[hw arr, ceeBlue] (src.east) -- (sev.west);
      \draw[hw arr, wireOrange] (sev.east) -- (ch.west);
      \draw[hw arr, ceeViolet] (ch.east) -- (dst.west);

      \hwNoteStrip[hw blue]{6.90, 0.38}{13.20cm}{\textbf{Exam Rule:} Lower severity number = HIGHER urgency (0 = Emergencies, 7 = Debugging). Setting level \cmd{warning (4)} outputs levels \textbf{0--4}!}
    \end{tikzpicture}%
  }%
}

% ---- P19: 7-Step Structured Troubleshooting Workflow -------------------------
\newcommand{\tikzTshootWorkflow}{%
  \cachetikz{arst-tshoot-flow}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Huawei 7-Step Structured Network Troubleshooting Lifecycle}

      \node[hw step, hw blue, minimum width=1.62cm, minimum height=0.88cm] (s1) at (1.06, 1.78) {\textbf{1. Report}\hwSub{Fault Ticket}\hwSub{Impact Scope}};
      \node[hw step, hw aqua, minimum width=1.62cm, minimum height=0.88cm] (s2) at (3.00, 1.78) {\textbf{2. Collect}\hwSub{Logs, Alarms}\hwSub{Topology/Cfg}};
      \node[hw step, hw violet, minimum width=1.62cm, minimum height=0.88cm] (s3) at (4.94, 1.78) {\textbf{3. Isolate}\hwSub{Pinpoint Fault}\hwSub{Domain/Layer}};
      \node[hw step, hw orange, minimum width=1.62cm, minimum height=0.88cm] (s4) at (6.88, 1.78) {\textbf{4. List Causes}\hwSub{Rank by Prob.}\hwSub{Divide-Conq.}};
      \node[hw step, hw red, minimum width=1.62cm, minimum height=0.88cm] (s5) at (8.82, 1.78) {\textbf{5. Test/Fix}\hwSub{1 Change/Time}\hwSub{Keep Backup}};
      \node[hw step, hw green, minimum width=1.62cm, minimum height=0.88cm] (s6) at (10.76, 1.78) {\textbf{6. Verify}\hwSub{Ping/Tracert}\hwSub{Service SLA}};
      \node[hw step, hw dark, minimum width=1.62cm, minimum height=0.88cm] (s7) at (12.70, 1.78) {\textbf{7. Document}\hwSub{Root Cause}\hwSub{Close Case}};

      \draw[hw arr] (s1.east) -- (s2.west);
      \draw[hw arr] (s2.east) -- (s3.west);
      \draw[hw arr] (s3.east) -- (s4.west);
      \draw[hw arr] (s4.east) -- (s5.west);
      \draw[hw arr] (s5.east) -- (s6.west);
      \draw[hw arr] (s6.east) -- (s7.west);

      \draw[hw dasharr, withdrawnred, line width=0.75pt] (s6.south) -- (10.76, 0.96) -- (6.88, 0.96) -- (s4.south);
      \node[hw lbl, text=withdrawnred] at (8.82, 0.80) {Not Resolved? Roll back test \& try next cause!};

      \hwNoteStrip[hw red]{6.90, 0.30}{13.20cm}{\textbf{Golden Rule:} Always save \cmd{display diagnostic-information} BEFORE rebooting or clearing sessions!}
    \end{tikzpicture}%
  }%
}

% ---- P20: Network Cutover 3-Phase Lifecycle & Rollback Gate ------------------
\newcommand{\tikzCutoverLifecycle}{%
  \cachetikz{arst-cutover-life}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Enterprise Network Cutover (Migration) 3-Phase Lifecycle \& Rollback Gate}

      \node[hw box, hw blue, minimum width=3.15cm, minimum height=1.28cm] (pre) at (1.92, 1.74)
        {\textbf{1. Pre-Cutover (Prep)}\hwSub{Survey \& Risk Assessment}\hwSub{Draft Impl + Rollback Plan}\hwSub{Lab Test \& Window Sign-Off}};
      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.28cm] (mid) at (5.58, 1.74)
        {\textbf{2. Mid-Cutover (Exec)}\hwSub{Snapshot Pre-State \& Backup}\hwSub{Hardware / CLI Cutover}\hwSub{Check Peers, Routes, Traffic}};
      \node[hw dec, minimum width=1.85cm, minimum height=1.10cm] (gate) at (8.60, 1.74)
        {\textbf{Verify Gate}\hwSub{Services OK}\hwSub{Within SLA?}};
      \node[hw box, hw green, minimum width=3.10cm, minimum height=1.28cm] (post) at (11.90, 1.74)
        {\textbf{3. Post-Cutover (Close)}\hwSub{24--72h Live Observation}\hwSub{Update As-Built Docs}\hwSub{Acceptance \& Summary}};

      \draw[hw arr, ceeBlue] (pre.east) -- (mid.west);
      \draw[hw arr, wireOrange] (mid.east) -- (gate.west);
      \draw[hw arr, ceeGreen!80!black] (gate.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Pass} (post.west);

      \draw[hw dasharr, withdrawnred, line width=0.85pt] (gate.south) -- (8.60, 0.80) -- (5.58, 0.80) -- (mid.south);
      \node[hw lbl, text=withdrawnred] at (7.09, 0.64) {Fail / Time Overrun $\to$ Execute Rollback Plan!};

      \hwNoteStrip[hw green]{6.90, 0.24}{13.20cm}{\textbf{Mandatory Cutover Discipline:} NEVER cut over without a pre-tested \textbf{Rollback Plan}, pre-cutover config backups, and rollback deadline!}
    \end{tikzpicture}%
  }%
}
"""

SEC_MPLS_VPN = r"""% ==============================================================================
% sec_mpls_vpn.tex — Pages 14-17 [MPLS, LDP, VPN1, VPN2]: MPLS & BGP/MPLS VPN
% ==============================================================================

% ==============================================================================
% PAGE 14 [MPLS]: MPLS Fundamentals, 32-Bit Shim Header, Tables & Static LSP
% ==============================================================================
\pageheader[14 MPLS Core \& LSP]{MPLS Technology I: Architecture, 32-Bit Shim Header, Tables \& Static LSP}{Label Space (0--15 Reserved), Control vs Forwarding Plane (LIB/LFIB/FTN/ILM/NHLFE), TTL Modes \& Static LSP VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{MPLS 32-Bit Shim Header \& Push / Swap / Pop LSP Pipeline}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMplsShimLsp}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{MPLS Label Space \& Critical Reserved Labels (0--15)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{1.85cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Label Value} & \hdrtext{Assignment / Name} & \hdrtext{Operational Meaning (RFC 3032)} \\
      \textbf{0} / \textbf{2} & \textbf{IPv4 / IPv6 Explicit Null} & Preserves QoS EXP bits to Egress LER (Egress pops 0/2 and does IP lookup). \\ \tabhline
      \textbf{1} & \textbf{Router Alert Label} & Forces transit LSR to punt packet to CPU for local inspection (cannot be BoS). \\ \tabhline
      \textbf{3} & \textbf{Implicit Null (PHP)} & Advertised by Egress LER only (NEVER put on wire!): instructs penultimate LSR to POP! \\ \tabhline
      \textbf{16--1023} & \textbf{Static LSP / CR-LSP} & Manually allocated static MPLS labels on Huawei VRP. \\ \tabhline
      \textbf{1024--1048575} & \textbf{Dynamic (LDP / MP-BGP)} & Dynamically allocated by LDP, RSVP-TE, and MP-BGP (VPNv4). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{MPLS Forwarding Tables (FTN, NHLFE, ILM) \& TTL Modes}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Table / Mode} & \hdrtext{Exact Function on LER / LSR} \\
      \textbf{FEC} & Forwarding Equivalence Class: packets forwarded identically over an LSP (e.g., same IP prefix). \\ \tabhline
      \textbf{FTN} & \textbf{FEC-to-NHLFE} (Ingress LER only): maps unlabeled IP prefix (when FIB \cmd{TunnelID != 0x0}) to NHLFE. \\ \tabhline
      \textbf{ILM} & \textbf{Incoming Label Map} (Transit \& Egress): maps incoming label $\to$ NHLFE (Swap or Pop). \\ \tabhline
      \textbf{NHLFE} & Next Hop Label Forwarding Entry: stores TunnelID, Out-IF, Next-Hop, Out-Label \& Operation (Push/Swap/Pop). \\ \tabhline
      \textbf{TTL: Uniform (Def)} & Copies IP TTL $\to$ MPLS TTL on Push, decrements per hop, copies MPLS TTL back $\to$ IP TTL on Pop (exposes MPLS hops to \cmd{tracert}). \\ \tabhline
      \textbf{TTL: Pipe} & Sets MPLS TTL=255 on Push; IP TTL decrements only at Ingress/Egress (hides ISP core hops!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Static LSP Configuration Playbook (\cmd{in-label} = \cmd{out-label})}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{LSR Role} & \hdrtext{Huawei VRP Static LSP CLI} \\
      \textbf{Global / IF} & \cmd{mpls lsr-id 1.1.1.1} $\to$ \cmd{mpls} $\vert$ \cmd{[IF] mpls} \\ \tabhline
      \textbf{Ingress} & \cmd{static-lsp ingress TO\_R3 destination 3.3.3.3 32 nexthop 10.1.12.2 out-label 100} \\ \tabhline
      \textbf{Transit} & \cmd{static-lsp transit TO\_R3 incoming-interface GE0/0/0 in-label 100 nexthop 10.1.23.3 out-label 200} \\ \tabhline
      \textbf{Egress} & \cmd{static-lsp egress TO\_R3 incoming-interface GE0/0/0 in-label 200} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [LDP]: MPLS LDP Architecture, Modes, PHP & VRP CLI
% ==============================================================================
\pageheader[15 MPLS LDP Engine]{MPLS Technology II: LDP Session Mechanics, Label Modes \& PHP}{UDP/TCP 646 Discovery \& Session FSM, DU/DoD, Ordered/Independent, Liberal/Conservative, PHP \& Huawei VRP LDP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{LDP Downstream Unsolicited (DU) Label Mapping \& PHP (Label 3)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzLdpPhpFlow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{LDP Discovery, Session Establishment (Port 646) \& Timers}
  {%
    \hwTabStyle{7.2}{9.2}{1.34}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{LDP Phase} & \hdrtext{Ports, Role Election \& Default Timers} \\
      \textbf{1. Basic Discovery} & Directly connected peers send \textbf{Link Hello} (UDP \textbf{646} to \cmd{224.0.0.2}). Hello = \textbf{5\,s}, Hold = \textbf{15\,s}. \\ \tabhline
      \textbf{1b. Ext. Discovery} & Non-direct peers send unicast \textbf{Targeted Hello} (UDP \textbf{646}). Hello = \textbf{15\,s}, Hold = \textbf{45\,s}. \\ \tabhline
      \textbf{2. TCP Setup} & Peer with the \textbf{LARGEST Transport Address} (default = \cmd{mpls lsr-id}) acts as \textbf{Active} and initiates \textbf{TCP 646} to Passive peer! \\ \tabhline
      \textbf{3. Session FSM} & \textbf{Non-Existent} $\to$ \textbf{Initialized} (Active sends \cmd{Initialization}) $\to$ \textbf{OpenSent / OpenRec} $\to$ \textbf{Operational} (after Keepalive exchange; KA = \textbf{15\,s}, Hold = \textbf{45\,s}). \\ \tabhline
      \textbf{4. LSP Trigger Trap} & Huawei default triggers LDP LSPs ONLY for \textbf{/32 host routes} (e.g., Loopback0)! Change via \cmd{[mpls] lsp-trigger all}. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{LDP Label Management Modes (Huawei Defaults Bolded!)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{2.70cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Policy} & \hdrtext{Huawei Default} & \hdrtext{Alternative \& Trade-Off} \\
      \textbf{Distribution} & \textbf{DU} (Downstream Unsolicited) & \textbf{DoD} (Downstream on Demand): upstream explicitly sends Label Request first. \\ \tabhline
      \textbf{Control} & \textbf{Ordered} (waits for downstream label or egress) & \textbf{Independent}: LSR advertises label immediately without waiting for downstream (faster, risk of transient blackhole). \\ \tabhline
      \textbf{Retention} & \textbf{Liberal} (keeps ALL received peer labels) & \textbf{Conservative}: keeps only optimal next-hop label (saves RAM, slower convergence). \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{PHP Control CLI: \normalfont Default on Huawei is \cmd{label advertise implicit-null} (Label 3). Switch to \cmd{explicit-null} (Label 0) to keep EXP QoS bits, or \cmd{non-null} to disable PHP!}

  \vspace{6pt}
  \sectitle[ceeGreen]{Huawei VRP MPLS LDP Configuration \& Verification CLI}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Task} & \hdrtext{Exact VRP Commands} \\
      \textbf{1. Global LDP} & \cmd{mpls lsr-id 10.10.10.1} (\textbf{MUST be /32 reachable in IGP!})\\
      & \cmd{mpls} $\to$ \cmd{mpls ldp} \\ \tabhline
      \textbf{2. Interface LDP} & \cmd{[GE0/0/1] mpls} $\to$ \cmd{mpls ldp} \\ \tabhline
      \textbf{3. Remote Peer} & \cmd{mpls ldp remote-peer R4} $\to$ \cmd{remote-ip 10.10.10.4} \\ \tabhline
      \textbf{4. Verify} & \cmd{display mpls ldp peer} $\vert$ \cmd{display mpls ldp session} (\cmd{Operational}) $\vert$ \cmd{display mpls lsp [verbose]} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [VPN1]: BGP/MPLS IP VPN Core Architecture & 2-Label Forwarding
% ==============================================================================
\pageheader[16 MPLS VPN Core]{MPLS Technology III: BGP/MPLS IP VPN Architecture \& Two-Label Data Plane}{PE/P/CE Roles, VRF Isolation, RD (96-Bit VPNv4) vs RT (Extended Community), MP-IBGP Control Plane \& Lab 6 VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{BGP/MPLS IP VPN: MP-IBGP VPNv4 Control Plane \& 2-Label Data Plane}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMplsVpnStack}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core BGP/MPLS IP VPN Concepts (RD vs RT — Exam Favorite!)}
  {%
    \hwTabStyle{7.2}{9.2}{1.34}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Component} & \hdrtext{Exact Role, Bit Length \& Distinction} \\
      \textbf{VRF (VPN-Instance)} & Virtual Routing \& Forwarding table on PE: isolates per-customer RIB, FIB, LFIB, interfaces, and routing processes. \\ \tabhline
      \textbf{RD (64-bit)} & \textbf{Route Distinguisher} (\cmd{ASN:nn} or \cmd{IP:nn}): prepended to 32-bit IPv4 prefix $\to$ globally unique \textbf{96-bit VPNv4} prefix! Solves overlapping customer IP space (\textbf{NOT} for route policy!). \\ \tabhline
      \textbf{RT (64-bit Ext-Comm)} & \textbf{Route Target}: controls route sharing \& VPN topology! PE1 tags routes with \textbf{Export RT}; PE2 imports into a VRF ONLY if \textbf{Export RT matches Import RT}! \\ \tabhline
      \textbf{2-Label Forwarding} & \textbf{Outer Label (LDP/TE)}: guides packet across BGP-free P core to egress PE2 (PHP-popped before PE2). \textbf{Inner Label (MP-BGP)}: tells PE2 which VRF/CE to forward the IPv4 packet to! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{End-to-End Packet & Route Flow Checklist}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Phase} & \hdrtext{Exact Sequence (CE1 $\to$ PE1 $\to$ P $\to$ PE2 $\to$ CE2)} \\
      \textbf{1. Underlay} & IGP (OSPF/IS-IS) advertises PE/P LoopBack0 \cmd{/32} routes; LDP establishes outer LSPs between PE1 \& PE2. \\ \tabhline
      \textbf{2. VPNv4 Adv} & CE2 advertises \cmd{10.1.2.0/24} to PE2 $\to$ PE2 adds RD + Export RT + allocates Inner Label (e.g., \cmd{1027}) $\to$ sends MP-IBGP VPNv4 Update to PE1. \\ \tabhline
      \textbf{3. VRF Import} & PE1 matches RT $\to$ installs \cmd{10.1.2.0/24} in VRF-A with Next-Hop PE2 + Inner Label \cmd{1027} + Outer LDP TunnelID $\to$ advertises IPv4 to CE1. \\ \tabhline
      \textbf{4. Data Plane} & PE1 pushes \textbf{Inner 1027} then \textbf{Outer LDP} $\to$ P swaps/PHPs Outer $\to$ PE2 pops \textbf{Inner 1027} $\to$ sends pure IPv4 to CE2! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Huawei VRP BGP/MPLS IP VPN CLI Playbook (Lab 6)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Block} & \hdrtext{Exact VRP Configuration on PE1} \\
      \textbf{1. VRF + RD/RT} & \cmd{ip vpn-instance VPNA} $\to$ \cmd{ipv4-family}\\
      & \cmd{route-distinguisher 100:1} $\vert$ \cmd{vpn-target 100:1 both} \\ \tabhline
      \textbf{2. Bind CE IF} & \cmd{[GE0/0/1] ip binding vpn-instance VPNA} (\textbf{BEFORE IP!})\\
      & \cmd{ip address 10.1.1.2 24} \\ \tabhline
      \textbf{3. MP-IBGP + CE} & \cmd{bgp 100} $\to$ \cmd{ipv4-family vpnv4} $\to$ \cmd{peer 4.4.4.4 enable}\\
      & \cmd{ipv4-family vpn-instance VPNA} $\to$ \cmd{peer 10.1.1.1 as-number 65001} \\ \tabhline
      \textbf{4. Verify} & \cmd{display bgp vpnv4 all routing-table [label]} $\vert$ \cmd{ping -vpn-instance VPNA 10.1.2.1} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 17 [VPN2]: VPN Topologies (Hub-Spoke) & PE-CE OSPF Extensions
% ==============================================================================
\pageheader[17 VPN Deploy/OSPF]{MPLS Technology IV: VPN Topologies (Intranet / Extranet / Hub-Spoke) \& OSPF VPN}{Route-Target Matrix, Hub-and-Spoke 2-VRF Design, OSPF Domain-ID, DN-Bit / Route-Tag Anti-Loop \& Sham-Link CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Hub \& Spoke 2-VRF RT Architecture \& OSPF Sham-Link Fix}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzVpnHubSpokeOspf}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{VPN Networking Topologies via Route-Target (RT) Design}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{2.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Topology} & \hdrtext{RT Export / Import Plan} & \hdrtext{Operational Behavior} \\
      \textbf{Intranet} (Mesh) & All sites: Exp \cmd{100:1}, Imp \cmd{100:1} & Full any-to-any reachability within one customer VPN. \\ \tabhline
      \textbf{Extranet} (Shared) & VPN-A: Imp \cmd{100:1} + \cmd{100:3}; Shared Server: Exp \cmd{100:3} & Selective cross-VPN access (e.g., partner/central servers) without merging full VPNs. \\ \tabhline
      \textbf{Hub \& Spoke} & Spokes: Exp \cmd{1:1}, Imp \cmd{2:2}; Hub-PE: \cmd{VRF\_in} Imp \cmd{1:1}, \cmd{VRF\_out} Exp \cmd{2:2} & Forces ALL Spoke-to-Spoke traffic through Hub-CE (central firewall/inspection). \trap{If EBGP PE-CE, Hub-PE needs \cmd{peer <CE> allow-as-loop}!} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{OSPF PE-CE Extensions: Superbackbone, Domain-ID \& Anti-Loop}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{OSPF VPN Feature} & \hdrtext{Exact Mechanism \& Exam Rules} \\
      \textbf{MPLS Superbackbone} & Treats the MPLS VPN backbone as a layer ABOVE OSPF Area 0; PE routers act like ABRs translating MP-BGP VPNv4 routes back into OSPF LSAs. \\ \tabhline
      \textbf{Domain-ID} & Carried in BGP Extended Community (default = OSPF Process ID): \textbf{Same Domain-ID} on PE1 \& PE2 $\Rightarrow$ intra/inter-area routes advertised as \textbf{Type 3 LSAs}! \textbf{Different Domain-ID} $\Rightarrow$ \textbf{Type 5 LSAs}. \\ \tabhline
      \textbf{DN-Bit (Anti-Loop)} & PE sets \textbf{DN=1} in Options of Type 3/5/7 LSAs sent to CE. If another PE receives an LSA with DN=1 from a dual-homed CE, it \textbf{ignores it in SPF} (prevents PE$\to$CE$\to$PE loops!). \\ \tabhline
      \textbf{VPN Route-Tag} & 32-bit tag (`0xD000` + BGP AS) set on Type 5/7 LSAs for legacy/RFC compatibility: PE ignores incoming Type 5/7 matching its own VPN Route-Tag. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{OSPF Sham-Link Configuration CLI}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Huawei VRP Sham-Link Commands} \\
      \textbf{1. Endpoint Loop} & Create \cmd{LoopBack10} bound to VRF (\cmd{/32}); advertise via \textbf{MP-BGP ONLY} (do NOT advertise into PE-CE OSPF!). \\ \tabhline
      \textbf{2. Create Sham} & \cmd{[ospf-100-area-0] sham-link 11.1.1.1 22.2.2.2 [cost 1]} \\ \tabhline
      \textbf{3. Verify} & \cmd{display ospf 100 sham-link} (State: \cmd{P-2-P}, beats backdoor!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_OPS_MIG = r"""% ==============================================================================
% sec_ops_mig.tex — Pages 18-20 [NetOM, Tshoot, Cutover]: O&M, Tshoot & Cutover
% ==============================================================================

% ==============================================================================
% PAGE 18 [NetOM]: Network O&M — Routine Inspection, Info-Center & Active Tools
% ==============================================================================
\pageheader[18 Network O\&M]{Network O\&M: Routine Inspection, Huawei Info-Center \& Diagnostic Tools}{Daily/Weekly/Monthly Inspection KPIs, Info-Center 10 Channels \& Severity Levels 0--7, NQA, Port Mirroring \& VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Huawei Info-Center Architecture (Sources $\to$ Severity $\to$ 10 Channels)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzInfoCenterFlow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{Info-Center 8 Severity Levels (0--7) \& Default Channel Mapping}
  {%
    \hwTabStyle{7.1}{9.1}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.85cm} M{2.05cm} M{2.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Lvl} & \hdrtext{Severity Name} & \hdrtext{Meaning / Example} & \hdrtext{Default Info-Center Channels} \\
      \textbf{0} & \textbf{Emergencies} & System unusable / crash & \textbf{Ch 0}: \cmd{console} (Console terminal) \\ \tabhline
      \textbf{1} & \textbf{Alerts} & Immediate action required & \textbf{Ch 1}: \cmd{monitor} (VTY Telnet/SSH) \\ \tabhline
      \textbf{2} & \textbf{Critical} & Critical hardware/fan/PSU & \textbf{Ch 2}: \cmd{loghost} (Syslog UDP 514) \\ \tabhline
      \textbf{3} & \textbf{Errors} & Non-urgent error condition & \textbf{Ch 3}: \cmd{trapbuffer} (RAM trap buffer) \\ \tabhline
      \textbf{4} & \textbf{Warnings} & Warning (e.g., threshold) & \textbf{Ch 4}: \cmd{logbuffer} (RAM log buffer) \\ \tabhline
      \textbf{5} & \textbf{Notifications} & Normal but significant (IF Up) & \textbf{Ch 5}: \cmd{snmpagent} (SNMP Trap UDP 162) \\ \tabhline
      \textbf{6--7} & \textbf{Info / Debug} & Normal info / Debug traces & \textbf{Ch 6--9}: Custom / Flash \cmd{logfile} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Routine Network Maintenance Inspection Checklist}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Audit Domain} & \hdrtext{Key Metrics \& Huawei VRP Inspection Commands} \\
      \textbf{Hardware \& Env} & Fans, power supplies, board temps, optical power:\\
      & \cmd{display device} $\vert$ \cmd{display environment} $\vert$ \cmd{display transceiver verbose} \\ \tabhline
      \textbf{CPU \& Memory} & Baseline CPU $<70\%$, Memory $<80\%$:\\
      & \cmd{display health} $\vert$ \cmd{display cpu-usage} $\vert$ \cmd{display memory-usage} \\ \tabhline
      \textbf{Interfaces \& L2} & CRC/input errors, flapping, STP topology changes:\\
      & \cmd{display interface brief} $\vert$ \cmd{display stp brief} $\vert$ \cmd{display eth-trunk} \\ \tabhline
      \textbf{Protocols \& Logs} & Neighbor states, alarms, config backup:\\
      & \cmd{display alarm active} $\vert$ \cmd{display logbuffer} $\vert$ \cmd{display trapbuffer} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Info-Center, NQA \& Port Mirroring VRP CLI}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{O\&M Tool} & \hdrtext{Essential Huawei VRP Commands} \\
      \textbf{Syslog Server} & \cmd{info-center enable} $\vert$ \cmd{info-center loghost 10.1.1.99}\\
      & \cmd{info-center source default channel loghost log level warning} \\ \tabhline
      \textbf{VTY Terminal} & \cmd{<R1> terminal monitor} + \cmd{terminal logging} (or \cmd{debugging}) \\ \tabhline
      \textbf{NQA + Track} & \cmd{nqa test-instance admin icmp1} $\to$ \cmd{test-type icmp} $\to$ \cmd{destination-address ipv4 10.1.2.2} $\to$ \cmd{start now}\\
      & Bind static route: \cmd{ip route-static 0.0.0.0 0 10.1.12.2 track nqa admin icmp1} \\ \tabhline
      \textbf{Port Mirroring} & \cmd{observe-port 1 interface GE0/0/24}\\
      & \cmd{[GE0/0/1] port-mirroring to observe-port 1 both} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 19 [Tshoot]: Structured Network Troubleshooting & Fault Playbooks
% ==============================================================================
\pageheader[19 Troubleshooting]{Network Troubleshooting: Structured Process, Methodologies \& Fault Trees}{7-Step Process, Top-Down/Bottom-Up/Divide-and-Conquer Methodologies, Diagnostic Commands \& IGP/BGP/MPLS Playbooks}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Huawei 7-Step Structured Troubleshooting Lifecycle}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzTshootWorkflow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Six Troubleshooting Methodologies (When to Pick Each)}
  {%
    \hwTabStyle{7.1}{9.1}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Methodology} & \hdrtext{Approach \& Ideal Exam / Field Scenario} \\
      \textbf{Bottom-Up} (L1$\to$L7) & Verify cables/optics $\to$ L2 VLAN/STP $\to$ L3 IP/Routing $\to$ App. Best for \textbf{new deployments} or suspected physical faults. \\ \tabhline
      \textbf{Top-Down} (L7$\to$L1) & Start at application/DNS/HTTP and work down. Best when \textbf{only one application} fails while ping works. \\ \tabhline
      \textbf{Divide-and-Conquer} & Start at \textbf{Layer 3} (\cmd{ping}/\cmd{tracert}) to bisect problem into L1--L2 vs L4--L7! Fastest for experienced engineers. \\ \tabhline
      \textbf{Path-Tracing} & Follow packet hop-by-hop from source to destination checking FIB/ACL/NAT at every router (isolates blackholes/loops). \\ \tabhline
      \textbf{Comparison / Replace} & \textbf{Comparison}: diff working vs broken config/state. \textbf{Replacement}: swap suspect SFP/cable/board to isolate hardware. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{High-Yield HCIP-ARST Protocol Fault Trees}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Symptom} & \hdrtext{Root Causes \& Targeted Verification CLI} \\
      \textbf{OSPF Stuck} & \textbf{Init}: 1-way Hello/ACL $\vert$ \textbf{2-Way}: DRother normal or all Pri=0 $\vert$ \textbf{ExStart}: \textbf{MTU mismatch} or dup RID $\vert$ \textbf{No peer}: Area ID, mask, auth, timers, Stub/NSSA flag mismatch!\\
      & CLI: \cmd{display ospf error} $\vert$ \cmd{display ospf peer last-nbr-down} \\ \tabhline
      \textbf{IS-IS No Adj} & Level mismatch (L1 vs L2), Area ID mismatch (L1), duplicate System ID, MTU $<1497$, P2P vs Broadcast mismatch, auth mismatch.\\
      & CLI: \cmd{display isis error} $\vert$ \cmd{display isis peer verbose} \\ \tabhline
      \textbf{BGP Not Estab.} & \textbf{Idle}: no route to peer IP $\vert$ \textbf{Active/Connect}: TCP 179 blocked, missing \cmd{connect-interface LoopBack0}, missing \cmd{ebgp-max-hop}, wrong AS, MD5/GTSM mismatch!\\
      & \textbf{Route hidden}: unreachable Next-Hop (missing \cmd{next-hop-local}) or AS\_Path/Cluster\_List loop! \\ \tabhline
      \textbf{MPLS / VPN Fail} & LDP not Operational (LSR-ID not \cmd{/32} in IGP), \cmd{TunnelID=0x0}, RT Export/Import mismatch, VRF bound after IP, missing \cmd{peer enable} under \cmd{vpnv4}! \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Diagnostic Dump: \normalfont Run \cmd{display diagnostic-information} (saves full state to Flash) + \cmd{debugging} ONLY with ACL filter + \cmd{undo debugging all} immediately after!}
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 20 [Cutover]: Network Migration & Cutover Lifecycle
% ==============================================================================
\pageheader[20 Network Cutover]{Network Migration: Cutover Lifecycle, Pre/Mid/Post Checklists \& Rollback}{Cutover Concepts, Pre-Cutover Risk \& Plan Design, Mid-Cutover Execution \& Go/No-Go Gate, Post-Cutover Observation \& Handover}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Enterprise Network Cutover 3-Phase Lifecycle \& Rollback Gate}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCutoverLifecycle}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Phase 1: Pre-Cutover Preparation Deliverables (80\% of Success!)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Pre-Cutover Task} & \hdrtext{Mandatory Activities \& Artifacts} \\
      \textbf{1. Live Survey} & Collect topology, IP/VLAN/routing tables, device software/hardware versions, traffic peaks, and SLA business windows. \\ \tabhline
      \textbf{2. Risk Assessment} & Identify single points of failure, protocol reconvergence impact, hardware incompatibilities, and define mitigation actions. \\ \tabhline
      \textbf{3. Cutover Plan} & Must include: Overview, \textbf{Step-by-Step Implementation CLI}, \textbf{Service Verification Checklist}, \textbf{Rollback Plan}, and Emergency Contacts! \\ \tabhline
      \textbf{4. Lab \& Approval} & Simulate target config in lab/eNSP; hold technical review; get formal customer sign-off on maintenance window \& rollback deadline. \\ \tabhline
      \textbf{5. Staging} & Pre-burn-in new hardware, pre-load tested configs/images, label cables, and verify spare optics/consoles before window opens. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Phase 2: Mid-Cutover Execution \& Verification Sequence}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Execution Step} & \hdrtext{Field Actions During Maintenance Window} \\
      \textbf{1. Freeze \& Backup} & Freeze all unrelated changes; capture pre-cutover baseline (\cmd{display current-configuration}, routing/ARP/MAC/BGP/LDP tables) to PC! \\ \tabhline
      \textbf{2. Execute} & Perform physical/CLI migration in logical order (e.g., redundant backup path first $\to$ drain traffic via IGP cost/BGP Local\_Pref $\to$ primary path). \\ \tabhline
      \textbf{3. Verify} & Compare post-cutover routing/peer/interface tables against pre-cutover baseline; run end-to-end customer business application tests! \\ \tabhline
      \textbf{4. Go / No-Go Gate} & If critical services fail AND cannot be resolved before the \textbf{Rollback Time Point}, \textbf{abort and execute the Rollback Plan immediately}! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Phase 3: Post-Cutover Observation, Handover \& Closure}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Closure Task} & \hdrtext{Final Acceptance Deliverables} \\
      \textbf{1. Live Watch} & Monitor CPU/memory, link utilization, logs, alarms, and key business traffic through peak hours (typically 24--72h). \\ \tabhline
      \textbf{2. Decommission} & Power down/remove legacy devices only after observation period confirms stability. \\ \tabhline
      \textbf{3. Handover} & Deliver updated \textbf{As-Built Topology}, IP/VLAN matrices, final backed-up configs, Cutover Summary Report, and obtain formal acceptance sign-off! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase2() -> None:
    # 1. Fix unescaped '&' in sec_ipv6_rt.tex
    v6_path = ROOT / "sec_ipv6_rt.tex"
    if v6_path.exists():
        txt = v6_path.read_text(encoding="utf-8")
        old = "peers—enable & set \\cmd{reflect-client}"
        new = "peers—enable \\& set \\cmd{reflect-client}"
        if old in txt:
            v6_path.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
            print(" [OK] Patched unescaped '&' in sec_ipv6_rt.tex")
        else:
            print(" [SKIP] sec_ipv6_rt.tex already patched")

    # 2. Fix DAI / IPSG box spacing in macros_v6_eth.tex
    eth_path = ROOT / "macros_v6_eth.tex"
    if eth_path.exists():
        etxt = eth_path.read_text(encoding="utf-8")
        pat = re.compile(
            r"% ---- P13: DHCP Snooping \+ DAI \+ IPSG Unified Access Defense Pipeline ---------\n.*?\Z",
            re.S,
        )
        if pat.search(etxt):
            etxt = pat.sub(lambda _: NEW_DHCP_DAI_IPSG + "\n", etxt, count=1)
            eth_path.write_text(etxt, encoding="utf-8", newline="\n")
            print(" [OK] Updated \\tikzDhcpDaiIpsg spacing in macros_v6_eth.tex")


def main() -> None:
    patch_phase2()
    files = {
        "macros_mpls_ops.tex": MACROS_MPLS_OPS,
        "sec_mpls_vpn.tex": SEC_MPLS_VPN,
        "sec_ops_mig.tex": SEC_OPS_MIG,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 20 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
