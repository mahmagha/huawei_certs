#!/usr/bin/env python3
r"""
fix_phase6.py — Phase 6 Polish: Eliminate All 6 Overfull \hbox Warnings
Targets the exact 3 tables flagged in main.log:
  1. sec_multicast.tex (line 32, 3x 9.03pt): widen col 1 M{2.60cm} -> M{3.08cm}
  2. sec_ipv6_core.tex (line 31, 1x 5.15pt): widen col 2 M{2.25cm} -> M{2.60cm}
  3. sec_svc_wlan.tex  (line 62, 4.14pt & 5.38pt): allow clean wraps in
     Candidate/Commit/Rollback and GET/POST/PUT/PATCH/DEL + widen cols to 2.65cm

Usage:
    cd ~/Projects/hcip-core
    python3 fix_phase6.py
    ./build_and_verify.sh
"""

from pathlib import Path
import subprocess
import sys

ROOT = Path.cwd()

PATCHES = [
    (
        "sec_multicast.tex",
        r"\begin{tabularx}{\linewidth}{M{2.60cm} M{2.25cm} L}",
        r"\begin{tabularx}{\linewidth}{M{3.08cm} M{2.05cm} L}",
        "Widen IPv4 multicast range column (eliminates 3x 9.03pt overfull hbox)",
    ),
    (
        "sec_ipv6_core.tex",
        r"\begin{tabularx}{\linewidth}{M{2.05cm} M{2.25cm} L}",
        r"\begin{tabularx}{\linewidth}{M{1.90cm} M{2.60cm} L}",
        "Widen IPv6 prefix column for FF02::1:FFxx:xxxx/104 (eliminates 5.15pt overfull hbox)",
    ),
    (
        "sec_svc_wlan.tex",
        r"\begin{tabularx}{\linewidth}{M{1.65cm} M{2.55cm} M{2.55cm} L}",
        r"\begin{tabularx}{\linewidth}{M{1.55cm} M{2.65cm} M{2.65cm} L}",
        "Balance NETCONF/RESTCONF table columns",
    ),
    (
        "sec_svc_wlan.tex",
        r"\textbf{Candidate/Commit/Rollback}, Locks & Stateless HTTP (GET/POST/PUT/PATCH/DEL)",
        r"\textbf{Candidate / Commit / Rollback}, Locks & Stateless HTTP (GET / POST / PUT / PATCH / DEL)",
        "Allow clean line wrap on slash-separated tokens (eliminates 4.14pt & 5.38pt overfull hbox)",
    ),
]


def main() -> int:
    print(f"Applying Phase 6 typography polish in: {ROOT}")
    applied = 0
    for fname, old, new, desc in PATCHES:
        p = ROOT / fname
        if not p.exists():
            print(f"  [ERR] Missing {fname}", file=sys.stderr)
            return 1
        txt = p.read_text(encoding="utf-8")
        if old in txt:
            txt = txt.replace(old, new, 1)
            p.write_text(txt, encoding="utf-8", newline="\n")
            print(f"  [OK] {fname}: {desc}")
            applied += 1
        elif new in txt:
            print(f"  [SKIP] {fname}: already patched ({desc})")
        else:
            print(f"  [WARN] Pattern not found in {fname}: {old}", file=sys.stderr)
            return 1

    print(f"\nApplied {applied} patch(es). Running pre-flight validator...")
    res = subprocess.run([sys.executable, str(ROOT / "validate_tex.py")], cwd=ROOT)
    if res.returncode != 0:
        return res.returncode

    print("\nPhase 6 polish complete! Run final verification on WSL Ubuntu:")
    print("  ./build_and_verify.sh")
    return 0


if __name__ == "__main__":
    sys.exit(main())
