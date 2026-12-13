#!/usr/bin/env python3
r"""
gen_sa_phase2.py — Phase 1 Hotfix + Phase 2 Final Production Sheets (Pages 09-16)
1. Escapes '&' on lines 61 and 81 of sec_sa_wandcn.tex.
2. Populates final 8 sheets (Pages 09-16):
   - macros_sa_p2.tex  : 7 cached hw_tikz diagrams (SASE/Sec, Portfolio, NCE/AI, Survey, HLD/LLD, BoQ, Cases)
   - sec_sa_port.tex   : P09 [SecSA], P10 [ProdHW], P11 [NCEAI]
   - sec_sa_method.tex : P12 [Survey], P13 [HLDLLD], P14 [BoQ]
   - sec_sa_exam.tex   : P15 [Cases], P16 [Traps]

Usage:
    cd ~/Projects/huawei/binders/hcip-sa
    python3 gen_sa_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_SA_P2 = r"""% ==============================================================================
% macros_sa_p2.tex — Shared hw_tikz Diagrams for Pages 09-15 (SA Phase 2)
% ==============================================================================

% ---- P09: Xinghe Intelligent SASE & E2E Security Architecture ----------------
\newcommand{\tikzSaSec}{%
  \cachetikz{sa-sase-sec}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{Huawei Xinghe Intelligent SASE \& End-to-End Enterprise Security Architecture}

      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (s1) at (1.82, 1.72)
        {\textbf{1. Endpoint / Edge}\hwSub{HiSec Endpoint EDR}\hwSub{802.1X / MAC / Portal}\hwSub{Zero-Trust Access}};
      \node[hw box, hw red, minimum width=2.95cm, minimum height=1.24cm] (s2) at (5.20, 1.72)
        {\textbf{2. Branch / Perimeter}\hwSub{USG6000F NGFW}\hwSub{SD-WAN + SASE PoP}\hwSub{IPS / AV / Anti-DDoS}};
      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (s3) at (8.60, 1.72)
        {\textbf{3. DC / Cloud Sec}\hwSub{EPG Microsegmentation}\hwSub{USG \cmd{vsys} + SFC}\hwSub{Encrypted Traffic AI}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (s4) at (11.98, 1.72)
        {\textbf{4. SecOps Brain}\hwSub{Qiankun / SecoManager}\hwSub{HiSec Insight NDR}\hwSub{Auto Quarantine!}};

      \draw[hw biarr, wireOrange] (s1.east) -- (s2.west);
      \draw[hw biarr, withdrawnred] (s2.east) -- (s3.west);
      \draw[hw biarr, ceeBlue] (s3.east) -- (s4.west);

      \hwNoteStrip[hw red]{6.90, 0.34}{13.20cm}{\textbf{Cloud-Network-Edge-Endpoint Synergy:} Detects 99\%+ unknown threats \& isolates compromised terminals across branches in seconds!}
    \end{tikzpicture}%
  }%
}

% ---- P10: Huawei Datacom Hardware Portfolio Positioning ----------------------
\newcommand{\tikzSaPortfolio}{%
  \cachetikz{sa-hw-portfolio}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Huawei Enterprise Datacom Hardware Portfolio: Campus, WLAN, WAN, DCN \& Security}

      \node[hw box, hw green, minimum width=2.55cm, minimum height=1.24cm] (p1) at (1.58, 1.72)
        {\textbf{Campus SW}\hwSub{S16700 / S12700E}\hwSub{S6730 / S5735}\hwSub{Multi-GE PoE++}};
      \node[hw box, hw aqua, minimum width=2.55cm, minimum height=1.24cm] (p2) at (4.24, 1.72)
        {\textbf{AirEngine AP}\hwSub{8771 / 6776 (W7)}\hwSub{5776 (In-Room)}\hwSub{Smart Antenna}};
      \node[hw box, hw orange, minimum width=2.55cm, minimum height=1.24cm] (p3) at (6.90, 1.72)
        {\textbf{Routers}\hwSub{AR6000 (SD-WAN)}\hwSub{NE8000 (IP WAN)}\hwSub{SRv6 / FlexE}};
      \node[hw box, hw blue, minimum width=2.55cm, minimum height=1.24cm] (p4) at (9.56, 1.72)
        {\textbf{DCN Switch}\hwSub{CE16800 (Spine)}\hwSub{CE6866 / 6885}\hwSub{400G iLossless}};
      \node[hw box, hw red, minimum width=2.55cm, minimum height=1.24cm] (p5) at (12.22, 1.72)
        {\textbf{Security}\hwSub{USG6000F / 6000E}\hwSub{HiSecEngine}\hwSub{NP + AI Engine}};

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{Selection Rule:} Match hardware to \textbf{actual service throughput} (IPsec/IPS/VXLAN/PoE++), not raw L2/L3 switching capacity!}
    \end{tikzpicture}%
  }%
}

