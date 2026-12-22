#!/usr/bin/env python3
r"""
build_master.py — Builds a ZERO-REDUNDANCY Huawei Datacom & CT Master Compendium
Cherry-picks only unique, highest-authority page ranges from all 17 tracks
(drops all 17 per-track Page 1 indexes and removes cross-track topic overlaps).

Usage:
    python3 scripts/build_master.py --mode simplex          # dist/huawei-all-tracks.pdf
    python3 scripts/build_master.py --mode duplex           # dist/huawei-all-tracks_duplex.pdf
    python3 scripts/build_master.py --mode portrait         # dist/huawei-all-tracks_portrait.pdf
    python3 scripts/build_master.py --mode portrait-duplex  # dist/huawei-all-tracks_portrait_duplex.pdf
    python3 scripts/build_master.py --mode slides           # dist/huawei-all-tracks_16x9.pdf
"""

import argparse
import json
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
    ("1. Foundations",  "hcia-datacom",       "2-18,21-22",    "TCP/IP, VRP/YunShan, VLAN/STP, Eth-Trunk, ACL/NAT, DHCP/PPP \\& IPv6"),

    # 2. Core & Expert Routing / Switching
    ("2. Routing",      "hcip-core",          "2-21",          "OSPF, IS-IS, BGP, Policy, MSTP, Multicast, IPv6, FW, VPN, BFD \\& VRRP"),
    ("2. Routing",      "hcip-arst",          "2-17,20",       "Advanced IGP/BGP, OSPFv3/IS-IS MT, L2 Sec, MPLS/LDP/VPN \\& Cutover"),
    ("2. Routing",      "hcie-datacom",       "2-7,16,23",     "Expert Routing, Inter-AS VPN, EVPN, TI-LFA \\& H12-892 Lab Strategy"),

    # 3. Campus & Wi-Fi 7
    ("3. Campus",       "hcip-campus",        "2-19",          "CloudCampus VXLAN/EVPN Fabric, NAC, Free Mobility, Native AC \\& Insight"),
    ("3. Campus",       "hcip-sa",            "5",             "Wi-Fi 7 (802.11be) \\& AirEngine AP Selection"),

    # 4. Enterprise WAN & SD-WAN
    ("4. WAN/SD-WAN",   "hcip-wan",           "2-18",          "Enterprise IP WAN: MPLS-TE, SR-MPLS, SRv6, QoS, FlexE, NCE-IP \\& iFIT"),
    ("4. WAN/SD-WAN",   "hcip-sdwan",         "2-18",          "SD-WAN Overlay, GRE/IPsec, HQoS, App-ID, A-FEC, Cloud vCPE \\& O\\&M"),

    # 5. Data Center & AI Fabric (HCIP-DCN unique IT/Lab CLI + HCIE-DCN Expert)
    ("5. Data Center",  "hcip-dcn",           "3-5,7,14-15",   "Server Virt, Cloud/AI IT, SLB/GSLB, M-LAG Lab CLI \\& Rack Leasing"),
    ("5. Data Center",  "hcie-dcn",           "2-19",          "Clos, M-LAG, VXLAN/EVPN, Microseg, SFC, iLossless AI, MDC \\& Lab"),

    # 6. Carrier IP, 5G & Telco Cloud (Carrier Core + HCIE-Carrier + unique HCIP Carrier pages)
    ("6. Carrier/5G",   "hcip-carrier-core",  "2,10,13-14,17-18", "Eth/RRPP, Carrier L2VPN, BFD/FRR/NSR, NetMgmt \\& NE8000 Ops"),
    ("6. Carrier/5G",   "hcie-carrier",       "2-19",          "5G Transport, vBRAS CUPS, Inter-AS/CSC, G-SRv6, FlexE, 1588v2, BIERv6 \\& ADN"),
    ("6. Carrier/5G",   "hcip-carrier-ip",    "3,13,15",       "CGNAT/DS-Lite, Active OAM (TWAMP / Y.1731) \\& 5G Core SBA"),
    ("6. Carrier/5G",   "hcip-carrier-cloud", "2-3,5,9-11,14", "ETSI NFV MANO, SDN Protos, USG Firewall/NAT/HRP/vsys \\& SR-IOV/DPDK"),

    # 7. Optical & Enterprise Wireless (CT)
    ("7. Optical/CT",   "hcia-ct",            "8-14,16",       "Fiber/SDH/MSTP, PON/POL, DWDM/OTN/fgOTN, F5G-A, 5G Private \\& DIS"),

    # 8. Automation, Security & Solution Architecture
    ("8. Auto/Arch",    "hcip-netauto",       "2-19",          "Python, Git, NETCONF/YANG, RESTCONF, gRPC, OPS, NCE API, AOC \\& CI/CD"),
    ("8. Auto/Arch",    "hcip-sa",            "3,9-14",        "Industry Mapping, SASE Security, HW Portfolio, HLD/LLD \\& BoQ/N1"),
    ("8. Auto/Arch",    "hcip-ensd",          "2-6,12",        "Enterprise Network Solution Design Architecture, Methodology \\& Cutover"),

    # 9. Consolidated High-Yield Exam Traps (Zero-Repetition Across All 8 Domains)
    ("9. Exam Traps",   "master-traps",       "1-4",           "80 Zero-Repetition High-Yield Exam Traps Across All 8 Unified Domains"),
]

