#!/usr/bin/env python3
r"""
gen_hcie_dc_phase2.py — Phase 1 Hotfix + Phase 2 Production Sheets (Pages 08-16)
1. Escapes '&' in sec_adv_rtg.tex (3 lines) and sec_vpn_evpn.tex (2 lines).
2. Populates Pages 08-16 (Labs 5, 6, 7 & 8):
   - macros_camp_sr.tex : 9 cached hw_tikz diagrams (VXLAN, Camp1/2, WAN1, SDW1/2, SRM1/2, TI-LFA)
   - sec_campus_exp.tex : P08 [VXLAN], P09 [Camp1], P10 [Camp2]
   - sec_sdwan_exp.tex  : P11 [WAN1], P12 [SDW1], P13 [SDW2]
   - sec_srmpls_exp.tex : P14 [SRM1], P15 [SRM2], P16 [TILFA]

Usage:
    cd ~/Projects/huawei/binders/hcie-datacom
    python3 gen_hcie_dc_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_CAMP_SR = r"""% ==============================================================================
% macros_camp_sr.tex — Shared hw_tikz Diagrams for Pages 08-16 (Campus/SDW/SR)
% ==============================================================================

% ---- P08: VXLAN Expert — Symmetric IRB & ARP Broadcast Suppression (Lab 5) ---
\newcommand{\tikzHcieVxlan}{%
  \cachetikz{hcie-vxlan-irb}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{VXLAN Expert: Distributed Anycast Gateway, Symmetric IRB (L3 VNI) \& ARP Suppression (Lab 5)}

      \node[hw box, hw orange, minimum width=2.05cm, minimum height=1.18cm] (s1) at (1.28, 1.72)
        {\textbf{1. Host Tx}\hwSub{Dst: .20.2}\hwSub{DMAC: Anycast}\hwSub{Vbdif10 MAC}};
      \node[hw box, hw blue, minimum width=2.45cm, minimum height=1.18cm] (s2) at (3.92, 1.72)
        {\textbf{2. Ingress VTEP}\hwSub{L3 VRF Lookup}\hwSub{Hit /32 IRB Route}\hwSub{DMAC$\to$Remote NVE}};
      \node[hw box, hw violet, minimum width=2.45cm, minimum height=1.18cm] (s3) at (6.90, 1.72)
        {\textbf{3. VXLAN Core}\hwSub{Encap \textbf{L3 VNI}}\hwSub{UDP 4789 (+50B)}\hwSub{ECMP Spine Route}};
      \node[hw box, hw green, minimum width=2.45cm, minimum height=1.18cm] (s4) at (9.88, 1.72)
        {\textbf{4. Egress VTEP}\hwSub{Decap L3 VNI}\hwSub{L3 VRF Lookup}\hwSub{ARP$\to$Dst Host}};
      \node[hw box, hw aqua, minimum width=2.05cm, minimum height=1.18cm] (s5) at (12.52, 1.72)
        {\textbf{5. Host Rx}\hwSub{SMAC: Vbdif20}\hwSub{DMAC: Dst MAC}\hwSub{TTL $-$ 2}};

      \draw[hw arr, wireOrange] (s1.east) -- (s2.west);
      \draw[hw arr, ceeBlue] (s2.east) -- (s3.west);
      \draw[hw arr, ceeViolet] (s3.east) -- (s4.west);
      \draw[hw arr, ceeGreen!80!black] (s4.east) -- (s5.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{ARP Suppression:} Local VTEP caches remote IP-MAC from EVPN Type 2 routes and answers ARP Requests locally (kills BUM floods)!}
    \end{tikzpicture}%
  }%
}

% ---- P09: CloudCampus I — Virtualized Fabric Roles & Auto-Underlay (Lab 6) ---
\newcommand{\tikzHcieCampOne}{%
  \cachetikz{hcie-camp-fabric}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{CloudCampus Virtualized Fabric: Underlay, Multi-VN Overlay \& Border/Edge/Transparent/Extended Roles (Lab 6)}

      \node[hw box, hw blue, minimum width=3.85cm, minimum height=0.46cm] (vn1) at (2.35, 2.34) {\textbf{VN 1: Office (OA)} — VRF + L3VNI};
      \node[hw box, hw green, minimum width=3.85cm, minimum height=0.46cm] (vn2) at (6.90, 2.34) {\textbf{VN 2: R\&D / Prod} — Isolated VRF};
      \node[hw box, hw orange, minimum width=3.85cm, minimum height=0.46cm] (vn3) at (11.45, 2.34) {\textbf{VN 3: IoT / Guest} — FW Inter-VN};

      \node[hw dev, hw red, minimum width=2.30cm, minimum height=0.66cm] (bd) at (1.58, 1.15) {Border (Core)\hwSub{EVPN RR + Native AC}\hwSub{WAN / FW Egress}};
      \node[hw dev, hw muted, minimum width=2.15cm, minimum height=0.66cm] (tr) at (4.60, 1.15) {Transparent\hwSub{Pure L3 IP Transit}\hwSub{Zero VXLAN State}};
      \node[hw dev, hw blue, minimum width=2.30cm, minimum height=0.66cm] (ed) at (7.68, 1.15) {Edge (Agg/Acc)\hwSub{VTEP + Dist GW}\hwSub{NAC + FreeMob PEP}};
      \node[hw dev, hw aqua, minimum width=2.25cm, minimum height=0.66cm] (ex) at (10.75, 1.15) {Extended (Acc)\hwSub{L2 Trunk + PoE}\hwSub{Non-VXLAN OK}};
      \node[hw dev, hw violet, minimum width=1.40cm, minimum height=0.66cm] (ap) at (12.92, 1.15) {Fit AP\hwSub{CAPWAP}};

      \draw[hw biarr, headerbg] (bd.east) -- (tr.west);
      \draw[hw biarr, headerbg] (tr.east) -- (ed.west);
      \draw[hw link, fiberAqua!85!black] (ed.east) -- (ex.west);
      \draw[hw link, ceeViolet] (ex.east) -- (ap.west);
      \draw[hw dasharr, ceeViolet] (bd.north) -- (1.58, 1.82) -- (7.68, 1.82) -- (ed.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (4.63, 1.82) {Automated BGP EVPN Overlay};

      \hwNoteStrip[hw green]{6.90, 0.28}{13.20cm}{\textbf{PnP Onboarding:} DHCP \textbf{Option 148} (or RQC) points switches to iMaster NCE-Campus (NETCONF 10020) $\to$ Auto-Underlay OSPF!}
    \end{tikzpicture}%
  }%
}

