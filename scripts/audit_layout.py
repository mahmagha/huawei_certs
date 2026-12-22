#!/usr/bin/env python3
"""
audit_layout.py — Page-fill and word-density audit for every binder variant.

Renders each PDF at low resolution, masks the edge-tab strip and the footer, and
reports how far down the usable page height the content reaches.

    python3 scripts/audit_layout.py                    # summary, all binders
    python3 scripts/audit_layout.py --pages hcip-sa    # per-page detail
    python3 scripts/audit_layout.py --check            # non-zero exit below thresholds
"""

import argparse
import io
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BINDERS = ROOT / "binders"
DPI = 50
MM = DPI / 25.4

# suffix: (tab strip mm, top margin mm, footer band mm)
VARIANTS = {
    "simplex": ("", 14.0, 8.0, 9.0),
    "portrait": ("_portrait", 14.0, 7.2, 7.2),
    "slides": ("_16x9", 0.0, 7.5, 8.5),
}
# variant: (minimum track mean, minimum single page, maximum single page)
THRESHOLDS = {
    "simplex": (0.72, 0.60, 1.0),
    "portrait": (0.74, 0.60, 1.0),
    "slides": (0.82, 0.50, 1.0),
}
# Minimum average words per landscape page. Tracks that were deepened keep a higher floor.
MIN_WORDS = 385
MIN_WORDS_TRACK = dict.fromkeys(
    ("hcip-sa", "hcip-netauto", "hcip-carrier-cloud", "hcip-carrier-ip", "hcia-ct"), 460
)


def page_words(pdf: Path) -> list[int]:
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True, capture_output=True).stdout
    return [len(re.findall(rb"\S+", p)) for p in text.split(b"\f")[:-1]]


def split_ppm(data: bytes) -> list[Image.Image]:
    """pdftoppm writes all pages of one PDF to stdout as concatenated PGM images."""
    images, pos = [], 0
    while pos < len(data):
        m = re.compile(rb"P5\s+(\d+)\s+(\d+)\s+255\s").match(data, pos)
        if not m:
            raise ValueError("unexpected pdftoppm output")
        end = m.end() + int(m[1]) * int(m[2])
        images.append(Image.open(io.BytesIO(data[pos:end])))
        pos = end
    return images


def bottom(img: Image.Image, x0: float, x1: float, top: float, limit: float) -> float:
    crop = img.crop((int(x0), int(top), int(x1), int(limit)))
    box = crop.point(lambda v: 255 if v < 215 else 0).getbbox()
    return box[3] / (limit - top) if box else 0.0


def audit(job: tuple[str, str]) -> tuple[str, str, list[tuple[float, float, int]]]:
    slug, variant = job
    suffix, tab, top_mm, foot_mm = VARIANTS[variant]
    pdf = BINDERS / slug / f"{slug}{suffix}.pdf"
    if not pdf.exists():
        raise FileNotFoundError(pdf)
    raw = subprocess.run(
        ["pdftoppm", "-gray", "-r", str(DPI), str(pdf)], check=True, capture_output=True
    ).stdout
    words = page_words(pdf)
    out = []
    for img, wc in zip(split_ppm(raw), words, strict=True):
        w, h = img.size
        right, top, limit = w - tab * MM, top_mm * MM, h - foot_mm * MM
        # Column split only matters in landscape simplex (0.55 / 0.435 minipages)
        mid = 10 * MM + 0.557 * (right - 10 * MM) if variant == "simplex" else right
        left = bottom(img, 0, mid, top, limit)
        rgt = bottom(img, mid, right, top, limit) if variant == "simplex" else left
        out.append((left, rgt, wc))
    return slug, variant, out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--pages", action="store_true", help="print every page")
    ap.add_argument("--check", action="store_true", help="fail when a threshold is missed")
    ap.add_argument("--variant", choices=VARIANTS, action="append", help="limit to these variants")
    ap.add_argument("--jobs", type=int, default=6)
    args = ap.parse_args()

    slugs = args.slugs or sorted(p.name for p in BINDERS.iterdir() if (p / "Makefile").exists())
    jobs = [(s, v) for s in slugs for v in args.variant or VARIANTS]
    with ThreadPoolExecutor(args.jobs) as pool:
        results = list(pool.map(audit, jobs))

    failures = []
    print(f"{'binder':20} {'variant':9} {'pages':>5} {'mean':>5} {'min':>5} {'max':>5} {'w/p':>5}  lowest pages")
    for slug, variant, pages in results:
        fill = [max(a, b) for a, b, _ in pages]
        mean = sum(fill) / len(fill)
        low = sorted(range(len(fill)), key=fill.__getitem__)[:4]
        print(
            f"{slug:20} {variant:9} {len(fill):5} {mean:5.2f} {min(fill):5.2f} {max(fill):5.2f} "
            f"{sum(p[2] for p in pages) / len(pages):5.0f}  "
            + " ".join(f"p{i + 1}={fill[i]:.2f}" for i in low)
        )
        if args.pages:
            for i, (a, b, wc) in enumerate(pages, 1):
                print(f"    p{i:<3} left={a:.2f} right={b:.2f} words={wc}")
        want_mean, want_min, want_max = THRESHOLDS[variant]
        if mean < want_mean:
            failures.append(f"{slug} {variant}: mean fill {mean:.2f} < {want_mean}")
        words = sum(p[2] for p in pages) / len(pages)
        floor = MIN_WORDS_TRACK.get(slug, MIN_WORDS)
        if variant == "simplex" and words < floor:
            failures.append(f"{slug} {variant}: {words:.0f} words/page < {floor}")
        for i, f in enumerate(fill, 1):
            if want_min and f < want_min:
                failures.append(f"{slug} {variant} p{i}: fill {f:.2f} < {want_min}")
            if f > want_max:
                failures.append(f"{slug} {variant} p{i}: fill {f:.2f} > {want_max}")

    if args.check and failures:
        print(f"\nLAYOUT AUDIT FAILED ({len(failures)}):", *failures, sep="\n  ")
        return 1
    if args.check:
        print("\nLAYOUT AUDIT PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
