#!/usr/bin/env python3
r"""
gen_campus_phase3.py — Phase 2 Hotfix + Phase 3 Final Production Sheets (Pages 14-20)
1. Fixes unescaped '&' on line 52 of sec_virt_campus.tex.
2. Populates final 7 sheets (Pages 14-20):
   - macros_branch_ops.tex  : 7 cached hw_tikz diagrams (SM Cloud, DSVPN, WLAN+, NCE, Insight, Fault, Design)
   - sec_sm_branch_wlan.tex : P14 [SMCamp], P15 [Branch], P16 [WLAN+]
   - sec_om_design.tex      : P17 [NCEOM], P18 [Insght], P19 [Fault], P20 [Design]

Usage:
    cd ~/Projects/huawei/binders/hcip-campus
    python3 gen_campus_phase3.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_BRANCH_OPS = r"""% ==============================================================================
% macros_branch_ops.tex — Shared hw_tikz Diagrams for Pages 14-20 (Cloud & Ops)
% ==============================================================================

% ---- P14: Small & Medium Cloud-Managed Campus ZTP & MSP Architecture (Lab 5) -
\newcommand{\tikzSmCloudCampus}{%
  \cachetikz{camp-sm-cloud}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Small \& Medium Cloud-Managed Campus: Multi-Tenant MSP Hierarchy \& Zero-Touch Provisioning (Lab 5)}

      % Top Cloud Management Tier
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=0.60cm] (msp) at (2.05, 2.24)
        {\textbf{MSP Admin (Tier 1)}\hwSub{Manages Multiple Tenants}};
      \node[hw box, hw blue, minimum width=3.35cm, minimum height=0.60cm] (ten) at (6.90, 2.24)
        {\textbf{Tenant Admin (Tier 2)}\hwSub{Site Templates + Policy + Auth}};
      \node[hw box, hw aqua, minimum width=3.10cm, minimum height=0.60cm] (rqc) at (11.75, 2.24)
        {\textbf{Huawei RQC / Opt 148}\hwSub{ESN $\to$ NCE URL / IP Lookup}};

      \draw[hw arr, ceeViolet] (msp.east) -- node[hw lbl, above=1pt, text=ceeViolet] {Creates} (ten.west);
      \draw[hw biarr, ceeBlue] (ten.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Sync ESN} (rqc.west);

      % Bottom Branch Site Devices
      \node[hw dev, hw orange, minimum width=2.35cm, minimum height=0.60cm] (ar) at (2.35, 1.08)
        {AR / FW Egress\hwSub{PPPoE / DHCP + NAT}\hwSub{Cloud Mode (NETCONF)}};
      \node[hw dev, hw green, minimum width=2.35cm, minimum height=0.60cm] (sw) at (6.90, 1.08)
        {PoE Access SW\hwSub{Cloud Mode + VLANs}\hwSub{PnP via Opt 148 / RQC}};
      \node[hw dev, hw blue, minimum width=2.35cm, minimum height=0.60cm] (ap) at (11.45, 1.08)
        {Cloud AP (AirEngine)\hwSub{Managed Directly by NCE}\hwSub{No Local AC Needed!}};

      \draw[hw link, wireOrange] (ar.east) -- (sw.west);
      \draw[hw link, ceeGreen!80!black] (sw.east) -- (ap.west);
      \draw[hw dasharr, ceeBlue] ([xshift=-1.10cm]ten.south) -- (ar.north);
      \draw[hw dasharr, ceeBlue] (ten.south) -- (sw.north);
      \draw[hw dasharr, ceeBlue] ([xshift=1.10cm]ten.south) -- (ap.north);

      \hwNoteStrip[hw orange]{6.90, 0.28}{13.20cm}{\textbf{Lab 5 Workflow:} Import ESNs $\to$ Create Site $\to$ Switch Devices to Cloud Mode $\to$ Push Site Template (AR + SW + Cloud AP SSID) in minutes!}
    \end{tikzpicture}%
  }%
}

% ---- P15: Multi-Branch Interconnection: DSVPN (mGRE + NHRP + IPsec) (Lab 3) --
\newcommand{\tikzMultiBranchDsvpn}{%
  \cachetikz{camp-branch-dsvpn}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Multi-Branch Interconnection: DSVPN (mGRE + NHRP + IPsec) Dynamic Spoke-to-Spoke Shortcut (Lab 3)}

      % Hub at top center
      \node[hw dev, hw blue, minimum width=3.15cm, minimum height=0.64cm] (hub) at (6.90, 2.26)
        {HQ Hub (AR1 — NHRP NHS)\hwSub{mGRE Tunnel0/0/0 $\vert$ Static Public IP}\hwSub{Maintains Dynamic NHRP Mapping Table}};

      % Spokes at bottom left & right
      \node[hw dev, hw green, minimum width=2.85cm, minimum height=0.64cm] (sp1) at (2.15, 1.12)
        {Branch 1 (Spoke AR2)\hwSub{Dynamic Public IP (NAT/PPPoE)}\hwSub{Tunnel: 10.1.1.2 $\vert$ LAN .10.0/24}};
      \node[hw dev, hw green, minimum width=2.85cm, minimum height=0.64cm] (sp2) at (11.65, 1.12)
        {Branch 2 (Spoke AR3)\hwSub{Dynamic Public IP (NAT/PPPoE)}\hwSub{Tunnel: 10.1.1.3 $\vert$ LAN .20.0/24}};

      % Hub-Spoke Registration
      \draw[hw biarr, ceeBlue, line width=0.80pt] (sp1.north) -- node[hw lbl, left=3pt, text=ceeBlue, align=right] {1. NHRP Reg\\(IPsec/mGRE)} (hub.south west);
      \draw[hw biarr, ceeBlue, line width=0.80pt] (sp2.north) -- node[hw lbl, right=3pt, text=ceeBlue, align=left] {1. NHRP Reg\\(IPsec/mGRE)} (hub.south east);

      % Direct Spoke-to-Spoke Shortcut
      \draw[hw biarr, ceeGreen!80!black, dashed, line width=1.05pt] (sp1.east) --
        node[hw lbl, above=1.5pt, text=ceeGreen!80!black] {2. NHRP Resolution Req/Reply $\to$ Direct Spoke-to-Spoke Tunnel!}
        node[hw lbl, below=1.5pt, text=ceeViolet] {(Shortcut Mode: Bypasses Hub for Data Traffic!)} (sp2.west);

      \hwNoteStrip[hw orange]{6.90, 0.28}{13.20cm}{\textbf{DSVPN Key:} \textbf{Normal Mode} (Spoke learns peer subnet via IGP) vs \textbf{Shortcut Mode} (Hub summarizes $\to$ triggers NHRP Redirect!).}
    \end{tikzpicture}%
  }%
}

