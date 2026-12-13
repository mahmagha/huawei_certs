#!/usr/bin/env python3
r"""
gen_netauto_phase3.py — Phase 2 Hotfix + Phase 3 Final Production Sheets (Pages 14-20)
1. Escapes '&' on lines 35 and 57 of sec_http_rest.tex.
2. Populates final 7 sheets (Pages 14-20):
   - macros_nce_aoc.tex  : 7 cached hw_tikz diagrams (gRPC Telemetry, OPS, NCE API, AOC I/II, CI/CD, Matrix)
   - sec_telem_ops.tex   : P14 [Telem], P15 [OPS]
   - sec_nce_aoc.tex     : P16 [NCEAPI], P17 [AOC1], P18 [AOC2]
   - sec_devops_exam.tex : P19 [DevOps], P20 [Exam]

Usage:
    cd ~/Projects/huawei/binders/hcip-netauto
    python3 gen_netauto_phase3.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_NCE_AOC = r"""% ==============================================================================
% macros_nce_aoc.tex — Shared hw_tikz Diagrams for Pages 14-20 (Telem/OPS/AOC)
% ==============================================================================

% ---- P14: gRPC / HTTP2 / GPB Telemetry (Dial-Out vs Dial-In) -----------------
\newcommand{\tikzGrpcTelem}{%
  \cachetikz{netauto-grpc-telem}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireBrown}{Model-Driven Streaming Telemetry: gRPC (HTTP/2 + TLS) + GPB Encoding (Dial-Out vs Dial-In)}

      \node[hw dev, hw blue, minimum width=2.85cm, minimum height=1.24cm] (dev) at (1.85, 1.72)
        {Huawei NE / CE\hwSub{Sensor Path (YANG)}\hwSub{Sample Interval (ms/s)}\hwSub{GPB / JSON Encoder}};
      \node[hw box, hw orange, minimum width=4.15cm, minimum height=1.24cm, align=left] (tr) at (6.90, 1.72)
        {\textbf{gRPC over HTTP/2 + TLS:}\\
         $\bullet$ \textbf{Dial-Out (Static/Def):} Device initiates\\
         \quad TCP to Collector (e.g., port 57400)\\
         $\bullet$ \textbf{Dial-In (Dynamic):} Collector dials\\
         \quad device \& subscribes on demand!};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.24cm] (col) at (11.95, 1.72)
        {\textbf{Telemetry Collector}\hwSub{iMaster NCE / Insight}\hwSub{Decodes \cmd{.proto} GPB}\hwSub{Stores in TSDB / AI}};

      \draw[hw arr, ceeBlue, line width=0.90pt] (dev.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Push} (tr.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.90pt] (tr.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {Stream} (col.west);

      \hwNoteStrip[hw yellow]{6.90, 0.34}{13.20cm}{\textbf{GPB (Google Protocol Buffers):} Compact binary serialization defined by \cmd{.proto} files — 3--10$\times$ smaller \& faster than XML/JSON!}
    \end{tikzpicture}%
  }%
}

% ---- P15: Huawei CloudEngine OPS (Open Programmability System) ---------------
\newcommand{\tikzHuaweiOps}{%
  \cachetikz{netauto-huawei-ops}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Huawei CloudEngine OPS (Open Programmability System): On-Box Event-Driven Automation}

      \node[hw box, hw orange, minimum width=2.85cm, minimum height=1.24cm] (ev) at (1.78, 1.72)
        {\textbf{1. Event Triggers}\hwSub{Syslog / Alarm Match}\hwSub{Timer / Cron Schedule}\hwSub{CLI Pattern / SNMP}};
      \node[hw box, hw blue, minimum width=3.45cm, minimum height=1.24cm] (op) at (5.72, 1.72)
        {\textbf{2. OPS Assistant (On-Box)}\hwSub{Executes Local Python 3}\hwSub{Uses \cmd{ops.OPSConnection()}}\hwSub{Zero External Server!}};
      \node[hw box, hw violet, minimum width=2.85cm, minimum height=1.24cm] (ac) at (9.68, 1.72)
        {\textbf{3. Local Actions}\hwSub{Run VRP CLI / REST}\hwSub{Modify Config / Shut IF}\hwSub{Send Syslog / Email}};
      \node[hw box, hw aqua, minimum width=2.15cm, minimum height=1.24cm] (ex) at (12.58, 1.72)
        {\textbf{External API}\hwSub{HTTP / REST}\hwSub{Client Calls}\hwSub{into Switch}};

      \draw[hw arr, wireOrange] (ev.east) -- (op.west);
      \draw[hw arr, ceeBlue] (op.east) -- (ac.west);
      \draw[hw biarr, fiberAqua!85!black] (ac.east) -- (ex.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{OPS Advantage:} Runs Python directly inside CloudEngine switch Linux/VRP sandbox $\to$ millisecond local self-healing even if WAN is down!}
    \end{tikzpicture}%
  }%
}

