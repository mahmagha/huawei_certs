#!/usr/bin/env python3
r"""
gen_netauto_phase2.py — Phase 2 Production Sheets (Pages 07-13)
Populates:
  - macros_proto_api.tex : 7 cached hw_tikz diagrams (SSH/Paramiko, SNMP, NETCONF, YANG, ncclient, HTTP, RESTCONF)
  - sec_ssh_snmp.tex     : P07 [SSH], P08 [SNMP]
  - sec_netconf_yang.tex : P09 [NETCNF], P10 [YANG], P11 [NCCli]
  - sec_http_rest.tex    : P12 [HTTP], P13 [REST]

Usage:
    cd ~/Projects/huawei/binders/hcip-netauto
    python3 gen_netauto_phase2.py
    make verify && make png-audit
"""

from pathlib import Path

ROOT = Path.cwd()

MACROS_PROTO_API = r"""% ==============================================================================
% macros_proto_api.tex — Shared hw_tikz Diagrams for Pages 07-13 (Proto & API)
% ==============================================================================

% ---- P07: SSHv2 Architecture & Paramiko Interactive Shell / SFTP Flow --------
\newcommand{\tikzSshParamiko}{%
  \cachetikz{netauto-ssh-paramiko}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{Python CLI Automation: SSHv2 Encrypted Channel (\cmd{paramiko} / \cmd{netmiko}) to Huawei VRP}

      \node[hw box, hw blue, minimum width=3.15cm, minimum height=1.24cm] (py) at (1.92, 1.72)
        {\textbf{Python Controller}\hwSub{\cmd{paramiko.SSHClient()}}\hwSub{\cmd{invoke\_shell()} (CLI)}\hwSub{\cmd{open\_sftp()} (File Copy)}};
      \node[hw box, hw violet, minimum width=3.85cm, minimum height=1.24cm] (ssh) at (6.90, 1.72)
        {\textbf{SSHv2 Tunnel (TCP 22)}\hwSub{1. Transport (AES / DH Key Exch)}\hwSub{2. User Auth (Password / RSA Key)}\hwSub{3. Connection (Shell / SFTP)}};
      \node[hw dev, hw green, minimum width=3.15cm, minimum height=1.24cm] (vrp) at (11.88, 1.72)
        {Huawei VRP Device\hwSub{\cmd{stelnet server enable}}\hwSub{VTY 0--4 (\cmd{protocol ssh})}\hwSub{AAA Local / RADIUS}};

      \draw[hw biarr, ceeBlue, line width=0.90pt] (py.east) -- node[hw lbl, above=1pt, text=ceeBlue] {API} (ssh.west);
      \draw[hw biarr, ceeGreen!80!black, line width=0.90pt] (ssh.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {TCP 22} (vrp.west);

      \hwNoteStrip[hw green]{6.90, 0.34}{13.20cm}{\textbf{VRP Trap:} On Huawei VRP, use \cmd{invoke\_shell()} (NOT \cmd{exec\_command()}) for multi-command config sessions, and disable paging (\cmd{screen-length 0 temporary})!}
    \end{tikzpicture}%
  }%
}

% ---- P08: SNMPv3 Architecture (NMS / Agent / MIB OID Tree) -------------------
\newcommand{\tikzSnmpAuto}{%
  \cachetikz{netauto-snmp-auto}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{SNMP Automation Architecture: Python \cmd{pysnmp} Manager $\leftrightarrow$ VRP Agent \& Huawei MIB OID Tree}

      \node[hw box, hw blue, minimum width=2.95cm, minimum height=1.24cm] (nms) at (1.82, 1.72)
        {\textbf{Python NMS (\cmd{pysnmp})}\hwSub{\cmd{getCmd} / \cmd{nextCmd}}\hwSub{\cmd{bulkCmd} / \cmd{setCmd}}\hwSub{SNMPv3 \cmd{authPriv}}};
      \node[hw dev, hw green, minimum width=2.95cm, minimum height=1.24cm] (ag) at (6.90, 1.72)
        {VRP SNMP Agent\hwSub{USM (SHA2 + AES128)}\hwSub{VACM (MIB View)}\hwSub{Reads Local MIB}};
      \node[hw box, hw violet, minimum width=3.65cm, minimum height=1.24cm, align=left] (oid) at (11.65, 1.72)
        {\textbf{OID Hierarchy Tree:}\\
         \cmd{1.3.6.1.2.1} = \textbf{mib-2} (Std)\\
         \cmd{1.3.6.1.4.1} = \textbf{enterprises}\\
         \cmd{...4.1.2011} = \textbf{Huawei!}};

      \draw[hw arr, ceeBlue, line width=0.85pt] ([yshift=0.22cm]nms.east) -- node[hw lbl, above=1pt, text=ceeBlue] {UDP 161 (Get/Bulk/Set)} ([yshift=0.22cm]ag.west);
      \draw[hw dasharr, wireOrange, line width=0.85pt] ([yshift=-0.22cm]ag.west) -- node[hw lbl, below=1pt, text=wireOrange] {UDP 162 (Trap / Inform)} ([yshift=-0.22cm]nms.east);
      \draw[hw biarr, ceeViolet] (ag.east) -- (oid.west);

      \hwNoteStrip[hw blue]{6.90, 0.34}{13.20cm}{\textbf{Why SNMP Falls Short for Config:} No atomic transaction/rollback, poor multi-vendor schema, slow polling $\to$ use \textbf{NETCONF/RESTCONF} for config!}
    \end{tikzpicture}%
  }%
}

% ---- P09: NETCONF 4-Layer Architecture & Datastore Transaction Flow ----------
\newcommand{\tikzNetconfLayers}{%
  \cachetikz{netauto-netconf-4layer}{%
    \begin{tikzpicture}[hw pic]
      % Left Pane: NETCONF 4-Layer Protocol Stack
      \hwPane{0.00, 0.00}{6.65, 3.05}{ceeViolet}{NETCONF 4-Layer Protocol Stack (RFC 6241)}

      \node[hw box, hw green, minimum width=5.95cm, minimum height=0.40cm] (l4) at (3.32, 2.34) {\textbf{4. Content Layer:} YANG-Modeled Config \& State Data (XML)};
      \node[hw box, hw blue, minimum width=5.95cm, minimum height=0.40cm] (l3) at (3.32, 1.84) {\textbf{3. Operations Layer:} \cmd{<get>}, \cmd{<get-config>}, \cmd{<edit-config>}, \cmd{<commit>}};
      \node[hw box, hw violet, minimum width=5.95cm, minimum height=0.40cm] (l2) at (3.32, 1.34) {\textbf{2. Messages Layer:} \cmd{<rpc>}, \cmd{<rpc-reply>}, \cmd{<notification>}};
      \node[hw box, hw dark, minimum width=5.95cm, minimum height=0.40cm] (l1) at (3.32, 0.84) {\textbf{1. Secure Transport:} \textbf{SSH (TCP 830)} / TLS (TCP 6513)};

      \hwNoteStrip[hw violet]{3.32, 0.30}{6.15cm}{Framed by \cmd{]]>]]>} (v1.0) or chunked framing (v1.1); begins with \cmd{<hello>}!}

      % Right Pane: NETCONF Datastore Transaction Lifecycle
      \hwPane{6.95, 0.00}{13.80, 3.05}{ceeBlue}{NETCONF Datastores \& Atomic Transaction Workflow}

      \node[hw box, hw orange, minimum width=1.85cm, minimum height=0.62cm] (ca) at (8.12, 1.98) {\textbf{Candidate}\hwSub{Staging DB}\hwSub{(\cmd{edit-config})}};
      \node[hw box, hw green, minimum width=1.85cm, minimum height=0.62cm] (rn) at (10.42, 1.98) {\textbf{Running}\hwSub{Active Live}\hwSub{Config DB}};
      \node[hw box, hw blue, minimum width=1.75cm, minimum height=0.62cm] (st) at (12.68, 1.98) {\textbf{Startup}\hwSub{Boot Flash}\hwSub{(\cmd{copy-cfg})}};

      \draw[hw arr, ceeGreen!80!black, line width=0.85pt] (ca.east) -- node[hw lbl, above=1pt, text=ceeGreen!80!black] {\cmd{<commit>}} (rn.west);
      \draw[hw arr, ceeBlue, line width=0.85pt] (rn.east) -- node[hw lbl, above=1pt, text=ceeBlue] {Save} (st.west);
      \draw[hw dasharr, withdrawnred] (ca.south) -- (8.12, 1.12) -- (10.42, 1.12) -- (rn.south);
      \node[hw lbl, text=withdrawnred] at (9.27, 0.94) {\cmd{<lock>} + \cmd{<validate>} + \cmd{<discard-changes>}};

      \hwNoteStrip[hw blue]{10.38, 0.34}{6.35cm}{\textbf{Confirmed-Commit:} Auto-rolls back if controller loses reachability!}
    \end{tikzpicture}%
  }%
}

% ---- P10: YANG 1.1 Tree Structure -> XML / JSON Serialization ----------------
\newcommand{\tikzYangTree}{%
  \cachetikz{netauto-yang-tree}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeViolet}{YANG 1.1 Data Modeling Language (RFC 7950): Schema Tree $\to$ XML (NETCONF) \& JSON (RESTCONF)}

      % Left: YANG Tree Nodes
      \node[hw box, hw dark, minimum width=2.45cm, minimum height=0.52cm] (mod) at (1.58, 2.18) {\textbf{\cmd{module huawei-ifm}}\hwSub{namespace + prefix}};
      \node[hw box, hw blue, minimum width=2.45cm, minimum height=0.50cm] (con) at (4.95, 2.18) {\textbf{\cmd{container interfaces}}\hwSub{Logical grouping node}};
      \node[hw box, hw green, minimum width=2.55cm, minimum height=0.50cm] (lst) at (4.95, 1.32) {\textbf{\cmd{list interface}}\hwSub{\cmd{key "name";}}};
      \node[hw box, hw orange, minimum width=2.45cm, minimum height=0.50cm] (lf1) at (1.58, 1.32) {\textbf{\cmd{leaf name} (string)}\hwSub{\cmd{leaf status} (enum)}};

      \draw[hw arr, headerbg] (mod.east) -- (con.west);
      \draw[hw arr, ceeBlue] (con.south) -- (lst.north);
      \draw[hw arr, ceeGreen!80!black] (lst.west) -- (lf1.east);

      % Right: Dual Encoding
      \node[hw box, hw violet, minimum width=5.65cm, minimum height=0.66cm, align=left] (xml) at (10.55, 2.12)
        {\textbf{NETCONF XML:} \cmd{<interfaces><interface>}\\
         \cmd{<name>GE0/0/1</name><status>up</status>...</interfaces>}};
      \node[hw box, hw aqua, minimum width=5.65cm, minimum height=0.66cm, align=left] (jsn) at (10.55, 1.16)
        {\textbf{RESTCONF JSON:} \cmd{\{"huawei-ifm:interfaces":}\\
         \cmd{\{"interface":[\{"name":"GE0/0/1","status":"up"\}]\}\}}};

      \draw[hw dasharr, ceeViolet] (con.east) -- (xml.west);
      \draw[hw dasharr, fiberAqua!85!black] (lst.east) -- (jsn.west);

      \hwNoteStrip[hw violet]{6.90, 0.30}{13.20cm}{\textbf{4 YANG Data Nodes:} \cmd{leaf} (1 value), \cmd{leaf-list} (array of values), \cmd{container} (struct), \cmd{list} (table indexed by \cmd{key})!}
    \end{tikzpicture}%
  }%
}

% ---- P11: Python ncclient RPC Session Workflow -------------------------------
\newcommand{\tikzNcclientFlow}{%
  \cachetikz{netauto-ncclient-flow}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeBlue}{Python \cmd{ncclient} Automated NETCONF Session Lifecycle Against Huawei VRP}

      \node[hw step, hw blue, minimum width=2.35cm, minimum height=0.98cm] (n1) at (1.45, 1.74)
        {\textbf{1. Connect}\hwSub{\cmd{manager.connect}}\hwSub{port=830, SSH}\hwSub{Exchange \cmd{<hello>}}};
      \node[hw step, hw aqua, minimum width=2.35cm, minimum height=0.98cm] (n2) at (4.18, 1.74)
        {\textbf{2. Read State}\hwSub{\cmd{m.get\_config()}}\hwSub{Subtree / XPath}\hwSub{XML Filter}};
      \node[hw step, hw orange, minimum width=2.35cm, minimum height=0.98cm] (n3) at (6.90, 1.74)
        {\textbf{3. Lock \& Edit}\hwSub{\cmd{m.locked('cand')}}\hwSub{\cmd{m.edit\_config()}}\hwSub{merge/replace/del}};
      \node[hw step, hw green, minimum width=2.35cm, minimum height=0.98cm] (n4) at (9.62, 1.74)
        {\textbf{4. Commit}\hwSub{\cmd{m.validate()}}\hwSub{\cmd{m.commit()}}\hwSub{Atomic Apply!}};
      \node[hw step, hw dark, minimum width=2.30cm, minimum height=0.98cm] (n5) at (12.35, 1.74)
        {\textbf{5. Close}\hwSub{Auto Unlock}\hwSub{\cmd{<close-session>}}\hwSub{via \cmd{with} block}};

      \draw[hw arr, ceeBlue] (n1.east) -- (n2.west);
      \draw[hw arr, fiberAqua!85!black] (n2.east) -- (n3.west);
      \draw[hw arr, wireOrange] (n3.east) -- (n4.west);
      \draw[hw arr, ceeGreen!80!black] (n4.east) -- (n5.west);

      \hwNoteStrip[hw blue]{6.90, 0.40}{13.20cm}{\textbf{Huawei Device Param:} Always pass \cmd{device\_params=\{'name':'huaweiyang'\}} (or \cmd{'huawei'}) in \cmd{manager.connect()}!}
    \end{tikzpicture}%
  }%
}

% ---- P12: HTTP Request/Response Anatomy & Python requests Flow ---------------
\newcommand{\tikzHttpRequests}{%
  \cachetikz{netauto-http-req}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{fiberAqua!85!black}{HTTP/HTTPS Client-Server Interaction \& Python \cmd{requests} Workflow}

      \node[hw box, hw blue, minimum width=3.15cm, minimum height=1.24cm] (cli) at (1.92, 1.72)
        {\textbf{Python Client (\cmd{requests})}\hwSub{\cmd{requests.get/post/put}}\hwSub{\cmd{headers=\{Accept, Token\}}}\hwSub{\cmd{json=payload, verify=False}}};
      \node[hw box, hw violet, minimum width=4.35cm, minimum height=1.24cm, align=left] (msg) at (6.90, 1.72)
        {\textbf{HTTP/1.1 Request $\to$ Response:}\\
         $\to$ \cmd{POST /api/v1/sites} + Headers + JSON\\
         $\leftarrow$ \cmd{200 OK} / \cmd{201 Created} + JSON Body\\
         (Errors: \cmd{401} Auth, \cmd{404} Not Found, \cmd{500})};
      \node[hw dev, hw green, minimum width=3.15cm, minimum height=1.24cm] (srv) at (11.88, 1.72)
        {Controller / Device API\hwSub{iMaster NCE / RESTCONF}\hwSub{Stateless HTTPS (443)}\hwSub{Returns JSON / XML}};

      \draw[hw arr, ceeBlue, line width=0.85pt] ([yshift=0.22cm]cli.east) -- ([yshift=0.22cm]msg.west);
      \draw[hw arr, ceeBlue, line width=0.85pt] ([yshift=0.22cm]msg.east) -- ([yshift=0.22cm]srv.west);
      \draw[hw dasharr, ceeGreen!80!black, line width=0.85pt] ([yshift=-0.22cm]srv.west) -- ([yshift=-0.22cm]msg.east);
      \draw[hw dasharr, ceeGreen!80!black, line width=0.85pt] ([yshift=-0.22cm]msg.west) -- ([yshift=-0.22cm]cli.east);

      \hwNoteStrip[hw aqua]{6.90, 0.34}{13.20cm}{\textbf{JSON vs XML:} JSON uses lightweight \cmd{\{"key": value\}} dicts/arrays (native Python \cmd{resp.json()}); XML uses verbose \cmd{<tag>} trees!}
    \end{tikzpicture}%
  }%
}

% ---- P13: RESTCONF (RFC 8040) URI Anatomy & CRUD-to-HTTP Mapping -------------
\newcommand{\tikzRestconfUri}{%
  \cachetikz{netauto-restconf-uri}{%
    \begin{tikzpicture}[hw pic]
      \hwPane{0.00, 0.00}{13.80, 3.05}{ceeGreen!85!black}{RESTCONF (RFC 8040): Stateless YANG-to-URI Mapping \& HTTP CRUD Operations}

      % Top URI Strip
      \node[hw seg, hw dark, minimum width=2.25cm] (u1) at (1.38, 2.24) {https://10.1.1.1\hwSub{Scheme + Host}};
      \node[hw seg, hw blue, minimum width=2.15cm] (u2) at (3.62, 2.24) {/restconf\hwSub{Root Entry}};
      \node[hw seg, hw violet, minimum width=1.85cm] (u3) at (5.65, 2.24) {/data\hwSub{Datastore}};
      \node[hw seg, hw green, minimum width=3.25cm] (u4) at (8.25, 2.24) {/huawei-ifm:interfaces\hwSub{YANG Module : Container}};
      \node[hw seg, hw orange, minimum width=3.55cm] (u5) at (11.68, 2.24) {/interface=GE0\%2F0\%2F1\hwSub{List Key (URL-Encoded!)}};

      % Bottom CRUD Boxes
      \node[hw box, hw blue, minimum width=2.35cm, minimum height=0.68cm] (c1) at (1.50, 1.12) {\textbf{GET}\hwSub{Read Config/State}};
      \node[hw box, hw green, minimum width=2.35cm, minimum height=0.68cm] (c2) at (4.20, 1.12) {\textbf{POST}\hwSub{Create / Invoke RPC}};
      \node[hw box, hw orange, minimum width=2.35cm, minimum height=0.68cm] (c3) at (6.90, 1.12) {\textbf{PUT}\hwSub{Full Replace/Create}};
      \node[hw box, hw violet, minimum width=2.35cm, minimum height=0.68cm] (c4) at (9.60, 1.12) {\textbf{PATCH}\hwSub{Partial Merge Edit}};
      \node[hw box, hw red, minimum width=2.35cm, minimum height=0.68cm] (c5) at (12.30, 1.12) {\textbf{DELETE}\hwSub{Remove Resource}};

      \hwNoteStrip[hw green]{6.90, 0.30}{13.20cm}{\textbf{Key Difference vs NETCONF:} RESTCONF is \textbf{stateless} (NO candidate datastore, NO \cmd{<lock>}, NO multi-step \cmd{<commit>}) — edits apply immediately!}
    \end{tikzpicture}%
  }%
}
"""