% ---- P10: CloudCampus II — NAC, Free Mobility & CampusInsight AI -------------
\newcommand{\tikzHcieCampTwo}{%
  \cachetikz{hcie-camp-nac-ai}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{CloudCampus Policy \& Intelligence: NAC Admission $\to$ Free Mobility SG Matrix $\to$ CampusInsight AI}

      \node[hw box, hw red, minimum width=3.85cm, minimum height=1.24cm] (n1) at (2.22, 1.72)
        {\textbf{1. Unified NAC}\hwSub{802.1X (EAP Relay / Term)}\hwSub{MAC Auth + Portal 2.0/HACA}\hwSub{Hybrid \cmd{dot1x-mac-bypass}}};
      \node[hw box, hw green, minimum width=4.15cm, minimum height=1.24cm] (n2) at (6.90, 1.72)
        {\textbf{2. Free Mobility (UCL)}\hwSub{User $\to$ \textbf{Security Group (SG)}}\hwSub{Global SG-to-SG Policy Matrix}\hwSub{IP-Group Subscription on PEPs}};
      \node[hw box, hw violet, minimum width=3.85cm, minimum height=1.24cm] (n3) at (11.58, 1.72)
        {\textbf{3. CampusInsight AI}\hwSub{gRPC Telemetry + eMDI}\hwSub{7-Dim Experience Scoring}\hwSub{1-3-5 Fault + Predictive RF}};

      \draw[hw arr, withdrawnred] (n1.east) -- (n2.west);
      \draw[hw arr, ceeGreen!80!black] (n2.east) -- (n3.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{RADIUS Dynamic VLAN Trap:} Requires \cmd{Tunnel-Type=13}, \cmd{Tunnel-Medium-Type=6}, \cmd{Tunnel-Private-Group-ID} + pre-created VLAN/ACL!}
    \end{tikzpicture}%
  }%
}

% ---- P11: Enterprise WAN Interconnection (GRE/IPsec/DSVPN + HQoS + SPR) ------
\newcommand{\tikzHcieWanTrad}{%
  \cachetikz{hcie-wan-trad}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Traditional Enterprise WAN Interconnection Toolkit: Tunnels, 3-Level HQoS \& HA / SPR (Lab 7)}

      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (w1) at (2.28, 1.72)
        {\textbf{1. Tunneling \& Sec}\hwSub{GRE (Proto 47) + Keepalive}\hwSub{IPsec ESP (50) / IKEv1--v2}\hwSub{\textbf{DSVPN} (mGRE+NHRP+IPsec)}};
      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (w2) at (6.90, 1.72)
        {\textbf{2. DiffServ \& HQoS}\hwSub{MQC Classify / Remark / CAR}\hwSub{GTS Outbound Shaping + WRED}\hwSub{3-Level Nested Parent/Child}};
      \node[hw box, hw green, minimum width=4.05cm, minimum height=1.24cm] (w3) at (11.52, 1.72)
        {\textbf{3. Branch HA \& SPR}\hwSub{VRRP + Uplink Track + Delay}\hwSub{BFD / NQA + Floating Routes}\hwSub{\textbf{SPR} SLA Link Switching}};

      \draw[hw biarr, ceeViolet] (w1.east) -- (w2.west);
      \draw[hw biarr, wireOrange] (w2.east) -- (w3.west);

      \hwNoteStrip[hw orange]{6.90, 0.34}{13.20cm}{\textbf{DSVPN Modes:} \textbf{Normal} (Spoke learns peer subnet) vs \textbf{Shortcut} (Hub summarizes $\to$ triggers \textbf{NHRP Redirect} for direct tunnel)!}
    \end{tikzpicture}%
  }%
}

