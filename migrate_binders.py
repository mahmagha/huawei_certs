#!/usr/bin/env python3
"""
migrate_binders.py — Idempotently migrates hcia and hcip-core onto common/
and prepares binders/hcip-arst/.

Usage (from ~/Projects/huawei):
    python3 migrate_binders.py
"""
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path.cwd()

BINDERS = {
    "hcip-core": {
        "old_dir": "hcip-core",
        "track_name": "Huawei HCIP-Datacom-Core (H12-821)",
        "expected_pages": 24,
        "track_config": r"""\newcommand{\hwTrackTitle}{Huawei HCIP-Datacom-Core Technology (H12-821) Field \& Exam Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIP-Datacom-Core Technology V1.0 (H12-821) Quick Reference}
\newcommand{\hwBinderRev}{HCIP-Datacom-Core V1.0 (H12-821) Field \& Exam Binder \textbullet\ Rev 1.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/Arch,3/OSPF1,4/OSPF2,5/OSPF3,6/ISIS1,7/ISIS2,8/BGP1,%
  9/BGP2,10/BGP3,11/Pol1,12/Pol2,13/L2SW,14/Mcast1,15/Mcast2,16/IPv6,%
  17/FW,18/Sec,19/VPN,20/Rel1,21/Rel2,22/SvcOps,23/WLAN,24/Sol%
}
""",
        "strip_index_macros": ("dirlink", "dombadge", "dirhline"),
    },
    "hcia-datacom": {
        "old_dir": "hcia",
        "track_name": "Huawei HCIA-Datacom V2.0 (H12-811)",
        "expected_pages": 22,
        "track_config": r"""\newcommand{\hwTrackTitle}{Huawei HCIA-Datacom Field \& Exam Reference Binder}
\newcommand{\hwTrackSubject}{Huawei HCIA-Datacom V2.0 (H12-811) Quick Reference}
\newcommand{\hwBinderRev}{HCIA-Datacom V2.0 (H12-811) Field \& Exam Binder \textbullet\ Rev 2.0}
\newcommand{\hwTabItems}{%
  1/Idx,2/Model,3/TCP,4/VRP,5/IPv4,6/Route,7/OSPF1,8/OSPF2,%
  9/L2,10/VLAN,11/STP,12/Trunk,13/Sec,14/NAT,15/Svc,16/WLAN,%
  17/WAN,18/IPv6,19/Mgmt,20/Auto,21/DCN,22/V2Ops%
}
""",
        "strip_index_macros": (),
    },
}

OBSOLETE_FILES = ("preamble.tex", "validate_tex.py", "build_and_verify.sh")