% ---- P16: Campus WLAN+ — Native AC, 802.11k/v/r Fast Roaming & Smart RF ------
\newcommand{\tikzCampusWlanPlus}{%
  \cachetikz{camp-wlan-plus}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Native AC Wired-Wireless Convergence
      \hwPane{0.00, 0.00}{6.70, 3.05}{fiberAqua!85!black}{Native AC Convergence (Wired + Wireless Unified Policy)}

      \node[hw dev, hw blue, minimum width=2.85cm, minimum height=0.64cm] (nac) at (3.35, 2.22)
        {CORE / AGG Switch (Native AC)\hwSub{CAPWAP Control + Local Forward}\hwSub{Single Auth / Free Mobility PEP}};
      \node[hw dev, hw aqua, minimum width=1.65cm, minimum height=0.56cm] (ap1) at (1.35, 1.15)
        {AirEngine AP1\hwSub{5 GHz Ch 36}};
      \node[hw dev, hw aqua, minimum width=1.65cm, minimum height=0.56cm] (ap2) at (5.35, 1.15)
        {AirEngine AP2\hwSub{5 GHz Ch 149}};

      \draw[hw biarr, ceeBlue] (nac.south west) -- node[hw lbl, left=2pt, text=ceeBlue] {CAPWAP} (ap1.north);
      \draw[hw biarr, ceeBlue] (nac.south east) -- node[hw lbl, right=2pt, text=ceeBlue] {CAPWAP} (ap2.north);
      \draw[hw arr, ceeGreen!80!black, dashed, line width=0.90pt] (ap1.east) --
        node[hw lbl, above=1pt, text=ceeGreen!80!black] {802.11k/v/r Roam}
        node[hw lbl, below=1pt, text=ceeViolet] {($<$50ms Fast BSS)} (ap2.west);

      \hwNoteStrip[hw aqua]{3.35, 0.34}{6.20cm}{No dedicated AC appliance; consistent wired/Wi-Fi SG policies!}

      % Right Pane: Smart Roaming & AI Radio Calibration Loop
      \hwPane{7.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{802.11k / v / r Standards \& Predictive RF Calibration}

      \node[hw box, hw blue, minimum width=1.82cm, minimum height=0.88cm] (k) at (8.12, 1.85)
        {\textbf{802.11k}\hwSub{Neighbor Report}\hwSub{Fast AP Scan}};
      \node[hw box, hw violet, minimum width=1.82cm, minimum height=0.88cm] (v) at (10.40, 1.85)
        {\textbf{802.11v}\hwSub{BSS Transition}\hwSub{Steer Sticky STA}};
      \node[hw box, hw green, minimum width=1.82cm, minimum height=0.88cm] (r) at (12.68, 1.85)
        {\textbf{802.11r}\hwSub{Fast Transition}\hwSub{Pre-Auth Keys}};

      \draw[hw arr, ceeBlue] (k.east) -- (v.west);
      \draw[hw arr, ceeViolet] (v.east) -- (r.west);

      \hwNoteStrip[hw green]{10.40, 0.56}{6.28cm}{\textbf{RF Calibration:} Auto-tunes Channel, Bandwidth (20/40/80 MHz) \& Tx Power to eliminate co-channel interference \& coverage holes!}
    \end{tikzpicture}%
  }%
}