% ---- P12: SD-WAN 3-Plane Architecture & ZTP (Lab 7) --------------------------
\newcommand{\tikzHcieSdwOne}{%
  \cachetikz{hcie-sdw-arch}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Huawei SD-WAN 3-Plane Architecture: NCE-WAN (Mgmt), RR/vRR (Control) \& Hybrid CPEs (Forwarding)}

      \node[hw box, hw blue, minimum width=5.45cm, minimum height=0.62cm] (nce) at (3.25, 2.26)
        {\textbf{iMaster NCE-WAN (Mgmt \& Orchestration)}\hwSub{Multi-Tenant (Sys/MSP/Tenant) $\vert$ ZTP $\vert$ NETCONF/TLS}};
      \node[hw box, hw violet, minimum width=5.45cm, minimum height=0.62cm] (rr) at (10.55, 2.26)
        {\textbf{RR / vRR (Control Plane Only — Zero Data!)}\hwSub{BGP EVPN over \textbf{DTLS} $\vert$ TNP + Routes + IPsec Keys}};

      \node[hw dev, hw green, minimum width=2.85cm, minimum height=0.62cm] (c1) at (2.10, 1.08) {Branch CPE (CPU+NP)\hwSub{MPLS + Inet + 5G}};
      \node[hw dev, hw orange, minimum width=2.85cm, minimum height=0.62cm] (c2) at (6.90, 1.08) {HQ Hub / Multi-PoP\hwSub{Dual-CPE Interlink}};
      \node[hw dev, hw aqua, minimum width=2.85cm, minimum height=0.62cm] (c3) at (11.70, 1.08) {IWG / Cloud vCPE\hwSub{Legacy MPLS / VPC}};

      \draw[hw biarr, ceeBlue] (nce.east) -- (rr.west);
      \draw[hw dasharr, ceeBlue] (nce.south) -- (c1.north);
      \draw[hw dasharr, ceeViolet] (rr.south) -- (c2.north);
      \draw[hw dasharr, ceeViolet] (rr.south) -- (c3.north);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (c1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {EVPN IPsec} (c2.west);
      \draw[hw biarr, wireOrange, line width=0.90pt] (c2.east) -- node[hw lbl, above=1pt, text=wireOrange] {Overlay} (c3.west);

      \hwNoteStrip[hw orange]{6.90, 0.28}{13.20cm}{\textbf{ZTP Modes:} Email (static/PPPoE/LTE), USB (batch staging), DHCP Option 148 / RQC (zero onsite skill)!}
    \end{tikzpicture}%
  }%
}

% ---- P13: SD-WAN App-ID, SLA Steering & A-FEC Optimization (Lab 7) -----------
\newcommand{\tikzHcieSdwTwo}{%
  \cachetikz{hcie-sdw-exp}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{SD-WAN Experience Assurance: 3 App-ID Engines $\to$ SLA/BW Steering (80\%/50\%) $\to$ Adaptive FEC}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (a1) at (2.25, 1.72)
        {\textbf{1. 3 App-ID Engines}\hwSub{\textbf{SA:} 6,000+ DPI signatures}\hwSub{\textbf{FPI:} 1st-Packet DNS/SNI}\hwSub{\textbf{Custom:} 5-tuple / URL / DSCP}};
      \node[hw box, hw orange, minimum width=4.05cm, minimum height=1.24cm] (a2) at (6.90, 1.72)
        {\textbf{2. Intelligent Steering}\hwSub{SLA (Delay/Jitter/Loss)}\hwSub{BW Hysteresis (\textbf{$>$80\% / $<$50\%})}\hwSub{Priority \& Weighted LB}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (a3) at (11.55, 1.72)
        {\textbf{3. WAN Optimization}\hwSub{\textbf{A-FEC:} 20\% loss, 0 freeze!}\hwSub{Multi-Path Packet Dup.}\hwSub{SaaS Local Breakout}};

      \draw[hw arr, ceeBlue] (a1.east) -- (a2.west);
      \draw[hw arr, wireOrange] (a2.east) -- (a3.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{Dual-CPE Interlink:} Merges two branch CPEs into 1 logical gateway so traffic on CPE-1 can steer across CPE-2's WAN link!}
    \end{tikzpicture}%
  }%
}

% ---- P14: SR-MPLS Core — Source Routing, SRGB & SR-MPLS BE (Lab 8) -----------
\newcommand{\tikzHcieSrmOne}{%
  \cachetikz{hcie-srmpls-be}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{SR-MPLS Source Routing: Uniform SRGB (16000--17000), Prefix/Adj SIDs \& SR-MPLS BE (Lab 8)}

      \node[hw dev, hw blue, minimum width=2.35cm, minimum height=0.66cm] (pe1) at (1.58, 1.66)
        {PE1 (Ingress)\hwSub{SRGB: 16000--17000}\hwSub{Node SID: \textbf{16001}}};
      \node[hw dev, hw violet, minimum width=2.55cm, minimum height=0.66cm] (p1) at (6.90, 1.66)
        {P1 (Transit — Zero State!)\hwSub{Node SID: \textbf{16006}}\hwSub{Swap 16004 $\to$ PHP Pop (3)}};
      \node[hw dev, hw green, minimum width=2.35cm, minimum height=0.66cm] (pe4) at (12.22, 1.66)
        {PE4 (Egress)\hwSub{Index 4 $\to$ \textbf{16004}}\hwSub{VPNv4 Inner Label}};

      \draw[hw dasharr, ceeViolet] (pe4.north) -- (12.22, 2.46) -- (1.58, 2.46) -- (pe1.north);
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (6.90, 2.46) {IS-IS (\cmd{cost-style wide}) Floods Prefix-SID Index + Adj-SIDs (NO LDP!)};

      \draw[hw arr, ceeBlue, line width=0.95pt] (pe1.east) -- node[hw lbl, above=1pt, text=ceeBlue] {[16004 $\vert$ VPN]} (p1.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.95pt] (p1.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {PHP Pop $\to$ [VPN]} (pe4.west);

      \hwNoteStrip[hw aqua]{6.90, 0.34}{13.20cm}{\textbf{SRGB vs SRLB:} \textbf{SRGB} = Global Prefix/Node SIDs ($\text{Label}=\text{Base}+\text{Index}$); \textbf{SRLB} = Local Static Adj-SIDs / Binding SIDs!}
    \end{tikzpicture}%
  }%
}

% ---- P15: SR-MPLS TE & SR-MPLS Policy (<Headend, Color, Endpoint>) (Lab 8) ---
\newcommand{\tikzHcieSrmTwo}{%
  \cachetikz{hcie-srmpls-pol}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{SR-MPLS Policy Architecture (\cmd{<Headend, Color, Endpoint>}): Candidate Paths, WCMP \& Steering (Lab 8)}

      \node[hw box, hw dark, minimum width=2.45cm, minimum height=0.72cm] (pol) at (1.58, 1.72)
        {\textbf{SR-MPLS Policy}\hwSub{\cmd{<PE1, C100, PE4>}}\hwSub{BSID: 20001}};
      \node[hw box, hw green, minimum width=2.45cm, minimum height=0.58cm] (cp1) at (4.95, 2.20)
        {\textbf{Candidate Path 1}\hwSub{Pref 200 (Active — BGP)}};
      \node[hw box, hw muted, minimum width=2.45cm, minimum height=0.58cm] (cp2) at (4.95, 1.24)
        {\textbf{Candidate Path 2}\hwSub{Pref 100 (Backup — Local)}};
      \node[hw box, hw blue, minimum width=2.65cm, minimum height=0.52cm] (sl1) at (8.55, 2.34) {\textbf{SID-List 1} (Weight $W_1$)};
      \node[hw box, hw aqua, minimum width=2.65cm, minimum height=0.52cm] (sl2) at (8.55, 1.72) {\textbf{SID-List 2} (Weight $W_2$)};
      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.24cm] (st) at (12.10, 1.72)
        {\textbf{3 Steering Modes}\hwSub{1. BGP \textbf{Color} (Def)}\hwSub{2. \textbf{DSCP} Policy Grp}\hwSub{3. \textbf{BSID} Label}};

      \draw[hw arr, ceeGreen!80!black] (pol.east) -- (cp1.west);
      \draw[hw dasharr, shellline] (pol.east) -- (cp2.west);
      \draw[hw arr, ceeBlue] (cp1.east) -- (sl1.west);
      \draw[hw arr, fiberAqua!85!black] (cp1.east) -- (sl2.west);
      \draw[hw arr, wireOrange] (sl1.east) -- (st.west |- sl1.east);
      \draw[hw arr, wireOrange] (sl2.east) -- (st.west |- sl2.east);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{WCMP + Backup:} Multiple Candidate Paths provide Primary/Backup (highest Preference wins); multiple SID-Lists do Weighted ECMP!}
    \end{tikzpicture}%
  }%
}

