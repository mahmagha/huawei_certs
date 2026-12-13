#!/usr/bin/env python3
r"""
gen_netauto_phase1.py — Phase 1 Scaffold, Index & Production Sheets (Pages 01-06)
Huawei HCIP-Datacom-Network Automation Developer V1.0 (H12-891)
20 Pages (10 Duplex A4 Landscape Sheets) | Built on ../../common/hw_binder + hw_tikz

Usage:
    mkdir -p ~/Projects/huawei/binders/hcip-netauto
    cd ~/Projects/huawei/binders/hcip-netauto
    python3 gen_netauto_phase1.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

TRACK_CONFIG = r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-Network Automation Developer V1.0 (H12-891) Field \& Exam Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-Network Automation Developer V1.0 (H12-891)}
\newcommand{\hwBinderRev}{HCIP-Datacom-NetAuto V1.0 (H12-891) Field \& Exam Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/Py1,3/Py2,4/PyAdv,5/Git,6/Gitflow,7/SSH,8/SNMP,9/NETCNF,10/YANG,%
  11/NCCli,12/HTTP,13/REST,14/Telem,15/OPS,16/NCEAPI,17/AOC1,18/AOC2,19/DevOps,20/Exam%
}
"""

MAKEFILE = """TRACK_NAME     := Huawei HCIP-Datacom-Network Automation Developer V1.0 (H12-891)
EXPECTED_PAGES := 20
include ../../common/binder.mk
"""

MAIN_TEX = r"""% ==============================================================================
% main.tex — Huawei HCIP-Datacom-Network Automation Developer V1.0 (H12-891)
% 20 Pages (10 Duplex A4 Landscape Sheets) | Shared common/ Monorepo Engine
% ==============================================================================

\makeatletter
\@ifundefined{ifdrafttabs}{\newif\ifdrafttabs\drafttabsfalse}{}
\@ifundefined{ifextcache}{\newif\ifextcache\extcachetrue}{}
\@ifundefined{ifduplexprint}{\newif\ifduplexprint\duplexprintfalse}{}
\makeatother

\ifduplexprint
  \PassOptionsToClass{twoside}{article}
\fi

\documentclass[10pt,a4paper,landscape]{article}

\input{track_config}
\usepackage{hw_binder}
\usepackage{hw_tikz}

\input{macros_py_git}
\input{macros_proto_api}
\input{macros_nce_aoc}

\begin{document}

\input{sec_index}         % Pg 01 [Idx] Clickable 20-sheet directory, H12-891 stack & defaults
\clearpage
\input{sec_python}        % Pg 02-04 [Py1, Py2, PyAdv] Python 3 Core, OOP, Regex & Concurrency
\clearpage
\input{sec_git}           % Pg 05-06 [Git, Gitflow] Git 4-Area CLI/GUI, CodeHub & Gitflow
\clearpage
\input{sec_ssh_snmp}      % Pg 07-08 [SSH, SNMP] Paramiko/Netmiko/SFTP & SNMP/pysnmp
\clearpage
\input{sec_netconf_yang}  % Pg 09-11 [NETCNF, YANG, NCCli] NETCONF, YANG 1.1 & ncclient
\clearpage
\input{sec_http_rest}     % Pg 12-13 [HTTP, REST] HTTP/JSON/requests & RESTCONF (RFC 8040)
\clearpage
\input{sec_telem_ops}     % Pg 14-15 [Telem, OPS] gRPC/GPB Telemetry & Huawei CloudEngine OPS
\clearpage
\input{sec_nce_aoc}       % Pg 16-18 [NCEAPI, AOC1, AOC2] iMaster NCE REST APIs & Huawei AOC
\clearpage
\input{sec_devops_exam}   % Pg 19-20 [DevOps, Exam] NetDevOps CI/CD, Ansible & H12-891 Traps

\end{document}
"""