% ---- P17: iMaster NCE-Campus O&M Protocol Bus & Config Consistency -----------
\newcommand{\tikzNceOmArch}{%
  \cachetikz{camp-nce-om}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{iMaster NCE-Campus O\&M Architecture: Northbound APIs, Southbound Protocols \& Config Consistency}

      \node[hw box, hw violet, minimum width=2.45cm, minimum height=1.28cm] (nbi) at (1.55, 1.72)
        {\textbf{Northbound Apps}\hwSub{OSS / ITSM / BI}\hwSub{RESTful (HTTPS)}\hwSub{Open APIs}};
      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.28cm] (nce) at (5.65, 1.72)
        {\textbf{iMaster NCE-Campus Core}\hwSub{Topology \& Asset Inventory}\hwSub{Batch Upgrade \& Patch Mgmt}\hwSub{Alarm Correlation \& Config Audit}};
      \node[hw box, hw green, minimum width=4.65cm, minimum height=1.28cm] (sbi) at (11.15, 1.72)
        {\textbf{Southbound Device Channels}\hwSub{\textbf{NETCONF (TCP 10020/830):} Config Push}\hwSub{\textbf{gRPC Telemetry:} Sub-Second KPIs}\hwSub{\textbf{SNMP / Syslog / RADIUS / Portal}}};

      \draw[hw biarr, ceeViolet] (nbi.east) -- node[hw lbl, above=1pt, text=ceeViolet] {REST} (nce.west);
      \draw[hw biarr, ceeGreen!80!black] (nce.east) -- (sbi.west);

      \hwNoteStrip[hw yellow]{6.90, 0.36}{13.20cm}{\textbf{Config Consistency Audit:} Detects manual CLI drift against NCE intent $\to$ supports \textbf{Sync from Device} or \textbf{Reconcile (Overwrite from NCE)}!}
    \end{tikzpicture}%
  }%
}

% ---- P18: CampusInsight Telemetry Pipeline & 7-Dim AI Experience Model -------
\newcommand{\tikzCampusInsightAi}{%
  \cachetikz{camp-insight-ai}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{CampusInsight Intelligent O\&M: Telemetry Collection $\to$ AI Baseline Engine $\to$ 7-Dimension Experience Scoring}

      \node[hw box, hw blue, minimum width=2.60cm, minimum height=1.26cm] (col) at (1.62, 1.74)
        {\textbf{Data Collection}\hwSub{gRPC Telemetry (s/ms)}\hwSub{eMDI (Audio/Video)}\hwSub{Syslog / NetStream}};
      \node[hw box, hw violet, minimum width=2.85cm, minimum height=1.26cm] (eng) at (5.05, 1.74)
        {\textbf{AI Analytics Engine}\hwSub{Dynamic KPI Baseline}\hwSub{Anomaly Detection}\hwSub{Protocol Replay DB}};
      \node[hw box, hw green, minimum width=3.15cm, minimum height=1.26cm] (sc7) at (8.75, 1.74)
        {\textbf{7-Dim Scoring (0--100)}\hwSub{1. Connection Success}\hwSub{2. Time to Connect}\hwSub{3. Coverage / 4. Capacity}\hwSub{5. Throughput / 6. Roam / 7. Avail}};
      \node[hw box, hw orange, minimum width=2.35cm, minimum height=1.26cm] (act) at (12.25, 1.74)
        {\textbf{Closed-Loop Ops}\hwSub{User Journey Replay}\hwSub{Root-Cause Advice}\hwSub{Push Fix via NCE}};

      \draw[hw arr, ceeBlue] (col.east) -- (eng.west);
      \draw[hw arr, ceeViolet] (eng.east) -- (sc7.west);
      \draw[hw arr, ceeGreen!80!black] (sc7.east) -- (act.west);

      \hwNoteStrip[hw violet]{6.90, 0.36}{13.20cm}{\textbf{Core Shift:} Moves O\&M from \textbf{Device-Centric} (interface Up/Down) to \textbf{User-Centric} (every user, every moment, every application)!}
    \end{tikzpicture}%
  }%
}

