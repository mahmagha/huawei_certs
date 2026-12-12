#!/usr/bin/env python3
r"""
gen_sdwan_phase3.py — Phase 2 Hotfix + Phase 3 Final Production Sheets (Pages 14-20)
1. Escapes '&' in sec_ha_spr.tex:91 and sec_sdwan_core.tex:39.
2. Populates final 7 sheets (Pages 14-20):
   - macros_sdwexp_ops.tex : 7 cached hw_tikz diagrams (App-ID/Steer, A-FEC, Cloud, Sec, O&M, Plan, Practice)
   - sec_sdwan_exp.tex     : P14 [SDWApp], P15 [SDWOpt], P16 [Cloud]
   - sec_sdwan_ops.tex     : P17 [SDWSec], P18 [SDWOM], P19 [SDWPlan], P20 [SDWPrac]

Usage:
    cd ~/Projects/huawei/binders/hcip-sdwan
    python3 gen_sdwan_phase3.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_SDWEXP_OPS = r"""% ==============================================================================
% macros_sdwexp_ops.tex — Shared hw_tikz Diagrams for Pages 14-20 (Exp & Ops)
% ==============================================================================

% ---- P14: 3 App-ID Engines & SLA / Bandwidth Traffic Steering (Lab 5.5) ------
\newcommand{\tikzSdwanAppSteer}{%
  \cachetikz{sdw-app-steer}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: 3 Application Identification Engines
      \hwPane{0.00, 0.00}{6.65, 3.05}{wireBrown}{3 App-ID Engines (L3--L7: 6,000+ Apps Identified)}

      \node[hw box, hw blue, minimum width=1.92cm, minimum height=1.28cm] (a1) at (1.16, 1.72)
        {\textbf{1. SA Engine}\hwSub{6,000+ Signatures}\hwSub{VoIP, Video, ERP}\hwSub{Deep Packet Insp.}};
      \node[hw box, hw green, minimum width=1.92cm, minimum height=1.28cm] (a2) at (3.32, 1.72)
        {\textbf{2. FPI (1st-Pkt)}\hwSub{DNS / TLS SNI}\hwSub{Office 365 / SaaS}\hwSub{Steer on 1st Pkt!}};
      \node[hw box, hw orange, minimum width=1.92cm, minimum height=1.28cm] (a3) at (5.48, 1.72)
        {\textbf{3. Custom Rules}\hwSub{5-Tuple / IP / Port}\hwSub{URL / DSCP Match}\hwSub{Private Apps}};

      \hwNoteStrip[hw yellow]{3.32, 0.36}{6.15cm}{Doubles L3--L7 identification accuracy; zero misrouted 1st SaaS flows!}

      % Right Pane: Bandwidth & SLA Threshold Steering (80% / 50%)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeBlue}{Application-Aware Steering: SLA + BW Hysteresis (80\% / 50\%)}

      \node[hw dev, hw blue, minimum width=1.60cm, minimum height=0.66cm] (br) at (8.02, 1.66)
        {Branch CPE\hwSub{App SLA + BW}\hwSub{Monitoring}};
      \node[hw box, hw green, minimum width=3.15cm, minimum height=0.56cm] (mp) at (11.88, 2.20)
        {\textbf{Primary: MPLS (20M)}\hwSub{VIP Voice/Video (Always Primary)}};
      \node[hw box, hw orange, minimum width=3.15cm, minimum height=0.56cm] (in) at (11.88, 1.12)
        {\textbf{Backup: Internet (100M)}\hwSub{Overflow Bulk if MPLS $>$ 80\%!}};

      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (br.east) -- node[hw lbl, above=1pt, sloped, text=ceeGreen!80!black] {VIP + $<$50\% Back} (mp.west);
      \draw[hw dasharr, wireOrange, line width=0.85pt] (br.east) -- node[hw lbl, below=1pt, sloped, text=wireOrange] {BW $>$80\% / SLA Fail} (in.west);

      \hwNoteStrip[hw blue]{10.38, 0.34}{6.35cm}{\textbf{Hysteresis Anti-Flap:} Offloads low-pri at \textbf{$>80\%$}, switches back at \textbf{$<50\%$}!}
    \end{tikzpicture}%
  }%
}

