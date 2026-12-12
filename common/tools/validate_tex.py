#!/usr/bin/env python3
r"""
validate_tex.py — Pre-Flight LaTeX & TikZ Hygiene Validator (v3, Monorepo-Aware)
Checks all .tex files in the current binder directory for:
  1. Balanced braces { } (ignoring escaped \{ \} and comments)
  2. Exact tabularx column counts per row + at least one stretchable L/C/R/X column
  3. Trailing \par immediately after \end{tabularx}
  4. Zero unescaped & outside tabular/matrix/align environments
  5. Zero un-doubled #1..#9 inside zero-argument \newcommand{\tikz...}{...}
  6. Explicit align= option on every multiline TikZ \node containing \\
  7. Zero stray whitespace inside \tabitems / \hwTabItems
  8. No trailing \clearpage at end of sec_*.tex files
  9. No direct \tikzifexternalizing wrapping blank lines or \par
 10. Zero digits or non-letter chars in \newcommand / \renewcommand macro names
"""

from pathlib import Path
import re
import sys


def strip_comment(line: str) -> str:
    out = []
    i = 0
    while i < len(line):
        if line[i] == "%":
            bs = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                bs += 1
                j -= 1
            if bs % 2 == 0:
                break
        out.append(line[i])
        i += 1
    return "".join(out)


def count_tabularx_cols(spec: str) -> tuple[int, bool]:
    s = spec.strip()
    while True:
        m = re.search(r"\\\*\{(\d+)\}\{([^{}]*)\}", s)
        if not m:
            break
        s = s[: m.start()] + (m.group(2) * int(m.group(1))) + s[m.end() :]
    cleaned = []
    i = 0
    while i < len(s):
        if s[i] in "><@!" and i + 1 < len(s) and s[i + 1] == "{":
            depth = 1
            i += 2
            while i < len(s) and depth > 0:
                if s[i] == "{":
                    depth += 1
                elif s[i] == "}":
                    depth -= 1
                i += 1
            continue
        cleaned.append(s[i])
        i += 1
    s = "".join(cleaned)
    cols = 0
    has_stretch = False
    i = 0
    while i < len(s):
        ch = s[i]
        if ch in "lcrLCRX":
            cols += 1
            if ch in "LCRX":
                has_stretch = True
            i += 1
        elif ch in "pmbMKN" and i + 1 < len(s) and s[i + 1] == "{":
            cols += 1
            depth = 1
            i += 2
            while i < len(s) and depth > 0:
                if s[i] == "{":
                    depth += 1
                elif s[i] == "}":
                    depth -= 1
                i += 1
        else:
            i += 1
    return cols, has_stretch


def count_unescaped_amps(text: str) -> int:
    cnt = 0
    for m in re.finditer(r"&", text):
        idx = m.start()
        bs = 0
        j = idx - 1
        while j >= 0 and text[j] == "\\":
            bs += 1
            j -= 1
        if bs % 2 == 0:
            cnt += 1
    return cnt


def extract_brace_group(text: str, start_brace: int) -> tuple[str, int]:
    depth = 0
    i = start_brace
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
                return text[start_brace + 1 : i], i + 1
        i += 1
    return text[start_brace + 1 :], len(text)