SEC_INDEX = r"""% ==============================================================================
% sec_index.tex — Page 1 [Idx]: Clickable 20-Sheet Directory & H12-891 Defaults
% ==============================================================================

\pageheader[01 Index \& Directory]{Huawei HCIP-Datacom-Network Automation Developer V1.0 (H12-891) Reference Binder}{Clickable 20-Sheet Directory, Python / Git / NETCONF / RESTCONF / gRPC / AOC Stack, Key Ports \& Make Controls}

\noindent
\begin{minipage}[t]{0.565\textwidth}
  \sectitle[ceeBlue]{Clickable 20-Sheet Directory (Tap Any Row to Jump)}
  {%
    \hwTabStyle{6.8}{8.5}{1.44}{3.0pt}
    \begin{tabularx}{\linewidth}{M{3.20cm} L K{1.34cm} M{2.42cm}}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Sheet / Jump} & \hdrtext{Core H12-891 Topics, Protocols \& Python / Git / API Code} & \hdrtext{Domain} & \hdrtext{Source File} \\
      \dirlink{1}{Master Index} & Clickable 20-sheet directory, H12-891 stack, ports \& Make & \dombadge{headerbg}{INDEX} & \cmd{sec\_index} \\ \grprule
      \dirlink{2}{Python Basics} & Mutable vs Immutable, Lists/Dicts/Sets, Shallow vs Deep Copy, Loops & \dombadge{ceeBlue}{PYTHON} & \cmd{sec\_python} \\ \dirhline
      \dirlink{3}{Func, I/O \& OOP} & \cmd{*args/**kwargs}, File \cmd{with}, \cmd{try/except}, Class/Encap/Inherit & \dombadge{ceeBlue}{PYTHON} & \cmd{sec\_python} \\ \dirhline
      \dirlink{4}{Python Advanced} & Regex (\cmd{re}), Decorators (\cmd{@}), Generators (\cmd{yield}), Threads/Proc & \dombadge{ceeBlue}{PYTHON} & \cmd{sec\_python} \\ \grprule
      \dirlink{5}{Git Core \& CLI} & 4 Git areas, \cmd{init/add/commit/log/branch/merge}, Conflict resolution & \dombadge{wireOrange}{GIT} & \cmd{sec\_git} \\ \dirhline
      \dirlink{6}{CodeHub/Gitflow} & SSH/HTTPS auth, Clone/Push/Pull, 5-branch Gitflow lifecycle & \dombadge{wireOrange}{GITFLOW} & \cmd{sec\_git} \\ \grprule
      \dirlink{7}{SSH \& Paramiko} & SSHv2, \cmd{paramiko} (\cmd{SSHClient}/\cmd{invoke\_shell}/SFTP) \& \cmd{netmiko} & \dombadge{ceeGreen}{CLI AUTO} & \cmd{sec\_ssh\_snmp} \\ \dirhline
      \dirlink{8}{SNMP Automation} & SNMPv1/v2c/v3 (USM/VACM), MIB/OID (\cmd{.2011}), Python \cmd{pysnmp} & \dombadge{ceeGreen}{SNMP} & \cmd{sec\_ssh\_snmp} \\ \grprule
      \dirlink{9}{NETCONF Core} & 4-layer stack (SSH 830), Datastores, \cmd{<get-config>/<edit-config>} & \dombadge{ceeViolet}{NETCONF} & \cmd{sec\_netconf\_yang} \\ \dirhline
      \dirlink{10}{YANG 1.1 Modeling} & \cmd{module}/\cmd{container}/\cmd{list}/\cmd{leaf}/\cmd{key}, XPath, Huawei YANG & \dombadge{ceeViolet}{YANG} & \cmd{sec\_netconf\_yang} \\ \dirhline
      \dirlink{11}{Python ncclient} & \cmd{manager.connect}, XML filters, \cmd{edit\_config}, \cmd{commit}/\cmd{lock} & \dombadge{ceeViolet}{NCCLIENT} & \cmd{sec\_netconf\_yang} \\ \grprule
      \dirlink{12}{HTTP \& requests} & HTTP methods/codes, JSON vs XML, Python \cmd{requests} \& Auth & \dombadge{fiberAqua}{HTTP} & \cmd{sec\_http\_rest} \\ \dirhline
      \dirlink{13}{RESTCONF API} & RFC 8040 URI mapping, CRUD (GET/POST/PUT/PATCH/DEL), Headers & \dombadge{fiberAqua}{RESTCNF} & \cmd{sec\_http\_rest} \\ \grprule
      \dirlink{14}{gRPC Telemetry} & HTTP/2 + TLS + Protobuf (GPB), Dial-Out vs Dial-In subscriptions & \dombadge{wireBrown}{TELEM} & \cmd{sec\_telem\_ops} \\ \dirhline
      \dirlink{15}{Huawei OPS} & CloudEngine OPS: Event/Timer/CLI triggers, Python API \& REST & \dombadge{wireBrown}{OPS} & \cmd{sec\_telem\_ops} \\ \grprule
      \dirlink{16}{iMaster NCE API} & NCE-Campus / NCE-Fabric / NCE-IP Northbound RESTful Token \& Calls & \dombadge{withdrawnred}{NCE API} & \cmd{sec\_nce\_aoc} \\ \dirhline
      \dirlink{17}{Huawei AOC I} & Agile Open Container: Architecture, SND (South) vs SSP (Service) & \dombadge{withdrawnred}{AOC} & \cmd{sec\_nce\_aoc} \\ \dirhline
      \dirlink{18}{Huawei AOC II} & Jinja2 template mapping, Dry-Run diff, Transaction commit/rollback & \dombadge{withdrawnred}{AOC} & \cmd{sec\_nce\_aoc} \\ \grprule
      \dirlink{19}{NetDevOps CI/CD} & Git $\to$ Lint/Pytest $\to$ Dry-Run $\to$ Deploy, Ansible \& Jinja2 & \dombadge{headerbg}{DEVOPS} & \cmd{sec\_devops\_exam} \\ \dirhline
      \dirlink{20}{H12-891 Traps} & Protocol selection matrix \& Top 8 High-Frequency H12-891 Exam Traps & \dombadge{headerbg}{EXAM} & \cmd{sec\_devops\_exam} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.420\textwidth}
  \sectitle[ceeGreen]{H12-891 V1.0 Core Automation Stack}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.85cm} K{1.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Technology Layer} & \hdrtext{Format} & \hdrtext{Primary Tool / Standard} \\
      \textbf{Language \& VCS} & Python 3 & Anaconda3, PyCharm, Git, CodeHub \\ \tabhline
      \textbf{CLI Automation} & Text & SSHv2 (22), \cmd{paramiko}, \cmd{netmiko} \\ \tabhline
      \textbf{Model-Driven Cfg} & XML/JSON & NETCONF (830), YANG 1.1, RESTCONF \\ \tabhline
      \textbf{Streaming O\&M} & GPB/JSON & gRPC Telemetry (HTTP/2), Huawei OPS \\ \tabhline
      \textbf{Controller / Orch} & JSON/YANG & iMaster NCE REST APIs, Huawei AOC \\ \tabbottomrule
    \end{tabularx}\par
  }
  \notebox[hybridbg]{headerbg}{Lab Environment: \normalfont \textbf{Anaconda3} (Jupyter Notebook) / \textbf{PyCharm} + \textbf{Git / TortoiseGit / CodeHub} + \textbf{CloudEngine / iMaster NCE / AOC}.}

  \vspace{6pt}
  \sectitle[wireOrange]{Automation Ports, Encodings \& Quick Defaults}
  {%
    \hwTabStyle{7.2}{9.2}{1.38}{2.8pt}
    \begin{tabularx}{\linewidth}{M{3.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Protocol / Tool} & \hdrtext{Port / Encoding / Key Rule} \\
      \textbf{SSH / SFTP} & TCP \textbf{22} (encrypted CLI/file transfer; replaces Telnet 23) \\ \tabhline
      \textbf{NETCONF} & \textbf{SSH TCP 830} (or 10020 callhome); \textbf{XML} + YANG 1.1 \\ \tabhline
      \textbf{RESTCONF / NCE} & \textbf{HTTPS TCP 443} (NCE: 18002/26335); \textbf{JSON} / XML \\ \tabhline
      \textbf{gRPC Telemetry} & \textbf{HTTP/2 + TLS} (e.g., 57400); \textbf{GPB} (binary Protobuf) \\ \tabhline
      \textbf{SNMPv3} & UDP \textbf{161} (Query) / \textbf{162} (Trap); Huawei OID \cmd{1.3.6.1.4.1.2011} \\ \tabhline
      \textbf{Python Mutability} & \textbf{Immutable}: int, float, str, tuple $\vert$ \textbf{Mutable}: list, dict, set \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{6pt}
  \sectitle[headerbg]{Shared Monorepo Build Controls (\cmd{common/binder.mk})}
  {%
    \hwTabStyle{7.1}{9.0}{1.35}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Command} & \hdrtext{Action} \\
      \cmd{make verify} & Lint (\cmd{validate\_tex.py}) + build duplex \& simplex + audit log/pages \\ \tabhline
      \cmd{make} / \cmd{make duplex} & Fast cached simplex (\cmd{main.pdf}) or mirrored duplex (\cmd{main\_duplex.pdf}) \\ \tabhline
      \cmd{make png-audit} & Render 150\,DPI PNGs into \cmd{audit\_png/} for visual inspection \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

MACROS_PY_GIT = r"""% ==============================================================================
% macros_py_git.tex — Shared hw_tikz Diagrams for Pages 02-06 (Python & Git)
% ==============================================================================