% ---- P15: Intelligent A-FEC (20% Packet Loss) & Packet Duplication -----------
\newcommand{\tikzSdwanAfecOpt}{%
  \cachetikz{sdw-afec-opt}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Huawei Adaptive FEC (A-FEC): Dynamic Redundancy Coding Recovers Up to 20\% Video Packet Loss}

      \node[hw dev, hw blue, minimum width=2.45cm, minimum height=0.68cm] (tx) at (1.65, 1.72)
        {Branch 1 CPE (Tx)\hwSub{Built-in WOC / A-FEC}\hwSub{Adds Adaptive Parity Pkts}};
      \node[hw box, hw red, minimum width=3.65cm, minimum height=0.72cm] (net) at (6.90, 1.72)
        {\textbf{Lossy Internet WAN}\hwSub{Up to \textbf{20\% Packet Loss} ($\times$)}\hwSub{Real-Time Loss Feedback $\to$ Tunes Window}};
      \node[hw dev, hw green, minimum width=2.45cm, minimum height=0.68cm] (rx) at (12.15, 1.72)
        {Branch 2 / HQ CPE (Rx)\hwSub{A-FEC Decoder}\hwSub{Reconstructs Lost Frames!}};

      \draw[hw arr, ceeBlue, line width=0.90pt] (tx.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Data + Parity} (net.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (net.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {0\% App Freeze} (rx.west);

      % Bottom overhead strip
      \node[hw seg, hw aqua, minimum width=3.95cm] (b1) at (2.40, 0.86) {5\% Loss $\to$ 7\% Overhead\hwSub{HD Video, Zero Freeze}};
      \node[hw seg, hw orange, minimum width=4.25cm] (b2) at (6.90, 0.86) {10\% Loss $\to$ 11\% Overhead\hwSub{Zero Artifact / Freeze}};
      \node[hw seg, hw green, minimum width=4.05cm] (b3) at (11.40, 0.86) {20\% Loss $\to$ 22\% Overhead\hwSub{Zero Artifact / Freeze!}};

      \hwNoteStrip[hw green]{6.90, 0.26}{13.20cm}{\textbf{A-FEC vs Static FEC vs Duplication:} A-FEC scales overhead dynamically; \textbf{Multi-Path Packet Duplication} sends copies on 2 links for ultra-critical VoIP!}
    \end{tikzpicture}%
  }%
}

% ---- P16: Cloud Interconnection — Public Cloud IaaS vCPE & SaaS Breakout -----
\newcommand{\tikzSdwanCloud}{%
  \cachetikz{sdw-cloud-conn}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Public Cloud IaaS Integration (vCPE / VPC)
      \hwPane{0.00, 0.00}{6.70, 3.05}{ceeBlue}{IaaS Public Cloud Access (Automated NFV vCPE)}

      \node[hw dev, hw green, minimum width=1.65cm, minimum height=0.60cm] (br1) at (1.10, 1.48) {Branch CPE\hwSub{Hybrid WAN}};
      \node[hw dev, hw blue, minimum width=1.78cm, minimum height=0.62cm] (vc) at (3.55, 1.48) {Cloud vCPE\hwSub{Auto-Deployed}\hwSub{by NCE API}};
      \node[hw box, hw violet, minimum width=1.55cm, minimum height=0.72cm] (vpc) at (5.75, 1.48) {\textbf{Public VPC}\hwSub{AWS / Azure}\hwSub{Huawei Cloud}};
      \node[hw box, hw aqua, minimum width=3.45cm, minimum height=0.42cm] (nc) at (3.55, 2.38) {\textbf{iMaster NCE-WAN} (Calls Cloud API)};

      \draw[hw biarr, ceeGreen!80!black, line width=0.85pt] (br1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {IPsec} (vc.west);
      \draw[hw biarr, ceeViolet] (vc.east) -- (vpc.west);
      \draw[hw dasharr, fiberAqua!85!black] (nc.south) -- (vc.north);

      \hwNoteStrip[hw blue]{3.35, 0.34}{6.20cm}{Treats Public Cloud VPC as a native SD-WAN site (zero manual vCPE CLI!).}

      % Right Pane: SaaS Access Optimization (3 Paths)
      \hwPane{7.00, 0.00}{13.80, 3.05}{wireOrange}{SaaS Cloud Access Optimization (Direct Local vs Pop/HQ)}

      \node[hw dev, hw orange, minimum width=1.60cm, minimum height=0.62cm] (br2) at (8.05, 1.56) {Branch CPE\hwSub{FPI + SLA}};
      \node[hw box, hw green, minimum width=2.45cm, minimum height=0.46cm] (p1) at (11.95, 2.26) {\textbf{1. Local Internet Breakout}\hwSub{Fastest / Saves MPLS BW}};
      \node[hw box, hw aqua, minimum width=2.45cm, minimum height=0.46cm] (p2) at (11.95, 1.56) {\textbf{2. Nearest PoP / SaaS GW}\hwSub{Cross-Border Acceleration}};
      \node[hw box, hw muted, minimum width=2.45cm, minimum height=0.46cm] (p3) at (11.95, 0.86) {\textbf{3. HQ Centralized Breakout}\hwSub{Strict Security Audit}};

      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (br2.east) -- (p1.west);
      \draw[hw arr, fiberAqua!85!black] (br2.east) -- (p2.west);
      \draw[hw dasharr, shellline] (br2.east) -- (p3.west);

      \hwNoteStrip[hw orange]{10.40, 0.28}{6.28cm}{Probes real-time HTTP/DNS latency to SaaS (e.g., O365) \& picks best exit!}
    \end{tikzpicture}%
  }%
}