% ---- P16: TI-LFA FRR 100% Topology Protection (P-Space / Q-Space / PQ) -------
\newcommand{\tikzHcieTilfa}{%
  \cachetikz{hcie-tilfa-frr}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{TI-LFA (Topology-Independent LFA): 100\% Post-Convergence Protection ($<$50\,ms) via P-Space, Q-Space \& Repair SIDs}

      \node[hw dev, hw blue, minimum width=1.65cm, minimum height=0.58cm] (s) at (1.35, 1.72) {S (PLR)\hwSub{Computes Repair}};
      \node[hw dev, hw red, minimum width=1.55cm, minimum height=0.56cm] (d) at (5.35, 2.26) {D (Dest)\hwSub{Primary Link $\times$}};
      \node[hw dev, hw green, minimum width=1.95cm, minimum height=0.58cm] (p) at (3.65, 1.08) {P-Node (P-Space)\hwSub{Reachable w/o S--D}};
      \node[hw dev, hw violet, minimum width=1.95cm, minimum height=0.58cm] (q) at (6.85, 1.08) {Q-Node (Q-Space)\hwSub{Reaches D w/o S--D}};

      \node[hw box, hw orange, minimum width=4.65cm, minimum height=1.52cm, align=left] (tb) at (11.15, 1.66)
        {\textbf{TI-LFA Repair List Cases:}\\
         1. \textbf{PQ Node Exists ($P \cap Q \ne \emptyset$):}\\
         \quad Push 1 \textbf{Node SID(PQ)}!\\
         2. \textbf{Disjoint P \& Q ($P \cap Q = \emptyset$):}\\
         \quad Push \textbf{[Node SID(P), Adj SID(P$\to$Q)]}!\\
         $\Rightarrow$ Follows exact post-convergence path!};

      \draw[hw dasharr, withdrawnred, line width=0.90pt] (s.north east) -- node[hw lbl, above=1pt, sloped, text=withdrawnred] {Failed Link} (d.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (s.south east) -- (p.west);
      \draw[hw arr, wireOrange, line width=0.95pt] (p.east) -- node[hw lbl, below=1pt, text=wireOrange] {Adj SID} (q.west);
      \draw[hw arr, ceeViolet, line width=0.90pt] (q.north) -- (d.south east);

      \hwNoteStrip[hw red]{6.90, 0.28}{13.20cm}{\textbf{Why TI-LFA Beats LFA/RLFA:} Classic LFA ($\sim$70\%) \& RLFA ($\sim$90\%) fail on asymmetric rings; \textbf{TI-LFA = 100\% coverage} + zero microloops!}
    \end{tikzpicture}%
  }%
}
"""

SEC_CAMPUS_EXP = r"""% ==============================================================================
% sec_campus_exp.tex — Pages 8-10 [VXLAN, Camp1, Camp2]: VXLAN & CloudCampus
% ==============================================================================