% ---- P02: Python Data Type Mutability & Shallow vs Deep Copy Memory Model ----
\newcommand{\tikzPyCopyTypes}{%
  \cachetikz{netauto-py-copy}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Mutable vs Immutable Types
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeBlue}{Python 3 Core Data Types: Immutable vs Mutable}

      \node[hw box, hw blue, minimum width=2.85cm, minimum height=1.50cm] (im) at (1.68, 1.66)
        {\textbf{Immutable Types}\hwSub{\cmd{int}, \cmd{float}, \cmd{bool}}\hwSub{\cmd{str} (\cmd{'python'})}\hwSub{\cmd{tuple} (\cmd{(1,2,)})}\hwSub{\cmd{frozenset}}\hwSub{Edit $\to$ New Object!}};
      \node[hw box, hw green, minimum width=2.85cm, minimum height=1.50cm] (mu) at (4.98, 1.66)
        {\textbf{Mutable Types}\hwSub{\cmd{list} (\cmd{[1, 2, 3]})}\hwSub{\cmd{dict} (\cmd{\{'k': 'v'\}})}\hwSub{\cmd{set} (\cmd{\{1, 2, 3\}})}\hwSub{Edit In-Place!}\hwSub{(Same Memory ID)}};

      \hwNoteStrip[hw blue]{3.32, 0.34}{6.15cm}{\textbf{Tuple Trap:} \cmd{t=(42,)} needs trailing comma; mutable list inside tuple CAN change!}

      % Right Pane: Shallow Copy vs Deep Copy
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeViolet}{Reference Assignment vs Shallow Copy vs Deep Copy}

      \node[hw box, hw orange, minimum width=1.95cm, minimum height=0.56cm] (d1) at (8.18, 2.15) {\textbf{Dict1}\hwSub{\cmd{'num': [1,2,8]}}};
      \node[hw box, hw aqua, minimum width=1.95cm, minimum height=0.56cm] (dc) at (8.18, 1.15) {\textbf{Dict\_copy}\hwSub{\cmd{Dict1.copy()}}};
      \node[hw box, hw red, minimum width=2.05cm, minimum height=0.62cm] (sh) at (10.75, 1.65) {\textbf{Shared List}\hwSub{\cmd{[1, 6, 8]}}\hwSub{(Both Change!)}};
      \node[hw box, hw green, minimum width=1.95cm, minimum height=1.18cm] (dd) at (12.75, 1.65) {\textbf{Dict\_dcopy}\hwSub{\cmd{deepcopy()}}\hwSub{Own List:}\hwSub{\cmd{[1, 2, 8]}}\hwSub{(Isolated!)}};

      \draw[hw arr, wireOrange] (d1.east) -- (sh.north west);
      \draw[hw arr, fiberAqua!85!black] (dc.east) -- (sh.south west);

      \hwNoteStrip[hw violet]{10.38, 0.34}{6.35cm}{\textbf{Rule:} \cmd{Dict2=Dict1} copies reference; \cmd{.copy()} shares nested objects; \cmd{copy.deepcopy()} clones all!}
    \end{tikzpicture}%
  }%
}

% ---- P03: Python Exception Flow & OOP (Encapsulation / Inheritance / Poly) ---
\newcommand{\tikzPyOopExcept}{%
  \cachetikz{netauto-py-oop}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Exception Handling Execution Flow
      \hwPane{0.00, 0.00}{6.65, 3.05}{withdrawnred}{Python Exception Handling Flow (\cmd{try / except / else / finally})}

      \node[hw box, hw blue, minimum width=1.45cm, minimum height=0.56cm] (tr) at (1.05, 1.85) {\textbf{\cmd{try:}}\hwSub{Run Code}};
      \node[hw dec, minimum width=1.45cm, minimum height=0.56cm] (er) at (2.88, 1.85) {Error?};
      \node[hw box, hw red, minimum width=1.75cm, minimum height=0.50cm] (ex) at (5.15, 2.26) {\textbf{\cmd{except E:}}\hwSub{Handle Error}};
      \node[hw box, hw green, minimum width=1.75cm, minimum height=0.50cm] (el) at (5.15, 1.44) {\textbf{\cmd{else:}}\hwSub{If No Error}};
      \node[hw box, hw dark, minimum width=5.65cm, minimum height=0.44cm] (fn) at (3.32, 0.72) {\textbf{\cmd{finally:}} ALWAYS Executes (Close SSH / File Handles!)};

      \draw[hw arr] (tr.east) -- (er.west);
      \draw[hw arr, withdrawnred] (er.east) -- node[hw lbl, above=1pt, text=withdrawnred] {Yes} (ex.west);
      \draw[hw arr, ceeGreen!80!black] (er.east) -- node[hw lbl, below=1pt, text=ceeGreen!80!black] {No} (el.west);
      \draw[hw arr, headerbg] (ex.south) -- ++(0,-0.15) -| ([xshift=1.8cm]fn.north);
      \draw[hw arr, headerbg] (el.south) -- ([xshift=1.8cm]fn.north);

      \hwNoteStrip[hw red]{3.32, 0.24}{6.15cm}{Use \cmd{with open(...) as f:} context manager to guarantee file close!}

      % Right Pane: OOP Encapsulation, Inheritance & Polymorphism
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Python OOP: Encapsulation, Inheritance \& Polymorphism}

      \node[hw box, hw blue, minimum width=2.75cm, minimum height=0.66cm] (par) at (10.38, 2.22)
        {\textbf{Parent: \cmd{class Dog}}\hwSub{\cmd{\_\_init\_\_(self, name, age)}}\hwSub{Private: \cmd{self.\_\_age} $\vert$ \cmd{shout()}}};
      \node[hw box, hw green, minimum width=2.45cm, minimum height=0.58cm] (c1) at (8.65, 1.12)
        {\textbf{\cmd{Husky(Dog)}}\hwSub{Inherits \cmd{name}/\cmd{get\_age}}\hwSub{Overrides \cmd{shout()}: 'woo'}};
      \node[hw box, hw orange, minimum width=2.55cm, minimum height=0.58cm] (c2) at (12.10, 1.12)
        {\textbf{\cmd{Tibetan\_Mastiff(Dog)}}\hwSub{Inherits parent attrs}\hwSub{Overrides \cmd{shout()}: 'bark'}};

      \draw[hw arr, ceeGreen!80!black] (c1.north) -- (par.south west);
      \draw[hw arr, wireOrange] (c2.north) -- (par.south east);

      \hwNoteStrip[hw green]{10.38, 0.34}{6.35cm}{\textbf{Polymorphism:} \cmd{sound(dog)} calls \cmd{dog.shout()} regardless of subclass!}
    \end{tikzpicture}%
  }%
}