% ---- P17: SD-WAN End-to-End Security & VAS Service Chaining ------------------
\newcommand{\tikzSdwanSec}{%
  \cachetikz{sdw-security-vas}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{End-to-End SD-WAN Security Architecture: System/Control, Encrypted Overlay \& Branch VAS Service Chain}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (s1) at (2.25, 1.72)
        {\textbf{1. Control \& Mgmt Sec}\hwSub{Device Cert + ESN Auth}\hwSub{NETCONF/TLS + DTLS to RR}\hwSub{RBAC Multi-Tenant Isolation}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (s2) at (6.90, 1.72)
        {\textbf{2. Data Plane Encryption}\hwSub{IPsec ESP (AES-256 / GCM)}\hwSub{RR Centralized Key Rotation}\hwSub{Strict Per-VN VRF Isolation}};
      \node[hw box, hw red, minimum width=4.05cm, minimum height=1.24cm] (s3) at (11.55, 1.72)
        {\textbf{3. Branch Security \& VAS}\hwSub{Built-in CPE FW / IPS / URL / AV}\hwSub{uCPE 3rd-Party VNF Chain}\hwSub{Cloud Security (SASE / FW)}};

      \draw[hw biarr, ceeBlue] (s1.east) -- (s2.west);
      \draw[hw biarr, withdrawnred] (s2.east) -- (s3.west);

      \hwNoteStrip[hw red]{6.90, 0.36}{13.20cm}{\textbf{VAS Orchestration:} Drag-and-drop service chaining on NCE-WAN steers local-breakout Internet traffic through Firewall/IPS VNFs in minutes!}
    \end{tikzpicture}%
  }%
}

% ---- P18: SD-WAN Visualized Intelligent O&M (45+ Views — Lab 5.6) ------------
\newcommand{\tikzSdwanOm}{%
  \cachetikz{sdw-visual-om}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{iMaster NCE-WAN Visualized O\&M: Real-Time Telemetry $\to$ 45+ Multi-Dimensional Views (Lab 5.6)}

      \node[hw box, hw blue, minimum width=2.45cm, minimum height=1.24cm] (o1) at (1.55, 1.72)
        {\textbf{Global GIS Map}\hwSub{Site Health Colors}\hwSub{Link SLA Status}\hwSub{Minute-Level Alarms}};
      \node[hw box, hw green, minimum width=2.55cm, minimum height=1.24cm] (o2) at (4.70, 1.72)
        {\textbf{Link \& Tunnel}\hwSub{Delay / Jitter / Loss}\hwSub{BW Utilization \%}\hwSub{Tunnel Up/Down}};
      \node[hw box, hw orange, minimum width=2.55cm, minimum height=1.24cm] (o3) at (7.95, 1.72)
        {\textbf{App Visibility}\hwSub{Top-N App Traffic}\hwSub{App Quality Score}\hwSub{Steering Audit Log}};
      \node[hw box, hw red, minimum width=3.15cm, minimum height=1.24cm] (o4) at (11.65, 1.72)
        {\textbf{Remote Fault Tools}\hwSub{1-Click Ping / Tracert}\hwSub{Flow Diag \& Pkt Capture}\hwSub{Batch Upgrade / ESN Swap}};

      \draw[hw arr, ceeBlue] (o1.east) -- (o2.west);
      \draw[hw arr, ceeGreen!80!black] (o2.east) -- (o3.west);
      \draw[hw arr, wireOrange] (o3.east) -- (o4.west);

      \hwNoteStrip[hw violet]{6.90, 0.36}{13.20cm}{\textbf{45+ Customizable Views:} Filter by \textbf{Site}, \textbf{Link}, \textbf{Application}, \textbf{Device}, or \textbf{User} for rapid root-cause isolation!}
    \end{tikzpicture}%
  }%
}

