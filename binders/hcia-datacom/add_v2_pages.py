#!/usr/bin/env python3
r"""
add_v2_pages.py — Expand Huawei HCIA Field & Exam Reference Binder from 20 -> 22 pages (Option A).

Adds:
  - macros_v2.tex     : Cached TikZ diagrams (\tikzSpineLeafVXLAN, \tikzTroubleshootFlow)
  - sec_v2_delta.tex  : Page 21 (21/DCN: DCN, Spine-Leaf, VXLAN, YunShan OS, FW Zones & Protocol Gaps)
                        Page 22 (22/V2Ops: SSH/SFTP CLI, RESTCONF, Python paramiko & Troubleshooting Playbook)

Safely patches (with .bak backups, idempotent):
  - main.tex          : Inserts \input{macros_v2}, \input{sec_v2_delta}, and edge tabs 21 & 22 (if defined there)
  - preamble.tex      : Appends edge tabs 21 & 22 if tab list lives in preamble.tex
  - sec_index.tex     : Appends index entries for Pages 21 & 22 and updates "20 Pages / 10 Duplex" wording

Usage:
  python3 add_v2_pages.py              # Apply updates in current directory
  python3 add_v2_pages.py --dry-run    # Preview detected patch points without modifying files
  python3 add_v2_pages.py --build      # Apply updates, then run `make clean-cache && make`
r"""

import argparse
import pathlib
import re
import shutil
import subprocess
import sys