MODE_MAP = {
    "simplex":         ("",                 "huawei-all-tracks.pdf",                 "landscape"),
    "duplex":          ("_duplex",          "huawei-all-tracks_duplex.pdf",          "landscape"),
    "portrait":        ("_portrait",        "huawei-all-tracks_portrait.pdf",        "portrait"),
    "portrait-duplex": ("_portrait_duplex", "huawei-all-tracks_portrait_duplex.pdf", "portrait"),
    "slides":          ("_16x9",            "huawei-all-tracks_16x9.pdf",            "slides"),
}


def expand_spec(spec: str) -> list[int]:
    pages: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            pages.extend(range(int(a), int(b) + 1))
        else:
            pages.append(int(part))
    return pages


def compress_pages(pages: list[int]) -> str:
    if not pages:
        return ""
    ranges: list[str] = []
    start = prev = pages[0]
    for p in pages[1:]:
        if p == prev + 1:
            prev = p
        else:
            ranges.append(f"{start}-{prev}" if start != prev else str(start))
            start = prev = p
    ranges.append(f"{start}-{prev}" if start != prev else str(start))
    return ",".join(ranges)


def count_spec_pages(spec: str) -> int:
    return len(expand_spec(spec))


def resolve_slide_spec(pdf_path: Path, sheet_spec: str) -> tuple[str, int]:
    """Map logical sheet numbers (tabpage:<N>) in an auto-split 16:9 PDF to exact slide ranges."""
    out = subprocess.check_output(
        ["qpdf", "--json", "--json-key=pages", "--json-key=qpdf", str(pdf_path)],
        text=True,
    )
    data = json.loads(out)
    total_pages = len(data["pages"])
    page_map = {p["object"]: idx for idx, p in enumerate(data["pages"], 1)}
    objs = data["qpdf"][1]

    sheet_start: dict[int, int] = {}
    for obj in objs.values():
        val = obj.get("value")
        if not (isinstance(val, dict) and isinstance(val.get("/Names"), list)):
            continue
        names = val["/Names"]
        for i in range(0, len(names) - 1, 2):
            key, ref = names[i], names[i + 1]
            if not isinstance(key, str):
                continue
            if key.startswith("u:tabpage:"):
                sheet_num = int(key.split(":")[-1])
            elif key.startswith("tabpage:"):
                sheet_num = int(key.split(":")[-1])
            else:
                continue

            target = ref
            if isinstance(ref, str):
                obj_key = ref if ref.startswith("obj:") else f"obj:{ref}"
                if obj_key in objs:
                    target = objs[obj_key].get("value")
            if isinstance(target, dict) and "/D" in target:
                target = target["/D"]
            if isinstance(target, list) and target and target[0] in page_map:
                sheet_start[sheet_num] = page_map[target[0]]

    if not sheet_start:
        return sheet_spec, count_spec_pages(sheet_spec)

    ordered_sheets = sorted(sheet_start)
    sheet_spans: dict[int, tuple[int, int]] = {}
    for idx, s in enumerate(ordered_sheets):
        start_p = sheet_start[s]
        end_p = (sheet_start[ordered_sheets[idx + 1]] - 1) if idx + 1 < len(ordered_sheets) else total_pages
        sheet_spans[s] = (start_p, max(start_p, end_p))

    slide_pages: list[int] = []
    for s in expand_spec(sheet_spec):
        if s not in sheet_spans:
            raise SystemExit(f"ERROR: Sheet {s} not found in named destinations of {pdf_path}")
        lo, hi = sheet_spans[s]
        slide_pages.extend(range(lo, hi + 1))

    return compress_pages(slide_pages), len(slide_pages)


