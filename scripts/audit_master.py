#!/usr/bin/env python3
"""
audit_master.py — Integrity checks for the five master compendiums in dist/.

Checks the one-page cover, page counts, cover links, bookmarks, outer-edge tab side on
every duplex page, and that the 80 consolidated exam traps are unique.
"""

import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations

from audit_layout import split_ppm
from build_master import BINDERS, DEDUP_CURRICULUM, DIST, MODE_MAP, count_spec_pages, resolve_slide_spec

DPI = 24
MM = DPI / 25.4


def tab_sides(pdf) -> list[str]:
    """'L', 'R' or '-' (blank divider / cover) for each page, from ink in the outer 8 mm."""
    raw = subprocess.run(
        ["pdftoppm", "-gray", "-r", str(DPI), str(pdf)], check=True, capture_output=True
    ).stdout
    sides = []
    for img in split_ppm(raw):
        w, h = img.size
        strip = round(8 * MM)
        ink = [
            sum(img.crop(box).histogram()[:250])
            for box in ((0, 0, strip, h), (w - strip, 0, w, h))
        ]
        sides.append("-" if max(ink) < 0.1 * strip * h else "LR"[ink[1] > ink[0]])
    return sides


def audit(mode: str) -> tuple[str, list[str]]:
    suffix, name, orient = MODE_MAP[mode]
    pdf = DIST / name
    errors = []
    data = json.loads(
        subprocess.check_output(["qpdf", "--json", "--json-key=pages", "--json-key=outlines", str(pdf)])
    )
    pages, marks = data["pages"], data["outlines"]
    content = 0
    for _, slug, spec, _ in DEDUP_CURRICULUM:
        src = BINDERS / slug / f"{slug}{suffix}.pdf"
        content += resolve_slide_spec(src, spec)[1] if orient == "slides" else count_spec_pages(spec)

    if len(marks) != len(DEDUP_CURRICULUM):
        errors.append(f"{len(marks)} bookmarks, expected {len(DEDUP_CURRICULUM)}")
    cover = subprocess.check_output(
        ["qpdf", "--qdf", "--object-streams=disable", "--empty", "--pages", str(pdf), "1", "--", "-"]
    )
    links = len(re.findall(rb"/Subtype /Link", cover))
    if links < 2 * len(DEDUP_CURRICULUM):
        errors.append(f"cover has {links} links, expected at least {2 * len(DEDUP_CURRICULUM)}")

    if "duplex" in mode:
        shown = [(i, s) for i, s in enumerate(tab_sides(pdf), 1) if s != "-"]
        if len(shown) != content:
            errors.append(f"{len(shown)} pages with edge tabs, expected {content}")
        if shown and shown[0][0] != 2:
            errors.append(f"cover spills: first sheet is on page {shown[0][0]}")
        wrong = [i for i, s in shown if s != "LR"[i % 2]]
        if wrong:
            errors.append(f"tabs on the binding edge of pages {wrong}")
    elif len(pages) != content + 1:
        errors.append(f"{len(pages)} pages, expected {content + 1}")
    return f"{name}: {len(pages)} pages, {len(marks)} bookmarks, {links} cover links", errors


def trap_errors() -> list[str]:
    src = (BINDERS / "master-traps" / "sec_master_traps.tex").read_text(encoding="utf-8")
    traps = dict(re.findall(r"^\s*\\textbf\{(\d+)\} & (.*?) \\\\", src, re.M))
    errors = [] if len(traps) == 80 else [f"{len(traps)} traps, expected 80"]
    words = {
        n: set(re.findall(r"[a-z0-9]{3,}", re.sub(r"\\[a-z]+", " ", t.lower()))) for n, t in traps.items()
    }
    for a, b in combinations(words, 2):
        overlap = len(words[a] & words[b]) / max(1, min(len(words[a]), len(words[b])))
        if overlap > 0.6:
            errors.append(f"traps {a} and {b} overlap {overlap:.0%}")
    return errors


def main() -> int:
    failed = False
    with ThreadPoolExecutor(3) as pool:
        for line, errors in pool.map(audit, MODE_MAP):
            print(("FAIL " if errors else "OK   ") + line, *errors, sep="\n       ")
            failed |= bool(errors)
    errors = trap_errors()
    print(("FAIL " if errors else "OK   ") + "master-traps uniqueness", *errors, sep="\n       ")
    return int(failed or bool(errors))


if __name__ == "__main__":
    sys.exit(main())