MACROS_V2_TEX = r"""% ==============================================================================
% macros_v2.tex — Cached TikZ Vector Diagrams for HCIA-Datacom V2.0 Delta (P21-22)
% ==============================================================================

% ------------------------------------------------------------------------------
% 1. Spine-Leaf Clos Fabric + VXLAN Overlay Tunnel & Encapsulation Anatomy
% ------------------------------------------------------------------------------
\newcommand{\tikzSpineLeafVXLAN}{%
\cachetikz{spineleafvxlan}{%
\begin{tikzpicture}[
  font=\sffamily,
  spine/.style={draw=ceeBlue, fill=ceeBlue!12, rounded corners=2pt, line width=0.8pt,
                minimum width=2.05cm, minimum height=0.62cm, align=center,
                font=\sffamily\bfseries\fontsize{6.0}{6.8}\selectfont, text=ceeBlue!90!black},
  leaf/.style={draw=ceeGreen, fill=ceeGreen!10, rounded corners=2pt, line width=0.8pt,
               minimum width=2.05cm, minimum height=0.68cm, align=center,
               font=\sffamily\bfseries\fontsize{5.8}{6.6}\selectfont, text=ceeGreen!85!black},
  host/.style={draw=headerbg!80, fill=rowalt, rounded corners=1.5pt, line width=0.6pt,
               minimum width=1.65cm, minimum height=0.48cm, align=center,
               font=\sffamily\fontsize{5.4}{6.2}\selectfont, text=black!85},
  hdr/.style={draw=black!55, line width=0.55pt, minimum height=0.46cm, align=center,
              font=\sffamily\bfseries\fontsize{5.2}{5.8}\selectfont, inner sep=1.8pt}
]
  % Underlay backdrop label
  \node[font=\sffamily\bfseries\fontsize{5.6}{6.2}\selectfont, text=ceeBlue] at (0.0, 2.38) {SPINE LAYER (L3 ECMP Underlay -- No STP Blocking)};
  \node[spine] (sp1) at (-2.05, 1.85) {Spine-1\\[-1pt]\normalfont\fontsize{5.0}{5.6}\selectfont OSPF / BGP};
  \node[spine] (sp2) at ( 2.05, 1.85) {Spine-2\\[-1pt]\normalfont\fontsize{5.0}{5.6}\selectfont OSPF / BGP};

  % Leaf layer
  \node[leaf] (lf1) at (-3.55, 0.35) {Leaf-1 (VTEP 1)\\[-1pt]\normalfont\fontsize{4.9}{5.5}\selectfont NVE: 10.0.0.1};
  \node[leaf] (lf2) at ( 0.00, 0.35) {Leaf-2 (VTEP 2)\\[-1pt]\normalfont\fontsize{4.9}{5.5}\selectfont NVE: 10.0.0.2};
  \node[leaf] (lf3) at ( 3.55, 0.35) {Leaf-3 (Border)\\[-1pt]\normalfont\fontsize{4.9}{5.5}\selectfont NVE: 10.0.0.3};

  % Full-mesh Underlay links
  \foreach \s in {sp1,sp2} {
    \foreach \l in {lf1,lf2,lf3} {
      \draw[ceeBlue!70, line width=0.65pt] (\s.south) -- (\l.north);
    }
  }

  % VXLAN Overlay Tunnel arc between Leaf-1 and Leaf-2
  \draw[ceeViolet, line width=1.15pt, dashed, -{Stealth[length=4.5pt]}, shorten <=2pt, shorten >=2pt]
    (lf1.east) to[bend right=12] node[below, font=\sffamily\bfseries\fontsize{5.3}{5.8}\selectfont, text=ceeViolet, fill=white, inner sep=1pt]
    {VXLAN Overlay Tunnel (UDP 4789 $\vert$ VNI 10010)} (lf2.west);

  % Hosts / VMs
  \node[host] (vm1) at (-3.55, -0.78) {\textbf{VM-A} (BD 10)\\[-1pt]\ttfamily 192.168.10.11};
  \node[host] (vm2) at ( 0.00, -0.78) {\textbf{VM-B} (BD 10)\\[-1pt]\ttfamily 192.168.10.22};
  \node[host] (ext) at ( 3.55, -0.78) {\textbf{WAN / FW}\\[-1pt]L3 Gateway};
  \draw[black!65, line width=0.65pt] (lf1.south) -- (vm1.north);
  \draw[black!65, line width=0.65pt] (lf2.south) -- (vm2.north);
  \draw[black!65, line width=0.65pt] (lf3.south) -- (ext.north);

  % VXLAN MAC-in-UDP Frame Strip at bottom
  \node[font=\sffamily\bfseries\fontsize{5.4}{6.0}\selectfont, text=headerbg, anchor=west] at (-4.95, -1.38) {VXLAN Frame (+50\,B Overhead):};
  \node[hdr, fill=ceeBlue!18, text=ceeBlue!90!black, minimum width=1.22cm, anchor=west]   (f1) at (-4.95, -1.82) {Outer Eth\\[-1pt]\normalfont 14\,B};
  \node[hdr, fill=ceeBlue!12, text=ceeBlue!90!black, minimum width=1.25cm, anchor=west]   (f2) at (f1.east)    {Outer IP\\[-1pt]\normalfont 20\,B (VTEP)};
  \node[hdr, fill=wireOrange!20, text=wireOrange!90!black, minimum width=1.28cm, anchor=west] (f3) at (f2.east) {Outer UDP\\[-1pt]\normalfont 8\,B (Dst 4789)};
  \node[hdr, fill=ceeViolet!22, text=ceeViolet!90!black, minimum width=1.60cm, anchor=west]   (f4) at (f3.east) {VXLAN Hdr\\[-1pt]\normalfont 8\,B (24\,b VNI)};
  \node[hdr, fill=ceeGreen!18, text=ceeGreen!85!black, minimum width=1.28cm, anchor=west]     (f5) at (f4.east) {Inner Eth\\[-1pt]\normalfont Orig.\ L2};
  \node[hdr, fill=rowalt, text=black!85, minimum width=2.45cm, anchor=west]                   (f6) at (f5.east) {Inner IP + L4 + Payload\\[-1pt]\normalfont Original Tenant Packet};
  \node[hdr, fill=black!10, text=black!80, minimum width=0.80cm, anchor=west]                 (f7) at (f6.east) {FCS\\[-1pt]\normalfont 4\,B};

  % Brace over 50B VXLAN outer overhead
  \draw[decorate, decoration={brace, amplitude=3pt, mirror}, withdrawnred, line width=0.7pt]
    ([yshift=-2pt]f1.south west) -- ([yshift=-2pt]f4.south east)
    node[midway, below=3pt, font=\sffamily\bfseries\fontsize{5.2}{5.8}\selectfont, text=withdrawnred]
    {Outer Encapsulation = 50\,B (Set Underlay MTU $\ge$ 1550\,B)};
\end{tikzpicture}%
}%
}

% ------------------------------------------------------------------------------
% 2. Structured Network Troubleshooting Workflow (HCIA-Datacom V2.0)
% ------------------------------------------------------------------------------
\newcommand{\tikzTroubleshootFlow}{%
\cachetikz{troubleshootflow}{%
\begin{tikzpicture}[
  font=\sffamily,
  stepbox/.style={draw=##1, fill=##1!11, rounded corners=2.5pt, line width=0.8pt,
                  minimum width=1.82cm, minimum height=0.82cm, align=center,
                  font=\sffamily\bfseries\fontsize{5.7}{6.5}\selectfont, text=##1!90!black},
  meth/.style={draw=##1, fill=white, rounded corners=2pt, line width=0.65pt,
               minimum width=2.85cm, minimum height=0.50cm, align=center,
               font=\sffamily\fontsize{5.3}{6.0}\selectfont, text=black!88},
  arr/.style={-{Stealth[length=4.2pt]}, line width=0.85pt, draw=headerbg!85}
]
  \node[stepbox=ceeBlue]     (s1) at (0.00, 0) {1. Collect\\[-1pt]\normalfont\fontsize{5.0}{5.6}\selectfont Scope, Logs, Diff};
  \node[stepbox=wireOrange]  (s2) at (2.15, 0) {2. Analyze\\[-1pt]\normalfont\fontsize{5.0}{5.6}\selectfont Pick Method};
  \node[stepbox=ceeViolet]   (s3) at (4.30, 0) {3. Isolate\\[-1pt]\normalfont\fontsize{5.0}{5.6}\selectfont Ping / Display};
  \node[stepbox=ceeGreen]    (s4) at (6.45, 0) {4. Resolve\\[-1pt]\normalfont\fontsize{5.0}{5.6}\selectfont Fix \& Verify};
  \node[stepbox=headerbg]    (s5) at (8.60, 0) {5. Close\\[-1pt]\normalfont\fontsize{5.0}{5.6}\selectfont Save \& Doc};

  \draw[arr] (s1) -- (s2);
  \draw[arr] (s2) -- (s3);
  \draw[arr] (s3) -- (s4);
  \draw[arr] (s4) -- (s5);

  % Feedback loop if not fixed
  \draw[withdrawnred, line width=0.7pt, dashed, -{Stealth[length=4pt]}]
    (s4.north) -- ++(0, 0.28) -| node[pos=0.25, above, font=\sffamily\bfseries\fontsize{5.0}{5.5}\selectfont, text=withdrawnred]
    {Fault persists? Rollback \& re-isolate} (s2.north);

  % 3 Core Method Pills underneath Step 2-3
  \node[meth=ceeBlue]    (m1) at (1.15, -1.08) {\textbf{Bottom-Up (L1 $\to$ L7)}: Link/VLAN/ARP faults};
  \node[meth=ceeViolet]  (m2) at (4.30, -1.08) {\textbf{Divide-\&-Conquer (L3 First)}: \cmd{ping}/\cmd{tracert} split};
  \node[meth=wireOrange] (m3) at (7.45, -1.08) {\textbf{Top-Down (L7 $\to$ L1)}: Single-app / DNS faults};

  \draw[headerbg!60, line width=0.6pt, -{Stealth[length=3.5pt]}] (s2.south) -- ++(0,-0.16) -| (m1.north);
  \draw[headerbg!60, line width=0.6pt, -{Stealth[length=3.5pt]}] (s3.south) -- (m2.north);
  \draw[headerbg!60, line width=0.6pt, -{Stealth[length=3.5pt]}] (s2.south) -- ++(0,-0.16) -| (m3.north);
\end{tikzpicture}%
}%
}
"""