% ---- P11: iMaster NCE + NetMaster AI Copilot & Digital Map -------------------
\newcommand{\tikzSaNceAi}{%
  \cachetikz{sa-nce-ai}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{iMaster NCE Autonomous Driving Platform + NetMaster Network Large Model (AI Copilot)}

      \node[hw box, hw dark, minimum width=3.95cm, minimum height=1.24cm] (n1) at (2.25, 1.72)
        {\textbf{1. NetMaster AI}\hwSub{Natural Language Q\&A}\hwSub{Auto Fault Diagnosis}\hwSub{80\%+ Self-Service Fix}};
      \node[hw box, hw blue, minimum width=4.05cm, minimum height=1.24cm] (n2) at (6.90, 1.72)
        {\textbf{2. Network Digital Map}\hwSub{4-Layer Visual Visibility}\hwSub{App / User / Net / Dev}\hwSub{1-Click Path Playback}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (n3) at (11.55, 1.72)
        {\textbf{3. Closed-Loop Ctrl}\hwSub{NCE-Campus / Fabric}\hwSub{NCE-WAN / NCE-IP}\hwSub{Digital Twin Pre-Verify}};

      \draw[hw biarr, ceeBlue] (n1.east) -- (n2.west);
      \draw[hw biarr, ceeGreen!80!black] (n2.east) -- (n3.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{O\&M Transformation:} Shifts enterprise teams from reactive CLI firefighting to proactive AI-assisted L4 autonomous operations!}
    \end{tikzpicture}%
  }%
}

% ---- P12: Presales Discovery & Pain-Point-to-Value Mapping -------------------
\newcommand{\tikzSaSurvey}{%
  \cachetikz{sa-survey-val}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{Presales Solution Discovery: Business Survey $\to$ Pain-Point Analysis $\to$ Value Proposition}

      \node[hw step, hw blue, minimum width=2.85cm, minimum height=1.18cm] (v1) at (1.72, 1.74)
        {\textbf{1. Business Goals}\hwSub{Growth / Cloud / AI}\hwSub{Compliance / Budget}\hwSub{3--5 Yr Roadmap}};
      \node[hw step, hw orange, minimum width=2.85cm, minimum height=1.18cm] (v2) at (5.16, 1.74)
        {\textbf{2. Network Audit}\hwSub{Existing Topology}\hwSub{Bottlenecks / SPOFs}\hwSub{Wi-Fi / WAN Pain}};
      \node[hw step, hw violet, minimum width=2.85cm, minimum height=1.18cm] (v3) at (8.60, 1.74)
        {\textbf{3. Tech Mapping}\hwSub{Pain $\to$ Huawei Sol.}\hwSub{Wi-Fi 7 / SD-WAN /}\hwSub{SRv6 / iLossless}};
      \node[hw step, hw green, minimum width=2.85cm, minimum height=1.18cm] (v4) at (12.04, 1.74)
        {\textbf{4. Value Pitch}\hwSub{Quantified ROI/TCO}\hwSub{PoC Verification}\hwSub{Executive Sign-Off}};

      \draw[hw arr, ceeBlue] (v1.east) -- (v2.west);
      \draw[hw arr, wireOrange] (v2.east) -- (v3.west);
      \draw[hw arr, ceeViolet] (v3.east) -- (v4.west);

      \hwNoteStrip[hw yellow]{6.90, 0.36}{13.20cm}{\textbf{Golden Presales Rule:} Never pitch features in isolation — tie every feature to a measurable customer KPI (OPEX, uptime, or speed)!}
    \end{tikzpicture}%
  }%
}