% ---- P19: SD-WAN Planning & 4-Layer Reliability Design Matrix ----------------
\newcommand{\tikzSdwanPlan}{%
  \cachetikz{sdw-plan-ha}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{SD-WAN Engineering Planning Workflow: Sizing $\to$ Addressing $\to$ Topology $\to$ 4-Layer Reliability}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (p1) at (1.72, 1.74)
        {\textbf{1. Site Sizing}\hwSub{Peak BW + IPSec Rate}\hwSub{Tunnel Count \& Apps}\hwSub{Pick AR6120 / 6280 / 6300}};
      \node[hw step, hw aqua, minimum width=2.85cm, minimum height=1.18cm] (p2) at (5.16, 1.74)
        {\textbf{2. Resource Plan}\hwSub{Transport Networks}\hwSub{Underlay / Overlay IPs}\hwSub{BGP AS \& VN VRFs}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (p3) at (8.60, 1.74)
        {\textbf{3. Role Placement}\hwSub{Dual Hubs + Dual RRs}\hwSub{IWG for Legacy MPLS}\hwSub{vCPE in Public Clouds}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (p4) at (12.04, 1.74)
        {\textbf{4. 4-Layer HA}\hwSub{Dual CPE + Interlink}\hwSub{Multi-Link (MPLS+Inet)}\hwSub{Dual Hub + NCE Cluster}};

      \draw[hw arr, ceeBlue] (p1.east) -- (p2.west);
      \draw[hw arr, fiberAqua!85!black] (p2.east) -- (p3.west);
      \draw[hw arr, ceeGreen!80!black] (p3.east) -- (p4.west);

      \hwNoteStrip[hw muted]{6.90, 0.36}{13.20cm}{\textbf{Sizing Rule:} Always size CPEs for \textbf{IPsec + App-ID + Security (FW/IPS)} throughput — never raw L3 routing throughput!}
    \end{tikzpicture}%
  }%
}

% ---- P20: End-to-End Multi-Branch SD-WAN Enterprise Practice Topology --------
\newcommand{\tikzSdwanPractice}{%
  \cachetikz{sdw-practice-e2e}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{End-to-End Enterprise Multi-Branch SD-WAN Practice Blueprint (HQ + Branches + Legacy + Cloud)}

      \node[hw box, hw violet, minimum width=4.65cm, minimum height=0.56cm] (ctl) at (6.90, 2.30)
        {\textbf{iMaster NCE-WAN Cluster + Dual RRs (vRR1 / vRR2)}\hwSub{Centralized Orchestration, ZTP, App-Steering \& Visual O\&M}};

      \node[hw dev, hw blue, minimum width=2.65cm, minimum height=0.64cm] (hq) at (1.78, 1.15)
        {HQ / DC (Dual Hub)\hwSub{CPE1+CPE2 Interlink}\hwSub{MPLS + Inet + ERP/DC}};
      \node[hw dev, hw green, minimum width=2.55cm, minimum height=0.64cm] (br) at (5.20, 1.15)
        {Branch Sites (100+)\hwSub{ZTP (Email/USB/DHCP)}\hwSub{MPLS + Inet + 5G}};
      \node[hw dev, hw orange, minimum width=2.55cm, minimum height=0.64cm] (leg) at (8.62, 1.15)
        {Legacy MPLS Sites\hwSub{Connected via IWG}\hwSub{Zero Disrupt Migration}};
      \node[hw dev, hw aqua, minimum width=2.55cm, minimum height=0.64cm] (cld) at (12.04, 1.15)
        {IaaS / SaaS Cloud\hwSub{Auto vCPE + Local Exit}\hwSub{A-FEC + FPI Steering}};

      \draw[hw biarr, ceeBlue] (hq.east) -- (br.west);
      \draw[hw biarr, wireOrange] (br.east) -- (leg.west);
      \draw[hw biarr, fiberAqua!85!black] (leg.east) -- (cld.west);
      \draw[hw dasharr, ceeViolet] ([xshift=-1.60cm]ctl.south) -- (hq.north);
      \draw[hw dasharr, ceeViolet] ([xshift=-0.50cm]ctl.south) -- (br.north);
      \draw[hw dasharr, ceeViolet] ([xshift=0.50cm]ctl.south) -- (leg.north);
      \draw[hw dasharr, ceeViolet] ([xshift=1.60cm]ctl.south) -- (cld.north);

      \hwNoteStrip[hw blue]{6.90, 0.28}{13.20cm}{\textbf{Result:} Minutes-level branch rollout, 50\%+ WAN OPEX savings via Internet+MPLS hybrid steering, and deterministic VIP app SLA!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SDWAN_EXP = r"""% ==============================================================================
% sec_sdwan_exp.tex — Pages 14-16 [SDWApp, SDWOpt, Cloud]: App Experience & Cloud
% ==============================================================================

% ==============================================================================
% PAGE 14 [SDWApp]: Application Identification & Intelligent Traffic Steering
% ==============================================================================
\pageheader[14 App-ID \& Steer]{SD-WAN Experience I: 3 App-ID Engines \& Intelligent Traffic Steering (Lab 5.5)}{SA 6000+ Signatures, First-Packet Identification (FPI), Custom Apps, 4 Steering Modes \& 80\% / 50\% BW Hysteresis}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{3 App-ID Engines \& SLA / Bandwidth Hysteresis Steering (Lab 5.5)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanAppSteer}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Four Intelligent Traffic Steering Modes in Huawei SD-WAN}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Steering Mode} & \hdrtext{Decision Logic \& Ideal Application Class} \\
      \textbf{1. Application Quality (SLA)} & Continuously measures per-link \textbf{Delay, Jitter, and Packet Loss} (via active probes). If primary link breaches app SLA threshold, switches flow in sub-second to a compliant backup link! \\ \tabhline
      \textbf{2. Bandwidth Utilization} & Monitors primary link group load: when utilization exceeds \textbf{80\%}, overflows low-priority traffic to backup; switches back only when load drops below \textbf{50\%} (prevents route oscillation!). \\ \tabhline
      \textbf{3. Priority-Based} & Pins VIP apps (voice, ERP, financial transactions) strictly to MPLS primary; pins bulk/guest apps to Internet; uses failover only on total link outage. \\ \tabhline
      \textbf{4. Load Balancing} & Splits traffic proportionally across multiple active links (e.g., MPLS 20M + Internet 100M) by \textbf{link bandwidth weight} for maximum WAN utilization! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Three Application Identification Engines (Exam Favorite!)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{App-ID Engine} & \hdrtext{How It Works \& Problem Solved} \\
      \textbf{1. SA (Service Awareness)} & Deep Packet Inspection (DPI) with a built-in signature DB of \textbf{6,000+ apps} (VoIP, Zoom, SAP, ERP); regularly updated from Huawei security center! \\ \tabhline
      \textbf{2. FPI (First-Packet ID)} & Traditional DPI needs 3--5 packets (first packets misrouted!). \textbf{FPI} caches DNS/IP/SNI bindings so \textbf{Office 365 / Salesforce} steer accurately on the \textbf{very first packet}! \\ \tabhline
      \textbf{3. Custom Rules} & Matches proprietary internal enterprise apps via \textbf{5-tuple, IP/Port, URL/Domain, or DSCP} values! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Lab 5.5 Policy Management Workflow (NCE-WAN GUI)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.70cm} M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Stage} & \hdrtext{NCE-WAN Configuration Action} \\
      \textbf{1} & \textbf{App Group} & Group target apps (e.g., \cmd{VIP\_Voice}, \cmd{Office\_Bulk}) using SA / Custom rules. \\ \tabhline
      \textbf{2} & \textbf{Traffic Policy} & Define SLA thresholds (Delay/Jitter/Loss), Primary vs Backup TNs (MPLS vs Inet), and Switchback policy. \\ \tabhline
      \textbf{3} & \textbf{Verify} & Inject loss/delay on MPLS $\to$ verify instant switchover to Internet in NCE \textbf{Traffic Steering Monitor}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [SDWOpt]: WAN Optimization — Adaptive FEC, Duplication & SD-WAN HQoS
% ==============================================================================
\pageheader[15 WAN Opt \& A-FEC]{SD-WAN Experience II: WAN Optimization, Adaptive FEC \& SD-WAN HQoS}{Packet Loss Concealment, Huawei A-FEC (20\% Loss Recovery), Multi-Path Packet Duplication, TCP/Data Opt \& SD-WAN HQoS}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Huawei Adaptive FEC (A-FEC): Dynamic Overhead for Up to 20\% Loss}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanAfecOpt}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{WAN Optimization Toolkit (When ALL WAN Links Degrade)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Optimization Tech} & \hdrtext{Mechanism, Overhead \& Target Service} \\
      \textbf{Adaptive FEC (A-FEC)} & Encodes parity redundancy blocks from historical frames; receiver rebuilds lost packets without TCP retransmit! Dynamically tunes redundancy window (7\%/11\%/22\% for 5\%/10\%/20\% loss) to keep \textbf{HD video freeze-free at 20\% loss}! \\ \tabhline
      \textbf{Multi-Path Duplication} & Clones ultra-critical packets (e.g., executive VoIP / trading) and sends identical copies across \textbf{2 independent WAN links} simultaneously; receiver keeps first arrival \& drops duplicate (100\% overhead, near-0\% loss!). \\ \tabhline
      \textbf{TCP / Data Opt} & TCP proxy acceleration (window scaling, fast retransmit) + byte-level deduplication \& compression for bulk file/ERP transfers over high-latency cross-border links! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{A-FEC Performance Benchmark Table (Training Deck)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} K{1.35cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{WAN Condition} & \hdrtext{A-FEC Ovh} & \hdrtext{Before A-FEC} & \hdrtext{After A-FEC} \\
      \textbf{30M / 65ms / 5\%} & \textbf{7\%} & Low def & \textbf{HD, zero freeze} \\ \tabhline
      \textbf{30M / 65ms / 10\%} & \textbf{11\%} & Artifacts/freeze & \textbf{Zero artifact!} \\ \tabhline
      \textbf{30M / 65ms / 20\%} & \textbf{22\%} & Severe freeze & \textbf{Zero artifact!} \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{A-FEC vs Steering: \normalfont Intelligent Steering switches away from bad links when a healthy link exists; \textbf{A-FEC / WAN Opt} rescues app quality when \textbf{every} available link suffers packet loss!}

  \vspace{6pt}
  \sectitle[ceeViolet]{SD-WAN Overlay HQoS (Bandwidth Guarantee + Policing)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{HQoS Layer} & \hdrtext{Role on Hybrid SD-WAN CPEs} \\
      \textbf{3-Tier Shaping} & Orchestrated via NCE-WAN: shapes per \textbf{WAN Uplink} $\to$ per \textbf{VN / Site} $\to$ per \textbf{App Priority Queue} (PQ for Voice, WFQ for Video/ERP/Bulk)! \\ \tabhline
      \textbf{Pre-Classification} & Copies inner DSCP to outer IPsec header (\cmd{qos pre-classify}) so underlay ISP MPLS/CPE queues honor app priorities! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [Cloud]: Cloud Interconnection — Public Cloud IaaS & SaaS Access
% ==============================================================================
\pageheader[16 Cloud Interconn]{SD-WAN Cloud Interconnection: Public Cloud IaaS vCPE \& SaaS Acceleration}{NFV Cloud vCPE Automated Orchestration, VPC Integration, 3 SaaS Access Paths, Local Internet Breakout \& SaaS Quality Probing}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Public Cloud IaaS vCPE Automation \& 3 SaaS Access Paths}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanCloud}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{IaaS Public Cloud Interconnection Workflow (vCPE Automation)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Cloud Stage} & \hdrtext{Automated NCE-WAN Operation (AWS / Azure / Huawei)} \\
      \textbf{1. Cloud Account} & Bind enterprise public cloud API credentials in iMaster NCE-WAN (no manual cloud console routing!). \\ \tabhline
      \textbf{2. Auto vCPE Spin-Up} & NCE calls public cloud APIs to instantiate HA \textbf{AR1000V vCPE} VMs in a Transit VPC, attach Elastic IPs, and register via ZTP! \\ \tabhline
      \textbf{3. Overlay Stitch} & vCPE joins the enterprise SD-WAN RR and builds encrypted IPsec overlay tunnels directly to all branches \& HQ! \\ \tabhline
      \textbf{4. VPC Route Sync} & Auto-updates cloud VPC Route Tables so branch subnets reach cloud workloads seamlessly with full SLA steering! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Three SaaS Access Modes Comparison Matrix}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SaaS Access Path} & \hdrtext{Pros} & \hdrtext{Cons / Best Fit} \\
      \textbf{1. Local Internet Breakout} & \textbf{Lowest delay}, offloads expensive HQ MPLS BW! & Needs local branch security (CPE FW/URL/IPS or cloud FW)! \\ \tabhline
      \textbf{2. Nearest PoP / SaaS GW} & Fast backbone to SaaS peering point (cross-border accel!) & Requires MSP PoP or cloud gateway subscription. \\ \tabhline
      \textbf{3. HQ Centralized Breakout} & Strict unified HQ NGFW / DLP security inspection & High hairpin latency \& wastes HQ MPLS bandwidth! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{SaaS Application Acceleration Mechanics}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Mechanism} & \hdrtext{How CPE Picks the Optimal SaaS Exit} \\
      \textbf{1. FPI Classification} & Identifies Office 365 / Salesforce / Zoom on packet 1 via DNS/SNI cache. \\ \tabhline
      \textbf{2. Real-Time Probing} & CPE sends lightweight HTTP/TCP probes to target SaaS URL across Local Inet, PoP, and HQ paths $\to$ dynamically switches to lowest-RTT path! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SDWAN_OPS = r"""% ==============================================================================
% sec_sdwan_ops.tex — Pages 17-20 [SDWSec, SDWOM, SDWPlan, SDWPrac]
% ==============================================================================

% ==============================================================================
% PAGE 17 [SDWSec]: SD-WAN End-to-End Security & VAS Service Chaining
% ==============================================================================
\pageheader[17 SD-WAN Security]{SD-WAN Security: Control/Data Protection, Branch UTM \& VAS Service Chains}{System/Control Security (Cert/DTLS/RBAC), Overlay IPsec Key Rotation, Built-in CPE Security (FW/IPS/URL/AV) \& uCPE VNF Chaining}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{End-to-End SD-WAN Security \& Branch VAS Service Chaining}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanSec}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Defense-in-Depth Security Layers in Huawei SD-WAN}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Security Layer} & \hdrtext{Protection Mechanisms \& Standards} \\
      \textbf{1. Device \& Control} & Digital certificates + ESN whitelist authenticate CPEs during ZTP; \textbf{NETCONF/TLS} secures NCE-WAN channel; \textbf{DTLS} secures CPE--RR BGP EVPN channel! \\ \tabhline
      \textbf{2. Data Plane IPsec} & Every overlay tunnel uses \textbf{IPsec ESP (AES-128/256-GCM)}; \textbf{RR distributes \& rotates keys centrally} (scales to thousands of sites without $O(N^2)$ IKE storms!). \\ \tabhline
      \textbf{3. Multi-Tenant / VN} & Separate VRFs per VN keep Production, POS, OA, and Guest traffic strictly isolated end-to-end across shared physical WAN links! \\ \tabhline
      \textbf{4. Branch Edge UTM} & Built-in AR6000 security (Stateful Firewall, IPS, Antivirus, URL Filtering) protects local Internet breakout without buying a second box! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{VAS (Value-Added Service) Chaining on uCPE \& Cloud}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{VAS Capability} & \hdrtext{Operational Architecture} \\
      \textbf{uCPE (Universal CPE)} & Open x86 branch hardware hosting virtualized \textbf{VNFs} (3rd-party NGFW, WOC, IDS) managed centrally by NCE-WAN! \\ \tabhline
      \textbf{Service Chain} & Drag-and-drop policy on NCE-WAN steers specific flows (e.g., Guest HTTP) through \cmd{CPE $\to$ vFW $\to$ vWOC $\to$ Internet} without manual VLAN/PBR cabling! \\ \tabhline
      \textbf{Cloud Sec (SASE)} & Redirects branch Internet breakout to cloud security gateways (Zscaler / Huawei Qiankun) over IPsec/GRE for unified threat defense! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Branch Local Breakout Security Policy Rules}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Control} & \hdrtext{Mandatory Safeguards for Direct Internet Access} \\
      \textbf{NAT + Zone FW} & Apply Source NAT (Easy-IP) + Stateful Trust$\to$Untrust policy + block inbound Untrust$\to$Local attacks! \\ \tabhline
      \textbf{URL \& IPS} & Whitelist trusted SaaS (O365/ERP) via FPI; block malicious URLs, C\&C callbacks, and exploits via IPS/AV! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 18 [SDWOM]: SD-WAN Visualized Intelligent O&M (Lab 5.6)