SEC_V2_DELTA_TEX = r"""% ==============================================================================
% sec_v2_delta.tex — Pages 21-22 [DCN, V2Ops]: HCIA-Datacom V2.0 Delta & Gaps
% ==============================================================================

% ==============================================================================
% PAGE 21: Data Center Network (DCN / VXLAN), YunShan OS, FW Zones & Core Gaps
% ==============================================================================
\pageheader[21 DCN, VXLAN \& V2]{Data Center Network (VXLAN), YunShan OS, FW Zones \& Protocol Gaps}{Spine-Leaf Clos, 24-Bit VNI, YunShan Commit Model, Security Zones, TCP 4-Way, ARP \& ICMP}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeBlue]{Spine-Leaf (Clos) Fabric \& VXLAN Overlay Encapsulation (RFC\,7348)}
  \begin{center}
    \vspace{-3pt}
    \resizebox{\linewidth}{!}{\tikzSpineLeafVXLAN}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{VXLAN vs.\ Traditional IEEE 802.1Q VLAN (DCN Basics -- 5\% Weight)}
  {%
    \scriptsize
    \setlength{\tabcolsep}{3.0pt}
    \renewcommand{\arraystretch}{1.11}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{1.90cm} L L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{Traditional VLAN (802.1Q)} & \hdrtext{VXLAN (MAC-in-UDP)} \\
      \textbf{Tenant Scale} & 12-bit VID $\to$ \textbf{4,094} segments & 24-bit \textbf{VNI} $\to$ \textbf{16.7 Million} segments \\ \tabhline
      \textbf{Underlay Path} & L2 STP (blocks redundant links!) & L3 \textbf{Spine-Leaf ECMP} (all links active, 2 hops) \\ \tabhline
      \textbf{Encapsulation} & 4\,B L2 tag (\cmd{0x8100}) & \textbf{UDP Dst 4789} + 8\,B VXLAN (\textbf{+50\,B total}) \\ \tabhline
      \textbf{Core Entities} & Access / Trunk / Hybrid ports & \textbf{NVE / VTEP} (tunnel ends) + \textbf{BD} (1:1 to VNI) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{2pt}
  \sectitle[ceeGreen]{Huawei YunShan OS (CloudEngine / NetEngine) vs.\ Classic VRP}
  {%
    \scriptsize
    \setlength{\tabcolsep}{3.1pt}
    \renewcommand{\arraystretch}{1.11}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{YunShan Concept} & \hdrtext{Behavior \& Mandatory V2.0 CLI} \\
      \textbf{Two-Stage Config} & Classic VRP activates commands immediately. \textbf{YunShan OS} stages edits in a candidate database---nothing takes effect until \cmd{commit}! \\ \tabhline
      \textbf{Commit / Rollback} & \cmd{display configuration candidate} (preview) $\vert$ \cmd{commit} (apply) $\vert$ \cmd{clear configuration candidate} $\vert$ \cmd{rollback configuration to commit-id \textit{n}}. \\ \tabhline
      \textbf{Cloud-Native OS} & Modular microservices, container/virtualization support, native \textbf{YANG / NETCONF / RESTCONF} \& sub-second gRPC Telemetry. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[withdrawnred]{Huawei Firewall Default Security Zones \& V2.0 NAT Taxonomy}
  {%
    \scriptsize
    \setlength{\tabcolsep}{3.0pt}
    \renewcommand{\arraystretch}{1.11}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{1.55cm} K{1.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Default Zone} & \hdrtext{Priority} & \hdrtext{Role \& Interzone Direction Rule} \\
      \textbf{Local} & \rpbadge{white}{withdrawnred}{100} & Firewall itself (mgmt/routing traffic to/from CPU). \\ \tabhline
      \textbf{Trust} & \rpbadge{white}{ceeGreen}{85} & Internal corporate LAN (highest user trust). \\ \tabhline
      \textbf{DMZ} & \rpbadge{white}{wireOrange}{50} & Public-facing internal servers (Web/Mail/FTP). \\ \tabhline
      \textbf{Untrust} & \rpbadge{white}{ceeBlue}{5} & External Internet / untrusted WAN networks. \\ \grprule
      \textbf{Direction} & \rpbadge{white}{headerbg}{Policy} & \textbf{Outbound} = High $\to$ Low priority; \textbf{Inbound} = Low $\to$ High. \\ \tabhline
      \textbf{NAT Classes} & \rpbadge{white}{ceeViolet}{V2.0} & \textbf{Source NAT} (Dynamic/NAPT/Easy IP) $\vert$ \textbf{Destination NAT} (NAT Server) $\vert$ \textbf{Bidirectional NAT} (Static 1:1 / SNAT+DNAT). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{2pt}
  \sectitle[wireOrange]{High-Frequency Exam Gaps: TCP Teardown, ARP Variants \& ICMP}
  {%
    \scriptsize
    \setlength{\tabcolsep}{3.1pt}
    \renewcommand{\arraystretch}{1.11}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol Detail} & \hdrtext{Exact Exam-Tested Rule} \\
      \textbf{TCP 4-Way Close} & \cmd{FIN} $\to$ \cmd{ACK} $\to$ \cmd{FIN} $\to$ \cmd{ACK}; active closer waits in \textbf{\cmd{TIME\_WAIT} (2\,MSL)} to absorb delayed packets \& re-ACK lost final ACK. \\ \tabhline
      \textbf{Seq / Ack \& Win} & $\text{Next Ack} = \text{Peer Seq} + \text{Payload Bytes}$ (SYN/FIN count as 1 byte). \textbf{Sliding Window} dynamically throttles sender to receiver buffer size. \\ \tabhline
      \textbf{Proxy ARP} & \cmd{arp-proxy enable}: router answers ARP with its own MAC when a host lacks a default gateway or spans split L2 segments. \\ \tabhline
      \textbf{Gratuitous ARP} & ARP Request with \textbf{Target IP = Sender IP}: detects duplicate IPs (\textbf{DAD}) \& refreshes switch MAC tables after VRRP/NIC failover. \\ \tabhline
      \textbf{ICMP Types} & \textbf{8/0}: Echo Req/Reply; \textbf{3}: Dst Unreachable; \textbf{5}: Redirect; \textbf{11}: Time Exceeded (\cmd{tracert} sends TTL $= 1,2,3\dots$ to trigger Type 11 per hop). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{2pt}
  \sectitle[headerbg]{Console Port Defaults, VTY Password CLI \& Minimal DHCPv6 CLI}
  {%
    \scriptsize
    \setlength{\tabcolsep}{3.1pt}
    \renewcommand{\arraystretch}{1.10}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Setup Block} & \hdrtext{Default Parameters / Minimal VRP Commands} \\
      \textbf{Console RS-232} & \textbf{9600\,bps}, \textbf{8} data bits, \textbf{None} parity, \textbf{1} stop bit (\cmd{9600-8-N-1}), Flow Control = \textbf{None}. \\ \tabhline
      \textbf{VTY Password} & \cmd{user-interface vty 0 4} $\to$ \cmd{authentication-mode password} $\to$ \cmd{set authentication password cipher \textit{Pwd}} $\to$ \cmd{user privilege level 15}. \\ \tabhline
      \textbf{DHCPv6 Server} & \cmd{dhcp enable} $\to$ \cmd{dhcpv6 pool p1} $\to$ \cmd{address prefix 2001:db8:1::/64} $\to$ \cmd{int g0/0/0} $\to$ \cmd{dhcpv6 server p1} $\vert$ \cmd{ipv6 nd autoconfig managed-address-flag} (\cmd{M=1}). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 22: SSH/SFTP CLI, RESTCONF, Python paramiko & Troubleshooting Playbook
% ==============================================================================
\pageheader[22 SSH, RESTCONF \& Ops]{SSH/SFTP CLI, RESTCONF, Python \texttt{paramiko} \& Troubleshooting}{STelnet/SFTP VRP Config, RESTCONF vs.\ NETCONF, \texttt{paramiko} SSH Template \& Fault Playbook}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[headerbg]{Huawei VRP SSH (STelnet) \& SFTP Server CLI (TCP 22)}
  {%
    \scriptsize
    \setlength{\tabcolsep}{3.1pt}
    \renewcommand{\arraystretch}{1.11}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{5.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{VRP Command Block (\texttt{[R1]})} & \hdrtext{Mandatory Deployment Step} \\
      \cmd{rsa local-key-pair create} & Generate RSA host keys (use $\ge 2048$\,bits; required first!). \\ \tabhline
      \cmd{stelnet server enable} $\vert$ \cmd{sftp server enable} & Activate SSH remote CLI and encrypted SFTP file server. \\ \tabhline
      \cmd{aaa} $\to$ \cmd{local-user admin password cipher \textit{Pwd}} & Add \cmd{privilege level 15} \& \cmd{service-type ssh} under AAA! \\ \tabhline
      \cmd{ssh user admin authentication-type password} & Set SSH auth mode (\cmd{password}, \cmd{rsa}, or \cmd{all}). \\ \tabhline
      \cmd{ssh user admin service-type stelnet} & Use \cmd{sftp} or \cmd{all} (SFTP also needs \cmd{sftp-directory flash:}). \\ \tabhline
      \cmd{user-interface vty 0 4} $\to$ \cmd{authentication-mode aaa} & Add \textbf{\cmd{protocol inbound ssh}} (disables plaintext Telnet!). \\ \tabhline
      \cmd{display ssh server status} / \cmd{stelnet \textit{ip}} & Verify SSHv2 status, active users \& test outbound STelnet client. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{2pt}
  \sectitle[ceeBlue]{V2.0 O\&M Protocols: SNMP vs.\ NETCONF vs.\ RESTCONF vs.\ Telemetry}
  {%
    \scriptsize
    \setlength{\tabcolsep}{2.9pt}
    \renewcommand{\arraystretch}{1.11}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{1.50cm} K{1.50cm} K{1.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol} & \hdrtext{Transport} & \hdrtext{Format} & \hdrtext{Model \& V2.0 Exam Role} \\
      \textbf{SNMP} & UDP 161/162 & ASN.1/BER & MIB/OID polling + Traps; legacy monitoring. \\ \tabhline
      \textbf{NETCONF} & \rpbadge{white}{ceeBlue}{SSH 830} & XML / RPC & \textbf{YANG}; stateful session, candidate/rollback config. \\ \tabhline
      \textbf{RESTCONF} & \rpbadge{white}{ceeGreen}{HTTPS 443} & \textbf{JSON} / XML & \textbf{YANG} over stateless HTTP (\cmd{GET/POST/PUT/PATCH/DELETE}); DevOps/Web API friendly! \\ \tabhline
      \textbf{Telemetry} & gRPC / TCP & GPB / JSON & Device-pushed sub-second streaming for AI O\&M. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{2pt}
  \sectitle[ceeGreen]{HCIA-Datacom V2.0 Python \texttt{paramiko} SSH Automation Template}
  \noindent\colorbox{rowalt}{%
    \parbox{\dimexpr\linewidth-2\fboxsep\relax}{%
      \ttfamily\fontsize{6.2}{7.2}\selectfont
      \textcolor{ceeViolet}{import} paramiko, time\\
      ssh = paramiko.SSHClient()\\
      ssh.set\_missing\_host\_key\_policy(paramiko.AutoAddPolicy()) \textcolor{black!55}{\# accept host key}\\
      ssh.connect(\textcolor{ceeGreen!75!black}{"192.168.1.1"}, port=\textcolor{wireOrange}{22}, username=\textcolor{ceeGreen!75!black}{"admin"}, password=\textcolor{ceeGreen!75!black}{"Huawei@123"})\\
      cli = ssh.invoke\_shell() \textcolor{black!55}{\# interactive VRP session}\\
      cli.send(\textcolor{ceeGreen!75!black}{"screen-length 0 temporary\textbackslash n"})\\
      cli.send(\textcolor{ceeGreen!75!black}{"system-view\textbackslash n vlan 20\textbackslash n quit\textbackslash n return\textbackslash n display vlan\textbackslash n"})\\
      time.sleep(\textcolor{wireOrange}{1.5})\\
      output = cli.recv(\textcolor{wireOrange}{65535}).decode(\textcolor{ceeGreen!75!black}{"utf-8"})\\
      \textcolor{ceeViolet}{print}(output); ssh.close()
    }%
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeViolet]{Structured Network Troubleshooting Workflow (10\% Exam Weight)}
  \begin{center}
    \vspace{-3pt}
    \resizebox{\linewidth}{!}{\tikzTroubleshootFlow}
    \vspace{-4pt}
  \end{center}

  \sectitle[wireOrange]{Fault Localization Method Selection Matrix}
  {%
    \scriptsize
    \setlength{\tabcolsep}{3.1pt}
    \renewcommand{\arraystretch}{1.11}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Method} & \hdrtext{Best Scenario \& Execution Rule} \\
      \textbf{Bottom-Up (L1$\to$L7)} & Check LEDs/cables/transceivers $\to$ VLAN/STP/ARP $\to$ IP/OSPF $\to$ App. Ideal for new installs or suspected physical/L2 faults. \\ \tabhline
      \textbf{Top-Down (L7$\to$L1)} & Start at browser/DNS/ACL/L4 ports downward. Ideal when \cmd{ping} succeeds or only a single application fails. \\ \tabhline
      \textbf{Divide-\&-Conquer} & Test \textbf{L3 first} (\cmd{ping} GW \& remote IP): failure $\Rightarrow$ debug L1--L3; success $\Rightarrow$ debug L4--L7. \textbf{Fastest general method!} \\ \tabhline
      \textbf{Compare / Swap} & Diff working vs.\ broken config (\cmd{display current-configuration}) or substitute known-good patch cord / SFP / port. \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{2pt}
  \sectitle[headerbg]{VRP Diagnostic Toolkit, Ping/Tracert Flags \& Debugging Safety}
  {%
    \scriptsize
    \setlength{\tabcolsep}{3.1pt}
    \renewcommand{\arraystretch}{1.10}
    \rowcolors{2}{rowalt}{white}
    \begin{tabularx}{\linewidth}{M{4.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Diagnostic Command} & \hdrtext{Purpose \& High-Value Flags} \\
      \cmd{ping -a \textit{src} -c 5 -s 1472 -f \textit{dst}} & \cmd{-a} source IP, \cmd{-c} count, \cmd{-s} payload, \cmd{-f} set DF (MTU test). \\ \tabhline
      \cmd{tracert -a \textit{src} -m 15 \textit{dst}} & Pinpoint exact failing hop (\cmd{* * *} = ICMP filtered or blackhole). \\ \tabhline
      \cmd{display interface [g0/0/0]} & Check Phy/Proto UP, CRC/input errors, duplex, drops \& load. \\ \tabhline
      \cmd{display logbuffer} / \cmd{trapbuffer} & Audit link flaps, OSPF/STP state changes \& AAA login failures. \\ \tabhline
      \cmd{display cpu-usage} / \cmd{memory-usage} & Verify device health before running live protocol debugs. \\ \tabhline
      \cmd{debugging \textit{proto}} + \cmd{terminal debugging} & Live packet trace (User View); \textbf{always end with \cmd{undo debugging all}}! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \notebox[hybridbg]{withdrawnred}{HCIA-Datacom V2.0 Survival Traps: \normalfont
    \textbf{1.} \trap{YunShan OS changes do NOTHING until \cmd{commit}} is executed.
    \textbf{2.} SSH fails silently unless BOTH \cmd{protocol inbound ssh} (VTY) AND \cmd{ssh user \textit{u} service-type stelnet} exist.
    \textbf{3.} \cmd{paramiko} needs \cmd{AutoAddPolicy()} to avoid unknown host-key exceptions on first connect.
    \textbf{4.} Never leave \cmd{debugging} active in production---it spikes CPU and can drop OSPF/STP adjacencies!}
\end{minipage}
"""


