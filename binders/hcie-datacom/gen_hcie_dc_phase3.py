#!/usr/bin/env python3
r"""
gen_hcie_dc_phase3.py — Phase 2 Hotfix + Phase 3 Final Production Sheets (Pages 17-24)
1. Escapes '&' in sec_sdwan_exp.tex (lines 40, 63) and sec_srmpls_exp.tex (line 80).
2. Populates final 8 sheets (Pages 17-24):
   - macros_srv6_exam.tex : 8 cached hw_tikz diagrams (SRv6 Core/Pol, CloudWAN, NetAuto, Telem/OPS, Panorama, Lab, Traps)
   - sec_srv6_wan.tex     : P17 [SRv6A], P18 [SRv6B], P19 [CldWN] (Lab 9)
   - sec_prog_auto.tex    : P20 [NetAu], P21 [Telem] (Lab 10)
   - sec_hcie_exam.tex    : P22 [Arch], P23 [LabEx], P24 [Traps]

Usage:
    cd ~/Projects/huawei/binders/hcie-datacom
    python3 gen_hcie_dc_phase3.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_SRV6_EXAM = r"""% ==============================================================================
% macros_srv6_exam.tex — Shared hw_tikz Diagrams for Pages 17-24 (SRv6 to Exam)
% ==============================================================================

% ---- P17: SRv6 Core — 128-Bit SID Anatomy & SRH Extension Header (Lab 9) -----
\newcommand{\tikzHcieSrvSixCore}{%
  \cachetikz{hcie-srv6-core}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: 128-bit SRv6 SID
      \hwPane{0.00, 0.00}{6.65, 3.05}{wireBrown}{128-Bit SRv6 SID (\cmd{Locator : Function : Args})}

      \node[hw seg, hw blue, minimum width=2.35cm, minimum height=0.66cm] (loc) at (1.48, 2.02) {\textbf{Locator} ($L$)\hwSub{Routable Prefix}\hwSub{\cmd{FC00:2::/96}}};
      \node[hw seg, hw violet, minimum width=2.10cm, minimum height=0.66cm] (fnc) at (3.72, 2.02) {\textbf{Function} ($F$)\hwSub{Local Opcode}\hwSub{\cmd{::22} (End.DT4)}};
      \node[hw seg, hw orange, minimum width=1.60cm, minimum height=0.66cm] (arg) at (5.58, 2.02) {\textbf{Args} ($A$)\hwSub{Optional}\hwSub{Metadata}};

      \node[hw box, hw green, minimum width=6.10cm, minimum height=0.58cm] (ex) at (3.32, 1.12)
        {\textbf{IGP Scaling:} IS-IS floods ONLY \cmd{Locator /96}; legacy IPv6 P routers forward natively via standard LPM!};

      \hwNoteStrip[hw yellow]{3.32, 0.34}{6.15cm}{Total $L+F+A = 128$ bits; Flavors: \textbf{PSP} (def), \textbf{USP}, \textbf{USD}.}

      % Right Pane: IPv6 SRH (Next Header = 43, Routing Type = 4)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{IPv6 SRH Extension Header (RFC 8754 — NH 43, Type 4)}

      \node[hw seg, hw muted, minimum width=1.45cm] (nh) at (7.85, 2.26) {Next Hdr\hwSub{4 (IPIP)}};
      \node[hw seg, hw muted, minimum width=1.45cm] (hl) at (9.30, 2.26) {Ext Len\hwSub{8B units}};
      \node[hw seg, hw red, minimum width=1.55cm] (rt) at (10.80, 2.26) {Type\hwSub{\textbf{4 (SRH)}}};
      \node[hw seg, hw orange, minimum width=1.80cm] (sl) at (12.48, 2.26) {Segs Left\hwSub{SL $\downarrow$}};

      \node[hw seg, hw green, minimum width=2.05cm] (s0) at (8.18, 1.48) {\textbf{List[0]}\hwSub{Last (DT4)}};
      \node[hw seg, hw blue, minimum width=2.05cm] (s1) at (10.30, 1.48) {\textbf{List[1]}\hwSub{Mid (End)}};
      \node[hw seg, hw violet, minimum width=2.05cm] (s2) at (12.42, 1.48) {\textbf{List[2]}\hwSub{1st Hop}};

      \draw[hw arr, wireOrange, line width=0.80pt] (12.42, 1.02) -- node[hw lbl, below=1pt, text=wireOrange] {SL decrements $2 \to 1 \to 0$ (copied to IPv6 DA)} (8.18, 1.02);

      \hwNoteStrip[hw violet]{10.38, 0.34}{6.35cm}{\textbf{PSP:} Penultimate node pops SRH when \cmd{SL} hits 0!}
    \end{tikzpicture}%
  }%
}