% ---- P19: CampusInsight Proactive Fault Demarcation & Predictive RF ----------
\newcommand{\tikzAiFaultTree}{%
  \cachetikz{camp-ai-fault}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{CampusInsight Protocol Trace Playback: Instant Root-Cause Demarcation Across the 4 Access Stages}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (f1) at (1.72, 1.74)
        {\textbf{1. 802.11 Assoc}\hwSub{Weak RSSI ($<-75$ dBm)}\hwSub{AP Overload / Co-Ch}\hwSub{Driver / Radio Mismatch}};
      \node[hw step, hw red, minimum width=2.85cm, minimum height=1.18cm] (f2) at (5.16, 1.74)
        {\textbf{2. Auth (802.1X/Prt)}\hwSub{Wrong Creds / Cert}\hwSub{RADIUS Timeout (1812)}\hwSub{Shared Key / ACL Err}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (f3) at (8.60, 1.74)
        {\textbf{3. DHCP IP Alloc}\hwSub{Address Pool Full}\hwSub{Missing Relay / Opt 82}\hwSub{VLAN / Snooping Drop}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (f4) at (12.04, 1.74)
        {\textbf{4. Roam \& App SLA}\hwSub{Sticky Client / Ping-Pong}\hwSub{eMDI Voice/Video Loss}\hwSub{Backhaul Congestion}};

      \draw[hw arr, ceeBlue] (f1.east) -- (f2.west);
      \draw[hw arr, withdrawnred] (f2.east) -- (f3.west);
      \draw[hw arr, wireOrange] (f3.east) -- (f4.west);

      \hwNoteStrip[hw red]{6.90, 0.36}{13.20cm}{\textbf{1-3-5 Target:} Detect faults in \textbf{1 min}, locate root cause in \textbf{3 min}, rectify in \textbf{5 min} via packet trace playback + AI knowledge base!}
    \end{tikzpicture}%
  }%
}

% ---- P20: End-to-End Campus Solution Selection Matrix ------------------------
\newcommand{\tikzCampusDesignMatrix}{%
  \cachetikz{camp-design-matrix}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{Huawei CloudCampus Architecture Selection Decision Flow (Day 0 Planning Blueprint)}

      \node[hw box, hw dark, minimum width=2.55cm, minimum height=0.88cm] (in) at (1.58, 1.76)
        {\textbf{Campus Requirements}\hwSub{Users / NEs / Sites}\hwSub{Multi-Service Isolation?}};

      \node[hw box, hw orange, minimum width=3.15cm, minimum height=0.72cm] (sm) at (5.65, 2.28)
        {\textbf{Small / Multi-Branch}\hwSub{$<200$ Users $\vert$ Cloud AP + ZTP}\hwSub{Traditional VLAN + MSP NCE}};
      \node[hw box, hw blue, minimum width=3.15cm, minimum height=0.72cm] (md) at (5.65, 1.24)
        {\textbf{Mid / Large Multi-Service}\hwSub{$>200$ Users $\vert$ VXLAN + EVPN}\hwSub{Multi-VN + Native AC + FreeMob}};

      \node[hw box, hw aqua, minimum width=3.95cm, minimum height=0.72cm] (sm2) at (10.95, 2.28)
        {\textbf{WAN \& Security (SM)}\hwSub{AR/FW + DSVPN/IPsec or SD-WAN}\hwSub{Cloud Portal / MAC / 802.1X}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=0.72cm] (md2) at (10.95, 1.24)
        {\textbf{Gateway \& AI O\&M (Large)}\hwSub{Dist GW (Edge at Agg/Acc) + FW Inter-VN}\hwSub{iMaster NCE-Campus + CampusInsight}};

      \draw[hw arr, wireOrange] (in.east) -- (3.35, 1.76) |- (sm.west);
      \draw[hw arr, ceeBlue] (in.east) -- (3.35, 1.76) |- (md.west);
      \draw[hw arr, wireOrange] (sm.east) -- (sm2.west);
      \draw[hw arr, ceeGreen!80!black] (md.east) -- (md2.west);

      \hwNoteStrip[hw muted]{6.90, 0.34}{13.20cm}{\textbf{Golden Planning Rule:} Match gateway model to scale, place Auth/PEP as close to edge as hardware allows, and reserve Jumbo MTU on Underlay!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SM_BRANCH_WLAN = r"""% ==============================================================================
% sec_sm_branch_wlan.tex — Pages 14-16 [SMCamp, Branch, WLAN+]: Cloud, WAN, WLAN
% ==============================================================================

% ==============================================================================
% PAGE 14 [SMCamp]: Small & Medium Cloud-Managed Campus Deployment (Lab 5)
% ==============================================================================
\pageheader[14 Small/Mid Lab 5]{Small \& Medium Cloud-Managed Campus Deployment (Lab 5)}{Cloud Management Mode, MSP vs Tenant Multi-Tenancy, Zero-Touch Onboarding (ZTP), Site Templates \& Lab 5 Playbook}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Small \& Medium Cloud-Managed Campus ZTP \& MSP Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSmCloudCampus}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Cloud-Managed Campus Core Characteristics \& Multi-Tenancy}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Cloud Aspect} & \hdrtext{Operational Design \& Huawei CloudCampus Benefits} \\
      \textbf{Target Scenarios} & Chain retail stores, hotels, primary/secondary schools, small/mid enterprises with many dispersed sites and \textbf{no onsite IT staff}. \\ \tabhline
      \textbf{3-Tier Tenancy} & \textbf{System Admin} (platform O\&M) $\to$ \textbf{MSP Admin} (Managed Service Provider managing multiple customers) $\to$ \textbf{Tenant Admin} (enterprise customer owning sites). \\ \tabhline
      \textbf{Cloud Mode Switch} & Devices must run in \textbf{Cloud Mode} (NETCONF enabled) instead of Traditional CLI mode: \cmd{ap-mode-switch cloud} (AP) / \cmd{netconf} + \cmd{callhome} (SW/AR). \\ \tabhline
      \textbf{Site Templates} & Define VLANs, SSIDs, DHCP, ACLs, and Portal auth ONCE in a \textbf{Site Template}, then bind to 100+ branch sites simultaneously (cuts rollout from weeks to hours!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Lab 5 Small/Medium Cloud Campus Deployment Sequence}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.85cm} M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Lab 5 Phase} & \hdrtext{Key NCE-Campus Actions} \\
      \textbf{1} & \textbf{Create Site} & Create branch site (select device types: AR, LSW, AP); import devices via \textbf{ESN} (or barcode scan via CloudCampus App!). \\ \tabhline
      \textbf{2} & \textbf{ZTP Online} & Power on AR/SW/AP; devices get WAN IP (DHCP/PPPoE) $\to$ query \textbf{RQC / Option 148} $\to$ establish TLS/NETCONF tunnel to NCE-Campus! \\ \tabhline
      \textbf{3} & \textbf{WAN \& LAN} & Push AR WAN uplink + Source NAT + VLANIF gateways + DHCP server pools; configure LSW trunk/access ports \& PoE. \\ \tabhline
      \textbf{4} & \textbf{Cloud WLAN} & Create Employee SSID (802.1X / PSK) \& Guest SSID (Cloud Portal / SMS / Social auth) pushed straight to Cloud APs (no AC!). \\ \tabhline
      \textbf{5} & \textbf{Verify} & Confirm all NEs \textbf{Normal (Online)} in NCE dashboard; test wired/wireless Portal login \& Internet access! \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Deployment Modes: \normalfont NCE-Campus supports \textbf{Huawei Public Cloud}, \textbf{MSP-Owned Cloud}, and \textbf{Enterprise On-Premises} deployment!}
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [Branch]: Multi-Branch Interconnection — GRE, IPsec & DSVPN (Lab 3)
% ==============================================================================
\pageheader[15 Multi-Branch]{Campus Multi-Branch Interconnection: GRE, IPsec \& DSVPN / NHRP (Lab 3)}{WAN Tunnel Selection, GRE over IPsec Encapsulation, DSVPN (mGRE + NHRP), Normal vs Shortcut Modes \& Lab 3 VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{DSVPN (mGRE + NHRP + IPsec) Dynamic Spoke-to-Spoke Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzMultiBranchDsvpn}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Multi-Branch WAN Tunnel Comparison (GRE vs IPsec vs DSVPN)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} M{2.55cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{GRE (Proto 47)} & \hdrtext{IPsec (ESP 50)} & \hdrtext{DSVPN (mGRE+NHRP+IPsec)} \\
      \textbf{Multicast / IGP} & \textbf{Yes} (OSPF/IS-IS OK) & \textbf{No} (Unicast IP only!) & \textbf{Yes} (mGRE carries OSPF/BGP!) \\ \tabhline
      \textbf{Encryption} & \textbf{None} (Cleartext!) & \textbf{Strong} (AES/SHA2) & \textbf{Strong} (IPsec profile on mGRE) \\ \tabhline
      \textbf{Dynamic Spoke IP} & Poor (Static peer IP) & Complex / Hub-only & \textbf{Native} (NHRP dynamic register!) \\ \tabhline
      \textbf{Spoke-to-Spoke} & Static full-mesh $O(N^2)$ & Hairpins via Hub & \textbf{Dynamic Direct Shortcut} ($O(1)$ cfg!) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{DSVPN Operating Modes \& NHRP Core Mechanics}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{DSVPN Concept} & \hdrtext{Exact Control-Plane Behavior} \\
      \textbf{mGRE + NHRP} & \textbf{mGRE} (1 tunnel IF maps to many NBMA public IPs) + \textbf{NHRP} (dynamically maps private Tunnel IP $\leftrightarrow$ public NBMA IP on Hub NHS!). \\ \tabhline
      \textbf{Normal Mode} & Hub does NOT summarize routes; Spoke1 learns Spoke2's subnet with Next-Hop = Spoke2 Tunnel IP $\to$ queries Hub via \textbf{NHRP Resolution Req} directly! \\ \tabhline
      \textbf{Shortcut Mode} & Hub summarizes routes (Next-Hop = Hub). When Spoke1 sends 1st packet via Hub, Hub returns \textbf{NHRP Redirect} $\to$ Spoke1 resolves Spoke2's NBMA IP and builds direct tunnel! \\ \tabhline
      \textbf{GRE over IPsec} & Classic combo (Lab 3): GRE encapsulates multicast/OSPF first $\to$ IPsec encrypts GRE packet (Transport mode saves 20B outer IP header!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Huawei VRP DSVPN / GRE-over-IPsec Key CLI (Lab 3)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Node} & \hdrtext{Core VRP Commands} \\
      \textbf{Hub (mGRE)} & \cmd{int Tunnel0/0/0} $\to$ \cmd{tunnel-protocol gre p2mp}\newline
        \cmd{source GE0/0/1} $\vert$ \cmd{nhrp network-id 100}\newline
        \cmd{nhrp entry multicast dynamic} $\vert$ \cmd{nhrp redirect} \\ \tabhline
      \textbf{Spoke (mGRE)} & \cmd{int Tunnel0/0/0} $\to$ \cmd{tunnel-protocol gre p2mp}\newline
        \cmd{nhrp entry <Hub-Tun> <Hub-Pub> register} $\vert$ \cmd{nhrp shortcut}\newline
        \cmd{ipsec profile <name>} (binds IPsec encryption to mGRE!) \\ \tabhline
      \textbf{Verify} & \cmd{display nhrp peer all} $\vert$ \cmd{display ike sa} $\vert$ \cmd{display ipsec sa} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [WLAN+]: Campus WLAN Planning, Native AC, Roaming & Smart RF
% ==============================================================================
\pageheader[16 Campus WLAN+]{Campus WLAN Planning, Native AC, 802.11k/v/r Roaming \& Smart RF}{WLAN Planner Day-0 RF Design, Native AC vs Independent AC, L2/L3 Roaming Anchors, 802.11k/v/r Fast Transition \& Radio Calibration}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{Native AC Convergence, 802.11k/v/r Fast Roaming \& Smart RF}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCampusWlanPlus}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Campus WLAN Day-0 Planning Parameters (WLAN Planner)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Planning Factor} & \hdrtext{Huawei Enterprise Engineering Guidelines} \\
      \textbf{Signal Threshold} & Design edge RSSI $\ge \mathbf{-65\text{\,dBm}}$ for voice/video/office (minimum $-70$\,dBm); SNR $\ge \mathbf{25\text{\,dB}}$; cell overlap \textbf{15\%--20\%} for seamless roaming! \\ \tabhline
      \textbf{2.4 vs 5 GHz} & 2.4\,GHz: ONLY \textbf{3 non-overlapping 20\,MHz channels (1, 6, 11)}. 5\,GHz: prefer \textbf{20/40\,MHz} in high-density halls (avoid 80/160\,MHz co-channel interference!). \\ \tabhline
      \textbf{AP Concurrency} & Target \textbf{20--30 active STAs per dual-band AP} (max 40--60 in auditoriums using AirEngine Wi-Fi 6/7 high-density APs with OFDMA!). \\ \tabhline
      \textbf{PoE Budget} & Verify PoE+ (\textbf{802.3at, 30\,W}) or PoE++ (\textbf{802.3bt, 60/90\,W}) for tri-radio Wi-Fi 6/7 APs and check total switch PoE power pool! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{WLAN Roaming Mechanics (L2 vs L3 & Fast Roaming)}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Roaming Concept} & \hdrtext{Exact Behavior in Huawei Campus WLAN} \\
      \textbf{L2 vs L3 Roaming} & \textbf{L2 Roam}: Same service VLAN/subnet across APs (IP unchanged, direct forward). \textbf{L3 Roam}: Different VLAN/subnet $\to$ traffic tunnels back from \textbf{FAC} (Foreign AC) to \textbf{HAC} (Home AC) to keep client IP! \\ \tabhline
      \textbf{Inter-AC Roaming} & Requires ACs in the same \textbf{Mobility Group} with matching SSID, security profile, and CAPWAP mobility tunnel! \\ \tabhline
      \textbf{802.11k / v / r} & \textbf{11k}: AP gives neighbor channel list (avoids full scan); \textbf{11v}: AP nudges sticky clients to better AP; \textbf{11r}: pre-derives PMK-R1 keys ($\to$ handoff \textbf{$<50$\,ms} for VoIP!). \\ \tabhline
      \textbf{Smart Roaming} & Huawei feature detecting sticky STAs (low RSSI/SNR) $\to$ uses 802.11v (or forced Deauth for non-11v STAs) to steer to closer AP! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Native AC vs Independent AC + Smart Radio Calibration}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Capability} & \hdrtext{Deployment Advantage} \\
      \textbf{Native AC (Core)} & Built into S12700E/S5731-H; shares single chassis HA (CSS/iStack), unified Free Mobility PEP, and eliminates separate AC box! \\ \tabhline
      \textbf{Radio Calibration} & Auto/Scheduled/Predictive modes tune channel, bandwidth, and Tx power; \textbf{Band Steering} pushes dual-band STAs to 5\,GHz! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_OM_DESIGN = r"""% ==============================================================================
% sec_om_design.tex — Pages 17-20 [NCEOM, Insght, Fault, Design]: O&M & Design
% ==============================================================================

% ==============================================================================
% PAGE 17 [NCEOM]: iMaster NCE-Campus O&M — APIs, Upgrades & Consistency
% ==============================================================================
\pageheader[17 NCE-Campus O\&M]{iMaster NCE-Campus O\&M: Protocols, Batch Upgrades, Alarms \& Config Audit}{Southbound/Northbound Architecture, Device Lifecycle O\&M, Config Consistency Reconciliation, Alarm Correlation \& Controller HA}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{iMaster NCE-Campus O\&M Architecture \& Protocol Bus}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNceOmArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{NCE-Campus Southbound vs Northbound Protocol Matrix}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / API} & \hdrtext{Direction / Port} & \hdrtext{Role in CloudCampus O\&M} \\
      \textbf{NETCONF / YANG} & Southbound (10020/830) & Primary encrypted configuration delivery, transactional rollback \& state query. \\ \tabhline
      \textbf{gRPC Telemetry} & Southbound (Device Push) & High-frequency (second/sub-second) KPI streaming to CampusInsight collector. \\ \tabhline
      \textbf{SNMPv3 / Syslog} & Southbound (161/162/514) & Legacy/third-party NE monitoring, trap ingestion, and centralized audit logging. \\ \tabhline
      \textbf{RADIUS / Portal} & Southbound (1812/2000) & Built-in AAA & Portal/HACA admission server for wired + wireless users. \\ \tabhline
      \textbf{RESTful API} & Northbound (HTTPS) & Open integration with enterprise ITSM, AD/LDAP, IoT, and LBS applications. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Core Day-N O\&M Functions on iMaster NCE-Campus}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{O\&M Function} & \hdrtext{Operational Workflow \& Best Practice} \\
      \textbf{Config Consistency} & Compares live device config against NCE database: flags \textbf{Inconsistent} if someone edits via CLI $\to$ choose \textbf{Reconcile} (push NCE intent) or \textbf{Sync} (import CLI change). \\ \tabhline
      \textbf{Batch Upgrade} & Upload \cmd{.cc} images/patches to NCE repo $\to$ schedule off-peak batch upgrades per site/model with automatic pre-check \& active/standby switchover! \\ \tabhline
      \textbf{Config Backup} & Automated scheduled backups of device configs + NCE database; supports 1-click config diff and rollback to historical snapshot. \\ \tabhline
      \textbf{Faulty NE Replace} & \textbf{ESN Replacement}: enter new spare switch's ESN in NCE $\to$ NCE auto-pushes old device's full config on boot (zero manual CLI!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Controller Deployment Scale \& High Availability}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Deployment Mode} & \hdrtext{Resilience \& Target Size} \\
      \textbf{Single Node} & Labs / small campuses (no controller HA; used in V1.5 Lab Guide!). \\ \tabhline
      \textbf{3-Node Cluster} & Production standard: active-active HA across 3 servers (survives 1 node failure) + optional geo-redundant DR cluster! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 18 [Insght]: CampusInsight Intelligent O&M & 7-Dim Experience Model