% ==============================================================================
\pageheader[18 Intelligent O\&M]{SD-WAN Intelligent O\&M: Visualized Dashboards, Diagnostics \& Lab 5.6}{45+ Custom Monitoring Views, GIS Topology, Application/Link Quality Dashboards, Remote Diagnostic Tools \& Fault Locating}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{iMaster NCE-WAN Visualized O\&M \& Diagnostic Pipeline (Lab 5.6)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanOm}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Key Monitoring Views on iMaster NCE-WAN (45+ Views)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{View Dimension} & \hdrtext{Primary Metrics} & \hdrtext{O\&M Decision Enabled} \\
      \textbf{Site Health View} & Site Up/Down, BW usage, CPU/Mem, Alarms & Instantly spots overloaded or offline branches on GIS map! \\ \tabhline
      \textbf{WAN Link View} & Real-time Delay, Jitter, Loss, Throughput trend & Validates carrier MPLS / Internet SLA compliance \& guides upgrades! \\ \tabhline
      \textbf{Application View} & Top-N apps, App Quality Score, Steering logs & Proves VIP app quality \& confirms why/when flows switched links! \\ \tabhline
      \textbf{Device / User View} & CPE hardware health, tunnel count, top users & Pinpoints noisy bandwidth hogs or failing branch hardware! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Lab 5.6 Routine O\&M \& Fault-Locating Toolkit}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{O\&M Operation} & \hdrtext{Zero-Onsite-Visit Workflow on NCE-WAN} \\
      \textbf{Remote Diagnostics} & Run GUI-driven \textbf{Ping, Tracert, Packet Capture, Flow Path Diagnosis}, and \textbf{Remote CLI} directly on any branch CPE! \\ \tabhline
      \textbf{Faulty CPE Swap} & \textbf{ESN Replacement}: input replacement CPE's ESN in NCE $\to$ courier ships box $\to$ onsite plug-in auto-restores full site config! \\ \tabhline
      \textbf{Batch Upgrade} & Push verified AR firmware/signature DB upgrades to hundreds of branches during scheduled maintenance windows with auto-rollback! \\ \tabhline
      \textbf{Log \& Audit} & Tracks every admin change, config delivery status, and northbound RESTful API call for compliance! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[withdrawnred]{Common SD-WAN Troubleshooting Checkpoints}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Symptom} & \hdrtext{Top Root Causes to Verify} \\
      \textbf{ZTP Online Fail} & Wrong ESN, missing WAN default route/DNS, firewall blocking NETCONF/TLS port, or wrong Option 148 string. \\ \tabhline
      \textbf{Overlay Tunnel Down} & Mismatched Transport Network (TN) binding, asymmetric NAT blocking UDP 4500, or RR DTLS session down! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 19 [SDWPlan]: SD-WAN Planning, Sizing & High-Availability Engineering