% ---- P18: SRv6 BE (No SRH) vs SRv6 TE Policy (Color + SRH) (Lab 9) -----------
\newcommand{\tikzHcieSrvSixPol}{%
  \cachetikz{hcie-srv6-pol}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{SRv6 BE (Single-SID, Zero SRH) vs SRv6 TE Policy (Color Steering + Explicit SRH Stack) (Lab 9)}

      % Top: SRv6 BE
      \node[hw box, hw green, minimum width=3.15cm, minimum height=0.62cm] (b1) at (1.95, 2.22)
        {\textbf{SRv6 BE (Best Effort)}\hwSub{1 SID in IPv6 DA (\cmd{End.DT4})}};
      \node[hw box, hw aqua, minimum width=4.35cm, minimum height=0.62cm] (b2) at (6.50, 2.22)
        {\textbf{NO SRH Header Needed!}\hwSub{IPv6 DA = \cmd{FC00:2::1:9D} $\vert$ NH = 4 (IPv4)}};
      \node[hw box, hw blue, minimum width=3.55cm, minimum height=0.62cm] (b3) at (11.55, 2.22)
        {\textbf{Auto-Allocated SID}\hwSub{\cmd{segment-routing ipv6 best-effort}}};

      % Bottom: SRv6 TE Policy
      \node[hw box, hw violet, minimum width=3.15cm, minimum height=0.62cm] (p1) at (1.95, 1.15)
        {\textbf{SRv6 TE Policy}\hwSub{Color \cmd{0:100} $\to$ \cmd{H.Encaps SRH}}};
      \node[hw box, hw orange, minimum width=4.35cm, minimum height=0.62cm] (p2) at (6.50, 1.15)
        {\textbf{Explicit SRH SID-List}\hwSub{List: \cmd{[End.DT4, PE4-End, P2-End]}, \cmd{SL=2}}};
      \node[hw box, hw red, minimum width=3.55cm, minimum height=0.62cm] (p3) at (11.55, 1.15)
        {\textbf{Tunnel Policy Recursion}\hwSub{\cmd{select-seq ipv6 srv6-te-policy}}};

      \draw[hw arr, ceeGreen!80!black] (b1.east) -- (b2.west);
      \draw[hw arr, fiberAqua!85!black] (b2.east) -- (b3.west);
      \draw[hw arr, ceeViolet] (p1.east) -- (p2.west);
      \draw[hw arr, wireOrange] (p2.east) -- (p3.west);

      \hwNoteStrip[hw blue]{6.90, 0.30}{13.20cm}{\textbf{Mandatory RR Config:} Enable \cmd{peer <PE> prefix-sid} under \cmd{ipv4-family vpnv4} on BOTH PEs and RRs!}
    \end{tikzpicture}%
  }%
}

% ---- P19: CloudWAN 3.0 Architecture (NCE-IP, BGP-LS, FlexE, iFIT) ------------
\newcommand{\tikzHcieCloudWan}{%
  \cachetikz{hcie-cloudwan}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{Huawei CloudWAN 3.0: iMaster NCE-IP (BGP-LS + BGP SR Policy) + FlexE Slicing + iFIT ($10^{-6}$)}

      \node[hw box, hw red, minimum width=5.95cm, minimum height=0.60cm] (nce) at (6.90, 2.28)
        {\textbf{iMaster NCE-IP (Manage + Control + Analyze + Cloud-Map)}\hwSub{Collects Topo/TWAMP via \textbf{BGP-LS} $\vert$ Pushes Paths via \textbf{BGP SR Policy / PCEP}}};

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=0.72cm] (c1) at (1.82, 1.12)
        {\textbf{One-Hop Cloud}\hwSub{E2E SRv6 Provisioning}\hwSub{Minutes vs Weeks}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=0.72cm] (c2) at (5.20, 1.12)
        {\textbf{FlexE Slicing}\hwSub{L1.5 TDM 5G Slots}\hwSub{100\% Hard BW!}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=0.72cm] (c3) at (8.60, 1.12)
        {\textbf{Cloud-Map Opt}\hwSub{Cloud + Net Factors}\hwSub{Optimal DC Steer}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=0.72cm] (c4) at (11.98, 1.12)
        {\textbf{iFIT (RFC 8321)}\hwSub{In-Band Coloring}\hwSub{$10^{-6}$ Hop-by-Hop}};

      \draw[hw dasharr, headerbg] (nce.south) -- (c1.north);
      \draw[hw dasharr, headerbg] (nce.south) -- (c2.north);
      \draw[hw dasharr, headerbg] (nce.south) -- (c3.north);
      \draw[hw dasharr, headerbg] (nce.south) -- (c4.north);

      \hwNoteStrip[hw yellow]{6.90, 0.28}{13.20cm}{\textbf{Exam Key:} \textbf{FlexE} guarantees absolute bandwidth; \textbf{iFIT} measures real customer flows (zero synthetic probe distortion)!}
    \end{tikzpicture}%
  }%
}