% ==============================================================================
\pageheader[18 CampusInsight]{CampusInsight Intelligent O\&M: Telemetry, AI Baseline \& 7-Dim Scoring}{Shift from Device-Centric to User-Centric O\&M, Telemetry + eMDI Collection, 7-Dimension Experience Model \& Protocol Playback}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{CampusInsight Telemetry Pipeline \& 7-Dimension AI Experience Model}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCampusInsightAi}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{CampusInsight 7-Dimension Network Experience Evaluation System}
  {%
    \hwTabStyle{7.1}{9.0}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{K{0.75cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Experience Dimension} & \hdrtext{Measured KPIs \& User Impact} \\
      \textbf{1} & \textbf{Connection Success} & Ratio of successful Wi-Fi/wired associations, 802.1X/Portal auths, and DHCP grants. \\ \tabhline
      \textbf{2} & \textbf{Time to Connect} & Total onboarding latency (Association + Auth + DHCP); flags slow RADIUS/DHCP servers! \\ \tabhline
      \textbf{3} & \textbf{Coverage} & Client RSSI distribution ($<-65$\,dBm weak-signal ratio) and coverage holes. \\ \tabhline
      \textbf{4} & \textbf{Capacity} & Air-interface channel utilization, co-channel interference, and per-AP STA load. \\ \tabhline
      \textbf{5} & \textbf{Throughput} & Actual negotiated PHY rates, packet retry rates, and uplink saturation. \\ \tabhline
      \textbf{6} & \textbf{Roaming} & Roaming success rate, handoff duration ($>50$\,ms), and sticky-client ratio. \\ \tabhline
      \textbf{7} & \textbf{Availability} & Device/port uptime, CPU/memory health, optical power, and PoE stability. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Traditional SNMP O\&M vs CampusInsight AI O\&M}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.80cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Traditional SNMP} & \hdrtext{CampusInsight (AI)} \\
      \textbf{Perspective} & Device-centric (Port Up/Down) & \textbf{User \& Application-centric} \\ \tabhline
      \textbf{Collection} & Pull polling (5--15 min lag) & \textbf{Telemetry push} (sec / sub-sec!) \\ \tabhline
      \textbf{Thresholds} & Static manual alarms (floods) & \textbf{AI Dynamic Baseline} (learns daily peaks!) \\ \tabhline
      \textbf{Fault Action} & Reactive (after user complains) & \textbf{Proactive} (flags anomalies first!) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Key CampusInsight Visibility Features}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{Diagnostic Value for Campus O\&M} \\
      \textbf{User Journey Replay} & Reconstructs a specific user's full timeline (every AP roamed, RSSI, auth/DHCP packet trace) up to days in the past—no need to reproduce intermittent bugs! \\ \tabhline
      \textbf{eMDI (App Quality)} & \textbf{Enhanced Media Delivery Index}: monitors real-time voice/video (Teams/Zoom/SIP) jitter, packet loss, and MOS score hop-by-hop across switches \& APs! \\ \tabhline
      \textbf{Dynamic Baseline} & Uses machine learning on 7+ days of history to model normal hourly curves; alerts ONLY when live KPIs deviate outside the learned envelope! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 19 [Fault]: AI Fault Demarcation & Predictive RF Optimization