def validate_tex(filename: str, content: str) -> list[str]:
    """Verify balanced braces, balanced begin/end, and exact column counts in every tabularx."""
    errors: list[str] = []
    # Check brace balance (ignoring escaped \{ \})
    depth = 0
    for idx, line in enumerate(content.splitlines(), 1):
        code = re.sub(r"(?<!\\)%.*$", "", line)
        code = code.replace(r"\{", "").replace(r"\}", "")
        depth += code.count("{") - code.count("}")
        if depth < 0:
            errors.append(f"{filename}:{idx}: Unmatched closing brace '}}'")
            depth = 0
    if depth != 0:
        errors.append(f"{filename}: Unbalanced braces (net depth = {depth})")

    # Check tabularx column counts & unescaped &
    lines = content.splitlines()
    in_tab = False
    expected_cols = 0
    for idx, line in enumerate(lines, 1):
        code = re.sub(r"(?<!\\)%.*$", "", line).strip()
        m_start = re.search(r"\\begin\{tabularx\}\{[^}]+\}\{(.+)\}", code)
        if m_start:
            spec = m_start.group(1)
            # Count column specifiers: L, X, l, c, r, M{...}, K{...}, N{...}, p{...}
            spec_clean = re.sub(r"\{[^}]*\}", "", spec)
            expected_cols = len(re.findall(r"[LXlcrMKNp]", spec_clean))
            in_tab = True
            if "L" not in spec_clean and "X" not in spec_clean:
                errors.append(f"{filename}:{idx}: tabularx missing stretchable L/X column")
            continue
        if r"\end{tabularx}" in code:
            if not code.endswith(r"\par"):
                errors.append(f"{filename}:{idx}: \\end{{tabularx}} missing trailing \\par")
            in_tab = False
            continue
        if not in_tab:
            # Outside tables, no unescaped & should appear in titles/notes
            if re.search(r"(?<!\\)&", code) and not code.startswith(r"\newcommand"):
                errors.append(f"{filename}:{idx}: Unescaped '&' outside table: {code[:70]}")
            continue
        if not code or code.startswith(r"\rowcolor") or code.startswith(r"\multicolumn"):
            continue
        if r"\\" in code:
            unescaped_amps = len(re.findall(r"(?<!\\)&", code))
            if unescaped_amps != expected_cols - 1:
                errors.append(
                    f"{filename}:{idx}: Expected {expected_cols - 1} '&' separators "
                    f"({expected_cols} cols), found {unescaped_amps}: {code[:80]}"
                )
    return errors