% ---- P20: Open Programmability I — NETCONF / YANG / RESTCONF (Lab 10) --------
\newcommand{\tikzHcieNetAuto}{%
  \cachetikz{hcie-netauto-api}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Open Network Programmability I: Model-Driven Automation (YANG 1.1 $\to$ NETCONF / RESTCONF / NCE API)}

      \node[hw box, hw blue, minimum width=3.15cm, minimum height=1.24cm] (py) at (1.92, 1.72)
        {\textbf{Python 3 Controller}\hwSub{\cmd{ncclient} (NETCONF)}\hwSub{\cmd{requests} (RESTCONF)}\hwSub{\cmd{paramiko} (Legacy SSH)}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (md) at (6.90, 1.72)
        {\textbf{YANG 1.1 Schema (RFC 7950)}\hwSub{\cmd{container} / \cmd{list(key)} / \cmd{leaf}}\hwSub{\textbf{NETCONF:} SSH 830, XML, Atomic}\hwSub{\textbf{RESTCONF:} HTTPS 443, JSON, Stateless}};
      \node[hw dev, hw green, minimum width=3.15cm, minimum height=1.24cm] (ne) at (11.88, 1.72)
        {Huawei VRP / NCE\hwSub{\cmd{snetconf server enable}}\hwSub{Candidate $\to$ \cmd{<commit>}}\hwSub{Token \cmd{X-ACCESS-TOKEN}}};

      \draw[hw biarr, ceeBlue, line width=0.90pt] (py.east) -- (md.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (md.east) -- (ne.west);

      \hwNoteStrip[hw red]{6.90, 0.34}{13.20cm}{\textbf{ncclient Rule:} Always pass \cmd{device\_params=\{'name':'huaweiyang'\}}; use \cmd{with m.locked('candidate'):} before \cmd{edit\_config} + \cmd{commit}!}
    \end{tikzpicture}%
  }%
}

% ---- P21: Open Programmability II — gRPC Telemetry, OPS & Huawei AOC ---------
\newcommand{\tikzHcieTelemAoc}{%
  \cachetikz{hcie-telem-aoc}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Open Programmability II: gRPC/GPB Streaming Telemetry, On-Box OPS \& Huawei AOC (SSP + SND)}

      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (t1) at (2.28, 1.72)
        {\textbf{1. gRPC Telemetry}\hwSub{HTTP/2 + TLS + \textbf{GPB}}\hwSub{Dial-Out (Dev$\to$Col, Def)}\hwSub{Sub-Second Push ($<$1s)}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (t2) at (6.90, 1.72)
        {\textbf{2. Huawei OPS}\hwSub{On-Box Python 3 Sandbox}\hwSub{Syslog / Timer / CLI Triggers}\hwSub{\cmd{ops.OPSConnection()} API}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (t3) at (11.52, 1.72)
        {\textbf{3. Huawei AOC}\hwSub{\textbf{SSP} (Service YANG + Jinja2)}\hwSub{\textbf{SND} (Multi-Vendor Driver)}\hwSub{Dry-Run + 2-Phase Commit}};

      \draw[hw biarr, wireOrange] (t1.east) -- (t2.west);
      \draw[hw biarr, ceeGreen!80!black] (t2.east) -- (t3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Closed-Loop NetDevOps:} Telemetry detects anomaly $\to$ OPS heals locally OR AOC/NCE executes atomic multi-device rollback!}
    \end{tikzpicture}%
  }%
}