% ---- P16: iMaster NCE Northbound RESTful API Authentication & Call Flow ------
\newcommand{\tikzNceRestApi}{%
  \cachetikz{netauto-nce-api}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{withdrawnred}{iMaster NCE Northbound RESTful API Integration: Token Auth $\to$ Service Orchestration}

      \hwActor[hw blue]{app}{2.10}{2.34}{0.68}{Python / OSS App\hwSub{\cmd{requests.Session()}}}
      \hwActor[hw red]{nce}{11.70}{2.34}{0.68}{iMaster NCE Controller\hwSub{Campus / Fabric / IP}}

      \draw[hw arr, ceeBlue, line width=0.85pt] (2.10, 1.84) --
        node[hw lbl, above=1.2pt, text=ceeBlue] {1. \cmd{POST /controller/v2/tokens} (JSON: \cmd{userName} + \cmd{password})} (11.70, 1.84);
      \draw[hw arr, ceeGreen!80!black, line width=0.85pt] (11.70, 1.44) --
        node[hw lbl, above=1.2pt, text=ceeGreen!80!black] {2. \cmd{200 OK} + \cmd{token\_id} (or \cmd{X-ACCESS-TOKEN} / \cmd{X-AUTH-TOKEN})} (2.10, 1.44);
      \draw[hw arr, ceeViolet, line width=0.85pt] (2.10, 1.04) --
        node[hw lbl, above=1.2pt, text=ceeViolet] {3. \cmd{GET/POST/PUT} Service URI with Header \cmd{X-ACCESS-TOKEN: <tok>} $\to$ Auto NETCONF Push!} (11.70, 1.04);

      \hwNoteStrip[hw red]{6.90, 0.28}{13.20cm}{\textbf{Lifecycle Rule:} Cache the token until expiry (typically 10--30 min), refresh on \cmd{401}, and always \cmd{DELETE} token on logout!}
    \end{tikzpicture}%
  }%
}

% ---- P17: Huawei AOC (Agile Open Container) SND & SSP Architecture -----------
\newcommand{\tikzAocArch}{%
  \cachetikz{netauto-aoc-arch}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{Huawei AOC (Agile Open Container): Service-Driven Multi-Vendor Orchestration (SSP + SND)}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (ssp) at (1.82, 1.72)
        {\textbf{SSP Package}\hwSub{Specific Service Pkg}\hwSub{Service YANG Model}\hwSub{+ Python / Jinja2 Map}};
      \node[hw box, hw violet, minimum width=3.85cm, minimum height=1.24cm] (aoc) at (6.05, 1.72)
        {\textbf{AOC Core Engine}\hwSub{YANG-Driven DB + Dry-Run}\hwSub{Multi-NE Atomic Transaction}\hwSub{Northbound RESTCONF / GUI}};
      \node[hw box, hw orange, minimum width=2.55cm, minimum height=1.24cm] (snd) at (9.95, 1.72)
        {\textbf{SND Package}\hwSub{Specific NE Driver}\hwSub{Device YANG + Adapter}\hwSub{(Huawei / Cisco / 3rd)}};
      \node[hw dev, hw green, minimum width=1.95cm, minimum height=1.24cm] (ne) at (12.65, 1.72)
        {Multi-Vendor\hwSub{NETCONF / CLI}\hwSub{Routers \& SWs}};

      \draw[hw arr, ceeBlue] (ssp.east) -- (aoc.west);
      \draw[hw arr, ceeViolet] (aoc.east) -- (snd.west);
      \draw[hw arr, ceeGreen!80!black] (snd.east) -- (ne.west);

      \hwNoteStrip[hw violet]{6.90, 0.34}{13.20cm}{\textbf{Decoupling:} \textbf{SSP} models business intent (e.g., L3VPN); \textbf{SND} adapts vendor-specific NE syntax $\to$ plug-and-play multi-vendor automation!}
    \end{tikzpicture}%
  }%
}