SEC_SSH_SNMP = r"""% ==============================================================================
% sec_ssh_snmp.tex — Pages 7-8 [SSH, SNMP]: SSH/Paramiko/Netmiko & SNMP/pysnmp
% ==============================================================================

% ==============================================================================
% PAGE 7 [SSH]: CLI Automation — SSHv2, Python paramiko, SFTP & netmiko
% ==============================================================================
\pageheader[07 SSH \& Paramiko]{CLI Automation: SSHv2, Python \cmd{paramiko}, SFTP \& \cmd{netmiko}}{SSHv2 3-Layer Protocol, \cmd{paramiko} Interactive Shell vs \cmd{exec\_command}, SFTP File Transfer \& \cmd{netmiko} VRP Drivers}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{SSHv2 Encrypted Channel \& Python \cmd{paramiko} Automation Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSshParamiko}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Python \cmd{paramiko} Core Classes \& VRP Automation Pattern}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\cmd{paramiko} Method} & \hdrtext{Exact Role in Huawei VRP Scripting} \\
      \textbf{\cmd{SSHClient()}} & High-level SSH client; set \cmd{set\_missing\_host\_key\_policy(AutoAddPolicy())} to accept unknown router host keys automatically! \\ \tabhline
      \textbf{\cmd{connect(...)}} & Opens TCP 22 session (\cmd{hostname}, \cmd{port=22}, \cmd{username}, \cmd{password} or \cmd{key\_filename}). \\ \tabhline
      \textbf{\cmd{invoke\_shell()}} & Opens interactive VTY shell for multi-step VRP CLI: \cmd{chan.send('sys\textbackslash n')} $\to$ \cmd{time.sleep(1)} $\to$ \cmd{chan.recv(65535).decode()}! \\ \tabhline
      \textbf{\cmd{open\_sftp()}} & Creates SFTP client on same SSH session: \cmd{sftp.put(local, remote)} / \cmd{sftp.get(remote, local)} for config/image backup! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{\cmd{paramiko} vs \cmd{netmiko} (Multi-Vendor Network Wrapper)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.05cm} M{2.60cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Aspect} & \hdrtext{\cmd{paramiko}} & \hdrtext{\cmd{netmiko} (Built on paramiko)} \\
      \textbf{VRP Paging} & Must send \cmd{screen-length 0} manually & \textbf{Auto-disables paging!} \\ \tabhline
      \textbf{Prompt Wait} & Manual \cmd{time.sleep()} guesses & \textbf{Smart prompt detection} (\cmd{<R1>}/\cmd{[R1]})! \\ \tabhline
      \textbf{Config Push} & Raw \cmd{chan.send()} loops & \cmd{send\_config\_set(['vlan 10', ...])} (\cmd{device\_type='huawei'})! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{Huawei VRP SSH Server Pre-Configuration Checklist}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Mandatory VRP Commands} \\
      \textbf{1. RSA + Service} & \cmd{rsa local-key-pair create} $\vert$ \cmd{stelnet server enable} $\vert$ \cmd{sftp server enable} \\ \tabhline
      \textbf{2. AAA User} & \cmd{aaa} $\to$ \cmd{local-user python password cipher ...} $\vert$ \cmd{privilege level 15} $\vert$ \cmd{service-type ssh} \\ \tabhline
      \textbf{3. SSH User + VTY} & \cmd{ssh user python authentication-type password} $\vert$ \cmd{service-type all}\newline
        \cmd{user-interface vty 0 4} $\to$ \cmd{authentication-mode aaa} $\vert$ \cmd{protocol inbound ssh} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 8 [SNMP]: SNMP Automation — SNMPv1/v2c/v3, MIB/OID & Python pysnmp
% ==============================================================================
\pageheader[08 SNMP Automation]{SNMP Automation: Protocol Versions, MIB / OID Tree \& Python \cmd{pysnmp}}{SNMPv1/v2c/v3 Security Evolution, UDP 161/162 PDUs, Huawei Enterprise OID (\cmd{.2011}), \cmd{pysnmp} API \& VRP SNMPv3 CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{SNMP Automation Architecture (\cmd{pysnmp} $\leftrightarrow$ VRP Agent \& MIB Tree)}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzSnmpAuto}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{SNMP Protocol Versions \& Core PDU Operations}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Version} & \hdrtext{Security Model} & \hdrtext{Key Operations \& Automation Notes} \\
      \textbf{SNMPv1} & Cleartext Community & \cmd{Get}, \cmd{GetNext}, \cmd{Set}, \cmd{Response}, \cmd{Trap} (unacknowledged!). \\ \tabhline
      \textbf{SNMPv2c} & Cleartext Community & Adds \textbf{\cmd{GetBulk}} (efficient table walk), 64-bit counters, and \textbf{\cmd{Inform}} (acknowledged Trap!). \\ \tabhline
      \textbf{SNMPv3} & \textbf{USM + VACM} & 3 levels: \cmd{noAuthNoPriv}, \cmd{authNoPriv} (SHA2), \textbf{\cmd{authPriv}} (SHA2 + AES128/256 — production standard!). \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{Python \cmd{pysnmp} High-Level API (hlapi) Mapping}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{\cmd{pysnmp} Function} & \hdrtext{Equivalent SNMP PDU \& Typical Query} \\
      \textbf{\cmd{getCmd()}} & Single OID scalar read (e.g., \cmd{1.3.6.1.2.1.1.5.0} = \cmd{sysName}). \\ \tabhline
      \textbf{\cmd{nextCmd()}} & Walks a MIB subtree (e.g., \cmd{ifDescr} / \cmd{ifOperStatus} table). \\ \tabhline
      \textbf{\cmd{bulkCmd()}} & High-speed SNMPv2c/v3 table walk (fetches $N$ rows per UDP packet!). \\ \tabhline
      \textbf{Auth Objects} & \cmd{CommunityData('public')} (v2c) vs \cmd{UsmUserData('u1', authKey, privKey, authProtocol, privProtocol)} (v3)! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Common Standard \& Huawei Enterprise OIDs}
  {%
    \hwTabStyle{7.0}{8.9}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{3.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{OID Prefix} & \hdrtext{Managed Object} \\
      \cmd{1.3.6.1.2.1.1.1.0 / .5.0} & \cmd{sysDescr} (VRP version) / \cmd{sysName} (hostname) \\ \tabhline
      \cmd{1.3.6.1.2.1.2.2.1.8} & \cmd{ifOperStatus} (1=Up, 2=Down) \\ \tabhline
      \cmd{1.3.6.1.4.1.2011} & \textbf{Huawei Private Enterprise MIB Root} (CPU/Mem/Temp) \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_NETCONF_YANG = r"""% ==============================================================================