% ==============================================================================
% PAGE 8 [VXLAN]: VXLAN Expert — Distributed GW, Symmetric IRB & ARP Supp (Lab 5)
% ==============================================================================
\pageheader[08 VXLAN Expert]{VXLAN Expert: Distributed Gateway, Symmetric IRB \& ARP Suppression (Lab 5)}{RFC 7348 +50B Encap, Centralized vs Distributed GW, Symmetric IRB L3 VNI Forwarding, Anycast VBDIF \& ARP Suppression}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Symmetric IRB Inter-Subnet Forwarding \& ARP Suppression (Lab 5)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieVxlan}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Centralized vs Distributed VXLAN Gateway (Expert Trade-Offs)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Centralized GW} & \hdrtext{Distributed GW (IRB — Standard!)} \\
      \textbf{L3 GW Location} & Core/Border only (\cmd{Vbdif} on Core) & \textbf{Every Edge/Leaf VTEP} (Anycast \cmd{Vbdif})! \\ \tabhline
      \textbf{East-West Path} & Hairpins to Core (suboptimal) & \textbf{Shortest direct Leaf-to-Leaf} via L3 VNI! \\ \tabhline
      \textbf{ARP / Host Scale} & Core ARP table bottleneck & Distributed linearly across all Leafs! \\ \tabhline
      \textbf{Control Plane} & Static tunnels or L2 EVPN & \textbf{BGP EVPN} (Type 2 IRB + Type 3 IMET + Type 5)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Mandatory Distributed GW EVPN Rules (Lab 5 Verification)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Expert Rule} & \hdrtext{Exact Huawei VRP Requirement} \\
      \textbf{EVPN $\to$ VRF RT} & L2 EVPN \cmd{export-extcommunity} MUST match L3 IP VPN \cmd{import-extcommunity evpn} so Type 2 IRB /32 routes enter VRF! \\ \tabhline
      \textbf{Anycast GW MAC} & Configure identical manual \cmd{mac-address} + \cmd{arp collect host enable} on every Edge \cmd{Vbdif} for seamless VM/user roaming! \\ \tabhline
      \textbf{ARP Suppression} & Enable \cmd{[bd] arp broadcast-suppress enable} to answer local ARP Requests from EVPN Type 2 host cache without flooding! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 9 [Camp1]: CloudCampus Expert I — Virtualized Fabric & Automation (Lab 6)
% ==============================================================================
\pageheader[09 CloudCampus I]{CloudCampus Expert I: Virtualized Campus Fabric \& Automation (Lab 6)}{Underlay/Fabric/Overlay Architecture, Border/Edge/Transparent/Extended Roles, Option 148 PnP, Auto-Underlay \& Inter-VN FW}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{CloudCampus Virtualized Fabric \& Multi-VN Role Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieCampOne}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Virtualized Campus Fabric Roles \& Inter-VN Design}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Role / Policy} & \hdrtext{Responsibilities in iMaster NCE-Campus} \\
      \textbf{Border Node} & Fabric egress to WAN/DC/FW; typically hosts \textbf{BGP EVPN RR} + \textbf{Native AC}; advertises \cmd{0/0} via EVPN Type 5! \\ \tabhline
      \textbf{Edge Node} & VTEP + Distributed GW + NAC Auth Point + Free Mobility PEP (deployed at Agg or Access layer!). \\ \tabhline
      \textbf{Transparent / Ext} & \textbf{Transparent}: pure L3 IP underlay transit (zero VXLAN). \textbf{Extended}: L2 PoE access switch trunked to Edge! \\ \tabhline
      \textbf{Inter-VN Security} & VNs are isolated VRFs by default; steer inter-VN traffic through external \textbf{USG Firewall} for L4--L7 inspection! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{CloudCampus 3 Pillars \& Automated Provisioning Sequence}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage / Pillar} & \hdrtext{Key Capability (Lab 6 Sequence)} \\
      \textbf{3 Pillars} & \textbf{Full Scenarios} (SM/Large/Multi-Branch), \textbf{Full Lifecycle} (Day 0--N), \textbf{Full Convergence} (1 NCE for LAN+WAN)! \\ \tabhline
      \textbf{Auto-Underlay} & Reserves global VLAN/P2P/Loop0 pools $\to$ reads LLDP topology $\to$ pushes OSPF Area 0 + IBGP EVPN automatically! \\ \tabhline
      \textbf{Reverse Teardown} & NCE enforces strict reverse dependency order when deleting: Auth $\to$ Users $\to$ Policy Matrix $\to$ VNs $\to$ Fabric $\to$ Devices! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [Camp2]: CloudCampus Expert II — NAC, Free Mobility, WLAN & AI (Lab 6)