% ---- P18: AOC Jinja2 Mapping, Dry-Run Diff & Atomic Transaction Flow ---------
\newcommand{\tikzAocWorkflow}{%
  \cachetikz{netauto-aoc-flow}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Huawei AOC Service Provisioning Lifecycle: Service Input $\to$ Jinja2 Render $\to$ Dry-Run $\to$ Atomic Commit}

      \node[hw step, hw blue, minimum width=2.35cm, minimum height=0.98cm] (a1) at (1.45, 1.74)
        {\textbf{1. Intent Input}\hwSub{REST / GUI Form}\hwSub{Validated by}\hwSub{SSP Service YANG}};
      \node[hw step, hw violet, minimum width=2.35cm, minimum height=0.98cm] (a2) at (4.18, 1.74)
        {\textbf{2. Jinja2 / Py}\hwSub{Maps Service Data}\hwSub{$\to$ Per-NE XML}\hwSub{via SND Model}};
      \node[hw step, hw orange, minimum width=2.35cm, minimum height=0.98cm] (a3) at (6.90, 1.74)
        {\textbf{3. Dry-Run Diff}\hwSub{Preview Exact}\hwSub{XML / CLI Diff}\hwSub{Zero Live Touch!}};
      \node[hw step, hw green, minimum width=2.35cm, minimum height=0.98cm] (a4) at (9.62, 1.74)
        {\textbf{4. 2-Phase Commit}\hwSub{Push to All NEs}\hwSub{All Succeed OR}\hwSub{All Roll Back!}};
      \node[hw step, hw aqua, minimum width=2.30cm, minimum height=0.98cm] (a5) at (12.35, 1.74)
        {\textbf{5. Sync Audit}\hwSub{Detect Drift}\hwSub{Sync-From / To}\hwSub{1-Click Rollback}};

      \draw[hw arr, ceeBlue] (a1.east) -- (a2.west);
      \draw[hw arr, ceeViolet] (a2.east) -- (a3.west);
      \draw[hw arr, wireOrange] (a3.east) -- (a4.west);
      \draw[hw arr, ceeGreen!80!black] (a4.east) -- (a5.west);

      \hwNoteStrip[hw blue]{6.90, 0.40}{13.20cm}{\textbf{All-or-Nothing Atomicity:} If NE-3 rejects a cross-network VPN change, AOC automatically rolls back NE-1 \& NE-2!}
    \end{tikzpicture}%
  }%
}

% ---- P19: NetDevOps CI/CD Pipeline (Git -> Test -> Dry-Run -> Deploy) --------
\newcommand{\tikzNetDevOps}{%
  \cachetikz{netauto-devops-cicd}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{headerbg}{NetDevOps CI/CD Automation Pipeline: Infrastructure as Code (IaC) for Enterprise Networks}

      \node[hw step, hw orange, minimum width=2.35cm, minimum height=0.98cm] (d1) at (1.45, 1.74)
        {\textbf{1. Code (Git)}\hwSub{YAML Vars +}\hwSub{Jinja2 Templates}\hwSub{Gitflow PR/MR}};
      \node[hw step, hw blue, minimum width=2.35cm, minimum height=0.98cm] (d2) at (4.18, 1.74)
        {\textbf{2. CI Lint/Test}\hwSub{flake8 / yamllint}\hwSub{pyang / pytest}\hwSub{Unit Checks}};
      \node[hw step, hw violet, minimum width=2.35cm, minimum height=0.98cm] (d3) at (6.90, 1.74)
        {\textbf{3. Stage / Dry}\hwSub{AOC Dry-Run}\hwSub{Lab / Digital Twin}\hwSub{Pre-Verify}};
      \node[hw step, hw green, minimum width=2.35cm, minimum height=0.98cm] (d4) at (9.62, 1.74)
        {\textbf{4. CD Deploy}\hwSub{Ansible / ncclient}\hwSub{NCE / AOC API}\hwSub{Canary Rollout}};
      \node[hw step, hw aqua, minimum width=2.30cm, minimum height=0.98cm] (d5) at (12.35, 1.74)
        {\textbf{5. Post-Verify}\hwSub{gRPC Telemetry}\hwSub{Auto Health Check}\hwSub{Rollback on Fail}};

      \draw[hw arr, wireOrange] (d1.east) -- (d2.west);
      \draw[hw arr, ceeBlue] (d2.east) -- (d3.west);
      \draw[hw arr, ceeViolet] (d3.east) -- (d4.west);
      \draw[hw arr, ceeGreen!80!black] (d4.east) -- (d5.west);

      \hwNoteStrip[hw muted]{6.90, 0.40}{13.20cm}{\textbf{Source of Truth (SoT):} Network intent lives in Git (YAML/JSON) — NEVER edit production switches manually via CLI!}
    \end{tikzpicture}%
  }%
}

