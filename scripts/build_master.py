#!/usr/bin/env python3
r"""
build_master.py — Builds a ZERO-REDUNDANCY Huawei Datacom & CT Master Compendium
Cherry-picks only unique, highest-authority page ranges from all 16 tracks
(drops all 16 per-track Page 1 indexes and removes cross-track topic overlaps).

Usage:
    python3 scripts/build_master.py --mode simplex          # dist/huawei-all-tracks.pdf
    python3 scripts/build_master.py --mode duplex           # dist/huawei-all-tracks_duplex.pdf
    python3 scripts/build_master.py --mode portrait         # dist/huawei-all-tracks_portrait.pdf
    python3 scripts/build_master.py --mode portrait-duplex  # dist/huawei-all-tracks_portrait_duplex.pdf
"""

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BINDERS = ROOT / "binders"
DIST = ROOT / "dist"
BUILD = ROOT / ".master_build"

# (Domain, Source Track Slug, Unique Pages Spec, Section Title)
# Every page range below is curated to avoid duplicating topics covered deeper elsewhere.
DEDUP_CURRICULUM = [
    # 1. Networking Foundations
    ("1. Foundations",  "hcia-datacom",       "2-11",    "TCP/IP, Ethernet, VLAN, STP, IPv4/IPv6 \\& VRP Basics"),

    # 2. Core & Expert Routing / Switching
    ("2. Routing",      "hcip-core",          "2-16",    "OSPF, IS-IS, BGP, Route Control, Multicast \\& MPLS Core"),
    ("2. Routing",      "hcip-arst",          "2-10",    "Advanced IGP/BGP Optimization, HA \\& Security"),
    ("2. Routing",      "hcie-datacom",       "2-7",     "Expert Routing, MPLS L3VPN \\& EVPN Control Plane"),

    # 3. Campus & Wi-Fi 7
    ("3. Campus",       "hcip-campus",        "2-16",    "CloudCampus VXLAN Fabric, Native AC, NAC \\& Free Mobility"),
    ("3. Campus",       "hcip-sa",            "5",       "Wi-Fi 7 (802.11be) \\& AirEngine AP Selection"),

    # 4. Enterprise WAN & SD-WAN
    ("4. WAN/SD-WAN",   "hcip-wan",           "2-14",    "Enterprise IP WAN: SR-MPLS, SRv6, QoS \\& iMaster NCE-WAN"),
    ("4. WAN/SD-WAN",   "hcip-sdwan",         "2-14",    "SD-WAN Overlay, App-ID, A-FEC, Dual-CPE \\& Multi-PoP"),

    # 5. Data Center & AI Fabric (HCIE-DCN supersedes HCIP-DCN)
    ("5. Data Center",  "hcie-dcn",           "2-19",    "Clos, M-LAG, VXLAN/EVPN, Microseg, SFC, iLossless AI, MDC \\& Insight"),

    # 6. Carrier IP, 5G & Telco Cloud (HCIE-Carrier + unique HCIP Carrier pages)
    ("6. Carrier/5G",   "hcie-carrier",       "2-19",    "5G Transport, vBRAS CUPS, Inter-AS/CSC, G-SRv6, FlexE, 1588v2, BIERv6 \\& ADN"),
    ("6. Carrier/5G",   "hcip-carrier-ip",    "3,11,14", "CGNAT/DS-Lite, 5G Core SBA \\& Active OAM (TWAMP / Y.1731)"),
    ("6. Carrier/5G",   "hcip-carrier-cloud", "2-3,5,9-11,14", "ETSI NFV MANO, SDN Protos, USG Firewall/NAT/HRP/vsys \\& SR-IOV/DPDK"),

    # 7. Optical & Enterprise Wireless (CT)
    ("7. Optical/CT",   "hcia-ct",            "4-9,11",  "PON/POL, DWDM/OTN/fgOTN, F5G-A Sensing, 5G Private, Microwave \\& DIS"),

    # 8. Automation, Security & Solution Architecture
    ("8. Auto/Arch",    "hcip-netauto",       "2-14",    "Python, NETCONF/YANG, RESTCONF, gRPC Telemetry \\& Huawei AOC"),
    ("8. Auto/Arch",    "hcip-sa",            "3,9-14",  "Industry Mapping, SASE Security, HW Portfolio, HLD/LLD \\& BoQ/N1"),
    ("8. Auto/Arch",    "hcip-ensd",          "2-6",     "Enterprise Network Solution Design Methodology \\& Cutover"),
]

MODE_MAP = {
    "simplex":         ("",                 "huawei-all-tracks.pdf",                 "landscape"),
    "duplex":          ("_duplex",          "huawei-all-tracks_duplex.pdf",          "landscape"),
    "portrait":        ("_portrait",        "huawei-all-tracks_portrait.pdf",        "portrait"),
    "portrait-duplex": ("_portrait_duplex", "huawei-all-tracks_portrait_duplex.pdf", "portrait"),
    "slides":          ("_16x9",            "huawei-all-tracks_16x9.pdf",            "slides"),
}