% ---- P22: Enterprise Network Panorama (4-Domain Unified Architecture) --------
\newcommand{\tikzHciePanorama}{%
  \cachetikz{hcie-panorama}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{HCIE-Datacom Enterprise Network Panorama: End-to-End Cross-Domain Synergy}

      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (d1) at (1.82, 1.72)
        {\textbf{CloudCampus}\hwSub{NCE-Campus + Insight}\hwSub{VXLAN + Native AC}\hwSub{NAC + Free Mobility}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (d2) at (5.20, 1.72)
        {\textbf{SD-WAN Branches}\hwSub{NCE-WAN + vRR}\hwSub{Hybrid MPLS/Inet/5G}\hwSub{App-ID + A-FEC}};
      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (d3) at (8.60, 1.72)
        {\textbf{CloudWAN 3.0}\hwSub{NCE-IP + BGP-LS}\hwSub{SRv6 + TI-LFA}\hwSub{FlexE + iFIT}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (d4) at (11.98, 1.72)
        {\textbf{CloudFabric DCN}\hwSub{NCE-Fabric + Insight}\hwSub{Spine-Leaf + M-LAG}\hwSub{EVPN + iLossless}};

      \draw[hw biarr, headerbg, line width=0.90pt] (d1.east) -- (d2.west);
      \draw[hw biarr, headerbg, line width=0.90pt] (d2.east) -- (d3.west);
      \draw[hw biarr, headerbg, line width=0.90pt] (d3.east) -- (d4.west);

      \hwNoteStrip[hw muted]{6.90, 0.34}{13.20cm}{\textbf{Unifying Threads:} \textbf{BGP EVPN} (control), \textbf{VXLAN/SRv6} (data), \textbf{NETCONF/YANG} (config), and \textbf{gRPC Telemetry} (AI O\&M)!}
    \end{tikzpicture}%
  }%
}

% ---- P23: HCIE-Datacom H12-892 8-Hour Lab Exam Execution Blueprint -----------
\newcommand{\tikzHcieLabPlan}{%
  \cachetikz{hcie-lab-plan}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{HCIE-Datacom H12-892 8-Hour Lab Exam Execution Timeline \& Verification Gates}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (l1) at (1.72, 1.74)
        {\textbf{Hr 0--1: Read \& Plan}\hwSub{Audit Topology / IPs}\hwSub{Map ASNs / RDs / RTs}\hwSub{Check Pre-Configs}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (l2) at (5.16, 1.74)
        {\textbf{Hr 1--4: Core Build}\hwSub{IGP $\to$ MPLS/SR/SRv6}\hwSub{BGP VPN / EVPN}\hwSub{Verify Every Layer!}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (l3) at (8.60, 1.74)
        {\textbf{Hr 4--6.5: SDN \& Auto}\hwSub{NCE-Campus / WAN / IP}\hwSub{Python / NETCONF}\hwSub{Policy \& Security}};
      \node[hw step, hw red, minimum width=2.85cm, minimum height=1.18cm] (l4) at (12.04, 1.74)
        {\textbf{Hr 6.5--8: Audit \& Save}\hwSub{Full Ping / Tracert}\hwSub{Failover Tests}\hwSub{\cmd{save} All Devices!}};

      \draw[hw arr, ceeBlue] (l1.east) -- (l2.west);
      \draw[hw arr, ceeGreen!80!black] (l2.east) -- (l3.west);
      \draw[hw arr, wireOrange] (l3.east) -- (l4.west);

      \hwNoteStrip[hw blue]{6.90, 0.36}{13.20cm}{\textbf{Golden Lab Rule:} NEVER start Overlay (EVPN/VXLAN/SR) until Underlay (OSPF/IS-IS + Loopbacks) is 100\% verified; \cmd{save} after every milestone!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SRV6_WAN = r"""% ==============================================================================
% sec_srv6_wan.tex — Pages 17-19 [SRv6A, SRv6B, CldWN]: SRv6 & CloudWAN (Lab 9)
% ==============================================================================

% ==============================================================================
% PAGE 17 [SRv6A]: SRv6 Expert I — SRH Header, 128-Bit SIDs & Behaviors (Lab 9)
% ==============================================================================
\pageheader[17 SRv6 Core]{SRv6 Expert I: SRH Extension Header, 128-Bit SIDs \& Network Programming (Lab 9)}{RFC 8754 SRH (NH 43 / Type 4 / SL), Locator:Function:Args, Core End/End.X/DT4/DT6/B6 Behaviors \& PSP/USP/USD Flavors}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{128-Bit SRv6 SID Anatomy \& IPv6 SRH Extension Header (RFC 8754)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieSrvSixCore}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core SRv6 Endpoint Behaviors (RFC 8986)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SRv6 Behavior} & \hdrtext{MPLS Equiv} & \hdrtext{Exact Forwarding Action} \\
      \textbf{\cmd{End}} & Node SID & Decrement \cmd{SL}, copy \cmd{List[SL]} to IPv6 DA, lookup IPv6 FIB! \\ \tabhline
      \textbf{\cmd{End.X}} & Adj SID & Decrement \cmd{SL}, update DA, forward out specific L3 link! \\ \tabhline
      \textbf{\cmd{End.DT4/DT6}} & L3VPN Label & Decapsulate outer IPv6+SRH $\to$ IPv4/IPv6 lookup in VRF! \\ \tabhline
      \textbf{\cmd{End.DT2U/M}} & EVPN L2 & Decapsulate $\to$ L2 Bridge Domain Unicast / BUM forward! \\ \tabhline
      \textbf{\cmd{End.B6.Encaps}} & Binding SID & Encapsulates packet into a new SRv6 Policy (cross-domain)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{SRv6 Headend Modes \& Penultimate Flavors}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mode / Flavor} & \hdrtext{Packet Transformation Rule} \\
      \textbf{\cmd{H.Encaps}} & Adds NEW outer IPv6 + SRH around original packet (standard for L3VPN/EVPN!). \\ \tabhline
      \textbf{\cmd{H.Insert}} & Inserts SRH inside existing IPv6 header (saves 40\,B, native IPv6 only). \\ \tabhline
      \textbf{PSP / USP / USD} & \textbf{PSP} (Huawei def): penultimate node strips SRH when \cmd{SL: 1$\to$0}. \textbf{USP}: egress strips SRH. \textbf{USD}: egress strips outer IPv6+SRH! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 18 [SRv6B]: SRv6 Expert II — SRv6 BE vs SRv6 TE Policy (Lab 9)
% ==============================================================================
\pageheader[18 SRv6 Policy]{SRv6 Expert II: SRv6 BE vs SRv6 TE Policy \& Color Steering (Lab 9)}{Single-SID SRv6 BE Without SRH, SRv6 TE Policy Color Extended Community, Manual vs Auto SIDs \& NE8000 Lab 9 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{SRv6 BE (Zero SRH) vs SRv6 TE Policy (Color + Explicit SRH)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieSrvSixPol}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{SRv6 BE vs SRv6 TE Policy Key NE8000 CLI (Lab 9)}
  {%
    \hwTabStyle{7.0}{8.9}{1.31}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei NE8000 VRPv8 Commands} \\
      \textbf{1. Locator + SIDs} & \cmd{segment-routing ipv6} $\to$ \cmd{encapsulation source-address FC01::2}\newline
        \cmd{locator SRv6 ipv6-prefix FC00:2:: 96 static 16}\newline
        \cmd{opcode ::1 end} $\vert$ \cmd{opcode ::22 end-dt4 vpn-instance vpna} \\ \tabhline
      \textbf{2. IS-IS + BGP} & \cmd{[isis-1] segment-routing ipv6 locator SRv6 [auto-sid-disable]}\newline
        \cmd{[bgp-af-vpnv4] peer FC01::6 prefix-sid} (on PEs AND RRs!) \\ \tabhline
      \textbf{3. SRv6 Policy} & \cmd{segment-list L1} $\to$ \cmd{index 5 sid ipv6 FC00:6::1}\newline
        \cmd{srv6-te policy p1 endpoint FC01::4 color 100} $\to$ \cmd{candidate-path ...} \\ \tabhline
      \textbf{4. Bind VRF} & \cmd{tunnel-policy p1} $\to$ \cmd{tunnel select-seq ipv6 srv6-te-policy load-balance-number 1}\newline
        \cmd{[vpn-vpna] tnl-policy p1} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{SRv6 Lab 9 Verification Commands}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{3.85cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NE8000 Command} & \hdrtext{What It Confirms} \\
      \cmd{display isis route ipv6 FC00:2::} & Locator \cmd{/96} flooded in IS-IS IPv6 MT \\ \tabhline
      \cmd{display segment-routing ipv6 local-sid end-dt4 forwarding} & Auto or static \cmd{End.DT4} VRF binding \\ \tabhline
      \cmd{display bgp vpnv4 all routing-table <p>} & \cmd{Prefix-sid} + \cmd{Color <0:100>} present \\ \tabhline
      \cmd{display tunnel-info all} & \cmd{srv6tepolicy} status \cmd{UP} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 19 [CldWN]: CloudWAN 3.0 Expert — NCE-IP, BGP-LS, FlexE & iFIT
% ==============================================================================
\pageheader[19 CloudWAN 3.0]{CloudWAN 3.0 Expert: iMaster NCE-IP, BGP-LS, FlexE Slicing \& iFIT}{Centralized PCE Path Computation, BGP-LS + BGP SR Policy Delivery, FlexE Hard TDM Slicing, iFIT ($10^{-6}$) \& Cloud-Map}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{Huawei CloudWAN 3.0 Architecture (NCE-IP + 4 Core Pillars)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieCloudWan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{CloudWAN Control, Slicing \& Telemetry Protocol Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CloudWAN Tech} & \hdrtext{Exact Function in Enterprise Bearer WAN} \\
      \textbf{BGP-LS + TWAMP} & RRs export IS-IS/OSPF topology, SR/SRv6 SIDs, BW \& TWAMP real-time link delay to NCE-IP PCE (\cmd{[isis-1] bgp-ls enable})! \\ \tabhline
      \textbf{BGP SR Policy} & Standardized vendor-interoperable delivery of SR-MPLS / SRv6 Policies from NCE-IP $\to$ RRs $\to$ Headend PEs! \\ \tabhline
      \textbf{FlexE Hard Slicing} & L1.5 TDM shim splits 100GE PHY into 20 $\times$ 5G calendar slots (64B/66B): \textbf{100\% guaranteed BW} for relay protection / finance! \\ \tabhline
      \textbf{iFIT (RFC 8321)} & Alternate-marking in-band flow coloring on real service packets ($10^{-6}$ loss precision); on-demand hop-by-hop fault locating! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Global Traffic Optimization Constraints \& Targets}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{PCE Factor} & \hdrtext{Optimization Rule} \\
      \textbf{6 Constraints} & Bandwidth, Priority/Preemption, Hop Count / \textbf{MSD}, Delay Threshold, Affinity (\cmd{include/exclude}), Explicit Path! \\ \tabhline
      \textbf{4 Targets} & Least-Cost, Shortest-Delay, Bandwidth-Balanced (most remaining BW), Maximum-Availability! \\ \tabhline
      \textbf{Cloud-Map} & Combines DC compute/storage load + WAN delay/BW to steer traffic to the optimal cloud DC! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_PROG_AUTO = r"""% ==============================================================================
% sec_prog_auto.tex — Pages 20-21 [NetAu, Telem]: Open Programmability (Lab 10)
% ==============================================================================

% ==============================================================================
% PAGE 20 [NetAu]: Open Programmability I — NETCONF, YANG & RESTCONF (Lab 10)
% ==============================================================================
\pageheader[20 NetAuto API]{Open Programmability I: NETCONF, YANG 1.1, \cmd{ncclient} \& RESTCONF (Lab 10)}{Model-Driven Automation Stack, NETCONF 4 Layers \& Atomic Commit, YANG 1.1 Nodes, Python \cmd{ncclient} \& RESTCONF (RFC 8040)}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Model-Driven Automation Stack (YANG 1.1 $\to$ NETCONF / RESTCONF)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieNetAuto}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{NETCONF vs RESTCONF vs SSH/Paramiko Comparison}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.55cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Aspect} & \hdrtext{NETCONF (830)} & \hdrtext{RESTCONF (443)} & \hdrtext{SSH / Paramiko (22)} \\
      \textbf{Encoding} & \textbf{XML} (YANG) & \textbf{JSON} / XML (YANG) & Unstructured Text CLI \\ \tabhline
      \textbf{Transactions} & \textbf{Full} (Lock/Commit) & Stateless (Immediate) & None (Error-prone) \\ \tabhline
      \textbf{Python Lib} & \cmd{ncclient} & \cmd{requests} & \cmd{paramiko} / \cmd{netmiko} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{High-Yield Lab 10 Python \& YANG Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Rule} & \hdrtext{Exact Implementation Detail} \\
      \textbf{NETCONF RPCs} & \cmd{<get>} = config + state; \cmd{<get-config>} = config ONLY; \cmd{<edit-config>} + \cmd{<commit>} = atomic apply! \\ \tabhline
      \textbf{RESTCONF URI} & \cmd{/restconf/data/huawei-ifm:interfaces/interface=GE0\%2F0\%2F1} (slash MUST be \cmd{\%2F}; header \cmd{application/yang-data+json})! \\ \tabhline
      \textbf{NCE REST Auth} & \cmd{POST /controller/v2/tokens} $\to$ pass \cmd{X-ACCESS-TOKEN} header in subsequent \cmd{requests} calls! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 21 [Telem]: Open Programmability II — Telemetry, OPS & AOC (Lab 10)
% ==============================================================================
\pageheader[21 Telem \& OPS]{Open Programmability II: gRPC Telemetry, Huawei OPS \& AOC (Lab 10)}{gRPC + HTTP/2 + GPB Dial-Out Subscriptions, On-Box CloudEngine OPS Python Scripts \& Huawei AOC (SSP / SND / Dry-Run)}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{gRPC Streaming Telemetry, On-Box OPS \& Huawei AOC Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieTelemAoc}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Telemetry, OPS \& AOC Core Operational Mechanics}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Platform / Tech} & \hdrtext{Key Mechanism \& Configuration} \\
      \textbf{gRPC Telemetry} & \cmd{telemetry} $\to$ \cmd{sensor-group} (YANG path) + \cmd{destination-group} (gRPC IP/port) + \cmd{subscription} (\cmd{sample-interval}, \cmd{encoding gpb})! \\ \tabhline
      \textbf{Huawei OPS} & Runs Python 3 directly inside CloudEngine switch (\cmd{ops install file X.py}); reacts to Syslog/Timer/CLI events even when controller is unreachable! \\ \tabhline
      \textbf{Huawei AOC} & \textbf{SSP} (Service YANG + Jinja2 mapping) + \textbf{SND} (vendor NE driver); supports \textbf{Dry-Run} diff preview \& 2-phase multi-NE atomic rollback! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{NetDevOps CI/CD & Gitflow Quick Recap}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Practice} & \hdrtext{Automation Standard} \\
      \textbf{Gitflow} & Permanent: \cmd{master}, \cmd{develop}. Temp: \cmd{feature/*} ($\to$ \cmd{develop}), \cmd{release/*} \& \cmd{hotfix/*} ($\to$ BOTH \cmd{master} \& \cmd{develop})! \\ \tabhline
      \textbf{IaC Pipeline} & Git YAML/Jinja2 $\to$ CI Lint/\cmd{pyang}/\cmd{pytest} $\to$ AOC Dry-Run $\to$ CD Deploy $\to$ Telemetry Post-Verify! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_HCIE_EXAM = r"""% ==============================================================================
% sec_hcie_exam.tex — Pages 22-24 [Arch, LabEx, Traps]: Panorama, Lab & Traps
% ==============================================================================

% ==============================================================================
% PAGE 22 [Arch]: Enterprise Network Panorama — Cross-Domain Synergy
% ==============================================================================
\pageheader[22 Ent Panorama]{Enterprise Network Panorama: Cross-Domain Architecture Synergy}{Connecting CloudCampus, SD-WAN, CloudWAN 3.0 \& CloudFabric DCN into One Autonomous, Secure, IPv6+ Enterprise Network}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{HCIE-Datacom Cross-Domain Enterprise Network Panorama}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHciePanorama}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{End-to-End Cross-Domain Technology Alignment}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} M{2.25cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Domain} & \hdrtext{Controller} & \hdrtext{Overlay / Tunnel} & \hdrtext{Signature HA \& AI O\&M} \\
      \textbf{Campus} & NCE-Campus & VXLAN + EVPN & iStack/CSS + Native AC + CampusInsight \\ \tabhline
      \textbf{SD-WAN} & NCE-WAN & EVPN IPsec & Dual-CPE Interlink + A-FEC + 45+ Views \\ \tabhline
      \textbf{Bearer WAN} & NCE-IP & SR-MPLS / SRv6 & TI-LFA ($<50$\,ms) + FlexE + iFIT ($10^{-6}$) \\ \tabhline
      \textbf{Data Center} & NCE-Fabric & VXLAN + EVPN & M-LAG + iLossless + FabricInsight \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Enterprise Solution Architect Decision Principles}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Principle} & \hdrtext{Cross-Domain Design Rule} \\
      \textbf{1. Isolate Domains} & Terminate VXLAN at Border Leafs / Campus Borders; use EVPN Type 5 or SRv6 across WAN to contain BUM/fault domains! \\ \tabhline
      \textbf{2. Zero SPOFs} & Dual uplinks, dual gateways (M-LAG / VRRP / Anycast), dual RRs, and 3-node NCE clusters across all 4 domains! \\ \tabhline
      \textbf{3. Automate First} & Enforce ZTP, NETCONF/YANG, Digital Twin pre-verification, and Telemetry closed-loop healing! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 23 [LabEx]: HCIE-Datacom H12-892 8-Hour Lab Exam Strategy
% ==============================================================================
\pageheader[23 H12-892 Lab]{HCIE-Datacom H12-892 8-Hour Lab Exam Strategy \& Verification}{Time Allocation Blueprint, Layer-by-Layer Verification Gates, Common Lab Pitfalls \& Fast Troubleshooting Commands}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{H12-892 8-Hour Lab Exam Execution Timeline \& Gates}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieLabPlan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Mandatory Layer-by-Layer Verification Checklist (Before Moving On!)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Layer} & \hdrtext{Exact Verification Commands} \\
      \textbf{1} & \textbf{IGP Underlay} & \cmd{display ospf peer brief} / \cmd{display isis peer} + ping all LoopBack0/1 IPs! \\ \tabhline
      \textbf{2} & \textbf{MPLS / SR / SRv6} & \cmd{display tunnel-info all} + \cmd{display segment-routing prefix mpls / ipv6 local-sid} \\ \tabhline
      \textbf{3} & \textbf{VPN / EVPN} & \cmd{display bgp vpnv4 / evpn all peer} + \cmd{display ip routing-table vpn-instance <v> verbose} \\ \tabhline
      \textbf{4} & \textbf{VXLAN / NCE} & \cmd{display vxlan tunnel} + \cmd{display access-user} + NCE GUI status \textbf{Normal} + \cmd{save}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Top 5 H12-892 Lab Exam Survival Rules}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Exam Habit} \\
      \textbf{1} & \textbf{NE8000 / CE Commit:} Run \cmd{system-view immediately} (or remember \cmd{commit}!) so configs actually take effect! \\ \tabhline
      \textbf{2} & \textbf{Never Skip Underlay:} 80\% of VXLAN/EVPN/SRv6 failures are missing \cmd{cost-style wide}, \cmd{LoopBack0}, or MTU! \\ \tabhline
      \textbf{3} & \textbf{RR Checklist:} Always check \cmd{undo policy vpn-target}, \cmd{reflect-client}, \cmd{advertise irb}, and \cmd{prefix-sid}! \\ \tabhline
      \textbf{4} & \textbf{Read Restrictions:} Watch for forbidden static routes, mandatory protocol constraints, and exact naming! \\ \tabhline
      \textbf{5} & \textbf{Save Frequently:} Run \cmd{save} after every completed module — unsaved configs score 0 if a node reboots! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 24 [Traps]: Top 12 HCIE-Datacom Written & Lab Exam Traps
% ==============================================================================
\pageheader[24 HCIE Traps]{Top 12 High-Frequency HCIE-Datacom Written \& Lab Exam Traps}{Rapid-Fire Expert Distinctions Across Routing, MPLS/EVPN, VXLAN, CloudCampus, SD-WAN, SR-MPLS, SRv6 \& NetAuto}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[withdrawnred]{Traps 1--6: Routing, MPLS VPN, EVPN \& VXLAN}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Expert Distinction} \\
      \textbf{1} & \textbf{IS-IS L2$\to$L1 Leak:} Sets the \textbf{Up/Down Bit} so leaked prefixes are NEVER re-advertised back into L2! \\ \tabhline
      \textbf{2} & \textbf{OSPFv3 Decoupling:} Prefix changes update Type 8/9 LSAs ONLY — they do NOT trigger a full Type 1/2 SPF! \\ \tabhline
      \textbf{3} & \textbf{Inter-AS Option C1 vs C2:} C1 = \textbf{3 labels} (LDP + BGP-LU + VPN); C2 = \textbf{2 labels} (PE /32 imported into IGP/LDP)! \\ \tabhline
      \textbf{4} & \textbf{EVPN Multi-Homing:} \textbf{Type 1} = Aliasing + Mass-Withdraw; \textbf{Type 4} = ES discovery + \textbf{DF Election}! \\ \tabhline
      \textbf{5} & \textbf{VXLAN Distributed GW:} L2 EVPN \cmd{export-extcommunity} MUST match L3 VRF \cmd{import-extcommunity evpn}! \\ \tabhline
      \textbf{6} & \textbf{Campus Option 148 vs 43:} Option 148 onboards switches/ARs to \textbf{NCE-Campus}; Option 43 points Fit APs to an AC! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeBlue]{Traps 7--12: SD-WAN, SR-MPLS, SRv6 \& NetAuto}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Expert Distinction} \\
      \textbf{7} & \textbf{SD-WAN RR \& A-FEC:} RR handles control plane ONLY (DTLS+EVPN); \textbf{A-FEC} recovers up to \textbf{20\% video packet loss}! \\ \tabhline
      \textbf{8} & \textbf{SR Policy 3-Tuple:} Uniquely identified by \textbf{\cmd{<Headend, Color, Endpoint>}}; highest Candidate Path Preference wins! \\ \tabhline
      \textbf{9} & \textbf{TI-LFA Coverage:} Achieves \textbf{100\% topology coverage} ($<50$\,ms) along exact post-convergence path via P/Q repair SIDs! \\ \tabhline
      \textbf{10} & \textbf{SRv6 BE vs Policy:} BE = 1 \cmd{End.DT4} SID in IPv6 DA (\textbf{NO SRH}); Policy = \textbf{SRH (NH 43, Type 4)} with \cmd{List[0]} = last hop! \\ \tabhline
      \textbf{11} & \textbf{FlexE vs iFIT:} \textbf{FlexE} guarantees absolute bandwidth (L1.5 TDM); \textbf{iFIT} measures real flows ($10^{-6}$ loss precision)! \\ \tabhline
      \textbf{12} & \textbf{NETCONF vs RESTCONF:} NETCONF = stateful XML/830 (\cmd{<commit>}); RESTCONF = stateless JSON/443 (encode \cmd{/} as \cmd{\%2F})! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase2() -> None:
    patches = [
        ("sec_sdwan_exp.tex", "Balanced cost & QoS;", r"Balanced cost \& QoS;"),
        ("sec_sdwan_exp.tex", "SD-WAN Core Planes, TNP & Control-Forwarding Separation",
         r"SD-WAN Core Planes, TNP \& Control-Forwarding Separation"),
        ("sec_srmpls_exp.tex", "SR-MPLS Policy & EVPN Tunnel Recursion CLI (Lab 8)",
         r"SR-MPLS Policy \& EVPN Tunnel Recursion CLI (Lab 8)"),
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
    patch_phase2()
    files = {
        "macros_srv6_exam.tex": MACROS_SRV6_EXAM,
        "sec_srv6_wan.tex": SEC_SRV6_WAN,
        "sec_prog_auto.tex": SEC_PROG_AUTO,
        "sec_hcie_exam.tex": SEC_HCIE_EXAM,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 24 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