% ---- P20: Automation Protocol Selection Decision Flow ------------------------
\newcommand{\tikzNetautoDecision}{%
  \cachetikz{netauto-proto-select}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Network Automation Protocol Selection Guide (H12-891 Architectural Decision Flow)}

      \node[hw box, hw dark, minimum width=2.55cm, minimum height=0.88cm] (in) at (1.58, 1.74)
        {\textbf{Automation Task}\hwSub{Config / Monitor /}\hwSub{Multi-NE / On-Box}};

      \node[hw box, hw green, minimum width=3.20cm, minimum height=0.52cm] (b1) at (5.65, 2.34)
        {\textbf{Atomic Device Config}\hwSub{NETCONF (830, XML) + YANG}};
      \node[hw box, hw aqua, minimum width=3.20cm, minimum height=0.52cm] (b2) at (5.65, 1.74)
        {\textbf{Web / Controller API}\hwSub{RESTCONF / NCE REST (JSON)}};
      \node[hw box, hw orange, minimum width=3.20cm, minimum height=0.52cm] (b3) at (5.65, 1.14)
        {\textbf{Sub-Sec Real-Time KPI}\hwSub{gRPC Telemetry (HTTP/2 + GPB)}};

      \node[hw box, hw violet, minimum width=4.15cm, minimum height=0.76cm] (r1) at (11.15, 2.15)
        {\textbf{Multi-Vendor Service Orch.}\hwSub{Huawei \textbf{AOC} (SSP + SND + Dry-Run)}\hwSub{or Ansible + Jinja2}};
      \node[hw box, hw red, minimum width=4.15cm, minimum height=0.76cm] (r2) at (11.15, 1.18)
        {\textbf{Legacy CLI / On-Box Self-Heal}\hwSub{Legacy: \cmd{paramiko}/\cmd{netmiko} (SSH 22)}\hwSub{On-Box Event: Huawei \textbf{OPS}}};

      \draw[hw arr, ceeGreen!80!black] (in.east) -- (3.35, 1.74) |- (b1.west);
      \draw[hw arr, fiberAqua!85!black] (in.east) -- (b2.west);
      \draw[hw arr, wireOrange] (in.east) -- (3.35, 1.74) |- (b3.west);
      \draw[hw arr, ceeViolet] (b1.east) -- (r1.west);
      \draw[hw arr, ceeViolet] (b2.east) -- (r1.west);
      \draw[hw arr, withdrawnred] (b3.east) -- (r2.west);

      \hwNoteStrip[hw blue]{6.90, 0.30}{13.20cm}{\textbf{Golden Rule:} Prefer model-driven APIs (NETCONF/RESTCONF/gRPC) over screen-scraping CLI (\cmd{paramiko}) whenever supported!}
    \end{tikzpicture}%
  }%
}
"""

SEC_TELEM_OPS = r"""% ==============================================================================
% sec_telem_ops.tex — Pages 14-15 [Telem, OPS]: gRPC Telemetry & Huawei OPS
% ==============================================================================