% ==============================================================================
\pageheader[19 SD-WAN Planning]{SD-WAN Planning \& Design: Site Sizing, Addressing \& 4-Layer Reliability}{CPE Hardware Sizing (IPsec + L7), Underlay/Overlay/TNP Resource Planning, RR/Hub/IWG Placement \& End-to-End HA Design}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{SD-WAN Engineering Planning Workflow (Day-0 Design)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanPlan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Mandatory Day-0 SD-WAN Resource Planning Checklist}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.40cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Planning Item} & \hdrtext{Engineering Rules \& Sizing Guidelines} \\
      \textbf{1. CPE Selection} & Match \textbf{SD-WAN IPsec + App-ID + Security (FW/IPS)} throughput (NOT raw L3 routing!), max overlay tunnels, and uplink types (5G/LTE/GE/10GE). \\ \tabhline
      \textbf{2. Transport Nets} & Classify every WAN link cleanly into TNs (\cmd{MPLS}, \cmd{Internet1}, \cmd{Internet2}, \cmd{LTE}); only matching TNs build direct tunnels by default! \\ \tabhline
      \textbf{3. Overlay Pools} & Reserve non-overlapping subnets for: (a) CPE loopback / system IPs, (b) Dual-CPE Interlink \cmd{/30}s, (c) per-VN LAN subnets, and (d) RR management! \\ \tabhline
      \textbf{4. RR Placement} & Deploy \textbf{at least 2 RRs} (active-active) in separate DCs/zones; small networks co-deploy RR on Hub CPE; large networks ($>100$ sites) use standalone vRRs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{4-Layer SD-WAN Reliability Design Matrix}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Failure Domain} & \hdrtext{Redundancy Design \& Failover Behavior} \\
      \textbf{1. WAN Link Fail} & Dual heterogeneous uplinks (MPLS + Internet / 5G): sub-second SLA/BFD detection shifts traffic onto surviving tunnel! \\ \tabhline
      \textbf{2. Branch CPE Fail} & \textbf{Dual-CPE + Interlink}: LAN runs VRRP or OSPF/BGP to both CPEs; if CPE-1 fails, CPE-2 takes over immediately; if CPE-1's WAN fails, Interlink uses CPE-2's WAN! \\ \tabhline
      \textbf{3. Hub Site Fail} & Deploy \textbf{Dual-Hub} (Active/Active or Active/Standby) across two cities; spokes auto-reroute to backup Hub upon primary Hub loss! \\ \tabhline
      \textbf{4. Controller / RR} & \textbf{3-Node NCE-WAN Cluster} (+ geo DR) + \textbf{Dual RRs}: even total NCE outage leaves live data plane untouched! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{MTU \& NAT Planning Traps on Hybrid Internet Links}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Field Trap} & \hdrtext{Mitigation in SD-WAN Design} \\
      \textbf{Symmetric NAT} & Full-Cone / Restricted NAT works CPE-to-CPE via STUN; if BOTH spokes sit behind Symmetric NAT, traffic relays via Hub/PoP! \\ \tabhline
      \textbf{Overlay MTU} & Auto TCP MSS clamping ($\sim 1350$--$1380$\,B) prevents IPsec + GRE fragmentation across PPPoE Internet links! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 20 [SDWPrac]: End-to-End SD-WAN Practice & Top H12-851 Exam Traps