% ---- P13: HLD vs LLD & Zero-Downtime Cutover Blueprint -----------------------
\newcommand{\tikzSaHldLld}{%
  \cachetikz{sa-hld-lld}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{Architecture Delivery Lifecycle: HLD (Blueprint) $\to$ LLD (Spec) $\to$ Phased Cutover \& Rollback}

      \node[hw box, hw blue, minimum width=3.95cm, minimum height=1.24cm] (h1) at (2.25, 1.72)
        {\textbf{HLD (High-Level Design)}\hwSub{Topology \& Domain Roles}\hwSub{Redundancy \& Security}\hwSub{Product \& Tech Selection}};
      \node[hw box, hw violet, minimum width=4.05cm, minimum height=1.24cm] (h2) at (6.90, 1.72)
        {\textbf{LLD (Low-Level Design)}\hwSub{IP / VLAN / VNI / ASN Plan}\hwSub{Port Cabling \& Naming}\hwSub{Exact CLI / NCE Templates}};
      \node[hw box, hw green, minimum width=3.95cm, minimum height=1.24cm] (h3) at (11.55, 1.72)
        {\textbf{Cutover \& Handover}\hwSub{Parallel Build + Pre-Test}\hwSub{Rollback Plan (Mandatory!)}\hwSub{As-Built Docs + Training}};

      \draw[hw arr, ceeBlue] (h1.east) -- (h2.west);
      \draw[hw arr, ceeViolet] (h2.east) -- (h3.west);

      \hwNoteStrip[hw yellow]{6.90, 0.34}{13.20cm}{\textbf{Cutover Safety:} Every production migration plan MUST include a tested, time-boxed \textbf{Rollback Procedure} and Go/No-Go checkpoints!}
    \end{tikzpicture}%
  }%
}