% sec_netconf_yang.tex — Pages 9-11 [NETCNF, YANG, NCCli]: NETCONF & YANG
% ==============================================================================

% ==============================================================================
% PAGE 9 [NETCNF]: NETCONF 4-Layer Architecture, Datastores & Core RPCs
% ==============================================================================
\pageheader[09 NETCONF Core]{Model-Driven Automation I: NETCONF 4-Layer Architecture \& RPCs}{RFC 6241 4-Layer Stack (SSH 830), Candidate/Running/Startup Datastores, Core RPC Operations, Capabilities \& Huawei VRP CLI}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{NETCONF 4-Layer Stack \& Atomic Datastore Transaction Flow}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNetconfLayers}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{Core NETCONF RPC Operations (RFC 6241)}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.65cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{NETCONF RPC} & \hdrtext{Exact Function \& Datastore Target} \\
      \textbf{\cmd{<get>}} & Reads BOTH \textbf{running configuration AND operational state} (counters, peers)! \\ \tabhline
      \textbf{\cmd{<get-config>}} & Reads \textbf{configuration data ONLY} from specified source (\cmd{running} / \cmd{candidate}). \\ \tabhline
      \textbf{\cmd{<edit-config>}} & Modifies config with \cmd{operation="merge | replace | create | delete | remove"}! \\ \tabhline
      \textbf{\cmd{<lock>} / \cmd{<unlock>}} & Prevents concurrent controllers from overwriting the same datastore! \\ \tabhline
      \textbf{\cmd{<validate>} / \cmd{<commit>}} & Syntax/semantic check $\to$ atomic apply from \cmd{candidate} $\to$ \cmd{running}! \\ \tabhline
      \textbf{\cmd{<discard-changes>}} & Aborts uncommitted edits in \cmd{candidate} (reverts to \cmd{running})! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{NETCONF Session Bootstrap \& Key Capabilities}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Capability / Step} & \hdrtext{Protocol Behavior} \\
      \textbf{\cmd{<hello>} Exchange} & Immediately after SSH TCP 830 auth, Client \& Server exchange \cmd{<hello>} XML listing supported NETCONF versions \& YANG model URIs! \\ \tabhline
      \textbf{\cmd{:candidate}} & Enables staging edits in \cmd{candidate} datastore before atomic \cmd{<commit>}. \\ \tabhline
      \textbf{\cmd{:confirmed-commit}} & Safety net: automatically rolls back commit after timeout (def 600\,s) unless a confirming \cmd{<commit/>} arrives! \\ \tabhline
      \textbf{\cmd{:rollback-on-error}} & If ANY part of an \cmd{<edit-config>} fails, entire operation rolls back cleanly! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{Huawei VRP NETCONF Server Enable CLI}
  {%
    \hwTabStyle{7.0}{8.9}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Step} & \hdrtext{Huawei CloudEngine / NetEngine Commands} \\
      \textbf{1. Enable SSH} & \cmd{snetconf server enable} (opens TCP \textbf{830}!) \\ \tabhline
      \textbf{2. Bind User} & \cmd{ssh user netconf authentication-type password}\newline
        \cmd{ssh user netconf service-type snetconf} \\ \tabhline
      \textbf{3. Verify} & \cmd{display netconf session} $\vert$ \cmd{display ssh server status} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 10 [YANG]: YANG 1.1 Data Modeling Language & XPath Filtering