def backup_and_write(path: pathlib.Path, new_text: str, dry_run: bool) -> None:
    if dry_run:
        print(f"  [dry-run] Would write {path}")
        return
    if path.exists():
        bak = path.with_suffix(path.suffix + ".bak")
        if not bak.exists():
            shutil.copy2(path, bak)
    path.write_text(new_text, encoding="utf-8")


def patch_tab_definitions(text: str, filename: str) -> tuple[str, bool]:
    """Detect how edge tabs are registered (e.g. Page 20 / Auto) and append Pages 21 & 22."""
    if any(tok in text for tok in ("21/DCN", "{DCN}", "{21}{DCN}", "V2Ops", "sec_v2_delta")):
        if "V2Ops" in text and "DCN" in text:
            return text, False

    # Pattern A: Macro call like \addtab{20}{Auto}{color} or \registertab{...}{Auto}{...}
    pat_macro = re.compile(
        r"(^[ \t]*\\[a-zA-Z@]*tab[a-zA-Z@]*\{20\}\{[^}]*\}(?:\{[^}]*\})*[^\n]*\n)",
        re.MULTILINE,
    )
    m = pat_macro.search(text)
    if m:
        line20 = m.group(1)
        # Extract macro name & color style from line 20
        m_parts = re.match(r"^([ \t]*\\[a-zA-Z@]*tab[a-zA-Z@]*)\{20\}\{[^}]*\}(.*)$", line20.rstrip("\n"))
        if m_parts:
            cmd_prefix, tail = m_parts.group(1), m_parts.group(2)
            # Replace color argument if present in tail
            t21 = re.sub(r"\{[a-zA-Z0-9!_]+\}", "{ceeBlue}", tail, count=1) if "{" in tail else tail
            t22 = re.sub(r"\{[a-zA-Z0-9!_]+\}", "{ceeViolet}", tail, count=1) if "{" in tail else tail
            addition = f"{cmd_prefix}{{21}}{{DCN}}{t21}\n{cmd_prefix}{{22}}{{V2Ops}}{t22}\n"
            return text[:m.end()] + addition + text[m.end():], True

    # Pattern B: \foreach comma-separated list containing 20/Auto/... or 20/Auto
    pat_foreach_3 = re.compile(r"(20/Auto/[a-zA-Z0-9!_]+)")
    if pat_foreach_3.search(text):
        new_text = pat_foreach_3.sub(r"\1,\n    21/DCN/ceeBlue,\n    22/V2Ops/ceeViolet", text, count=1)
        return new_text, True

    pat_foreach_2 = re.compile(r"(20/Auto)(?![/a-zA-Z])")
    if pat_foreach_2.search(text):
        new_text = pat_foreach_2.sub(r"\1, 21/DCN, 22/V2Ops", text, count=1)
        return new_text, True

    return text, False