% ---- P04: Python Decorators, Generators & Multithreading vs Multiprocessing --
\newcommand{\tikzPyAdvConc}{%
  \cachetikz{netauto-py-adv}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: Decorator & Generator Flow
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeViolet}{Decorators (\cmd{@wrapper}) \& Lazy Generators (\cmd{yield})}

      \node[hw box, hw violet, minimum width=2.80cm, minimum height=1.35cm] (dec) at (1.68, 1.72)
        {\textbf{Decorator (\cmd{@dec})}\hwSub{Wraps \cmd{func()} inside}\hwSub{\cmd{wrapper()} without}\hwSub{modifying original}\hwSub{function source!}};
      \node[hw box, hw aqua, minimum width=2.85cm, minimum height=1.35cm] (gen) at (4.98, 1.72)
        {\textbf{Generator (\cmd{yield})}\hwSub{Lazy on-demand eval}\hwSub{Woken via \cmd{next()}}\hwSub{or \cmd{send(val)}}\hwSub{Saves huge RAM!}};

      \hwNoteStrip[hw violet]{3.32, 0.36}{6.15cm}{\textbf{Iterator Protocol:} Implements \cmd{\_\_iter\_\_()} + \cmd{\_\_next\_\_()} (raises \cmd{StopIteration}).}

      % Right Pane: Multithreading (I/O-Bound) vs Multiprocessing (CPU-Bound)
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeBlue}{Concurrency: \cmd{threading} (I/O) vs \cmd{multiprocessing} (CPU)}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.35cm] (th) at (8.62, 1.72)
        {\textbf{Multithreading}\hwSub{Shared Process Memory}\hwSub{Needs \cmd{threading.Lock()}}\hwSub{Best for \textbf{I/O-Bound}}\hwSub{(SSH / NETCONF / REST)}};
      \node[hw box, hw green, minimum width=2.95cm, minimum height=1.35cm] (mp) at (12.12, 1.72)
        {\textbf{Multiprocessing}\hwSub{Isolated Memory / PID}\hwSub{Bypasses Python GIL}\hwSub{Best for \textbf{CPU-Bound}}\hwSub{(Heavy Parsing / Math)}};

      \draw[hw biarr, headerbg] (th.east) -- node[hw lbl, above=1pt, text=headerbg] {vs} (mp.west);

      \hwNoteStrip[hw blue]{10.38, 0.36}{6.35cm}{\textbf{NetAuto Rule:} Use \cmd{threading} / \cmd{ThreadPoolExecutor} to poll 100+ routers concurrently!}
    \end{tikzpicture}%
  }%
}

% ---- P05: Git 4-Area Architecture (Workspace -> Stage -> Local -> Remote) ----
\newcommand{\tikzGitFourAreas}{%
  \cachetikz{netauto-git-areas}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{wireOrange}{Git 4-Area Version Control Architecture (Workspace $\leftrightarrow$ Staging $\leftrightarrow$ Local Repo $\leftrightarrow$ Remote CodeHub)}

      \node[hw box, hw orange, minimum width=2.55cm, minimum height=1.18cm] (w) at (1.58, 1.74)
        {\textbf{1. Workspace}\hwSub{Working Directory}\hwSub{Untracked / Modified}\hwSub{Local Files}};
      \node[hw box, hw aqua, minimum width=2.55cm, minimum height=1.18cm] (s) at (5.12, 1.74)
        {\textbf{2. Staging Area}\hwSub{Index (\cmd{.git/index})}\hwSub{Ready to Commit}\hwSub{\cmd{git status} Green}};
      \node[hw box, hw blue, minimum width=2.65cm, minimum height=1.18cm] (l) at (8.68, 1.74)
        {\textbf{3. Local Repo}\hwSub{\cmd{.git/} Object DB}\hwSub{Branches \& \cmd{HEAD}}\hwSub{Commit History}};
      \node[hw box, hw green, minimum width=2.55cm, minimum height=1.18cm] (r) at (12.22, 1.74)
        {\textbf{4. Remote Repo}\hwSub{CodeHub / GitHub}\hwSub{SSH / HTTPS}\hwSub{Team Collaboration}};

      % Forward commands (top)
      \draw[hw arr, wireOrange, line width=0.85pt] ([yshift=0.22cm]w.east) -- node[hw lbl, above=1pt, text=wireOrange] {\cmd{git add}} ([yshift=0.22cm]s.west);
      \draw[hw arr, ceeBlue, line width=0.85pt] ([yshift=0.22cm]s.east) -- node[hw lbl, above=1pt, text=ceeBlue] {\cmd{git commit}} ([yshift=0.22cm]l.west);
      \draw[hw arr, ceeGreen!80!black, line width=0.85pt] ([yshift=0.22cm]l.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {\cmd{git push}} ([yshift=0.22cm]r.west);

      % Reverse commands (bottom)
      \draw[hw dasharr, ceeViolet, line width=0.80pt] ([yshift=-0.22cm]r.west) -- node[hw lbl, below=1pt, text=ceeViolet] {\cmd{fetch / pull}} ([yshift=-0.22cm]l.east);
      \draw[hw dasharr, withdrawnred, line width=0.80pt] ([yshift=-0.22cm]l.west) -- node[hw lbl, below=1pt, text=withdrawnred] {\cmd{switch / reset}} ([yshift=-0.22cm]s.east);
      \draw[hw dasharr, shellline, line width=0.80pt] ([yshift=-0.22cm]s.west) -- node[hw lbl, below=1pt, text=headerbg] {\cmd{restore / rm}} ([yshift=-0.22cm]w.east);

      \hwNoteStrip[hw orange]{6.90, 0.36}{13.20cm}{\textbf{Key Distinction:} \cmd{git fetch} updates remote tracking refs only; \cmd{git pull} = \cmd{git fetch} + \cmd{git merge} into current branch!}
    \end{tikzpicture}%
  }%
}