% ==============================================================================
\pageheader[10 CloudCampus II]{CloudCampus Expert II: NAC, Free Mobility, Native AC \& CampusInsight (Lab 6)}{802.1X EAP Relay/Term, Portal 2.0 vs HACA, Hybrid Bypass, Free Mobility SG Matrix, 802.11k/v/r Roaming \& 7-Dim AI Scoring}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Unified NAC Admission $\to$ Free Mobility SG Matrix $\to$ CampusInsight AI}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieCampTwo}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{NAC Modes, Escape Resilience \& Free Mobility PEP Placement}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Technology} & \hdrtext{Expert Design Rule} \\
      \textbf{802.1X / MAC / Prt} & 802.1X (corporate PCs, EAP Relay for PEAP/TLS); MAC (printers/IoT); Portal 2.0 (UDP 2000) or HACA (HTTPS, NAT-friendly) for guests! \\ \tabhline
      \textbf{Auth Domains} & Pre-Auth (DHCP/DNS/Portal only) $\to$ Auth (dynamic VLAN/SG) $\vert$ \textbf{Escape} (fallback VLAN if RADIUS unreachable!). \\ \tabhline
      \textbf{Free Mobility PEP} & \textbf{Source PEP} blocks early (subscribes Dst IP-Group); \textbf{Destination PEP} enforces at Border/DC (subscribes Src IP-Group)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Native AC WLAN \& CampusInsight 7-Dim AI O\&M}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Capability} & \hdrtext{Engineering Value} \\
      \textbf{Native AC + 11k/v/r} & Core switch runs built-in AC (unified wired/Wi-Fi PEP); \textbf{802.11k/v/r} delivers $<50$\,ms VoIP roaming + Smart Roaming! \\ \tabhline
      \textbf{7-Dim AI Scoring} & Evaluates Connection Success, Time-to-Connect, Coverage, Capacity, Throughput, Roaming \& Availability + User Journey Replay! \\ \tabhline
      \textbf{Predictive RF} & Uses 7-day historical load to simulate global channel/power optimization BEFORE pushing (20--50\%+ throughput gain)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SDWAN_EXP = r"""% ==============================================================================
% sec_sdwan_exp.tex — Pages 11-13 [WAN1, SDW1, SDW2]: WAN & SD-WAN (Lab 7)
% ==============================================================================

% ==============================================================================
% PAGE 11 [WAN1]: Enterprise WAN Interconnection Toolkit (Lab 7 Foundation)
% ==============================================================================
\pageheader[11 WAN Interconn]{Enterprise WAN Interconnection: GRE / IPsec / DSVPN, HQoS \& SPR (Lab 7)}{Private Lines vs Internet VPNs, GRE over IPsec, DSVPN (mGRE+NHRP), 3-Level Nested HQoS, VRRP/BFD/NQA \& Smart Policy Routing}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Traditional Enterprise WAN Toolkit (Tunnels, HQoS \& HA / SPR)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieWanTrad}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{WAN Tunneling \& QoS Expert Selection Rules}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{WAN Technology} & \hdrtext{Key Mechanism \& Exam Rule} \\
      \textbf{GRE over IPsec} & GRE (Proto 47) carries multicast/OSPF; \cmd{ipsec profile} on Tunnel IF encrypts with ESP (50); Transport mode saves 20\,B! \\ \tabhline
      \textbf{DSVPN (mGRE+NHRP)} & Dynamic Hub-Spoke \& Spoke-Spoke shortcuts for dynamic-IP branches; \cmd{nhrp redirect} + \cmd{nhrp shortcut} bypasses Hub! \\ \tabhline
      \textbf{3-Level HQoS} & Parent policy shapes per-VLAN/subscriber (GTS outbound only); each parent behavior binds \textbf{at most ONE} child flow policy (LLQ/EF/AF+WRED)! \\ \tabhline
      \textbf{VRRP + BFD + SPR} & VRRP uplink track + \cmd{preempt-mode timer delay}; \textbf{SPR} switches app flows dynamically across WAN links by NQA Delay/Loss/Jitter! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Private Line vs Internet VPN Decision Summary}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Link Type} & \hdrtext{Cost / SLA / Typical Enterprise Fit} \\
      \textbf{Transmission Line} & Bare Fiber / SDH / MSTP / WDM: highest SLA \& cost (financial core/DCs). \\ \tabhline
      \textbf{Carrier MPLS VPN} & Balanced cost & QoS; no hard TDM pipe; primary link for branches. \\ \tabhline
      \textbf{Internet + VPN} & Lowest OPEX, high BW; user-controlled IPsec/SSL encryption; backup or SD-WAN hybrid link! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 12 [SDW1]: SD-WAN Expert I — 3-Plane Architecture, TNP & ZTP (Lab 7)
% ==============================================================================
\pageheader[12 SD-WAN Arch]{SD-WAN Expert I: 3-Plane Architecture, RR / TNP, Multi-Tenancy \& ZTP (Lab 7)}{NCE-WAN Management, RR/vRR Control (BGP EVPN + DTLS), TNP Abstraction, ZTP Onboarding \& Enterprise/MSP/Carrier Models}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Huawei SD-WAN 3-Plane Architecture (Mgmt, Control \& Forwarding)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieSdwOne}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SD-WAN Core Planes, TNP & Control-Forwarding Separation}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SD-WAN Concept} & \hdrtext{Exact Technical Behavior} \\
      \textbf{RR / vRR Role} & Pure control plane (NEVER forwards user data!); distributes TNP public/NAT IPs, tenant VPN routes \& centralized IPsec keys via \textbf{BGP EVPN over DTLS}! \\ \tabhline
      \textbf{TN \& TNP} & \textbf{TN} = Transport Network (\cmd{MPLS}, \cmd{Internet}, \cmd{5G}); \textbf{TNP} = WAN uplink binding to TN (auto-discovers NAT IP/port via STUN!). \\ \tabhline
      \textbf{3 Deploy Models} & \textbf{Enterprise-Built} (HQ NCE), \textbf{MSP-Built} (Multi-Tenant + Multi-PoP), \textbf{Carrier-Built} (Carrier DC + SD-WAN Gateways)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{ZTP Modes \& Controller Failure Resilience}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Operational Topic} & \hdrtext{Best-Practice Rule} \\
      \textbf{ZTP Selection} & \textbf{DHCP/RQC}: zero-touch DHCP WAN; \textbf{Email}: static IP/PPPoE/LTE; \textbf{USB}: batch warehouse staging! \\ \tabhline
      \textbf{NCE Outage} & Existing EVPN IPsec tunnels, RR route exchange, and local app steering continue running with zero data outage! \\ \tabhline
      \textbf{CPU + NP Hardware} & Huawei AR6000 CPEs offload IPsec, App-ID \& HQoS to NP chips (avoids 80\% L7 throughput drop!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [SDW2]: SD-WAN Expert II — Overlay, App Steering, A-FEC & Cloud (Lab 7)
% ==============================================================================
\pageheader[13 SD-WAN Exp]{SD-WAN Expert II: Overlay Topologies, App-ID Steering, A-FEC \& Cloud (Lab 7)}{Per-VN Topologies, Dual-CPE Interlink, 3 App-ID Engines (SA/FPI/Custom), 80\%/50\% Steering, A-FEC (20\% Loss) \& IWG/vCPE}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{SD-WAN Experience Assurance: App-ID $\to$ Steering $\to$ A-FEC}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieSdwTwo}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SD-WAN Overlay Topologies, Interlink \& Cloud Integration}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SD-WAN Feature} & \hdrtext{Expert Design Behavior} \\
      \textbf{Per-VN Topologies} & Same CPEs can run \textbf{Full-Mesh} for VN1 (Voice/Video) and \textbf{Hub-Spoke} for VN2 (POS/Audit) simultaneously! \\ \tabhline
      \textbf{Dual-CPE Interlink} & Connects CPE-1 \& CPE-2 at a site into 1 logical gateway so both share MPLS + Internet uplinks seamlessly! \\ \tabhline
      \textbf{IaaS vCPE \& SaaS} & NCE calls public cloud APIs to auto-deploy HA \textbf{vCPE} in AWS/Azure/Huawei VPC; \textbf{FPI + Local Breakout} accelerates O365/SaaS! \\ \tabhline
      \textbf{Legacy IWG} & \textbf{SD-WAN Gateway (IWG)} bridges new SD-WAN overlays to legacy MPLS VPN sites during phased migration! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Traffic Steering Thresholds \& A-FEC Benchmarks}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Metric / Tech} & \hdrtext{Exact Huawei Benchmark} \\
      \textbf{BW Hysteresis} & Offload low-priority apps to backup link at \textbf{$>80\%$} primary BW; switch back only at \textbf{$<50\%$}! \\ \tabhline
      \textbf{A-FEC Overhead} & 5\% loss $\to$ 7\% parity; 10\% $\to$ 11\%; \textbf{20\% loss $\to$ 22\%} parity with \textbf{zero video freezing/artifacts}! \\ \tabhline
      \textbf{Packet Duplication} & Clones ultra-critical VoIP across 2 independent links (100\% overhead, near-0\% loss!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SRMPLS_EXP = r"""% ==============================================================================