def patch_main_tex(root: pathlib.Path, dry_run: bool) -> bool:
    main_p = root / "main.tex"
    if not main_p.exists():
        print("WARN: main.tex not found in current directory.")
        return False

    s = main_p.read_text(encoding="utf-8")
    changed = False

    # 1. Input macros_v2 after macros_secwan
    if "macros_v2" not in s:
        if r"\input{macros_secwan}" in s:
            s = s.replace(r"\input{macros_secwan}", "\\input{macros_secwan}\n\\input{macros_v2}", 1)
            changed = True
            print("  + main.tex: Added \\input{macros_v2}")
        elif r"\input{macros_secwan.tex}" in s:
            s = s.replace(r"\input{macros_secwan.tex}", "\\input{macros_secwan.tex}\n\\input{macros_v2.tex}", 1)
            changed = True
            print("  + main.tex: Added \\input{macros_v2.tex}")
        else:
            print("  ! main.tex: Could not find \\input{macros_secwan}; please add \\input{macros_v2} manually.")

    # 2. Input sec_v2_delta after sec_mgmt_sdn
    if "sec_v2_delta" not in s:
        if r"\input{sec_mgmt_sdn}" in s:
            s = s.replace(r"\input{sec_mgmt_sdn}", "\\input{sec_mgmt_sdn}\n\\clearpage\n\\input{sec_v2_delta}", 1)
            # Avoid double \clearpage if sec_mgmt_sdn already ends with one
            s = s.replace("\\input{sec_mgmt_sdn}\n\\clearpage\n\\input{sec_v2_delta}",
                          "\\input{sec_mgmt_sdn}\n\\clearpage\n\\input{sec_v2_delta}")
            changed = True
            print("  + main.tex: Added \\clearpage + \\input{sec_v2_delta}")
        elif r"\input{sec_mgmt_sdn.tex}" in s:
            s = s.replace(r"\input{sec_mgmt_sdn.tex}", "\\input{sec_mgmt_sdn.tex}\n\\clearpage\n\\input{sec_v2_delta.tex}", 1)
            changed = True
            print("  + main.tex: Added \\clearpage + \\input{sec_v2_delta.tex}")
        else:
            print("  ! main.tex: Could not find \\input{sec_mgmt_sdn}; please add \\input{sec_v2_delta} manually.")

    # 3. Tabs in main.tex (if registered here)
    s2, tab_patched = patch_tab_definitions(s, "main.tex")
    if tab_patched:
        s = s2
        changed = True
        print("  + main.tex: Appended clickable edge tabs 21 (DCN) & 22 (V2Ops)")

    if changed:
        backup_and_write(main_p, s, dry_run)
    return tab_patched