% ---- P14: Commercial BoQ Sizing, Licensing & TCO/ROI -------------------------
\newcommand{\tikzSaBoq}{%
  \cachetikz{sa-boq-lic}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Commercial BoQ Architecture: Hardware + Accessories + N1 Software Licensing + Services}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (b1) at (1.82, 1.72)
        {\textbf{1. Core Hardware}\hwSub{Chassis / Fixed SW}\hwSub{Dual MPU / PSU / Fan}\hwSub{+20--30\% Port Buffer}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (b2) at (5.20, 1.72)
        {\textbf{2. Optics \& Power}\hwSub{SMF / MMF / DAC}\hwSub{PoE+ / PoE++ Budget}\hwSub{Mounting / Cables}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (b3) at (8.60, 1.72)
        {\textbf{3. N1 Licensing}\hwSub{Foundation / Advanced}\hwSub{NCE Device Mgmt Lic}\hwSub{SnS Software Support}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (b4) at (11.98, 1.72)
        {\textbf{4. TCO \& Services}\hwSub{CAPEX + 5-Yr OPEX}\hwSub{Power / Space / O\&M}\hwSub{SLA / Spares (Hi-Care)}};

      \draw[hw arr, ceeBlue] (b1.east) -- (b2.west);
      \draw[hw arr, wireOrange] (b2.east) -- (b3.west);
      \draw[hw arr, ceeViolet] (b3.east) -- (b4.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{BoQ Trap:} Forgetting optical transceivers, dual PSUs, PoE power modules, or NCE management licenses is the \#1 presales quoting error!}
    \end{tikzpicture}%
  }%
}

% ---- P15: Integrated Multi-Domain Enterprise Architecture Case ---------------
\newcommand{\tikzSaCases}{%
  \cachetikz{sa-multi-case}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{Integrated Multi-Domain Solution Case: Global HQ Campus + 200 Branches + Active-Active Dual DC}

      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (c1) at (1.82, 1.72)
        {\textbf{HQ Campus (5k Users)}\hwSub{CloudCampus VXLAN}\hwSub{AirEngine Wi-Fi 7}\hwSub{Free Mobility + NAC}};
      \node[hw box, hw orange, minimum width=2.95cm, minimum height=1.24cm] (c2) at (5.20, 1.72)
        {\textbf{200 Global Branches}\hwSub{AR6000 SD-WAN}\hwSub{MPLS + Inet + 5G}\hwSub{SASE + Local SaaS}};
      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (c3) at (8.60, 1.72)
        {\textbf{Dual-DC Backbone}\hwSub{NE8000 SRv6 + FlexE}\hwSub{iMaster NCE-IP}\hwSub{iFIT ($10^{-6}$) SLA}};
      \node[hw box, hw violet, minimum width=2.95cm, minimum height=1.24cm] (c4) at (11.98, 1.72)
        {\textbf{Active-Active DCs}\hwSub{CloudFabric + MDC}\hwSub{CE16800 iLossless}\hwSub{USG \cmd{vsys} + Microseg}};

      \draw[hw biarr, headerbg, line width=0.90pt] (c1.east) -- (c2.west);
      \draw[hw biarr, headerbg, line width=0.90pt] (c2.east) -- (c3.west);
      \draw[hw biarr, headerbg, line width=0.90pt] (c3.east) -- (c4.west);

      \hwNoteStrip[hw muted]{6.90, 0.34}{13.20cm}{\textbf{Unified Governance:} Single iMaster NCE architecture + Qiankun Security delivers end-to-end automation, visibility \& zero-trust!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SA_PORT = r"""% ==============================================================================
% sec_sa_port.tex — Pages 9-11 [SecSA, ProdHW, NCEAI]: Security, HW & NCE AI
% ==============================================================================

% ==============================================================================
% PAGE 9 [SecSA]: Xinghe Intelligent SASE & E2E Security Design
% ==============================================================================
\pageheader[09 E2E Security]{Xinghe Intelligent SASE \& End-to-End Enterprise Security Design}{Cloud-Network-Edge-Endpoint Synergy, USG6000F NGFW, HiSec Insight NDR, Encrypted Traffic Detection \& Zero-Trust Access}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Huawei Xinghe Intelligent SASE \& E2E Defense-in-Depth Architecture}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaSec}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Security Architecture Selection by Enterprise Need}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Security Challenge} & \hdrtext{Huawei Security Solution Component} \\
      \textbf{Branch Cloud Access} & \textbf{Xinghe SASE}: combines SD-WAN AR6000 + cloud security PoP + HiSec Endpoint EDR for unified branch protection! \\ \tabhline
      \textbf{Encrypted Malware} & \textbf{ECA (Encrypted Comms Analytics)}: detects malware inside TLS 1.3 traffic without full SSL decryption overhead! \\ \tabhline
      \textbf{Ransomware / Lateral} & \textbf{HiSec Insight} + Campus Free Mobility / DCN EPG Microsegmentation quarantines infected hosts in seconds! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{NGFW Sizing Checklist (Presales Critical!)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sizing Parameter} & \hdrtext{Mandatory Architect Check} \\
      \textbf{Threat Throughput} & Size USG6000F by \textbf{FW + IPS + AV} throughput (NOT plain L3 firewall throughput!). \\ \tabhline
      \textbf{Sessions \& VPN} & Verify concurrent sessions, new connections/sec (CPS), and max IPsec/SSL VPN tunnels! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [ProdHW]: Huawei Datacom Hardware Portfolio & Selection Matrix
% ==============================================================================
\pageheader[10 HW Portfolio]{Huawei Datacom Hardware Portfolio \& Product Selection Matrix}{CloudEngine S-Series Campus, AirEngine Wi-Fi 7, NetEngine AR6000 / NE8000, CloudEngine DCN \& USG6000F Selection}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Huawei Enterprise Datacom End-to-End Hardware Portfolio}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaPortfolio}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Quick Product-to-Role Selection Matrix (H12-861 / SA)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Role} & \hdrtext{Huawei Series} & \hdrtext{Key Selection Trigger} \\
      \textbf{Campus Core / Acc} & S16700 / S12700E / S5735 & Native AC, VXLAN Border/Edge, Multi-GE PoE++ \\ \tabhline
      \textbf{Campus WLAN} & AirEngine 8771 / 6776 & Wi-Fi 7 (320\,MHz, MLO), Wi-Fi Shield, Smart Antenna \\ \tabhline
      \textbf{SD-WAN / IP WAN} & AR6000 / NE8000 & CPU+NP IPsec offload (AR); SRv6/FlexE/iFIT (NE) \\ \tabhline
      \textbf{DCN Spine / Leaf} & CE16800 / CE6866 & 400G/800G Clos, M-LAG, iLossless AI Ethernet \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Common Hardware Sizing Traps}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sizing Trap} & \hdrtext{How to Avoid It} \\
      \textbf{Wi-Fi 7 on 1GE} & Always pair Wi-Fi 7 APs with \textbf{2.5G/5G/10GE PoE++} switches so uplink never chokes air rate! \\ \tabhline
      \textbf{Campus SW in DC} & Never deploy Campus S-Series switches as AI/DCN Spine-Leaf — use \textbf{CloudEngine CE} (deep buffers + M-LAG + iLossless)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 11 [NCEAI]: iMaster NCE Autonomous Driving & NetMaster AI O&M
% ==============================================================================
\pageheader[11 NCE \& AI]{iMaster NCE Autonomous Driving Platform \& NetMaster AI O\&M}{4-in-1 Management/Control/Analysis/AI Engine, NetMaster Network Large Model Copilot, 4-Layer Digital Map \& Digital Twin}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{iMaster NCE + NetMaster AI Copilot \& Network Digital Map}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaNceAi}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{iMaster NCE Deployment Models (On-Prem vs Cloud vs MSP)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} M{2.45cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Deploy Mode} & \hdrtext{Target Customer} & \hdrtext{Key Advantage} \\
      \textbf{On-Premises} & Finance / Gov / Large Ent & Full data sovereignty, air-gapped security, 3-node HA cluster! \\ \tabhline
      \textbf{Huawei Cloud} & SMEs / Retail / Hotels & Zero controller hardware CAPEX; instant multi-branch ZTP! \\ \tabhline
      \textbf{MSP Multi-Tenant} & Carriers / Managed IT & 1 platform manages hundreds of isolated enterprise tenants! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{NetMaster AI Copilot Capabilities}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{AI Capability} & \hdrtext{Operational Impact} \\
      \textbf{Conversational O\&M} & Engineers ask natural-language queries ("Why is VIP Room 302 Wi-Fi slow?") and get instant root-cause + fix! \\ \tabhline
      \textbf{Closed-Loop Heal} & Integrates Digital Map + Telemetry + 30+ yrs Huawei O\&M knowledge to resolve 80\%+ routine faults automatically! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SA_METHOD = r"""% ==============================================================================
% sec_sa_method.tex — Pages 12-14 [Survey, HLDLLD, BoQ]: Presales Method
% ==============================================================================

% ==============================================================================
% PAGE 12 [Survey]: Presales Discovery & Pain-Point-to-Value Mapping
% ==============================================================================
\pageheader[12 Survey \& Val]{Presales Discovery: Requirement Survey \& Pain-Point-to-Value Mapping}{Structured Customer Discovery Framework, Stakeholder Alignment (CIO vs IT Ops), Pain-to-Value Translation \& PoC Design}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{Presales Solution Discovery: Business Goals $\to$ Winning Value Pitch}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaSurvey}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Stakeholder-Specific Value Messaging Matrix}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stakeholder} & \hdrtext{Primary Care-About} & \hdrtext{Winning Solution Architect Pitch} \\
      \textbf{CIO / CFO} & ROI, TCO, business agility & 50\% lower WAN OPEX (SD-WAN), 5-yr investment protection, AI readiness! \\ \tabhline
      \textbf{CISO / SecOps} & Zero-trust, compliance & Xinghe SASE, Wi-Fi Shield, EPG Microseg, automated threat quarantine! \\ \tabhline
      \textbf{NetOps / IT} & Uptime, fast O\&M & ZTP rollout, Digital Twin pre-verify, 1-3-5 AI fault locating! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Mandatory Site Survey Checklist}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Survey Area} & \hdrtext{Data to Capture Before Designing} \\
      \textbf{Scale \& Growth} & Current + 5-yr projected users, APs, servers, branches, and peak bandwidth! \\ \tabhline
      \textbf{Physical \& Legacy} & Fiber type (SMF/MMF), rack power/cooling, existing multi-vendor gear \& migration window! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [HLDLLD]: Architecture Blueprinting (HLD vs LLD & Cutover)