% ==============================================================================
\pageheader[20 Practice \& Traps]{Enterprise SD-WAN Practice Blueprint \& Top H12-851 Exam Traps}{End-to-End Multi-Branch SD-WAN Architecture Summary, Technology Selection Guide \& Top 8 High-Frequency H12-851 Exam Traps}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{End-to-End Enterprise Multi-Branch SD-WAN Practice Blueprint}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSdwanPractice}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Quick Technology Selection Guide (H12-851 Scenarios)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Enterprise Requirement} & \hdrtext{Best Technology} & \hdrtext{Why It Wins} \\
      \textbf{Multicast/OSPF over Inet} & \textbf{GRE over IPsec} & GRE carries multicast; \cmd{ipsec profile} encrypts it! \\ \tabhline
      \textbf{Remote Traveling Staff} & \textbf{SSL VPN / L2TP} & SSL VPN = browser clientless (443); L2TP/IPsec = OS native. \\ \tabhline
      \textbf{Per-Tenant + Per-App QoS} & \textbf{3-Level HQoS} & Parent shapes per VLAN; child schedules LLQ/EF/AF + WRED! \\ \tabhline
      \textbf{100+ Branches + Cloud} & \textbf{Huawei SD-WAN} & ZTP rollout, FPI/SA steering, A-FEC (20\% loss), auto vCPE! \\ \tabhline
      \textbf{Legacy MPLS Migration} & \textbf{SD-WAN GW (IWG)} & Seamless interworking between SD-WAN \& legacy MPLS sites! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Top 8 H12-851 V1.0 Exam Traps (Rapid Review)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Exam Rule / Distinction} \\
      \textbf{1} & \textbf{Private Lines vs VPN:} Private lines = Bare Fiber, SDH/MSTP/WDM, MPLS VPN (NOT IPsec or L2TP!). \\ \tabhline
      \textbf{2} & \textbf{GRE Security Trap:} \cmd{gre key} (digits only!) does \textbf{NOT} encrypt traffic — use \cmd{ipsec profile} on the Tunnel IF for encryption! \\ \tabhline
      \textbf{3} & \textbf{IPsec Policy vs Profile:} \cmd{ipsec policy} binds to a \textbf{physical IF} (needs ACL); \cmd{ipsec profile} binds ONLY to a \textbf{Tunnel IF} (GRE/mGRE/IPsec)! \\ \tabhline
      \textbf{4} & \textbf{HQoS Nesting Rule:} Each parent traffic behavior binds to \textbf{ONLY ONE} child policy; GTS shaping works \textbf{outbound ONLY}! \\ \tabhline
      \textbf{5} & \textbf{VRRP Preempt Delay:} Always add \cmd{preempt-mode timer delay} greater than OSPF convergence time to avoid recovery blackholes! \\ \tabhline
      \textbf{6} & \textbf{BW Steering Hysteresis:} Offloads low-priority traffic at \textbf{$>80\%$} primary BW and switches back at \textbf{$<50\%$}! \\ \tabhline
      \textbf{7} & \textbf{Huawei A-FEC Benchmark:} Dynamically adjusts redundancy window to guarantee zero video freezing at up to \textbf{20\% packet loss}! \\ \tabhline
      \textbf{8} & \textbf{RR Role in SD-WAN:} RR / vRR handles ONLY \textbf{control plane} (BGP EVPN + DTLS + IPsec keys) — NEVER forwards user data! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase2() -> None:
    patches = [
        ("sec_ha_spr.tex", "Delay, Jitter, Loss & CMI!", r"Delay, Jitter, Loss \& CMI!"),
        ("sec_sdwan_core.tex", "real-time KPIs & alarms.", r"real-time KPIs \& alarms."),
    ]
    for fname, old, new in patches:
        p = ROOT / fname
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        if old in txt:
            p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
            print(f" [OK] Patched unescaped '&' in {fname}")
        else:
            print(f" [SKIP] {fname} already patched")


def main() -> None:
    patch_phase2()
    files = {
        "macros_sdwexp_ops.tex": MACROS_SDWEXP_OPS,
        "sec_sdwan_exp.tex": SEC_SDWAN_EXP,
        "sec_sdwan_ops.tex": SEC_SDWAN_OPS,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 20 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