% ==============================================================================
\pageheader[10 YANG 1.1 Modeling]{Model-Driven Automation II: YANG 1.1 Data Modeling \& XPath}{RFC 7950 Schema Tree, 4 Core Data Nodes, \cmd{config true/false}, Standard (IETF/OpenConfig) vs Huawei YANG \& XPath Filters}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeViolet]{YANG 1.1 Schema Tree $\to$ NETCONF XML \& RESTCONF JSON}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzYangTree}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{YANG 1.1 Four Core Data Nodes \& Structural Keywords}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{YANG Statement} & \hdrtext{Meaning \& Modeling Rules} \\
      \textbf{\cmd{leaf}} & Single scalar value (e.g., \cmd{leaf ip \{ type inet:ipv4-address; \}}); has NO child nodes! \\ \tabhline
      \textbf{\cmd{leaf-list}} & Sequence/array of scalar values of the same type (e.g., list of DNS server IPs). \\ \tabhline
      \textbf{\cmd{container}} & Logical grouping wrapper (like a folder/struct); holds child leaves, lists, or sub-containers. \\ \tabhline
      \textbf{\cmd{list} + \cmd{key}} & Table of structured entries; every \cmd{config true} list \textbf{MUST define a \cmd{key}} (unique primary key, e.g., \cmd{key "name";})! \\ \tabhline
      \textbf{\cmd{config true|false}} & \cmd{true} (default) = writable config data; \cmd{false} = read-only operational state (counters, up/down)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{YANG Model Ecosystem (Standard vs OpenConfig vs Native)}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{YANG Source} & \hdrtext{Scope \& Trade-Off} \\
      \textbf{IETF YANG} & Standard RFC models (e.g., \cmd{ietf-interfaces}, \cmd{ietf-ip}); wide vendor support, slower feature updates. \\ \tabhline
      \textbf{OpenConfig} & Operator-driven vendor-neutral models (Google/carriers); popular for multi-vendor Telemetry \& BGP! \\ \tabhline
      \textbf{Huawei Native} & \cmd{huawei-ifm}, \cmd{huawei-vlan}, \cmd{huawei-bgp} — exposes 100\% of Huawei VRP features! \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[wireOrange]{YANG Reuse (\cmd{typedef}/\cmd{grouping}) \& \cmd{pyang} Tool}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.15cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Keyword / Tool} & \hdrtext{Developer Usage} \\
      \textbf{\cmd{grouping} / \cmd{uses}} & Defines reusable block of nodes (\cmd{grouping}) and inserts it elsewhere (\cmd{uses}); \cmd{augment} extends another module! \\ \tabhline
      \textbf{\cmd{pyang -f tree}} & CLI tool that validates \cmd{.yang} syntax and prints a human-readable ASCII tree (\cmd{rw} = config, \cmd{ro} = state)! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 11 [NCCli]: Python ncclient Huawei VRP Playbook