% ==============================================================================
% PAGE 14 [Telem]: Streaming Telemetry — gRPC, HTTP/2 & Protobuf (GPB)
% ==============================================================================
\pageheader[14 gRPC Telemetry]{Streaming O\&M: gRPC Telemetry, HTTP/2, Protobuf (GPB) \& Subscriptions}{Push vs Pull Architecture, gRPC + HTTP/2 + GPB Stack, Dial-Out vs Dial-In Modes, Sensor Paths \& Huawei VRP Telemetry CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireBrown]{Model-Driven gRPC Telemetry Pipeline (Dial-Out vs Dial-In)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzGrpcTelem}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Telemetry Dial-Out vs Dial-In Subscription Modes}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{Static Dial-Out (Default)} & \hdrtext{Dynamic Dial-In} \\
      \textbf{TCP Initiator} & \textbf{Network Device} dials Collector & \textbf{Collector} dials Network Device \\ \tabhline
      \textbf{Persistence} & Saved in device config (survives reboot) & Ephemeral (stops when gRPC closes) \\ \tabhline
      \textbf{Best Use Case} & Continuous 24/7 monitoring (NCE/Insight) & On-demand troubleshooting / short tests \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Huawei VRP Static Dial-Out Telemetry CLI (3 Core Objects)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Telemetry Block} & \hdrtext{Exact Huawei VRPv8 Commands (\cmd{[sys] telemetry})} \\
      \textbf{1. Sensor Group} & \cmd{sensor-group S1}\newline
        \cmd{sensor-path huawei-ifm:ifm/interfaces/interface/mib-statistics} \\ \tabhline
      \textbf{2. Destination} & \cmd{destination-group D1}\newline
        \cmd{ipv4-address 10.1.1.100 port 57400 protocol grpc} \\ \tabhline
      \textbf{3. Subscription} & \cmd{subscription SUB1} $\to$ \cmd{sensor-group S1 sample-interval 10000} (ms)\newline
        \cmd{destination-group D1} $\vert$ \cmd{encoding gpb} \\ \tabhline
      \textbf{4. Verify} & \cmd{display telemetry subscription} $\vert$ \cmd{display telemetry sensor-path} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 15 [OPS]: Huawei CloudEngine OPS (Open Programmability System)
% ==============================================================================
\pageheader[15 Huawei OPS]{Device Open Programmability: Huawei CloudEngine OPS Architecture}{On-Box Python Execution, Event/Timer/CLI Assistants, \cmd{ops.OPSConnection} API, RESTful Access \& VRP OPS Configuration}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{Huawei CloudEngine OPS On-Box Event-Driven Automation}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHuaweiOps}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{OPS Event Trigger Types \& Local Python API}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{OPS Component} & \hdrtext{Exact Capability on CloudEngine Switches} \\
      \textbf{Event Triggers} & \textbf{Syslog/Trap} (match specific log/alarm), \textbf{Timer/Cron} (periodic health check), \textbf{CLI} (intercept/block dangerous commands like \cmd{reboot}!), \textbf{Route/Interface} state changes! \\ \tabhline
      \textbf{Python OPS API} & Scripts import \cmd{ops} module: \cmd{o = ops.OPSConnection()} $\to$ \cmd{o.get/post/put/delete(uri, body)} to query/edit local VRP state via RESTful URI! \\ \tabhline
      \textbf{2 Assistant Modes} & \textbf{CLI Assistant} (runs VRP commands directly) vs \textbf{Python Assistant} (executes full \cmd{.py} script stored in Flash)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Huawei VRP OPS Configuration Playbook (CloudEngine)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Exact CloudEngine VRP Commands} \\
      \textbf{1. Install Script} & Upload \cmd{auto\_fix.py} to Flash via SFTP $\to$\newline
        \cmd{<CE> ops install file auto\_fix.py} \\ \tabhline
      \textbf{2. Bind Assistant} & \cmd{[CE] ops} $\to$ \cmd{script-assistant python auto\_fix.py}\newline
        (or \cmd{assistant A1} $\to$ \cmd{condition timer cron ...} $\to$ \cmd{execute 1 command ...}) \\ \tabhline
      \textbf{3. Verify} & \cmd{display ops assistant [verbose]} $\vert$ \cmd{display ops event} \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{OPS vs External Script: \normalfont External \cmd{paramiko}/\cmd{ncclient} scripts need controller reachability; \textbf{OPS} runs locally on the switch CPU for instant autonomous recovery!}
\end{minipage}
"""

SEC_NCE_AOC = r"""% ==============================================================================
% sec_nce_aoc.tex — Pages 16-18 [NCEAPI, AOC1, AOC2]: NCE APIs & Huawei AOC
% ==============================================================================