def is_git_tracked(path: Path) -> bool:
    rel = str(path.relative_to(ROOT))
    res = subprocess.run(
        ["git", "ls-files", "--error-unmatch", rel],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return res.returncode == 0


def ensure_common() -> None:
    sty = ROOT / "common" / "hw_binder.sty"
    if not sty.exists():
        setup_script = ROOT / "setup_common.py"
        if setup_script.exists():
            print("[INFO] common/ missing — running setup_common.py...")
            subprocess.run([sys.executable, str(setup_script)], cwd=ROOT, check=True)
        else:
            sys.exit("ERROR: common/hw_binder.sty not found. Run setup_common.py first.")


def patch_validator_style_align() -> None:
    """Upgrade Check #6 in common/tools/validate_tex.py to recognize local /.style={...align=...}."""
    vpath = ROOT / "common" / "tools" / "validate_tex.py"
    if not vpath.exists():
        return
    txt = vpath.read_text(encoding="utf-8")
    if "aligned_styles" in txt:
        print(" [SKIP] common/tools/validate_tex.py already recognizes local /.style align=")
        return

    old_block = """    # 6. Explicit align= on every multiline TikZ \\node containing \\\\
    for m in re.finditer(r"\\\\node\\b", clean_text):"""
    new_block = """    # 6. Explicit align= on every multiline TikZ \\node containing \\\\
    aligned_styles: set[str] = set()
    for sm in re.finditer(r"([A-Za-z0-9_-]+)\\s*/\\.style\\s*=\\s*\\{", clean_text):
        sbody, _ = extract_brace_group(clean_text, sm.end() - 1)
        if "align=" in sbody:
            aligned_styles.add(sm.group(1))

    for m in re.finditer(r"\\\\node\\b", clean_text):"""

    old_cond = (
        '        has_hw_style = bool(re.search(r"\\bhw\\s+(box|dev|state|step|dec|seg|note|lbl|pill)\\b", opts))\n'
        '        if r"\\\\" in node_body and "align=" not in opts and not has_hw_style:'
    )
    new_cond = (
        '        has_hw_style = bool(re.search(r"\\bhw\\s+(box|dev|state|step|dec|seg|note|lbl|pill)\\b", opts))\n'
        '        has_local_align = any(\n'
        '            re.search(rf"(?<![A-Za-z0-9_-]){re.escape(st)}(?![A-Za-z0-9_-])", opts)\n'
        '            for st in aligned_styles\n'
        '        )\n'
        '        if r"\\\\" in node_body and "align=" not in opts and not has_hw_style and not has_local_align:'
    )

    if old_block in txt and old_cond in txt:
        txt = txt.replace(old_block, new_block, 1).replace(old_cond, new_cond, 1)
        vpath.write_text(txt, encoding="utf-8", newline="\n")
        print(" [OK] Upgraded common/tools/validate_tex.py Check #6 for local /.style align=")
    else:
        print(" [WARN] Could not auto-patch validate_tex.py Check #6 (pattern mismatch)")


def move_binder_dir(old_name: str, slug: str) -> Path:
    src = ROOT / old_name
    dst = ROOT / "binders" / slug
    (ROOT / "binders").mkdir(parents=True, exist_ok=True)

    if dst.exists() and (dst / "main.tex").exists():
        print(f" [SKIP] binders/{slug} already contains main.tex")
        return dst

    if not src.exists():
        sys.exit(f"ERROR: Neither {old_name}/ nor binders/{slug}/main.tex exists.")

    if dst.exists():
        # Remove empty placeholder directory created during earlier scaffolding
        if any(dst.rglob("*.tex")):
            sys.exit(f"ERROR: Destination binders/{slug} already contains .tex files.")
        shutil.rmtree(dst)

    if is_git_tracked(src / "main.tex"):
        subprocess.run(["git", "mv", str(src), str(dst)], cwd=ROOT, check=True)
        print(f" [OK] git mv {old_name} -> binders/{slug}")
    else:
        shutil.move(str(src), str(dst))
        print(f" [OK] moved {old_name} -> binders/{slug}")
    return dst


def strip_newcommand(text: str, macro_name: str) -> str:
    """Brace-balanced removal of a single \\newcommand{\\<macro_name>} definition."""
    pat = re.compile(rf"\\newcommand\{{\\{re.escape(macro_name)}\}}(?:\[\d+\])?\s*\{{")
    m = pat.search(text)
    if not m:
        return text
    i = m.end() - 1
    depth = 0
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                while end < len(text) and text[end] in " \t":
                    end += 1
                if end < len(text) and text[end] == "\n":
                    end += 1
                return text[: m.start()] + text[end:]
        i += 1
    return text


def migrate_binder(slug: str, cfg: dict) -> None:
    bdir = move_binder_dir(cfg["old_dir"], slug)

    # 1. track_config.tex
    (bdir / "track_config.tex").write_text(cfg["track_config"], encoding="utf-8", newline="\n")
    print(f" [OK] binders/{slug}/track_config.tex")

    # 2. Thin Makefile
    makefile_txt = (
        f"TRACK_NAME     := {cfg['track_name']}\n"
        f"EXPECTED_PAGES := {cfg['expected_pages']}\n"
        f"include ../../common/binder.mk\n"
    )
    (bdir / "Makefile").write_text(makefile_txt, encoding="utf-8", newline="\n")
    print(f" [OK] binders/{slug}/Makefile")

    # 3. Patch main.tex
    main_tex = bdir / "main.tex"
    txt = main_tex.read_text(encoding="utf-8")
    replacement = "\\input{track_config}\n\\usepackage{hw_binder}\n\\usepackage{hw_tikz}"
    if "\\usepackage{hw_binder}" in txt:
        print(f" [SKIP] binders/{slug}/main.tex already uses hw_binder")
    elif "\\input{preamble}" in txt:
        txt = txt.replace("\\input{preamble}", replacement, 1)
        main_tex.write_text(txt, encoding="utf-8", newline="\n")
        print(f" [OK] Patched binders/{slug}/main.tex")
    else:
        sys.exit(f"ERROR: Could not find \\input{{preamble}} in binders/{slug}/main.tex")

    # 4. Strip now-shared macros from sec_index.tex (hcip-core)
    if cfg["strip_index_macros"]:
        idx_tex = bdir / "sec_index.tex"
        itxt = idx_tex.read_text(encoding="utf-8")
        orig = itxt
        itxt = re.sub(r"% Local directory pill helpers[^\n]*\n", "", itxt)
        for mname in cfg["strip_index_macros"]:
            itxt = strip_newcommand(itxt, mname)
        itxt = re.sub(r"\n{3,}", "\n\n", itxt)
        if itxt != orig:
            idx_tex.write_text(itxt, encoding="utf-8", newline="\n")
            print(f" [OK] Removed shared directory macros from binders/{slug}/sec_index.tex")
        else:
            print(f" [SKIP] binders/{slug}/sec_index.tex already clean")

    # 5. Remove obsolete per-binder files
    for fname in OBSOLETE_FILES:
        fpath = bdir / fname
        if fpath.exists():
            if is_git_tracked(fpath):
                subprocess.run(["git", "rm", "-f", str(fpath.relative_to(ROOT))], cwd=ROOT, check=True)
            else:
                fpath.unlink()
            print(f" [OK] Removed obsolete binders/{slug}/{fname}")


def update_gitignore() -> None:
    gi = ROOT / ".gitignore"
    lines = gi.read_text(encoding="utf-8").splitlines() if gi.exists() else []
    added = []
    for entry in ("audit_png/", "tikzcache/"):
        if entry not in lines:
            lines.append(entry)
            added.append(entry)
    if added:
        gi.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        print(f" [OK] Added {', '.join(added)} to .gitignore")
    else:
        print(" [SKIP] .gitignore already contains audit_png/ and tikzcache/")


def main() -> None:
    ensure_common()
    patch_validator_style_align()
    for slug, cfg in BINDERS.items():
        migrate_binder(slug, cfg)
    (ROOT / "binders" / "hcip-arst").mkdir(parents=True, exist_ok=True)
    update_gitignore()
    print("\nMigration complete. Next: run ./verify_and_push.sh")


if __name__ == "__main__":
    main()