% ==============================================================================
\pageheader[13 HLD \& LLD]{Architecture Blueprinting: HLD vs LLD, Redundancy \& Cutover}{HLD Architecture Scope vs LLD Implementation Spec, 4-Layer SPOF Audit, Parallel Migration \& Mandatory Rollback Plans}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{Architecture Delivery Lifecycle: HLD $\to$ LLD $\to$ Phased Cutover}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaHldLld}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{HLD vs LLD Deliverable Boundary}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Item} & \hdrtext{HLD (Presales / Architect)} & \hdrtext{LLD (Delivery Engineer)} \\
      \textbf{Focus} & Architecture, redundancy, security zones, product selection & Exact IP/VLAN/VNI tables, port cabling, ASNs, CLI/NCE templates \\ \tabhline
      \textbf{Approval} & Signed off before contract / staging & Signed off before production cutover \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Zero-Downtime Migration Principles}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Principle} & \hdrtext{Risk-Control Practice} \\
      \textbf{Parallel Build} & Stage and burn-in new core/fabric alongside legacy network before shifting user traffic! \\ \tabhline
      \textbf{Phased Cutover} & Migrate non-critical pilot groups first during maintenance windows with a verified rollback trigger! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 14 [BoQ]: Commercial Sizing, Licensing (N1) & TCO/ROI