def check_spec(pdf_path: Path, spec: str, sheets: int) -> None:
    """Reject a curriculum entry that points past the end of its binder or repeats a sheet."""
    wanted = expand_spec(spec)
    bad = [p for p in wanted if not 1 <= p <= sheets]
    if bad or len(set(wanted)) != len(wanted):
        raise SystemExit(f"ERROR: spec '{spec}' is invalid for {pdf_path.name} ({sheets} sheets): {bad or 'repeated sheet'}")


def pdf_page_count(pdf_path: Path) -> int:
    return int(subprocess.check_output(["qpdf", "--show-npages", str(pdf_path)], text=True))


def split_contiguous_runs(pages: list[int]) -> list[tuple[int, int]]:
    if not pages:
        return []
    runs: list[tuple[int, int]] = []
    start = prev = pages[0]
    for p in pages[1:]:
        if p == prev + 1:
            prev = p
        else:
            runs.append((start, prev))
            start = prev = p
    runs.append((start, prev))
    return runs


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=list(MODE_MAP.keys()), default="simplex")
    args = ap.parse_args()

    suffix, out_name, orient = MODE_MAP[args.mode]
    is_duplex = "duplex" in args.mode
    DIST.mkdir(exist_ok=True)
    BUILD.mkdir(exist_ok=True)

    entries = []
    includes = []
    cur_page = 2  # Page 1 is the cover sheet; duplex parity padding is added automatically per run
    for idx, (domain, slug, page_spec, title) in enumerate(DEDUP_CURRICULUM, 1):
        pdf_path = (BINDERS / slug / f"{slug}{suffix}.pdf").resolve()
        if not pdf_path.exists():
            raise SystemExit(f"ERROR: Missing {pdf_path}. Run 'make {args.mode}' first.")
        bm_title = title.replace(r"\&", "&")
        if orient != "slides":  # slide specs are resolved, and checked, by sheet destination
            check_spec(pdf_path, page_spec, pdf_page_count(pdf_path))

        if orient == "slides":
            include_spec, pages = resolve_slide_spec(pdf_path, page_spec)
            start_p = cur_page
            includes.append(
                f"\\phantomsection\\hypertarget{{sec:{idx}}}{{}}\n"
                f"\\pdfbookmark[1]{{{domain} — {bm_title}}}{{bm:{idx}}}\n"
                f"\\includepdf[pages={{{include_spec}}},fitpaper=true]{{{pdf_path.as_posix()}}}\n"
            )
            cur_page += pages
        elif is_duplex:
            # Preserve exact odd/even parity for every included run so outer-edge tabs NEVER land in the gutter
            runs = split_contiguous_runs(expand_spec(page_spec))
            content_pages = sum(b - a + 1 for a, b in runs)
            first_run_padded = False
            chunk_lines = []
            for r_i, (a, b) in enumerate(runs):
                if (cur_page % 2) != (a % 2):
                    chunk_lines.append("\\thispagestyle{empty}\\mbox{}\\clearpage")
                    cur_page += 1
                    if r_i == 0:
                        first_run_padded = True
                if r_i == 0:
                    start_p = cur_page
                    chunk_lines.append(f"\\phantomsection\\hypertarget{{sec:{idx}}}{{}}")
                    chunk_lines.append(f"\\pdfbookmark[1]{{{domain} — {bm_title}}}{{bm:{idx}}}")
                run_spec = f"{a}-{b}" if a != b else str(a)
                chunk_lines.append(f"\\includepdf[pages={{{run_spec}}},fitpaper=true]{{{pdf_path.as_posix()}}}")
                cur_page += (b - a + 1)
            includes.append("\n".join(chunk_lines) + "\n")
            pages = content_pages
        else:
            include_spec, pages = page_spec, count_spec_pages(page_spec)
            start_p = cur_page
            includes.append(
                f"\\phantomsection\\hypertarget{{sec:{idx}}}{{}}\n"
                f"\\pdfbookmark[1]{{{domain} — {bm_title}}}{{bm:{idx}}}\n"
                f"\\includepdf[pages={{{include_spec}}},fitpaper=true]{{{pdf_path.as_posix()}}}\n"
            )
            cur_page += pages

        entries.append((idx, domain, slug, page_spec, title, start_p, pages))

    total_pages = cur_page - 1
    doc_opts = "10pt,a4paper,landscape" if orient == "landscape" else "10pt,a4paper"

    rows = []
    for idx, domain, slug, page_spec, title, start_p, pages in entries:
        rows.append(
            f"\\textbf{{{domain}}} & \\hyperlink{{sec:{idx}}}{{\\textbf{{{title}}}}} & "
            f"\\texttt{{{slug}}} (p.\\,{page_spec}) & {pages} & \\hyperlink{{sec:{idx}}}{{p.\\,{start_p}}} \\\\ \\hline"
        )

    geom_pkg = (
        r"\usepackage[paperwidth=288mm,paperheight=162mm,left=10mm,right=10mm,top=6mm,bottom=6mm]{geometry}"
        if orient == "slides"
        else r"\usepackage[margin=1.1cm]{geometry}"
    )
    cover_break = "\\clearpage\n"
    unit_label = "Slides" if orient == "slides" else ("Total Pages (Parity-Aligned)" if is_duplex else "Unique Pages")
    table_stretch = "1.03" if orient == "slides" else "1.20"
    title_size = r"\Large" if orient == "slides" else r"\LARGE"
    table_font = r"\scriptsize" if orient == "slides" else r"\footnotesize"
    header_gap = "3pt" if orient == "slides" else "6pt"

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
  pdfsubject={{Zero-Redundancy Master Compendium Across All 17 Huawei Tracks + Consolidated Exam Traps}}
}}
\begin{{document}}
\thispagestyle{{empty}}
\begin{{center}}
  {{{title_size}\bfseries Huawei Complete Datacom \& CT Master Compendium (Deduplicated)}}\\[3pt]
  {{\normalsize Mode: \texttt{{{args.mode}}} \textbullet\ 8 Unified Domains + Consolidated Exam Traps (17 Tracks) \textbullet\ {total_pages} {unit_label}}}
\end{{center}}
\vspace{{{header_gap}}}
\renewcommand{{\arraystretch}}{{{table_stretch}}}
{table_font}
\begin{{tabularx}}{{\linewidth}}{{|l|X|l|r|r|}}
  \hline
  \textbf{{Domain}} & \textbf{{Unified Topic Module (Click to Jump)}} & \textbf{{Source (Sheets)}} & \textbf{{Qty}} & \textbf{{Start}} \\ \hline
  {chr(10).join(rows)}
\end{{tabularx}}
{cover_break}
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

    built = pdf_page_count(BUILD / f"master_{args.mode}.pdf")
    if built != total_pages:
        raise SystemExit(f"ERROR: {out_name} has {built} pages, expected {total_pages} (does the cover spill?)")
    out_pdf = DIST / out_name
    out_pdf.write_bytes((BUILD / f"master_{args.mode}.pdf").read_bytes())
    print(f" [OK] Built deduplicated {out_pdf} ({total_pages} {unit_label.lower()})")


if __name__ == "__main__":
    main()