def patch_preamble_tabs(root: pathlib.Path, dry_run: bool) -> bool:
    pre_p = root / "preamble.tex"
    if not pre_p.exists():
        return False
    s = pre_p.read_text(encoding="utf-8")
    s2, tab_patched = patch_tab_definitions(s, "preamble.tex")
    if tab_patched:
        print("  + preamble.tex: Appended clickable edge tabs 21 (DCN) & 22 (V2Ops)")
        backup_and_write(pre_p, s2, dry_run)
    return tab_patched


def patch_sec_index(root: pathlib.Path, dry_run: bool) -> None:
    idx_p = root / "sec_index.tex"
    if not idx_p.exists():
        return
    s = idx_p.read_text(encoding="utf-8")
    changed = False

    # Update "20 Pages" / "10 Duplex" counts if present
    for old, new in [
        ("20 Pages", "22 Pages"),
        ("20 pages", "22 pages"),
        ("10 Duplex", "11 Duplex"),
        ("10 duplex", "11 duplex"),
        ("1--20", "1--22"),
    ]:
        if old in s:
            s = s.replace(old, new)
            changed = True

    # Append index rows for Pages 21 & 22 if not already present
    if "VXLAN" not in s and "21" not in re.findall(r"\b21\b", s):
        # Find the row mentioning Page 20 / Python & Campus / Auto
        lines = s.splitlines(True)
        for i, line in enumerate(lines):
            if ("20" in line) and ("Python" in line or "Campus" in line or "Auto" in line) and (r"\\" in line):
                # Count columns in this row to match schema
                cols = len(re.findall(r"(?<!\\)&", line)) + 1
                end_rule = r"\tabhline"
                if r"\tabbottomrule" in line:
                    lines[i] = line.replace(r"\tabbottomrule", r"\tabhline")
                if cols == 3:
                    r21 = "      \\rpbadge{white}{ceeBlue}{21} & \\textbf{DCN, VXLAN \\& V2} & Spine-Leaf, 24-bit VNI, YunShan OS, FW Zones, TCP 4-Way, ARP \\& ICMP \\\\ \\tabhline\n"
                    r22 = "      \\rpbadge{white}{ceeViolet}{22} & \\textbf{SSH, RESTCONF \\& Ops} & STelnet/SFTP CLI, RESTCONF, Python \\cmd{paramiko} \\& Troubleshooting \\\\ \\tabbottomrule\n"
                elif cols == 4:
                    r21 = "      \\rpbadge{white}{ceeBlue}{21} & \\textbf{21/DCN} & DCN, VXLAN, YunShan OS \\& Gaps & Spine-Leaf, 24-b VNI, \\cmd{commit}, FW Zones, TCP/ARP/ICMP \\\\ \\tabhline\n"
                    r22 = "      \\rpbadge{white}{ceeViolet}{22} & \\textbf{22/V2Ops} & SSH, RESTCONF, \\texttt{paramiko} \\& Ops & STelnet/SFTP CLI, RESTCONF, Python SSH \\& Fault Playbook \\\\ \\tabbottomrule\n"
                else:
                    r21 = r22 = ""
                if r21:
                    lines.insert(i + 1, r21)
                    lines.insert(i + 2, r22)
                    s = "".join(lines)
                    changed = True
                    print(f"  + sec_index.tex: Added Index rows for Pages 21 & 22 ({cols}-col table)")
                break

    if changed:
        backup_and_write(idx_p, s, dry_run)