def count_spec_pages(spec: str) -> int:
    total = 0
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            total += int(b) - int(a) + 1
        else:
            total += 1
    return total


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=list(MODE_MAP.keys()), default="simplex")
    args = ap.parse_args()

    suffix, out_name, orient = MODE_MAP[args.mode]
    DIST.mkdir(exist_ok=True)
    BUILD.mkdir(exist_ok=True)

    entries = []
    cur_page = 3 if "duplex" in args.mode else 2
    for idx, (domain, slug, page_spec, title) in enumerate(DEDUP_CURRICULUM, 1):
        pdf_path = BINDERS / slug / f"{slug}{suffix}.pdf"
        if not pdf_path.exists():
            raise SystemExit(f"ERROR: Missing {pdf_path}. Run 'make {args.mode}' first.")
        pages = count_spec_pages(page_spec)
        entries.append((idx, domain, slug, page_spec, title, pdf_path.resolve(), cur_page, pages))
        cur_page += pages

    total_pages = cur_page - 1
    doc_opts = "10pt,a4paper,landscape" if orient in ("landscape", "slides") else "10pt,a4paper"

    rows = []
    for idx, domain, slug, page_spec, title, _, start_p, pages in entries:
        rows.append(
            f"\\textbf{{{domain}}} & \\hyperlink{{sec:{idx}}}{{\\textbf{{{title}}}}} & "
            f"\\texttt{{{slug}}} (p.\\,{page_spec}) & {pages} & \\hyperlink{{sec:{idx}}}{{p.\\,{start_p}}} \\\\ \\hline"
        )

    includes = []
    for idx, domain, slug, page_spec, title, pdf_path, _, _ in entries:
        bm_title = title.replace(r"\&", "&")
        includes.append(
            f"\\phantomsection\\hypertarget{{sec:{idx}}}{{}}\n"
            f"\\pdfbookmark[1]{{{domain} — {bm_title}}}{{bm:{idx}}}\n"
            f"\\includepdf[pages={{{page_spec}}},fitpaper=true]{{{pdf_path.as_posix()}}}\n"
        )

    geom_pkg = r"\usepackage[paperwidth=373.33mm,paperheight=210mm,margin=1.1cm]{geometry}" if orient == "slides" else r"\usepackage[margin=1.1cm]{geometry}"
    duplex_blank = "\\clearpage\\thispagestyle{empty}\\mbox{}\\clearpage\n" if "duplex" in args.mode else "\\clearpage\n"

    tex = rf"""\documentclass[{doc_opts}]{{article}}
{geom_pkg}
\usepackage{{pdfpages}}
\usepackage{{xcolor}}
\usepackage{{tabularx}}
\usepackage{{hyperref}}
\usepackage{{bookmark}}
\hypersetup{{
  colorlinks=true,
  linkcolor=blue!60!black,
  pdftitle={{Huawei Complete Deduplicated Datacom \& CT Reference Compendium}},
  pdfsubject={{Zero-Redundancy Master Compendium Across All 16 Huawei Tracks}}
}}
\begin{{document}}
\thispagestyle{{empty}}
\begin{{center}}
  {{\LARGE\bfseries Huawei Complete Datacom \& CT Master Compendium (Deduplicated)}}\\[4pt]
  {{\normalsize Mode: \texttt{{{args.mode}}} \textbullet\ 8 Unified Domains (Curated from 16 Tracks) \textbullet\ {total_pages} Unique Pages}}
\end{{center}}
\vspace{{6pt}}
\renewcommand{{\arraystretch}}{{1.24}}
\footnotesize
\begin{{tabularx}}{{\linewidth}}{{|l|X|l|r|r|}}
  \hline
  \textbf{{Domain}} & \textbf{{Unified Topic Module (Click to Jump)}} & \textbf{{Source (Pages)}} & \textbf{{Qty}} & \textbf{{Start}} \\ \hline
  {chr(10).join(rows)}
\end{{tabularx}}
{duplex_blank}
{chr(10).join(includes)}
\end{{document}}
"""

    tex_file = BUILD / f"master_{args.mode}.tex"
    tex_file.write_text(tex, encoding="utf-8", newline="\n")

    for _ in (1, 2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex_file.name],
            cwd=BUILD,
            check=True,
            stdout=subprocess.DEVNULL,
        )

    out_pdf = DIST / out_name
    out_pdf.write_bytes((BUILD / f"master_{args.mode}.pdf").read_bytes())
    print(f" [OK] Built deduplicated {out_pdf} ({total_pages} unique pages)")


if __name__ == "__main__":
    main()