def validate_file(path: Path) -> list[str]:
    errors: list[str] = []
    raw_lines = path.read_text(encoding="utf-8").splitlines()
    clean_lines = [strip_comment(ln) for ln in raw_lines]
    clean_text = "\n".join(clean_lines)

    # 1. Balanced braces
    depth = 0
    for lineno, ln in enumerate(clean_lines, 1):
        i = 0
        while i < len(ln):
            if ln[i] == "\\" and i + 1 < len(ln):
                i += 2
                continue
            if ln[i] == "{":
                depth += 1
            elif ln[i] == "}":
                depth -= 1
                if depth < 0:
                    errors.append(f"{path.name}:{lineno}: Unexpected closing brace '}}'")
                    depth = 0
            i += 1
    if depth != 0:
        errors.append(f"{path.name}: Unbalanced braces (net open count = {depth})")

    # 2 & 3. tabularx checks
    tab_pat = re.compile(r"\\begin\{tabularx\}\s*\{[^{}]*\}\s*\{")
    pos = 0
    tab_ranges: list[tuple[int, int]] = []
    while True:
        m = tab_pat.search(clean_text, pos)
        if not m:
            break
        spec, body_start = extract_brace_group(clean_text, m.end() - 1)
        end_m = re.search(r"\\end\{tabularx\}", clean_text[body_start:])
        if not end_m:
            lineno = clean_text[: m.start()].count("\n") + 1
            errors.append(f"{path.name}:{lineno}: Unclosed tabularx environment")
            break
        body_end = body_start + end_m.start()
        after_end = body_start + end_m.end()
        tab_ranges.append((m.start(), after_end))

        expected_cols, has_stretch = count_tabularx_cols(spec)
        lineno = clean_text[: m.start()].count("\n") + 1
        if not has_stretch:
            errors.append(
                f"{path.name}:{lineno}: tabularx spec '{spec}' missing stretchable L/C/R/X column"
            )

        tail_chunk = clean_text[after_end : after_end + 12].lstrip()
        if not tail_chunk.startswith(r"\par"):
            end_ln = clean_text[:after_end].count("\n") + 1
            errors.append(f"{path.name}:{end_ln}: \\end{{tabularx}} not immediately followed by \\par")

        body = clean_text[body_start:body_end]
        rows = re.split(r"\\\\(?:\[[^\]]*\])?", body)
        for row in rows:
            stripped = re.sub(
                r"\\(rowcolor|tabhline|dirhline|grprule|tabbottomrule|hline|cline|toprule|midrule|bottomrule|specialrule)(\{[^}]*\})*",
                "",
                row,
            ).strip()
            if not stripped:
                continue
            mc_extra = 0
            for mc in re.finditer(r"\\multicolumn\{(\d+)\}", stripped):
                mc_extra += int(mc.group(1)) - 1
            amps = count_unescaped_amps(stripped)
            actual_cols = amps + 1 + mc_extra
            if expected_cols > 0 and actual_cols != expected_cols:
                row_ln = clean_text[: body_start + body.find(row)].count("\n") + 1
                errors.append(
                    f"{path.name}:{row_ln}: tabularx row has {actual_cols} cols, expected {expected_cols}"
                )
        pos = after_end

    for env in ("tabular", "array", "align", "align*", "aligned", "matrix", "pmatrix", "bmatrix", "cases"):
        for m in re.finditer(rf"\\begin\{{{re.escape(env)}\}}", clean_text):
            em = re.search(rf"\\end\{{{re.escape(env)}\}}", clean_text[m.end() :])
            if em:
                tab_ranges.append((m.start(), m.end() + em.end()))

    # 4. Zero unescaped & outside table/align environments
    for m in re.finditer(r"&", clean_text):
        idx = m.start()
        bs = 0
        j = idx - 1
        while j >= 0 and clean_text[j] == "\\":
            bs += 1
            j -= 1
        if bs % 2 != 0:
            continue
        if not any(s <= idx <= e for s, e in tab_ranges):
            lineno = clean_text[:idx].count("\n") + 1
            errors.append(f"{path.name}:{lineno}: Unescaped '&' outside tabular/align environment")

    # 5. Zero un-doubled #1..#9 inside zero-arg \newcommand{\tikz...}{...}
    for m in re.finditer(r"\\newcommand\s*\{\\tikz[A-Za-z@]*\}\s*(?!\[)\{", clean_text):
        body, _ = extract_brace_group(clean_text, m.end() - 1)
        for pm in re.finditer(r"(?<!#)#([1-9])", body):
            lineno = clean_text[: m.end() + pm.start()].count("\n") + 1
            errors.append(
                f"{path.name}:{lineno}: Single '#{pm.group(1)}' inside zero-arg TikZ macro (use '##{pm.group(1)}')"
            )

    # 6. Explicit align= on every multiline TikZ \node containing \\
    aligned_styles: set[str] = set()
    for sm in re.finditer(r"([A-Za-z0-9_-]+)\s*/\.style\s*=\s*\{", clean_text):
        sbody, _ = extract_brace_group(clean_text, sm.end() - 1)
        if "align=" in sbody:
            aligned_styles.add(sm.group(1))

    for m in re.finditer(r"\\node\b", clean_text):
        scan = m.end()
        opts = ""
        while scan < len(clean_text) and clean_text[scan].isspace():
            scan += 1
        if scan < len(clean_text) and clean_text[scan] == "[":
            depth_b = 1
            opt_start = scan + 1
            scan += 1
            while scan < len(clean_text) and depth_b > 0:
                if clean_text[scan] == "[":
                    depth_b += 1
                elif clean_text[scan] == "]":
                    depth_b -= 1
                scan += 1
            opts = clean_text[opt_start : scan - 1]
        semi = clean_text.find(";", scan)
        if semi == -1:
            continue
        brace_idx = clean_text.find("{", scan, semi)
        if brace_idx == -1:
            continue
        node_body, _ = extract_brace_group(clean_text, brace_idx)
        # Skip if using \hwSub or a built-in hw style that already sets align=center
        has_hw_style = bool(re.search(r"\bhw\s+(box|dev|state|step|dec|seg|note|lbl|pill)\b", opts))
        has_local_align = any(
            re.search(rf"(?<![A-Za-z0-9_-]){re.escape(st)}(?![A-Za-z0-9_-])", opts)
            for st in aligned_styles
        )
        if r"\\" in node_body and "align=" not in opts and not has_hw_style and not has_local_align:
            lineno = clean_text[: m.start()].count("\n") + 1
            errors.append(
                f"{path.name}:{lineno}: Multiline TikZ \\node (contains \\\\) missing explicit 'align=' option"
            )

    # 7. Zero stray spaces inside \tabitems or \hwTabItems
    if path.name in ("preamble.tex", "track_config.tex"):
        raw_text = "\n".join(raw_lines)
        for tm in re.finditer(r"\\(?:re)?newcommand\{\\(?:tabitems|hwTabItems)\}\{", raw_text):
            ti_raw, _ = extract_brace_group(raw_text, tm.end() - 1)
            ti_tex = re.sub(r"%[^\n]*\n[ \t]*", "", ti_raw).strip()
            if re.search(r",\s+", ti_tex) or re.search(r"\s+,", ti_tex):
                errors.append(f"{path.name}: Stray whitespace around commas in tab manifest")

    # 8. No trailing \clearpage at end of sec_*.tex files
    if path.name.startswith("sec_"):
        non_empty = [ln.strip() for ln in clean_lines if ln.strip()]
        if non_empty and re.match(r"^\\(clearpage|newpage)\b", non_empty[-1]):
            errors.append(
                f"{path.name}: Ends with trailing \\clearpage/\\newpage (main.tex already inserts \\clearpage)"
            )

    # 9. No direct \tikzifexternalizing wrapping blank lines or \par
    for m in re.finditer(r"\\tikzifexternalizing\s*\{", clean_text):
        b1, next_i = extract_brace_group(clean_text, m.end() - 1)
        b2 = ""
        if next_i < len(clean_text) and clean_text[next_i] == "{":
            b2, _ = extract_brace_group(clean_text, next_i)
        if "\n\n" in b1 or r"\par" in b1 or "\n\n" in b2 or r"\par" in b2:
            lineno = clean_text[: m.start()].count("\n") + 1
            errors.append(
                f"{path.name}:{lineno}: Direct \\tikzifexternalizing wraps \\par or blank lines (use \\hc@ifext)"
            )

    # 10. Zero digits or invalid chars inside \newcommand / \renewcommand macro names
    for m in re.finditer(r"\\(?:re)?newcommand\*?\s*\{\\([^}]+)\}", clean_text):
        mname = m.group(1)
        if not re.fullmatch(r"[A-Za-z@]+", mname):
            lineno = clean_text[: m.start()].count("\n") + 1
            errors.append(
                f"{path.name}:{lineno}: Invalid LaTeX macro name '\\{mname}' (letters only; digits break TeX!)"
            )

    return errors


def main() -> int:
    tex_files = sorted(Path.cwd().glob("*.tex"))
    if not tex_files:
        print("ERROR: No .tex files found in current directory.")
        return 1
    all_errors: list[str] = []
    for tf in tex_files:
        all_errors.extend(validate_file(tf))

    if all_errors:
        print(f"VALIDATION FAILED ({len(all_errors)} issue(s)):")
        for err in all_errors:
            print(f"  [FAIL] {err}")
        return 1

    print(f"VALIDATION PASSED: {len(tex_files)} .tex files checked — 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