% ==============================================================================
\pageheader[14 BoQ \& Lic.]{Commercial Sizing: BoQ, Optics / PoE, N1 Licensing \& TCO / ROI}{Complete BoQ Anatomy, 20--30\% Growth Buffer, Huawei N1 Software Licensing Model, SnS Support \& 5-Year TCO Analysis}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Commercial BoQ Anatomy: Hardware + Optics + N1 Licensing + Services}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaBoq}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Huawei N1 Software Licensing Model (Simplified Quoting)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{N1 License Tier} & \hdrtext{Included Capabilities \& Value} \\
      \textbf{Foundation} & Basic device management, ZTP deployment, standard routing/switching \& topology visualization. \\ \tabhline
      \textbf{Advanced} & Full SDN overlay (VXLAN/EVPN/SRv6), AI O\&M (CampusInsight / FabricInsight), Free Mobility \& Digital Map! \\ \tabhline
      \textbf{SnS (Support)} & Annual Software Subscription \& Support — required for ongoing version upgrades, security patches \& AI model updates! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{5-Year TCO (Total Cost of Ownership) Drivers}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{TCO Component} & \hdrtext{How Huawei Lowers 5-Year Cost} \\
      \textbf{CAPEX} & Converged FMC/Full-Ethernet eliminates separate FC SAN, InfiniBand \& legacy AC appliances! \\ \tabhline
      \textbf{OPEX (60\%+)} & SD-WAN cuts leased-line bills; AI O\&M + ZTP slashes onsite IT labor \& power/rack footprint! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_SA_EXAM = r"""% ==============================================================================
% sec_sa_exam.tex — Pages 15-16 [Cases, Traps]: Integrated Cases & SA Traps
% ==============================================================================

% ==============================================================================
% PAGE 15 [Cases]: Integrated Multi-Domain Enterprise Architecture Cases
% ==============================================================================
\pageheader[15 SA Cases]{Integrated Multi-Domain Enterprise Solution Architecture Cases}{Combining CloudCampus (Wi-Fi 7), SD-WAN (200 Branches), CloudWAN (SRv6/FlexE) \& CloudFabric (Dual-DC MDC) into One Proposal}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{End-to-End Multi-Domain Enterprise Solution Architecture Case}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSaCases}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Cross-Domain Integration Checklist (Zero-Gap Architecture)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Domain Boundary} & \hdrtext{Clean Handoff Design} \\
      \textbf{Campus $\leftrightarrow$ WAN} & Terminate Campus VXLAN at Border + USG6000F perimeter; hand off clean L3 VRFs to SD-WAN / IP WAN! \\ \tabhline
      \textbf{WAN $\leftrightarrow$ Dual DC} & Terminate SRv6 / SD-WAN on dual Border Leafs; inject \textbf{EVPN /32} + \textbf{GSLB} to prevent cross-DC tromboning! \\ \tabhline
      \textbf{Unified Security} & Share user/EPG identity across NAC, SASE, USG \cmd{vsys} \& HiSec Insight for end-to-end Zero-Trust! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Executive Proposal Summary Structure}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Winning Solution Proposal Sections} \\
      \textbf{1} & Executive Summary (Business Pain $\to$ Quantified Value) \\ \tabhline
      \textbf{2} & Target HLD Architecture (Campus + WAN + DCN + Sec) \\ \tabhline
      \textbf{3} & Hardware BoQ, N1 Licensing, 5-Yr TCO \& Phased Cutover Plan \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 16 [Traps]: Top 10 HCIP-Datacom Solution Architect Exam Traps
% ==============================================================================
\pageheader[16 SA Traps]{Top 10 HCIP-Datacom Solution Architect V1.0 Exam Traps}{Rapid-Fire Presales, Portfolio, Sizing, Wi-Fi 7, SD-WAN, CloudFabric, SASE \& Licensing Distinctions}

\noindent
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[withdrawnred]{Traps 1--5: Campus, Wi-Fi 7, WAN \& DCN}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Solution Architect Distinction} \\
      \textbf{1} & \textbf{Wi-Fi 7 Uplinks:} Wi-Fi 7 (320\,MHz, 4K-QAM, MLO) requires \textbf{Multi-GE (2.5G/5G/10GE) PoE++} access ports! \\ \tabhline
      \textbf{2} & \textbf{Optical-Electrical PoE:} Hybrid cable powers remote APs/RUs over \textbf{300\,m+} (eliminates floor ELV closets!). \\ \tabhline
      \textbf{3} & \textbf{AR6000 CPU+NP:} Hardware NP offload prevents the 80\% L7 throughput drop seen on pure x86 SD-WAN CPEs! \\ \tabhline
      \textbf{4} & \textbf{DCN Oversubscription:} General Cloud = \textbf{3:1}; AI Training / HPC / NVMe-oF = \textbf{1:1 non-blocking + iLossless}! \\ \tabhline
      \textbf{5} & \textbf{Controller Mapping:} Campus = NCE-Campus; SD-WAN = NCE-WAN; IP WAN = NCE-IP; DCN = \textbf{NCE-Fabric}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.49\textwidth}
  \sectitle[ceeBlue]{Traps 6--10: Security, BoQ, Licensing \& Delivery}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Solution Architect Distinction} \\
      \textbf{6} & \textbf{NGFW Sizing:} Always size USG6000F by \textbf{FW + IPS + AV} threat throughput, NOT raw L3 throughput! \\ \tabhline
      \textbf{7} & \textbf{ECA Detection:} Encrypted Communications Analytics detects malware in TLS 1.3 \textbf{without full decryption}! \\ \tabhline
      \textbf{8} & \textbf{BoQ Growth Buffer:} Always reserve \textbf{20\%--30\%} spare ports, PoE budget, and optics for 3--5 year expansion! \\ \tabhline
      \textbf{9} & \textbf{N1 + SnS Licensing:} \textbf{Advanced} unlocks VXLAN/SRv6/AI O\&M; \textbf{SnS} is required for ongoing upgrades \& patches! \\ \tabhline
      \textbf{10} & \textbf{Cutover Safety:} Every production migration plan MUST include a tested, time-boxed \textbf{Rollback Procedure}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase1() -> None:
    p = ROOT / "sec_sa_wandcn.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    patches = [
        ("SD-WAN Architecture & CPE Sizing Rules",
         r"SD-WAN Architecture \& CPE Sizing Rules"),
        ("Mid/Large branch & HQ Hub",
         r"Mid/Large branch \& HQ Hub"),
    ]
    for old, new in patches:
        if old in txt:
            txt = txt.replace(old, new, 1)
            print(f" [OK] Patched sec_sa_wandcn.tex: {old}")
    p.write_text(txt, encoding="utf-8", newline="\n")


def main() -> None:
    patch_phase1()
    files = {
        "macros_sa_p2.tex": MACROS_SA_P2,
        "sec_sa_port.tex": SEC_SA_PORT,
        "sec_sa_method.tex": SEC_SA_METHOD,
        "sec_sa_exam.tex": SEC_SA_EXAM,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 complete (all 16 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