% sec_srmpls_exp.tex — Pages 14-16 [SRM1, SRM2, TILFA]: SR-MPLS & TI-LFA (Lab 8)
% ==============================================================================

% ==============================================================================
% PAGE 14 [SRM1]: SR-MPLS Expert I — Source Routing, SRGB & SR-MPLS BE (Lab 8)
% ==============================================================================
\pageheader[14 SR-MPLS Core]{SR-MPLS Expert I: Source Routing, SRGB / SRLB, SIDs \& SR-MPLS BE (Lab 8)}{Stateless Transit Source Routing, SRGB Label Formula, Prefix/Node vs Adjacency SIDs, PHP \& L3VPNv4 over SR-MPLS BE CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{SR-MPLS Source Routing: Uniform SRGB \& 2-Label BE Stack (Lab 8)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieSrmOne}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SR-MPLS SID Types \& IGP Extension Rules}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SR-MPLS Element} & \hdrtext{Scope, Allocation \& Control-Plane Advantage} \\
      \textbf{Prefix / Node SID} & \textbf{Global} (from SRGB: $\text{Label} = \text{Base} + \text{Index}$); flooded via IS-IS (\cmd{cost-style wide}) or OSPF Opaque LSA; supports IGP ECMP! \\ \tabhline
      \textbf{Adjacency SID} & \textbf{Local} (dynamic outside SRGB, or static from \textbf{SRLB}); forces exact egress link hop in SR-TE explicit paths! \\ \tabhline
      \textbf{Zero LDP / Sync} & Eliminates LDP entirely (NO \cmd{mpls} needed on interfaces, NO LDP-IGP sync blackholes!); serves as DR fallback for SR-TE! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{SR-MPLS BE Core Configuration (NE8000 — Lab 8)}
  {%
    \hwTabStyle{7.0}{8.9}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Block} & \hdrtext{Exact Huawei NE8000 VRPv8 Commands} \\
      \textbf{1. Global SR} & \cmd{mpls lsr-id 1.0.0.1} $\vert$ \cmd{mpls} $\vert$ \cmd{segment-routing} \\ \tabhline
      \textbf{2. IS-IS SRGB} & \cmd{isis 1} $\to$ \cmd{cost-style wide} $\vert$ \cmd{segment-routing mpls}\newline
        \cmd{segment-routing global-block 16000 17000} \\ \tabhline
      \textbf{3. Node SID} & \cmd{[LoopBack0] isis prefix-sid index 1} (Label = \cmd{16001}) \\ \tabhline
      \textbf{4. Verify} & \cmd{display segment-routing prefix mpls forwarding}\newline
        \cmd{ping lsp segment-routing ip 1.0.0.4 32 version draft2} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [SRM2]: SR-MPLS Expert II — SR-MPLS TE, SR Policy & DSCP Groups (Lab 8)