% ==============================================================================
\pageheader[11 Python ncclient]{Model-Driven Automation III: Python \cmd{ncclient} Huawei VRP Playbook}{\cmd{manager.connect()} Parameters, Subtree vs XPath Filtering, \cmd{edit\_config} XML Payload, \cmd{locked}/\cmd{commit} \& Error Handling}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeBlue]{Python \cmd{ncclient} Automated NETCONF Session Lifecycle}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzNcclientFlow}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeGreen]{Complete Python \cmd{ncclient} Read \& Edit Pattern (Huawei VRP)}
  {%
    \hwTabStyle{6.9}{8.7}{1.30}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.00cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Code Block} & \hdrtext{Production Python 3 Snippet (\cmd{from ncclient import manager})} \\
      \textbf{1. Connect} & \cmd{with manager.connect(host='10.1.1.1', port=830, username='nc',}\newline
        \cmd{  password='...', hostkey\_verify=False,}\newline
        \cmd{  device\_params=\{'name': 'huaweiyang'\}) as m:} \\ \tabhline
      \textbf{2. Subtree Filter} & \cmd{flt = '<ifm xmlns="urn:huawei:yang:huawei-ifm"><interfaces/></ifm>'}\newline
        \cmd{res = m.get(('subtree', flt))} $\to$ \cmd{print(res.data\_xml)} \\ \tabhline
      \textbf{3. Edit + Commit} & \cmd{cfg = '<config><vlan xmlns="..."><vlans><vlan><id>10</id></vlan></vlans></vlan></config>'}\newline
        \cmd{with m.locked('candidate'):}\newline
        \cmd{  m.edit\_config(target='candidate', config=cfg)}\newline
        \cmd{  m.commit()} \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeViolet]{\cmd{ncclient} Key Arguments, Filters \& Operations}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Parameter / Method} & \hdrtext{Exact Behavior \& Gotcha} \\
      \textbf{\cmd{hostkey\_verify=False}} & Skips \cmd{\~/.ssh/known\_hosts} check in lab/automated pipelines. \\ \tabhline
      \textbf{\cmd{device\_params}} & Use \cmd{\{'name':'huaweiyang'\}} for CloudEngine/NE8000 (VRPv8 YANG); \cmd{'huawei'} for legacy VRP schema! \\ \tabhline
      \textbf{XML Operation Attr} & Add \cmd{nc:operation="delete"} (or \cmd{"replace"}) inside XML tag to delete/replace specific list entries! \\ \tabhline
      \textbf{Parse Reply XML} & Use \cmd{xml.etree.ElementTree} or \cmd{xmltodict.parse(res.data\_xml)} to convert NETCONF XML directly into Python dicts! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