% ==============================================================================
% PAGE 16 [NCEAPI]: iMaster NCE Northbound RESTful APIs (Campus / Fabric / IP)
% ==============================================================================
\pageheader[16 iMaster NCE API]{Controller Openness: iMaster NCE-Campus, Fabric \& IP RESTful APIs}{Northbound Token Authentication Flow, Common Controller Endpoints, Pagination/Filtering \& Python Integration Pattern}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{iMaster NCE Northbound RESTful API Token \& Service Call Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNceRestApi}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{iMaster NCE Product Family Northbound API Reference}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NCE Domain} & \hdrtext{Typical Port} & \hdrtext{Common Northbound RESTful Automation Tasks} \\
      \textbf{NCE-Campus} & \cmd{18002} & Create Sites, import ESNs, configure SSIDs/VLANs, query terminal auth logs, push Free Mobility SGs! \\ \tabhline
      \textbf{NCE-Fabric} & \cmd{26335} / \cmd{443} & Create Tenant VPCs, Logical Switches/Routers, SFC chains, query FabricInsight health! \\ \tabhline
      \textbf{NCE-IP} & \cmd{26335} / \cmd{443} & Provision SR-MPLS / SRv6 Policies, L3VPNs, query BGP-LS topology \& iFIT SLA KPIs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Python NCE-Campus API Integration Pattern}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Minimal Python 3 \cmd{requests} Flow} \\
      \textbf{1. Get Token} & \cmd{r = requests.post(f'https://\{ip\}:18002/controller/v2/tokens',}\newline
        \cmd{  json=\{'userName': u, 'password': p\}, verify=False)}\newline
        \cmd{tok = r.json()['data']['token\_id']} \\ \tabhline
      \textbf{2. Call API} & \cmd{hdr = \{'X-ACCESS-TOKEN': tok, 'Accept': 'application/json'\}}\newline
        \cmd{sites = requests.get(f'https://\{ip\}:18002/controller/campus/v3/sites', headers=hdr, verify=False).json()} \\ \tabhline
      \textbf{3. Best Practice} & Create a dedicated \textbf{NBI API User} (separate from GUI admin) with least-privilege RBAC scope! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 17 [AOC1]: Huawei AOC (Agile Open Container) I — Architecture, SND & SSP
% ==============================================================================
\pageheader[17 Huawei AOC I]{Huawei AOC (Agile Open Container) I: Architecture, SND \& SSP Packages}{Multi-Vendor Network Programmability Platform, YANG-Driven Core, Specific NE Driver (SND) vs Specific Service Package (SSP)}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Huawei AOC Architecture: SSP Service Intent $\to$ Core $\to$ SND Driver}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzAocArch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{SND (Specific NE Driver) vs SSP (Specific Service Package)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{SND (Southbound Driver)} & \hdrtext{SSP (Northbound Service)} \\
      \textbf{Purpose} & Adapts a specific vendor/OS device model to AOC & Models end-to-end business services (e.g., L3VPN, VLAN) \\ \tabhline
      \textbf{Core Files} & Device YANG models + protocol adapter (NETCONF/CLI/SNMP) & \textbf{Service YANG} + \textbf{Jinja2 templates} / Python mapping logic \\ \tabhline
      \textbf{Benefit} & Plug-in multi-vendor NE support without changing AOC core! & Rapidly build custom enterprise services without modifying SND! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Why Enterprises Use Huawei AOC Over Raw Scripts}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{AOC Advantage} & \hdrtext{Engineering Value} \\
      \textbf{YANG-Driven GUI/API} & Loading an SSP YANG model automatically generates both Web UI forms AND Northbound RESTCONF APIs! \\ \tabhline
      \textbf{Multi-NE Atomicity} & Coordinates 2-phase commits across 10+ routers simultaneously—all succeed or all roll back! \\ \tabhline
      \textbf{Config Drift Audit} & Maintains a live database mirror of every managed device; detects \& reconciles out-of-band CLI edits! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 18 [AOC2]: Huawei AOC II — Jinja2 Mapping, Dry-Run & Atomic Rollback