% ==============================================================================
\pageheader[15 SR-MPLS Pol]{SR-MPLS Expert II: SR-MPLS TE, SR Policy, BSID \& DSCP Groups (Lab 8)}{SR Policy 3-Tuple, Candidate Path Preference, Weighted ECMP SID-Lists, BGP Color / BSID / DSCP Steering \& NE8000 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{SR-MPLS Policy Data Model (\cmd{<Headend, Color, Endpoint>}) \& Steering}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieSrmTwo}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{SR-MPLS Policy Key Mechanisms (RFC 9256)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{SR Policy Concept} & \hdrtext{Exact Operational Behavior} \\
      \textbf{3-Tuple Identity} & Uniquely identified by \textbf{\cmd{<Headend, Color, Endpoint>}}; Color encodes SLA intent (e.g., 100 = Low Delay, 200 = High BW)! \\ \tabhline
      \textbf{Candidate Paths} & Active/Backup by highest \textbf{Preference}; tie-break by Protocol-Origin (PCEP/BGP/Local) + Discriminator! \\ \tabhline
      \textbf{Binding SID (BSID)} & Local label bound to an SR Policy: compresses deep inter-domain SID stacks to stay within hardware \textbf{MSD} (Max SID Depth)! \\ \tabhline
      \textbf{DSCP Policy Group} & Maps different DSCP classes inside the SAME VRF to different Colors/Policies (\cmd{color 100 match dscp ipv4 41})! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{SR-MPLS Policy & EVPN Tunnel Recursion CLI (Lab 8)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact Huawei NE8000 Commands} \\
      \textbf{1. SID-List} & \cmd{segment-routing} $\to$ \cmd{segment-list L1}\newline
        \cmd{index 10 sid label 16006} $\vert$ \cmd{index 20 sid label 145537} \\ \tabhline
      \textbf{2. SR Policy} & \cmd{sr-te policy p1 endpoint 1.0.0.4 color 100}\newline
        \cmd{candidate-path preference 100} $\to$ \cmd{segment-list L1} \\ \tabhline
      \textbf{3. Bind VRF} & \cmd{tunnel-policy p1} $\to$ \cmd{tunnel select-seq sr-te ...}\newline
        EVPN L3VPN: \cmd{[vpn-af-ipv4] tnl-policy p1 evpn}! \\ \tabhline
      \textbf{4. Verify} & \cmd{display sr-te policy} $\vert$ \cmd{ping lsp sr-te policy policy-name p1} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [TILFA]: SR-MPLS Expert III — TI-LFA 100% Topology Protection
% ==============================================================================
\pageheader[16 TI-LFA FRR]{SR-MPLS Expert III: TI-LFA 100\% Topology Protection (P / Q / PQ Space)}{Comparing LFA, RLFA \& TI-LFA, P-Space / Extended P-Space / Q-Space Computation, Post-Convergence Repair List \& Anti-Microloop}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{TI-LFA 100\% Post-Convergence Repair (P-Space, Q-Space \& Adj-SID)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHcieTilfa}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{IP / SR Fast Reroute Evolution Matrix (LFA vs RLFA vs TI-LFA)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.25cm} M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{FRR Tech} & \hdrtext{Topo Coverage} & \hdrtext{Post-Conv Path?} & \hdrtext{Repair Mechanism} \\
      \textbf{Classic LFA} & $\sim$70\% (fails rings) & No & Direct loop-free neighbor (1-hop) \\ \tabhline
      \textbf{Remote LFA} & $\sim$90\% (needs $P \cap Q$) & No & Targeted LDP tunnel to PQ node \\ \tabhline
      \textbf{TI-LFA (SR)} & \textbf{100\% (ALL topos!)} & \textbf{Yes (Exact!)} & \textbf{SR Repair SID-list} ([Node(P), Adj(P$\to$Q)])! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{TI-LFA Space Definitions \& Microloop Avoidance}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{TI-LFA Term} & \hdrtext{Exact Mathematical Definition} \\
      \textbf{P-Space} & Set of routers reachable from PLR (\cmd{S}) without traversing the failed link/node. \\ \tabhline
      \textbf{Q-Space} & Set of routers that can reach Destination (\cmd{D}) without traversing the failed link/node (computed via Reverse SPF from \cmd{D}!). \\ \tabhline
      \textbf{SR Anti-Microloop} & Uses a temporary explicit SR SID-list during IGP reconvergence so asynchronous FIB updates between routers NEVER create transient routing loops! \\ \tabhline
      \textbf{VRP Enable CLI} & \cmd{[isis-1] frr} $\to$ \cmd{loop-free-alternate level-2} $\vert$ \cmd{ti-lfa level-2} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase1() -> None:
    patches = [
        ("sec_adv_rtg.tex", "OSPF vs IS-IS Expert Tuning & Loop-Prevention Matrix",
         r"OSPF vs IS-IS Expert Tuning \& Loop-Prevention Matrix"),
        ("sec_adv_rtg.tex", "Key HCIE IGP Troubleshooting & Design Rules",
         r"Key HCIE IGP Troubleshooting \& Design Rules"),
        ("sec_adv_rtg.tex", "IPv6 Transition Technologies (Enterprise & Carrier)",
         r"IPv6 Transition Technologies (Enterprise \& Carrier)"),
        ("sec_vpn_evpn.tex", "MPLS L3VPN Loop Prevention & Fast Failover",
         r"MPLS L3VPN Loop Prevention \& Fast Failover"),
        ("sec_vpn_evpn.tex", "All-Active vs Single-Active Multi-Homing & EVPN VPWS",
         r"All-Active vs Single-Active Multi-Homing \& EVPN VPWS"),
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
        "macros_camp_sr.tex": MACROS_CAMP_SR,
        "sec_campus_exp.tex": SEC_CAMPUS_EXP,
        "sec_sdwan_exp.tex": SEC_SDWAN_EXP,
        "sec_srmpls_exp.tex": SEC_SRMPLS_EXP,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 08-16)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