SEC_HTTP_REST = r"""% ==============================================================================
% sec_http_rest.tex — Pages 12-13 [HTTP, REST]: HTTP/requests & RESTCONF
% ==============================================================================

% ==============================================================================
% PAGE 12 [HTTP]: HTTP/HTTPS Fundamentals, JSON vs XML & Python requests
% ==============================================================================
\pageheader[12 HTTP \& requests]{Web APIs I: HTTP/HTTPS Protocol, JSON vs XML \& Python \cmd{requests}}{HTTP Methods \& Status Codes, REST Architectural Principles, JSON/XML Serialization, Auth Headers \& Python \cmd{requests} Patterns}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[fiberAqua]{HTTP/HTTPS Client-Server Interaction \& Python \cmd{requests}}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzHttpRequests}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{HTTP Status Code Families \& RESTful Method Semantics}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{K{1.15cm} M{2.35cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Code} & \hdrtext{Meaning} & \hdrtext{Typical API Automation Interpretation} \\
      \textbf{200 / 201} & OK / Created & Request succeeded (\cmd{201} = new resource created via \cmd{POST}; \cmd{204} = No Content on \cmd{DELETE}). \\ \tabhline
      \textbf{400} & Bad Request & Malformed JSON syntax or invalid YANG/schema field value! \\ \tabhline
      \textbf{401 / 403} & Unauth / Forbidden & \cmd{401} = missing/expired Token or bad creds; \cmd{403} = valid login but insufficient RBAC rights! \\ \tabhline
      \textbf{404 / 405} & Not Found / Method & Wrong URI path (\cmd{404}) or unsupported HTTP verb (\cmd{405}). \\ \tabhline
      \textbf{500 / 503} & Server Error & Controller/device internal crash or overloaded service. \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[ceeGreen]{Python \cmd{requests} & \cmd{json} Production Playbook}
  {%
    \hwTabStyle{7.0}{8.9}{1.32}{2.5pt}
    \begin{tabularx}{\linewidth}{M{1.95cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Task} & \hdrtext{Exact Python 3 \cmd{requests} Syntax} \\
      \textbf{1. Session + Auth} & \cmd{s = requests.Session()} $\vert$ \cmd{s.verify = False}\newline
        \cmd{s.headers.update(\{'Content-Type':'application/json', 'X-ACCESS-TOKEN': tok\})} \\ \tabhline
      \textbf{2. GET / POST} & \cmd{r = s.get(url, params=\{'page':1\}, timeout=10)}\newline
        \cmd{r = s.post(url, json=\{'name':'Site1'\})} \\ \tabhline
      \textbf{3. Parse \& Check} & \cmd{r.raise\_for\_status()} (throws on 4xx/5xx!)\newline
        \cmd{data = r.json()} (parses JSON body $\to$ Python \cmd{dict}!) \\ \tabhline
      \textbf{\cmd{json} Module} & \cmd{json.dumps(d)} (dict $\to$ str) $\vert$ \cmd{json.loads(s)} (str $\to$ dict) \\ \tabbottomrule
    \end{tabularx}\par
  }

  \vspace{7pt}
  \sectitle[ceeViolet]{REST Architectural Constraints}
  {%
    \hwTabStyle{7.1}{9.1}{1.35}{2.6pt}
    \begin{tabularx}{\linewidth}{M{2.20cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{REST Principle} & \hdrtext{Meaning for Network APIs} \\
      \textbf{Stateless} & Every HTTP request carries full auth token & context (server stores no client session state!). \\ \tabhline
      \textbf{Uniform URI} & Every network object (Site, VLAN, Tunnel) is a unique noun URI manipulated via standard HTTP verbs! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}

\clearpage

% ==============================================================================
% PAGE 13 [REST]: RESTCONF (RFC 8040) URI Mapping & CRUD Operations
% ==============================================================================
\pageheader[13 RESTCONF API]{Web APIs II: RESTCONF (RFC 8040) URI Mapping \& CRUD Operations}{YANG-to-RESTCONF URI Encoding, Mandatory MIME Headers, HTTP-to-NETCONF Operation Mapping \& NETCONF vs RESTCONF Matrix}

\noindent
\begin{minipage}[t]{0.55\textwidth}
  \sectitle[ceeGreen]{RESTCONF (RFC 8040) URI Anatomy \& HTTP CRUD Mapping}
  \begin{center}
    \vspace{-2pt}
    \resizebox{\linewidth}{!}{\tikzRestconfUri}
    \vspace{-4pt}
  \end{center}

  \sectitle[ceeBlue]{NETCONF vs RESTCONF Comparison (Exam Favorite!)}
  {%
    \hwTabStyle{7.1}{9.0}{1.33}{2.5pt}
    \begin{tabularx}{\linewidth}{M{2.10cm} M{3.30cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{Dimension} & \hdrtext{NETCONF (RFC 6241)} & \hdrtext{RESTCONF (RFC 8040)} \\
      \textbf{Transport / Port} & \textbf{SSH (TCP 830)} & \textbf{HTTPS (TCP 443)} \\ \tabhline
      \textbf{Data Encoding} & \textbf{XML only} & \textbf{JSON} (preferred) or XML \\ \tabhline
      \textbf{Data Model} & YANG 1.0 / 1.1 & \textbf{Same YANG 1.0 / 1.1!} \\ \tabhline
      \textbf{Transactions} & \textbf{Stateful}: Candidate, Lock, Commit, Rollback & \textbf{Stateless}: immediate single-request edit (NO lock/candidate!) \\ \tabhline
      \textbf{Best Use Case} & Complex multi-device atomic transactions & Lightweight web/cloud app integration \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}%
\hfill
\begin{minipage}[t]{0.435\textwidth}
  \sectitle[wireOrange]{RESTCONF Mandatory Headers \& URI Encoding Traps}
  {%
    \hwTabStyle{7.2}{9.2}{1.36}{2.8pt}
    \begin{tabularx}{\linewidth}{M{2.25cm} L}
      \rowcolor{headerbg}
      \hdrstrut\hdrtext{RESTCONF Rule} & \hdrtext{Exact RFC 8040 Requirement} \\
      \textbf{MIME Headers} & \cmd{Content-Type: application/yang-data+json}\newline
        \cmd{Accept: application/yang-data+json} (or \cmd{+xml})! \\ \tabhline
      \textbf{List Key Syntax} & Use \cmd{=} to address list items by key: \cmd{/interface=GE0\%2F0\%2F1} (\trap{Slashes \cmd{/} inside key values MUST be percent-encoded as \cmd{\%2F}!}). \\ \tabhline
      \textbf{Root Resources} & \cmd{/restconf/data} (config + state) $\vert$ \cmd{/restconf/operations} (YANG RPCs via \cmd{POST}) $\vert$ \cmd{/restconf/yang-library-version}. \\ \tabhline
      \textbf{PUT vs PATCH} & \textbf{\cmd{PUT}} replaces the entire target resource (deletes omitted fields!); \textbf{\cmd{PATCH}} merges only specified fields! \\ \tabbottomrule
    \end{tabularx}\par
  }
\end{minipage}
"""

FILES = {
    "macros_proto_api.tex": MACROS_PROTO_API,
    "sec_ssh_snmp.tex": SEC_SSH_SNMP,
    "sec_netconf_yang.tex": SEC_NETCONF_YANG,
    "sec_http_rest.tex": SEC_HTTP_REST,
}


def main() -> None:
    for name, content in FILES.items():
        (ROOT / name).write_text(content.lstrip("\n"), encoding="utf-8", newline="\n")
        print(f" [OK] {name}")
    print("\nPhase 2 generated (Pages 07-13)! Run: make verify && make png-audit")


if __name__ == "__main__":
    main()
