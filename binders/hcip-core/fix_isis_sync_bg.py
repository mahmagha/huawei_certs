#!/usr/bin/env python3
r"""
fix_isis_sync_bg.py — Remove opaque fill=white from \tikzIsisSync arrow labels
Because \tikzIsisSync sits inside tinted `rowalt` panes and every message label
is placed `above=2pt` of its arrow (zero line crossing), removing `fill=white`
eliminates the white cutout boxes while keeping text crisp and transparent.

Usage:
    cd ~/Projects/hcip-core
    python3 fix_isis_sync_bg.py
    make duplex && make
"""

from pathlib import Path
import subprocess
import sys

ROOT = Path.cwd()

OLD = r"msg/.style={font=\sffamily\fontsize{5.0}{5.5}\selectfont, fill=white, inner sep=1.2pt, align=center}"
NEW = r"msg/.style={font=\sffamily\fontsize{5.0}{5.5}\selectfont, inner sep=1.2pt, align=center}"


def main() -> int:
    target = ROOT / "macros_igp.tex"
    if not target.exists():
        print("ERROR: macros_igp.tex not found in current directory.", file=sys.stderr)
        return 1

    txt = target.read_text(encoding="utf-8")
    if OLD in txt:
        target.write_text(txt.replace(OLD, NEW, 1), encoding="utf-8", newline="\n")
        print("  [OK] Removed fill=white from msg/.style in macros_igp.tex")
    elif NEW in txt:
        print("  [SKIP] Already patched in macros_igp.tex")
    else:
        print("ERROR: Could not find msg/.style in macros_igp.tex", file=sys.stderr)
        return 1

    cache_dir = ROOT / "tikzcache"
    removed = 0
    if cache_dir.exists():
        for f in cache_dir.glob("fig-igp-isis-sync*"):
            f.unlink()
            removed += 1
    print(f"  [OK] Cleared {removed} cached file(s) for fig-igp-isis-sync")

    res = subprocess.run([sys.executable, str(ROOT / "validate_tex.py")], cwd=ROOT)
    if res.returncode != 0:
        return res.returncode

    print("\nDone! Rebuild on WSL Ubuntu (~2s):")
    print("  make duplex && make")
    return 0


if __name__ == "__main__":
    sys.exit(main())
