#!/usr/bin/env python3
r"""
fix_index_table.py — Visual Polish for Page 1 Clickable 24-Sheet Directory
Eliminates the jammed/brick-wall appearance on Page 1 by:
  1. Adding generous vertical breathing room (\arraystretch{1.42} at 6.5/8.0pt)
     so rows are ~11.4pt tall while slim badges are ~7.4pt tall (~2pt clear air
     above & below every pill — zero badge-to-rule collisions).
  2. Fixing uneven P1..P9 vs P10..P24 alignment using a uniform-width page badge
     (\makebox[1.55em][c]{P#1}) so all 24 sheet titles align vertically.
  3. Standardizing all Domain pills to uniform width (\dombadge{bg}{text}, 1.18cm)
     with crisp 5.5pt bold text instead of jagged narrow/wide boxes.
  4. Widening the left minipage slightly (0.562\textwidth) and balancing column
     widths + \tabcolsep (3.4pt) so all 24 rows stay single-line with clean air.
  5. Softening internal row hairlines (\rowsep = rulegray!65) while keeping crisp
     group dividers (\grprule) for effortless visual scanning.

Usage:
    cd ~/Projects/hcip-core
    python3 fix_index_table.py
    ./build_and_verify.sh
"""

from pathlib import Path
import subprocess
import sys

ROOT = Path.cwd()

NEW_SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 24-Sheet Directory, Defaults & Controls
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-Core V1.0 (H12-821) Field \& Exam Reference Binder}{Clickable 24-Sheet Directory, Exam-Critical VRP Defaults, Abbreviations Decoder \& Makefile Controls}