% ==============================================================================
\pageheader[19 AI Fault Locating]{CampusInsight Fault Demarcation Trees \& Predictive RF Optimization}{1-3-5 Fault Locating Framework, Protocol Trace Playback Across 4 Onboarding Stages, Root-Cause Trees \& AI Predictive RF Calibration}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Protocol Trace Playback: Root-Cause Demarcation Across 4 Stages}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzAiFaultTree}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{CampusInsight Proactive Fault Root-Cause Matrix (Exam High-Yield)}
  {%
    \hwTabStyle{7.1}{9.1}{1.34}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Fault Category} & \hdrtext{Typical Root Causes} & \hdrtext{CampusInsight Evidence \& Remediation} \\
      \textbf{Auth Failures} & Wrong password, expired cert, RADIUS timeout, key mismatch & Inspect EAP/RADIUS packet sequence in User Journey; distinguishes client error vs server timeout! \\ \tabhline
      \textbf{DHCP Failures} & Pool exhaustion, missing VLAN/relay, Snooping drop & Tracks DORA exact stop point (e.g., Discover sent, no Offer $\to$ check Relay / Trusted port!). \\ \tabhline
      \textbf{Weak / Co-Ch RF} & Overlapping 2.4/5 GHz channels, excessive Tx power, physical block & Heatmaps + channel utilization metrics $\to$ triggers \textbf{Predictive RF Calibration}! \\ \tabhline
      \textbf{Roaming / Sticky} & High Tx power mismatch, missing 11k/v/r, AP edge gap & Flags ping-pong / sticky STAs; recommends Tx power balance \& Smart Roaming! \\ \tabhline
      \textbf{Wired / Fabric} & CRC/optical degradation, STP loop, VXLAN/EVPN drop & Correlates interface telemetry + alarms to isolate exact faulty port/SFP/link! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Predictive RF Calibration vs Traditional RF Calibration}
  {%
    \hwTabStyle{7.3}{9.4}{1.38}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.80cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Aspect} & \hdrtext{Traditional Calibration} & \hdrtext{AI Predictive Calibration} \\
      \textbf{Data Basis} & Instant snapshot at calibration time only & \textbf{7-day historical load \& interference trends!} \\ \tabhline
      \textbf{Network Impact} & Local greedy tweaks; may cause ping-pong shifts & \textbf{Global simulated optimization} (verifies gain BEFORE pushing!) \\ \tabhline
      \textbf{Performance Gain} & Basic conflict avoidance & Boosts whole-network throughput by \textbf{20\%--50\%+} in dense offices! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Closed-Loop Campus Troubleshooting CLI Companion}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Symptom} & \hdrtext{Direct VRP Verification Commands} \\
      \textbf{Device Offline} & \cmd{display netconf callhome status} $\vert$ \cmd{display dhcp client} (check Opt 148!) \\ \tabhline
      \textbf{NAC / User Fail} & \cmd{display access-user} $\vert$ \cmd{display aaa offline-record all} $\vert$ \cmd{test-aaa} \\ \tabhline
      \textbf{VXLAN / EVPN} & \cmd{display vxlan tunnel} $\vert$ \cmd{display bgp evpn all routing-table} $\vert$ \cmd{display arp all} \\ \tabhline
      \textbf{AP / STA Fail} & \cmd{display ap all} $\vert$ \cmd{display station all} $\vert$ \cmd{display station online-fail-record} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 20 [Design]: End-to-End Campus Design Matrix & H12-841 Exam Playbook