% ---- P06: Gitflow 5-Branch Collaborative Workflow ----------------------------
\newcommand{\tikzGitflowBranch}{%
  \cachetikz{netauto-gitflow}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Gitflow 5-Branch Collaborative Workflow (Permanent: \cmd{master}/\cmd{develop} + Temporary: \cmd{feature}/\cmd{release}/\cmd{hotfix})}

      % Horizontal lane lines
      \draw[ceeBlue, line width=1.2pt] (1.65, 2.34) -- (13.35, 2.34);
      \node[hw lbl, text=ceeBlue, anchor=west] at (0.15, 2.34) {\cmd{master}};

      \draw[withdrawnred, dashed, line width=0.85pt] (3.40, 1.92) -- (6.20, 1.92);
      \node[hw lbl, text=withdrawnred, anchor=west] at (0.15, 1.92) {\cmd{hotfix/*}};

      \draw[wireOrange, dashed, line width=0.85pt] (8.50, 1.52) -- (11.50, 1.52);
      \node[hw lbl, text=wireOrange, anchor=west] at (0.15, 1.52) {\cmd{release/*}};

      \draw[ceeGreen!80!black, line width=1.2pt] (1.65, 1.12) -- (13.35, 1.12);
      \node[hw lbl, text=ceeGreen!80!black, anchor=west] at (0.15, 1.12) {\cmd{develop}};

      \draw[ceeViolet, dashed, line width=0.85pt] (3.00, 0.72) -- (7.60, 0.72);
      \node[hw lbl, text=ceeViolet, anchor=west] at (0.15, 0.72) {\cmd{feature/*}};

      % Branch / Merge arrows
      \draw[hw arr, withdrawnred] (3.40, 2.34) -- (3.40, 1.92);
      \draw[hw arr, withdrawnred] (6.20, 1.92) -- (6.20, 2.34);
      \draw[hw arr, withdrawnred] (6.20, 1.92) -- (6.20, 1.12);

      \draw[hw arr, ceeViolet] (3.00, 1.12) -- (3.00, 0.72);
      \draw[hw arr, ceeViolet] (7.60, 0.72) -- (7.60, 1.12);

      \draw[hw arr, wireOrange] (8.50, 1.12) -- (8.50, 1.52);
      \draw[hw arr, wireOrange] (11.50, 1.52) -- (11.50, 2.34);
      \draw[hw arr, wireOrange] (11.50, 1.52) -- (11.50, 1.12);

      % Labels
      \node[hw pill, draw=ceeBlue, text=ceeBlue] at (2.35, 2.34) {v1.0};
      \node[hw pill, draw=withdrawnred, text=withdrawnred] at (4.80, 1.92) {Urgent Fix};
      \node[hw pill, draw=ceeBlue, text=ceeBlue] at (6.95, 2.34) {v1.0.1};
      \node[hw pill, draw=ceeViolet, text=ceeViolet] at (5.30, 0.72) {New Feature};
      \node[hw pill, draw=wireOrange, text=wireOrange] at (10.00, 1.52) {QA / Staging};
      \node[hw pill, draw=ceeBlue, text=ceeBlue] at (12.40, 2.34) {v1.1};

      \hwNoteStrip[hw blue]{6.90, 0.26}{13.20cm}{\textbf{Merge Rule:} \cmd{hotfix} branches from \cmd{master} and merges back into \textbf{BOTH \cmd{master} \& \cmd{develop}}; \cmd{feature} merges ONLY into \cmd{develop}!}
    \end{tikzpicture}%
  }%
}
"""

SEC_PYTHON = r"""% ==============================================================================
% sec_python.tex — Pages 2-4 [Py1, Py2, PyAdv]: Python 3 Core, OOP & Advanced
% ==============================================================================

% ==============================================================================
% PAGE 2 [Py1]: Python 3 Data Types, Copy Semantics & Control Flow
% ==============================================================================
\pageheader[02 Python Basics]{Python 3 Programming I: Data Types, Copy Semantics \& Control Flow}{Mutable vs Immutable Types, String/List/Dict/Set Operations, Shallow vs Deep Copy, \cmd{if/elif/else} \& \cmd{for/while} Loops}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Python 3 Mutability \& Shallow vs Deep Copy Memory Model}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzPyCopyTypes}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Built-In Data Types \& High-Frequency Methods (Lab 2.2.1)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Data Type} & \hdrtext{Key Operators, Methods \& Exam Traps} \\
      \textbf{Numerics \& Bool} & \cmd{True==1}, \cmd{False==0} (\cmd{True+False == 1}); \cmd{//} floor div (\cmd{5//2==2}), \cmd{\%} modulo, \cmd{**} power; logic keywords: \cmd{and}, \cmd{or}, \cmd{not}. \\ \tabhline
      \textbf{Strings (\cmd{str})} & Immutable! Slicing \cmd{S[1:]}, negative index \cmd{S[-1]}; \cmd{.split()}, \cmd{.replace()}, \cmd{.upper()}/\cmd{.lower()}, \cmd{''.join(list)}, \cmd{'\%s \%d' \% (...)}. \\ \tabhline
      \textbf{Lists (\cmd{[]})} & Mutable ordered sequence: \cmd{.append(x)}, \cmd{.insert(i,x)}, \cmd{.remove(x)}, \cmd{.pop(i)}, \cmd{.sort()}, \cmd{.reverse()}, \cmd{enumerate(L)}, comprehension \cmd{[x*2 for x in L]}. \\ \tabhline
      \textbf{Dicts (\cmd{\{k:v\}})} & Fast key-value map: \cmd{d.get('k', default)} (avoids \cmd{KeyError}!), \cmd{d.keys()}, \cmd{d.values()}, \cmd{d.items()}, \cmd{d.clear()}. \\ \tabhline
      \textbf{Sets (\cmd{\{a,b\}})} & Unordered unique elements: \cmd{list(set(L))} deduplicates a list! \cmd{.add()}, \cmd{.remove()}, \cmd{frozenset()} (immutable). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Control Flow: Conditionals \& Loops (Lab 2.2.3--2.2.4)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Construct} & \hdrtext{Syntax \& Execution Behavior} \\
      \textbf{Chained \cmd{if}} & Python allows chained comparisons: \cmd{if 100 >= score >= 90:} $\to$ \cmd{elif} $\to$ \cmd{else:}. Indentation (4 spaces) defines blocks! \\ \tabhline
      \textbf{\cmd{for} Loop} & Traverses any iterable (\cmd{range(1, 10)}, lists, dicts, files): \cmd{for i, val in enumerate(items):}. \\ \tabhline
      \textbf{\cmd{break} vs \cmd{continue}} & \cmd{continue} skips the rest of the \textbf{current iteration} and jumps to the next; \cmd{break} exits the \textbf{entire innermost loop} immediately! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Shallow vs Deep Copy Trap (Lab 2.2.2 Exam Favorite!)}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Assignment} & \hdrtext{Effect When Nested \cmd{Dict1['num'][1] = 6} Runs} \\
      \cmd{Dict2 = Dict1} & Copies object reference only $\to$ \textbf{Dict2 changes!} \\ \tabhline
      \cmd{Dict1.copy()} & Shallow copy (new outer dict, \textbf{shared inner list}) $\to$ \textbf{changes!} \\ \tabhline
      \cmd{copy.deepcopy(D)} & Recursive full clone $\to$ \textbf{completely isolated (unchanged)!} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 3 [Py2]: Functions, File I/O, Exceptions & Object-Oriented Programming
% ==============================================================================
\pageheader[03 Func, I/O \& OOP]{Python 3 Programming II: Functions, File I/O, Exceptions \& OOP}{Positional/Keyword/\cmd{*args}/\cmd{**kwargs}, File Modes \& \cmd{with} Context Manager, \cmd{try/except/else/finally} \& Python Classes}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[withdrawnred]{Exception Handling Pipeline \& Python OOP Hierarchy}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzPyOopExcept}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Functions (\cmd{def}) \& File I/O Modes (Lab 2.2.5--2.2.6)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Feature} & \hdrtext{Exact Python 3 Syntax \& Rules} \\
      \textbf{Function Params} & \cmd{def f(a, b=1, *args, **kwargs):} — default args, \cmd{*args} packs extra positional args into a \textbf{tuple}, \cmd{**kwargs} packs keyword args into a \textbf{dict}! \\ \tabhline
      \textbf{File Open Modes} & \cmd{'r'} read (def) $\vert$ \cmd{'w'} write (overwrites/creates) $\vert$ \cmd{'a'} append $\vert$ \cmd{'rb'/'wb'} binary $\vert$ \cmd{'r+'/'w+'/'a+'} read+write! \\ \tabhline
      \textbf{Context Manager} & \cmd{with open('cfg.txt', 'r') as f: data = f.read()} — automatically closes file handle even if an exception occurs! \\ \tabhline
      \textbf{Common Errors} & \cmd{ZeroDivisionError}, \cmd{SyntaxError}, \cmd{NameError}, \cmd{AttributeError}, \cmd{KeyError}; catch all via \cmd{except Exception as e:}. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Object-Oriented Programming (OOP) Pillars (Lab 2.2.8)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{OOP Concept} & \hdrtext{Python 3 Implementation \& Rules} \\
      \textbf{Class \& \cmd{\_\_init\_\_}} & Constructor \cmd{def \_\_init\_\_(self, name, age):} initializes instance attributes; \cmd{self} is always the 1st parameter of instance methods! \\ \tabhline
      \textbf{Encapsulation} & Prefix with \textbf{double underscore} (\cmd{self.\_\_age}) to make an attribute private (direct external access raises \cmd{AttributeError}; expose via getter method!). \\ \tabhline
      \textbf{Inheritance} & \cmd{class Husky(Dog):} inherits parent attributes \& methods (supports multiple inheritance \cmd{class C(A, B):}); private \cmd{\_\_attrs} are NOT directly inherited! \\ \tabhline
      \textbf{Polymorphism} & Duck typing: functions call \cmd{obj.shout()} without checking class type—each subclass overrides \cmd{shout()} with its own behavior! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 4 [PyAdv]: Python Advanced — Regex, Decorators, Generators & Concurrency
% ==============================================================================
\pageheader[04 Python Advanced]{Python 3 Programming III: Regex (\cmd{re}), Decorators, Generators \& Concurrency}{\cmd{re} Module Functions \& Flags, \cmd{@decorator} Closures, \cmd{yield} Generators, Iterators \& \cmd{threading} vs \cmd{multiprocessing}}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{Decorators, Lazy Generators \& Multithreading vs Multiprocessing}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzPyAdvConc}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Python \cmd{re} Module Reference for CLI Parsing (Lab 3.2.1)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\cmd{re} Function / Flag} & \hdrtext{Exact Behavior \& Network Automation Use} \\
      \textbf{\cmd{re.match(p, s)}} & Matches ONLY at the \textbf{start} of string \cmd{s} (returns \cmd{None} if mismatch at pos 0!). \\ \tabhline
      \textbf{\cmd{re.search(p, s)}} & Scans the \textbf{entire string} and returns the 1st match object anywhere! \\ \tabhline
      \textbf{\cmd{re.findall(p, s)}} & Returns a \textbf{list of ALL} non-overlapping matches (e.g., all IPs in \cmd{display ip int brief})! \\ \tabhline
      \textbf{\cmd{re.sub} / \cmd{re.split}} & \cmd{re.sub(p, repl, s)} replaces matches; \cmd{re.split(p, s)} splits string into list; \cmd{re.compile(p)} pre-compiles pattern for loops! \\ \tabhline
      \textbf{Key Tokens \& Flags} & \cmd{\textbackslash d} digit, \cmd{\textbackslash w} alnum, \cmd{.} any char, \cmd{*} 0+, \cmd{+} 1+, \cmd{?} 0/1, \cmd{\{n,m\}} range. Flags: \cmd{re.I} (ignore case), \cmd{re.M} (multiline), \cmd{re.S} (dot matches \cmd{\textbackslash n}). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Multithreading (\cmd{threading}) vs Multiprocessing (Lab 3.2.5)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{\cmd{threading}} & \hdrtext{\cmd{multiprocessing}} \\
      \textbf{Memory} & Shared global vars (needs \cmd{Lock()}) & \textbf{Isolated} per process (own PID) \\ \tabhline
      \textbf{Python GIL} & Limited to 1 CPU core at a time & \textbf{True multi-core} parallelism! \\ \tabhline
      \textbf{Best NetAuto Use} & \textbf{I/O-bound}: 100+ SSH/API calls & \textbf{CPU-bound}: giant log/XML parse \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Thread Synchronization \& Generator Snippet}
  {%
    \hwTabStyle{7.0}{8.9}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.90cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Pattern} & \hdrtext{Minimal Reference Code (Lab 3.2)} \\
      \textbf{Mutex Lock} & \cmd{mutex = threading.Lock()} $\to$ \cmd{mutex.acquire()} $\to$ modify shared var $\to$ \cmd{mutex.release()} (or \cmd{with mutex:})! \\ \tabhline
      \textbf{Generator} & \cmd{G = (x*2 for x in range(5))} or \cmd{def fib(): yield num1} — call \cmd{next(f)} or \cmd{f.send(val)}! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_GIT = r"""% ==============================================================================
% sec_git.tex — Pages 5-6 [Git, Gitflow]: Git Core, CodeHub & Gitflow
% ==============================================================================

% ==============================================================================
% PAGE 5 [Git]: Git 4-Area Architecture, CLI Operations & Conflict Resolution
% ==============================================================================
\pageheader[05 Git Core \& CLI]{Version Control I: Git 4-Area Architecture, CLI Commands \& Conflicts}{Distributed VCS Advantages, 4 Git Areas, Init/Add/Commit/Log/Branch/Merge CLI, Merge Conflict Resolution \& TortoiseGit}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[wireOrange]{Git 4-Area Version Control Architecture (Local \& Remote)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzGitFourAreas}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Essential Git CLI Command Cheat-Sheet (Git Lab 1.3)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{4.10cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Git CLI Command} & \hdrtext{Exact Function} \\
      \cmd{git config --global user.name / user.email} & Set author identity (\cmd{git config -l} lists all) \\ \tabhline
      \cmd{ssh-keygen -t rsa -C "email"} & Generate \cmd{\~/.ssh/id\_rsa} \& \cmd{id\_rsa.pub} for CodeHub \\ \tabhline
      \cmd{git init} / \cmd{git status} & Initialize \cmd{.git/} repo / inspect untracked \& staged files \\ \tabhline
      \cmd{git add <file>} $\to$ \cmd{git commit -m "msg"} & Stage file to index $\to$ record snapshot in local repo \\ \tabhline
      \cmd{git log --pretty=oneline --graph} & Compact ASCII commit \& branch merge history \\ \tabhline
      \cmd{git branch <br>} $\to$ \cmd{git switch <br>} & Create branch $\to$ switch workspace \cmd{HEAD} to branch \\ \tabhline
      \cmd{git merge <br>} & Merge target branch into current branch (Fast-Forward or 3-way) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[withdrawnred]{Resolving Git Merge Conflicts (4-Step Procedure — Lab 1.3.6)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{K{0.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\#} & \hdrtext{Exact Conflict Resolution Sequence} \\
      \textbf{1} & \cmd{git merge feature} stops with \cmd{CONFLICT (content)} when both branches edited the same lines. \\ \tabhline
      \textbf{2} & Run \cmd{git status} to list unmerged files; open file to inspect conflict markers: \cmd{<<<<<<< HEAD} (current) \cmd{=======} (divider) \cmd{>>>>>>> feature} (incoming). \\ \tabhline
      \textbf{3} & Manually edit to keep desired content and \textbf{remove all marker lines}! \\ \tabhline
      \textbf{4} & Run \cmd{git add <file>} (marks resolved) $\to$ \cmd{git commit} (completes merge commit; or \cmd{git merge --abort} to cancel!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeGreen]{Distributed VCS (Git) vs Centralized VCS (SVN) \& TortoiseGit}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Concept} & \hdrtext{Key Advantage} \\
      \textbf{Distributed (Git)} & Every developer holds a full local repository (offline commits, fast branching, zero SPOF vs SVN!). \\ \tabhline
      \textbf{TortoiseGit (GUI)} & Windows shell icons show status live; Commit combines \cmd{add+commit}; uses Git's \cmd{ssh.exe} for key auth! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 6 [Gitflow]: CodeHub Remote Hosting & Gitflow 5-Branch Workflow
% ==============================================================================
\pageheader[06 CodeHub/Gitflow]{Version Control II: Huawei Cloud CodeHub \& Gitflow Workflow}{Remote Repository Auth (SSH vs HTTPS), Clone/Push/Pull Collaboration, CodeHub Scrum Projects \& 5-Branch Gitflow Lifecycle}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Gitflow 5-Branch Collaborative Development Workflow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzGitflowBranch}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Gitflow Five Branch Roles (Exam Classification Table!)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{1.90cm} M{2.05cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Branch} & \hdrtext{Lifespan} & \hdrtext{Branched From} & \hdrtext{Merged Back Into \& Purpose} \\
      \textbf{\cmd{master}} & \textbf{Permanent} & Initial repo & Production-ready tagged releases ONLY (\cmd{v1.0}, \cmd{v1.1})! \\ \tabhline
      \textbf{\cmd{develop}} & \textbf{Permanent} & \cmd{master} & Main integration branch holding latest completed features. \\ \tabhline
      \textbf{\cmd{feature/*}} & Temporary & \cmd{develop} & \textbf{\cmd{develop} ONLY}: new feature development (deleted after merge). \\ \tabhline
      \textbf{\cmd{release/*}} & Temporary & \cmd{develop} & \textbf{\cmd{master} \& \cmd{develop}}: QA testing, bugfixes, version bump before launch. \\ \tabhline
      \textbf{\cmd{hotfix/*}} & Temporary & \textbf{\cmd{master}} & \textbf{\cmd{master} \& \cmd{develop}}: urgent production bugfixes! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{Huawei Cloud CodeHub Remote Workflow (Git Lab 2)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Stage} & \hdrtext{Exact CodeHub \& Git CLI Steps} \\
      \textbf{1. Auth Setup} & Upload \cmd{\~/.ssh/id\_rsa.pub} to CodeHub (\textbf{SSH Key}) OR set dedicated \textbf{HTTPS Password} (requires bound email!). \\ \tabhline
      \textbf{2. Project \& Repo} & Create \textbf{Scrum Project} on DevCloud $\to$ Code $\to$ Create Repository (starts with \cmd{README.md}). \\ \tabhline
      \textbf{3. Clone} & \cmd{git clone git@codehub...:<proj>/<repo>.git [MyDir]} \\ \tabhline
      \textbf{4. Push \& Pull} & \cmd{git add .} $\to$ \cmd{git commit -m "..."} $\to$ \cmd{git push} (upload local commits); \cmd{git pull} (sync remote team changes!). \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Collaborative Team Best Practices}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Practice} & \hdrtext{Why It Prevents Production Breakage} \\
      \textbf{Branch Protection} & Lock \cmd{master} against direct pushes; require Merge Requests (MRs) + peer code review! \\ \tabhline
      \textbf{Pull Before Push} & Always \cmd{git pull} latest remote changes before pushing to catch conflicts locally! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

# ---- Placeholders for Phases 2 & 3 (Pages 07-20) so 20-page build passes -----
MACROS_PROTO_API = "% macros_proto_api.tex — Populated in Phase 2 (Pages 07-13)\n"
MACROS_NCE_AOC = "% macros_nce_aoc.tex — Populated in Phase 3 (Pages 14-20)\n"


def make_stub_page(num: int, bm: str, title: str, subtitle: str) -> str:
    return (
        f"\\pageheader[{num:02d} {bm}]{{{title}}}{{{subtitle}}}\n"
        f"\\notebox[hybridbg]{{ceeBlue}}{{Phase 2/3 Placeholder — Page {num:02d}: \\normalfont "
        f"Content and \\cmd{{hw\\_tikz}} vector diagrams will be populated in the next build phase.}}\n"
    )


SEC_SSH_SNMP = "\n\\clearpage\n\n".join([
    make_stub_page(7, "SSH \\& Paramiko", "CLI Automation: SSHv2, Python paramiko, SFTP \\& netmiko", "Phase 2 Pending"),
    make_stub_page(8, "SNMP Automation", "SNMP Automation: SNMPv1/v2c/v3, MIB/OID \\& Python pysnmp", "Phase 2 Pending"),
])

SEC_NETCONF_YANG = "\n\\clearpage\n\n".join([
    make_stub_page(9, "NETCONF Core", "Model-Driven Automation I: NETCONF 4-Layer Architecture \\& RPCs", "Phase 2 Pending"),
    make_stub_page(10, "YANG 1.1 Modeling", "Model-Driven Automation II: YANG 1.1 Data Modeling \\& XPath", "Phase 2 Pending"),
    make_stub_page(11, "Python ncclient", "Model-Driven Automation III: Python ncclient Huawei VRP Playbook", "Phase 2 Pending"),
])

SEC_HTTP_REST = "\n\\clearpage\n\n".join([
    make_stub_page(12, "HTTP \\& requests", "Web APIs I: HTTP Methods/Codes, JSON vs XML \\& Python requests", "Phase 2 Pending"),
    make_stub_page(13, "RESTCONF API", "Web APIs II: RESTCONF (RFC 8040) URI Mapping \\& CRUD Operations", "Phase 2 Pending"),
])

SEC_TELEM_OPS = "\n\\clearpage\n\n".join([
    make_stub_page(14, "gRPC Telemetry", "Streaming O\\&M: gRPC Telemetry, HTTP/2, Protobuf (GPB) \\& Dial-Out", "Phase 3 Pending"),
    make_stub_page(15, "Huawei OPS", "Device Open Programmability: Huawei CloudEngine OPS Architecture", "Phase 3 Pending"),
])

SEC_NCE_AOC = "\n\\clearpage\n\n".join([
    make_stub_page(16, "iMaster NCE API", "Controller Openness: iMaster NCE-Campus / Fabric / IP RESTful APIs", "Phase 3 Pending"),
    make_stub_page(17, "Huawei AOC I", "Huawei AOC (Agile Open Container) I: Architecture, SND \\& SSP", "Phase 3 Pending"),
    make_stub_page(18, "Huawei AOC II", "Huawei AOC II: Jinja2 Mapping, Dry-Run Diff \\& Atomic Rollback", "Phase 3 Pending"),
])

SEC_DEVOPS_EXAM = "\n\\clearpage\n\n".join([
    make_stub_page(19, "NetDevOps CI/CD", "NetDevOps CI/CD Pipelines, Ansible, Jinja2 \\& Automated Testing", "Phase 3 Pending"),
    make_stub_page(20, "H12-891 Traps", "Network Automation Protocol Matrix \\& Top H12-891 Exam Traps", "Phase 3 Pending"),
])

FILES = {
    "track_config.tex": TRACK_CONFIG,
    "Makefile": MAKEFILE,
    "main.tex": MAIN_TEX,
    "sec_index.tex": SEC_INDEX,
    "macros_py_git.tex": MACROS_PY_GIT,
    "macros_proto_api.tex": MACROS_PROTO_API,
    "macros_nce_aoc.tex": MACROS_NCE_AOC,
    "sec_python.tex": SEC_PYTHON,
    "sec_git.tex": SEC_GIT,
    "sec_ssh_snmp.tex": SEC_SSH_SNMP,
    "sec_netconf_yang.tex": SEC_NETCONF_YANG,
    "sec_http_rest.tex": SEC_HTTP_REST,
    "sec_telem_ops.tex": SEC_TELEM_OPS,
    "sec_nce_aoc.tex": SEC_NCE_AOC,
    "sec_devops_exam.tex": SEC_DEVOPS_EXAM,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 1 generated (Pages 01-06)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