% Local directory pill helpers (fixed-width page & domain badges for crisp alignment)
\newcommand{\dirlink}[2]{%
  \hyperlink{tabpage:#1}{%
    {\setlength{\fboxsep}{0.95pt}%
     \colorbox{headerbg}{\makebox[1.55em][c]{\textcolor{white}{\sffamily\bfseries\fontsize{5.6}{6.0}\selectfont\vphantom{Ag}P#1}}}}%
    \hspace{4.0pt}\textcolor{headerbg}{\bfseries #2}%
  }%
}
\newcommand{\dombadge}[2]{%
  {\setlength{\fboxsep}{0.95pt}%
   \colorbox{#1}{\makebox[1.16cm][c]{\textcolor{white}{\sffamily\bfseries\fontsize{5.5}{5.9}\selectfont\vphantom{Ag}#2}}}}%
}
\newcommand{\dirhline}{\arrayrulecolor{rulegray!65}\hline\arrayrulecolor{rulegray}}

\noindent
\begin{minipage}[t]{0.562\textwidth}
  \sectitle[ceeBlue]{Clickable 24-Sheet Directory (Tap Any Row to Jump)}
  {%
    \fontsize{6.5}{8.0}\selectfont
    \setlength{\tabcolsep}{3.4pt}
    \renewcommand{\arraystretch}{1.42}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{3.42cm} L K{1.34cm} M{2.08cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core H12-821 Topics, Defaults \& VRP CLI} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 24-sheet directory, HCIP defaults, abbreviations, Makefile & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \dirhline
      \dirlink{2}{Device Arch \& RIB} & MPU/SFU/LPU, 3 planes, PFE/FIB pipeline, RIB/FIB, route import & \dombadge{ceeBlue}{ARCH} & \cmd{sec\_arch\_ospf} \\ \grprule
      \dirlink{3}{OSPF Intra \& Inter} & LSA 1/2 (Stub/Trans/P2P/Vlink), SPF tree, LSA 3, ABR loop rules & \dombadge{ceeGreen}{OSPF} & \cmd{sec\_arch\_ospf} \\ \dirhline
      \dirlink{4}{OSPF Ext \& Summ} & LSA 4/5, E1 vs E2 cost math, FA rules, \cmd{abr-summary}/\cmd{asbr-summary} & \dombadge{ceeGreen}{OSPF} & \cmd{sec\_arch\_ospf} \\ \dirhline
      \dirlink{5}{OSPF Special \& Adv} & Stub, Totally Stub, NSSA (7$\to$5, P-bit), Vlink, Auth, Silent-IF, GR/BFD & \dombadge{ceeGreen}{OSPF} & \cmd{sec\_arch\_ospf} \\ \grprule
      \dirlink{6}{IS-IS Fundamentals} & NSAP/NET, L1/L2/L1-2, ATT bit, P2P vs Bcast, DIS vs OSPF DR & \dombadge{fiberAqua}{IS-IS} & \cmd{sec\_isis} \\ \dirhline
      \dirlink{7}{IS-IS Sync \& CLI} & IIH/LSP/CSNP/PSNP sync, Narrow/Wide metric, L2$\to$L1 leaking, Auth & \dombadge{fiberAqua}{IS-IS} & \cmd{sec\_isis} \\ \grprule
      \dirlink{8}{BGP Core \& FSM} & TCP 179, 5 msgs, 6-state FSM, EBGP/IBGP, Next-Hop-Local, Loopback & \dombadge{ceeBlue}{BGP} & \cmd{sec\_bgp} \\ \dirhline
      \dirlink{9}{BGP Attrs \& Path} & Well-Known/Optional matrix, Huawei 13-step best-path, BGP ECMP & \dombadge{ceeBlue}{BGP} & \cmd{sec\_bgp} \\ \dirhline
      \dirlink{10}{BGP Scale \& EVPN} & RR rules, Originator\_ID, Cluster\_List, Confed, Comm, MP-BGP EVPN & \dombadge{ceeBlue}{BGP} & \cmd{sec\_bgp} \\ \grprule
      \dirlink{11}{Route Match \& Pol} & Basic/Adv ACL, \cmd{ip-prefix} ge/le, AS-Path regex, Comm, \cmd{route-policy} & \dombadge{ceeViolet}{POLICY} & \cmd{sec\_policy} \\ \dirhline
      \dirlink{12}{Filter, PBR \& MQC} & \cmd{filter-policy}, dual-point redist loops/tags, IF/Local PBR, MQC & \dombadge{ceeViolet}{POLICY} & \cmd{sec\_policy} \\ \grprule
      \dirlink{13}{RSTP, MSTP \& Stack} & RSTP P/A \& guards, MSTP Region/MSTI/CIST, iStack/CSS \& MAD & \dombadge{wireOrange}{L2 SW} & \cmd{sec\_switching} \\ \grprule
      \dirlink{14}{Mcast \& IGMP} & 224.0.0.0/4, 01-00-5E (32:1), RPF check, IGMPv1/v2/v3 \& Snooping & \dombadge{wireBrown}{MCAST} & \cmd{sec\_multicast} \\ \dirhline
      \dirlink{15}{PIM-DM vs PIM-SM} & Flood/Prune, SPT, Assert, Graft; Static/BSR RP, Register, RPT$\to$SPT & \dombadge{wireBrown}{MCAST} & \cmd{sec\_multicast} \\ \grprule
      \dirlink{16}{IPv6 Core Routing} & 40\,B hdr, Ext chain, GUA/LLA/ULA/SNMA, NDP/DAD, SLAAC, OSPFv3/BGP4+ & \dombadge{ceeBlue}{IPv6} & \cmd{sec\_ipv6\_core} \\ \grprule
      \dirlink{17}{USG Firewall \& NAT} & Local/Trust/DMZ/Untrust zones, Session, Server-Map, ASPF, NAT CLI & \dombadge{withdrawnred}{FW} & \cmd{sec\_security} \\ \dirhline
      \dirlink{18}{Hardening \& VRF} & Local Attack Def/CP-CAR, URPF, DHCP Snoop, DAI, IPSG, Port-Sec, VRF & \dombadge{withdrawnred}{SEC} & \cmd{sec\_security} \\ \dirhline
      \dirlink{19}{Enterprise VPNs} & GRE, IPsec AH/ESP, Transport/Tunnel, IKEv1/v2, SSL VPN, MPLS L3VPN & \dombadge{withdrawnred}{VPN} & \cmd{sec\_security} \\ \grprule
      \dirlink{20}{BFD Fast Failover} & Single/Multi-hop, Async/Demand/Echo, Discriminators, IGP/BGP/VRRP link & \dombadge{ceeRed}{HA/BFD} & \cmd{sec\_reliability} \\ \dirhline
      \dirlink{21}{VRRP Redundancy} & Master/Backup, Preempt, Virtual MAC, Load-Bal, Track IF/BFD/NQA, v2/v3 & \dombadge{ceeRed}{HA/VRRP} & \cmd{sec\_reliability} \\ \grprule
      \dirlink{22}{DHCP \& NetMgmt} & Global/IF/Relay, Opt 43/82; SNMPv3 USM/VACM, NETCONF/YANG, gRPC & \dombadge{ceeViolet}{OPS} & \cmd{sec\_svc\_wlan} \\ \dirhline
      \dirlink{23}{Large-Scale WLAN} & VLAN Pool, L2/L3 Roaming (HAP/FAP/HA), Dual-Link/HSB/N+1, NAC & \dombadge{fiberAqua}{WLAN} & \cmd{sec\_svc\_wlan} \\ \dirhline
      \dirlink{24}{Solutions \& Tshoot} & CloudCampus VXLAN, DC EVPN, SR-MPLS/SRv6, SD-WAN, HCIP Tshoot & \dombadge{ceeGreen}{SOL} & \cmd{sec\_svc\_wlan} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{4pt}
  \sectitle[wireOrange]{Makefile Controls \& Pre-Flight Verification Workflow}
  {%
    \fontsize{6.5}{7.7}\selectfont
    \setlength{\tabcolsep}{3.6pt}
    \renewcommand{\arraystretch}{1.18}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{2.8cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Make Target} & \hdrtext{Action \& WSL Ubuntu Output (\texttt{\textasciitilde/Projects/hcip-core})} \\
      \cmd{make} / \cmd{make pdf} & Smart 1--3 pass simplex build (\cmd{main.pdf}) using \cmd{tikzcache/} externalization \\ \tabhline
      \cmd{make draft} & Fast single-pass preview skipping edge-tab overlays while reusing \cmd{tikzcache/} \\ \tabhline
      \cmd{make duplex} & Two-sided build mirroring even-page tabs to left outer edge (\cmd{main\_duplex.pdf}, 12 sheets) \\ \tabhline
      \cmd{make validate} & Runs \cmd{validate\_tex.py} (braces, \cmd{tabularx} cols/\cmd{\textbackslash par}, \cmd{\&}, TikZ \cmd{\#\#1} \& \cmd{align=}) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.423\textwidth}
  \sectitle[withdrawnred]{HCIP-Core Exam-Critical VRP Defaults (Quick-Glance)}
  {%
    \fontsize{6.5}{7.5}\selectfont
    \setlength{\tabcolsep}{3.2pt}
    \renewcommand{\arraystretch}{1.12}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / Feature} & \hdrtext{Huawei Default Values \& High-Yield Exam Traps} \\
      Route Preferences & Direct \textbf{0} $\vert$ OSPF \textbf{10} $\vert$ IS-IS \textbf{15} $\vert$ Static \textbf{60} $\vert$ OSPF ASE/NSSA \textbf{150} $\vert$ BGP \textbf{255} \\ \tabhline
      OSPF Core Defaults & IP \textbf{89}; \cmd{224.0.0.5/.6}; RefBW \textbf{100\,M}; Hello/Dead \textbf{10/40\,s}; Ext=\textbf{E2} Cost \textbf{1}; MaxAge \textbf{3600\,s} \\ \tabhline
      IS-IS Core Defaults & L2 encap; MAC \cmd{01-80-C2-00-00-14} (L1)/\cmd{-15} (L2); \textbf{L1-2}; Narrow Cost \textbf{10} (max 63); DIS Pri \textbf{64} \\ \tabhline
      BGP Core Defaults & TCP \textbf{179}; KA/Hold \textbf{60/180\,s}; PrefVal \textbf{0}; LocPrf \textbf{100}; MED \textbf{0}; EBGP TTL \textbf{1}; EVPN AFI \textbf{25}/SAFI \textbf{70} \\ \tabhline
      Policy \& ACL Rules & Basic \textbf{2000--2999}, Adv \textbf{3000--3999} (step 5); \cmd{ip-prefix} step 10; \cmd{route-policy} implicit \textbf{deny} \\ \tabhline
      RSTP / MSTP / Stack & 802.1t cost (1G=\textbf{20000}); Hello/FD/Max \textbf{2/15/20\,s}; MSTI\,0=CIST; iStack Pri \textbf{100} (high wins) \\ \tabhline
      Multicast \& PIM & \cmd{224.0.0.0/4}; MAC \cmd{01-00-5E} (32:1); PIM IP \textbf{103} (\cmd{224.0.0.13}), Hello/Hold \textbf{30/105\,s}, DR Pri \textbf{1} \\ \tabhline
      USG Firewall \& VPN & Local \textbf{100} $>$ Trust \textbf{85} $>$ DMZ \textbf{50} $>$ Untrust \textbf{5}; IKE UDP \textbf{500/4500}, ESP \textbf{50}, AH \textbf{51}, GRE \textbf{47} \\ \tabhline
      BFD \& VRRP HA & BFD UDP \textbf{3784/4784/3785}; VRRP IP \textbf{112} (\cmd{224.0.0.18}), Pri \textbf{100}, Adver \textbf{1\,s}, Preempt \textbf{ON} \\ \tabhline
      Mgmt \& WLAN Ports & DHCP \textbf{67/68}; SNMP \textbf{161/162}; NETCONF \textbf{830}; RESTCONF \textbf{443}; gRPC \textbf{57400}; CAPWAP \textbf{5246/5247} \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{3pt}
  \sectitle[ceeViolet]{Key HCIP-Datacom-Core Abbreviations Decoder}
  {%
    \fontsize{6.4}{7.5}\selectfont
    \setlength{\tabcolsep}{2.8pt}
    \renewcommand{\arraystretch}{1.12}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{1.25cm} L M{1.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Abbr} & \hdrtext{Expansion} & \hdrtext{Abbr} & \hdrtext{Expansion} \\
      \textbf{MPU/SFU} & Main Proc / Switch Fabric Unit & \textbf{LPU/PFE} & Line Proc Unit / Pkt Fwd Engine \\ \tabhline
      \textbf{RIB/FIB} & Routing / Forwarding Info Base & \textbf{LSA/FA} & Link-State Adv / Fwd Address \\ \tabhline
      \textbf{NSAP/NET} & Net Svc Access Pt / Net Entity Title & \textbf{DIS/SNP} & Desig IS / Seq Number PDU \\ \tabhline
      \textbf{ATT/OL} & Attached / Overload Bit (IS-IS) & \textbf{NLRI} & Net Layer Reachability Info \\ \tabhline
      \textbf{RR/MED} & Route Reflector / Multi-Exit Disc & \textbf{EVPN} & Ethernet Virtual Private Net \\ \tabhline
      \textbf{PBR/MQC} & Policy-Based Route / Modular QoS & \textbf{MSTI/CIST} & MST Instance / Common \& Int ST \\ \tabhline
      \textbf{MAD} & Multi-Active Detection (Stack) & \textbf{RPF/SPT} & Reverse Path Fwd / Shortest Tree \\ \tabhline
      \textbf{RP/BSR} & Rendezvous Pt / Bootstrap Router & \textbf{NDP/DAD} & Neighbor Disc / Dup Addr Detect \\ \tabhline
      \textbf{ASPF} & App-Specific Packet Filter & \textbf{CP-CAR} & Control-Plane Committed Access \\ \tabhline
      \textbf{URPF/DAI} & Unicast RPF / Dyn ARP Inspection & \textbf{IPSG/VRF} & IP Source Guard / Virt Routing \\ \tabhline
      \textbf{IKE/SA} & Internet Key Exch / Security Assoc & \textbf{RD/RT} & Route Distinguisher / Target \\ \tabhline
      \textbf{BFD/HSB} & Bidir Fwd Detect / Hot Standby & \textbf{HAP/FAP} & Home AP / Foreign AP (WLAN) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{3pt}
  \sectitle[ceeGreen]{Rev 1.0 Specification \& Coverage Manifest}
  {%
    \fontsize{6.5}{7.6}\selectfont
    \setlength{\tabcolsep}{3.5pt}
    \renewcommand{\arraystretch}{1.14}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{K{0.9cm} K{1.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Rev} & \hdrtext{Target} & \hdrtext{Scope, Syllabus Mapping \& CLI Baseline} \\
      \textbf{1.0} & H12-821 & Full Huawei HCIP-Datacom-Core V1.0 syllabus mapped to 24 A4 landscape sheets (12 duplex) \\ \tabhline
      \textbf{CLI} & VRPv5/8 / YunShan & Covers NE/AR routers, S12700E/CE switches, USG6000 FW, AC6605/AirEngine \& iMaster NCE \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def main() -> int:
    target = ROOT / "sec_index.tex"
    target.write_text(NEW_SEC_INDEX, encoding="utf-8", newline="\n")
    print(f"  [OK] Updated sec_index.tex ({len(NEW_SEC_INDEX.splitlines())} lines)")

    print("\nRunning pre-flight LaTeX validator...")
    res = subprocess.run([sys.executable, str(ROOT / "validate_tex.py")], cwd=ROOT)
    if res.returncode != 0:
        return res.returncode

    print("\nDone! Rebuild on WSL Ubuntu (reuses tikzcache/ — takes ~3 seconds):")
    print("  make && make duplex")
    return 0


if __name__ == "__main__":
    sys.exit(main())