% ==============================================================================
\pageheader[20 Campus Design]{End-to-End Campus Network Design Matrix \& H12-841 Exam Playbook}{Day-0 Solution Selection Blueprint, Gateway/Auth/PEP Placement Rules, High-Availability Design \& Top H12-841 Exam Traps}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{Huawei CloudCampus Solution Selection Blueprint (Day-0 Planning)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzCampusDesignMatrix}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Campus Planning Decision Matrix (Small vs Midsize vs Large)}
  {%
    \hwTabStyle{7.1}{9.0}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{3.10cm} M{3.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Design Area} & \hdrtext{Small / Multi-Branch} & \hdrtext{Midsize Campus} & \hdrtext{Large Multi-Service} \\
      \textbf{Architecture} & 2-Tier (Egress + Acc) & 2- or 3-Tier VXLAN & \textbf{3-Tier VXLAN Fabric} \\ \tabhline
      \textbf{Management} & Cloud NCE (ZTP/MSP) & On-Prem / Cloud NCE & \textbf{3-Node NCE + Insight} \\ \tabhline
      \textbf{L3 Gateway} & AR / FW / Core VLANIF & Cent or Dist VXLAN GW & \textbf{Dist Anycast VBDIF} \\ \tabhline
      \textbf{WLAN Mode} & Cloud AP / Leader AP & Native AC / Fit AP & \textbf{Native AC (Core CSS)} \\ \tabhline
      \textbf{Security / NAC} & Cloud Portal / MAC & 802.1X + MAC Bypass & \textbf{NAC + Free Mobility + FW} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Top 8 H12-841 V1.5 Exam Traps (Rapid Review)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Exam Rule / Distinction} \\
      \textbf{1} & \textbf{CloudCampus 3 Pillars:} Full Scenarios, Full Lifecycle, Full Convergence (NOT "Full Services"). \\ \tabhline
      \textbf{2} & \textbf{RADIUS Dynamic VLAN} requires ALL 3 attrs (\cmd{Tunnel-Type=13}, \cmd{Medium=6}, \cmd{Private-Group-ID}) AND pre-created VLAN/ACL on NAS! \\ \tabhline
      \textbf{3} & \textbf{Portal 2.0 vs HACA:} Portal 2.0 uses \textbf{UDP 2000} (needs NAT server map behind NAT); HACA uses device-initiated HTTPS! \\ \tabhline
      \textbf{4} & \textbf{VXLAN L2 Sub-IFs:} Require \cmd{vcmp role silent} (fails if switch is VCMP Client!). Underlay MTU must allow +50B overhead! \\ \tabhline
      \textbf{5} & \textbf{EVPN IRB RT Match:} L2 EVPN \cmd{export-extcommunity} MUST match L3 IP VPN \cmd{import-extcommunity evpn}! \\ \tabhline
      \textbf{6} & \textbf{Distributed GW Mobility:} Manual identical \cmd{mac-address} on \cmd{Vbdif} + \cmd{arp collect host enable} + \cmd{advertise irb}! \\ \tabhline
      \textbf{7} & \textbf{PnP Option 148 vs 43:} Option 148 onboards switches/ARs/APs to \textbf{iMaster NCE-Campus}; Option 43 points Fit APs to an AC! \\ \tabhline
      \textbf{8} & \textbf{Inter-VN Security:} VNs are isolated by default; route inter-VN traffic through an external \textbf{Firewall} for L4--L7 inspection! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase2() -> None:
    p = ROOT / "sec_virt_campus.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    old = "LoopBack0 \\cmd{/32} for VTEP & EVPN peering!"
    new = r"LoopBack0 \cmd{/32} for VTEP \& EVPN peering!"
    if old in txt:
        p.write_text(txt.replace(old, new, 1), encoding="utf-8", newline="\n")
        print(" [OK] Patched unescaped '&' in sec_virt_campus.tex")
    else:
        print(" [SKIP] sec_virt_campus.tex already patched")


def main() -> None:
    patch_phase2()
    files = {
        "macros_branch_ops.tex": MACROS_BRANCH_OPS,
        "sec_sm_branch_wlan.tex": SEC_SM_BRANCH_WLAN,
        "sec_om_design.tex": SEC_OM_DESIGN,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 20 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