def main() -> int:
    parser = argparse.ArgumentParser(description="Add HCIA-Datacom V2.0 Delta Pages (21-22) to binder.")
    parser.add_argument("--dry-run", action="store_true", help="Validate & inspect without writing files")
    parser.add_argument("--build", action="store_true", help="Run `make clean-cache && make` after patching")
    args = parser.parse_args()

    root = pathlib.Path.cwd()
    print(f"==> Working directory: {root}")

    # 1. Validate generated LaTeX payloads before writing anything
    errs = validate_tex("macros_v2.tex", MACROS_V2_TEX) + validate_tex("sec_v2_delta.tex", SEC_V2_DELTA_TEX)
    if errs:
        print("VALIDATION FAILED:")
        for e in errs:
            print("  -", e)
        return 1
    print("  [ok] Built-in LaTeX validator passed (0 unescaped '&', balanced braces, valid tabularx specs)")

    # 2. Write macros_v2.tex and sec_v2_delta.tex
    backup_and_write(root / "macros_v2.tex", MACROS_V2_TEX.lstrip("\n"), args.dry_run)
    backup_and_write(root / "sec_v2_delta.tex", SEC_V2_DELTA_TEX.lstrip("\n"), args.dry_run)
    print("  + Wrote macros_v2.tex (2 cached TikZ diagrams: fig-spineleafvxlan, fig-troubleshootflow)")
    print("  + Wrote sec_v2_delta.tex (Pages 21 & 22: DCN/VXLAN/YunShan/Gaps & SSH/RESTCONF/paramiko/Ops)")

    # 3. Patch main.tex, preamble.tex (tabs), and sec_index.tex
    tabs_done = patch_main_tex(root, args.dry_run)
    if not tabs_done:
        tabs_done = patch_preamble_tabs(root, args.dry_run)
    if not tabs_done:
        print("  ! NOTE: Edge-tab registration list was not auto-matched in main.tex/preamble.tex.")
        print("    Check where tab 20 (Auto) is defined and append tabs 21 (DCN, ceeBlue) & 22 (V2Ops, ceeViolet).")

    patch_sec_index(root, args.dry_run)

    # 4. Optional build
    if args.build and not args.dry_run:
        print("==> Rebuilding binder with TikZ cache...")
        subprocess.run(["make", "clean-cache"], check=True)
        subprocess.run(["make"], check=True)

    print("==> Done! Next step: run `./build_and_verify.sh` (or `make clean-cache && make`).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