% ==============================================================================
\pageheader[18 Huawei AOC II]{Huawei AOC II: Jinja2 Template Mapping, Dry-Run Diff \& Atomic Commit}{Service-to-Device Jinja2 Rendering, Dry-Run Pre-Change Inspection, 2-Phase Multi-Device Commit \& 1-Click Rollback}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{AOC Service Provisioning Lifecycle (Intent $\to$ Dry-Run $\to$ Commit)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzAocWorkflow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeViolet]{Jinja2 Template Syntax Essentials (Used in AOC \& Ansible)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.55cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Jinja2 Construct} & \hdrtext{Meaning \& Network Config Example} \\
      \textbf{\cmd{\{\{ var \}\}}} & Variable substitution: \cmd{<name>\{\{ iface.name \}\}</name>} \\ \tabhline
      \textbf{\cmd{\{\% for x in L \%\}...\{\% endfor \%\}}} & Loops over lists (e.g., render XML/CLI blocks for every VLAN or BGP peer!). \\ \tabhline
      \textbf{\cmd{\{\% if cond \%\}...\{\% endif \%\}}} & Conditional config generation (e.g., add \cmd{ospf cost} only if specified). \\ \tabhline
      \textbf{\cmd{\{\# comment \#\}}} & Template comment (excluded from rendered XML/CLI output). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{AOC Operational Safety Features (Dry-Run \& Rollback)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Safety Control} & \hdrtext{Exact Operational Behavior} \\
      \textbf{Dry-Run} & Renders the exact XML/CLI diff that will be sent to every target NE WITHOUT touching live devices — catches typos pre-change! \\ \tabhline
      \textbf{Commit Queue} & Tracks every transaction ID; supports \textbf{1-click rollback} to any previous historical commit point! \\ \tabhline
      \textbf{Sync-From / Sync-To} & \cmd{Sync-From}: imports manual CLI changes into AOC DB. \cmd{Sync-To}: overwrites drifted switch config with AOC intent! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_DEVOPS_EXAM = r"""% ==============================================================================
% sec_devops_exam.tex — Pages 19-20 [DevOps, Exam]: CI/CD & H12-891 Exam Traps
% ==============================================================================

% ==============================================================================
% PAGE 19 [DevOps]: NetDevOps CI/CD Pipelines, Ansible & Automated Testing
% ==============================================================================
\pageheader[19 NetDevOps CI/CD]{NetDevOps CI/CD Pipelines, Ansible, Jinja2 \& Automated Testing}{Infrastructure as Code (IaC), Git-Driven CI/CD Stages, Agentless Ansible Playbooks for Huawei VRP (\cmd{ce\_*} / \cmd{netconf}) \& Testing}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[headerbg]{NetDevOps CI/CD Pipeline: Infrastructure as Code (IaC) Lifecycle}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNetDevOps}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Ansible Agentless Network Automation Architecture}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Ansible Element} & \hdrtext{Role in Huawei VRP Automation} \\
      \textbf{Agentless} & Runs from Linux control node over \textbf{SSH / NETCONF} (zero agent installed on switches/routers!). \\ \tabhline
      \textbf{Inventory (\cmd{hosts})} & Defines managed device groups (\cmd{[spines]}, \cmd{[leafs]}) and connection vars (\cmd{ansible\_network\_os}). \\ \tabhline
      \textbf{Playbook (YAML)} & Declarative, \textbf{idempotent} task list (running the same playbook twice produces the exact same desired state!). \\ \tabhline
      \textbf{Roles \& Jinja2} & Packages reusable YAML tasks + \cmd{.j2} templates + group vars for clean Git version control! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Automated Network Testing \& Quality Gates}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{CI/CD Gate} & \hdrtext{Tools \& Checks Before Production Push} \\
      \textbf{1. Static Lint} & \cmd{flake8}/\cmd{ruff} (Python), \cmd{yamllint} (YAML), \cmd{pyang} (YANG syntax). \\ \tabhline
      \textbf{2. Unit / Dry-Run} & \cmd{pytest} for parser logic + \textbf{AOC Dry-Run} or \cmd{ansible-playbook --check --diff}! \\ \tabhline
      \textbf{3. Post-Deploy Test} & Automated \cmd{pytest} / Telemetry checks verifying BGP Established, OSPF Full, and zero packet loss! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 20 [Exam]: Automation Protocol Matrix & Top H12-891 Exam Traps
% ==============================================================================
\pageheader[20 H12-891 Traps]{Network Automation Protocol Selection Guide \& Top H12-891 Exam Traps}{Architectural Protocol Selection Decision Flow, Complete Protocol Matrix \& Top 8 High-Frequency H12-891 Exam Traps}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Network Automation Protocol Selection Decision Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNetautoDecision}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Master Protocol Comparison Matrix (H12-891 Summary)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.4pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} M{2.00cm} M{1.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol} & \hdrtext{Transport} & \hdrtext{Format} & \hdrtext{Primary Strength} \\
      \textbf{SSH / Paramiko} & TCP 22 & Text CLI & Universal legacy CLI fallback \\ \tabhline
      \textbf{SNMPv3} & UDP 161/162 & ASN.1/BER & Basic legacy monitoring/traps \\ \tabhline
      \textbf{NETCONF} & SSH TCP 830 & \textbf{XML} & Stateful atomic config + rollback \\ \tabhline
      \textbf{RESTCONF} & HTTPS 443 & \textbf{JSON}/XML & Stateless web/cloud YANG API \\ \tabhline
      \textbf{gRPC Telemetry} & HTTP/2+TLS & \textbf{GPB} & Sub-second streaming push KPIs \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Top 8 H12-891 V1.0 Exam Traps (Rapid Review)}
  {%
    \hwTabStyle{7.2}{9.2}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Critical Exam Rule / Distinction} \\
      \textbf{1} & \textbf{Python Copy:} \cmd{d.copy()} is a \textbf{shallow copy} (nested lists stay shared!); use \cmd{copy.deepcopy(d)} for full isolation! \\ \tabhline
      \textbf{2} & \textbf{\cmd{re.match} vs \cmd{re.search}:} \cmd{match()} checks ONLY the start of the string; \cmd{search()} scans the entire string! \\ \tabhline
      \textbf{3} & \textbf{Gitflow Branches:} \cmd{hotfix} branches from \cmd{master} and merges into \textbf{BOTH \cmd{master} \& \cmd{develop}}; \cmd{feature} merges ONLY into \cmd{develop}! \\ \tabhline
      \textbf{4} & \textbf{Paramiko on VRP:} Use \cmd{invoke\_shell()} (NOT \cmd{exec\_command()}) for multi-command VRP config sessions! \\ \tabhline
      \textbf{5} & \textbf{NETCONF \cmd{<get>} vs \cmd{<get-config>}:} \cmd{<get>} returns config + operational state; \cmd{<get-config>} returns config ONLY! \\ \tabhline
      \textbf{6} & \textbf{RESTCONF Stateless:} No candidate datastore, no \cmd{<lock>}, no \cmd{<commit>}; slashes in list keys MUST be \cmd{\%2F}-encoded! \\ \tabhline
      \textbf{7} & \textbf{gRPC Telemetry:} Uses \textbf{HTTP/2 + GPB}; \textbf{Dial-Out} = device initiates to collector; \textbf{Dial-In} = collector initiates to device! \\ \tabhline
      \textbf{8} & \textbf{Huawei AOC:} \textbf{SSP} = Service model + Jinja2 mapping; \textbf{SND} = Southbound NE device driver; \textbf{Dry-Run} previews diff! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""


def patch_phase2() -> None:
    p = ROOT / "sec_http_rest.tex"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    patches = [
        (r"\sectitle[ceeGreen]{Python \cmd{requests} & \cmd{json} Production Playbook}",
         r"\sectitle[ceeGreen]{Python \cmd{requests} \& \cmd{json} Production Playbook}"),
        ("full auth token & context",
         r"full auth token \& context"),
    ]
    for old, new in patches:
        if old in txt:
            txt = txt.replace(old, new, 1)
            print(f" [OK] Patched sec_http_rest.tex: {old[:32]}...")
    p.write_text(txt, encoding="utf-8", newline="\n")


def main() -> None:
    patch_phase2()
    files = {
        "macros_nce_aoc.tex": MACROS_NCE_AOC,
        "sec_telem_ops.tex": SEC_TELEM_OPS,
        "sec_nce_aoc.tex": SEC_NCE_AOC,
        "sec_devops_exam.tex": SEC_DEVOPS_EXAM,
    }
    for name, content in files.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 3 complete (all 20 pages populated)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
