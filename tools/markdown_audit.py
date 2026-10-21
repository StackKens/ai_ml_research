"""
markdown_audit.py — check that every Markdown file in the repository renders
correctly on GitHub, and that every file is clean UTF-8.

What GitHub's renderer actually breaks on:
  1. A table row with a different number of cells than the header -> the whole
     table stops rendering as a table.
  2. An unbalanced code fence -> everything after it is swallowed as code.
  3. An odd number of backticks on a line -> inline code spans break.
  4. Invalid UTF-8 or a BOM -> mojibake, or a stray character at the top.
  5. Mixed line endings -> noisy diffs.
  6. A skipped heading level -> broken document outline.
  7. Unbalanced $ signs -> broken LaTeX.
  8. Trailing whitespace / tabs -> invisible noise, and broken hard breaks.

Run:  python markdown_audit.py
"""

import os
import re
import sys
import unicodedata

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__"}

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})\s*([A-Za-z0-9_+.-]*)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
TABLE_ROW_RE = re.compile(r"^\s*\|.*\|\s*$")
TABLE_SEP_RE = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
DISPLAY_MATH_RE = re.compile(r"^\s*\$\$\s*$")


def split_row(line):
    """Split a markdown table row into cells, honouring escaped pipes."""
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]

    cells, buf, i = [], [], 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "|":
            cells.append("".join(buf).strip())
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def mark_fences(lines):
    """
    Return (in_code, in_math) boolean lists.

    in_code[i]  : line i is inside a fenced code block
    in_math[i]  : line i is inside a $$ ... $$ display-math block

    A fence closes only on a marker of the same character that is at least as
    long as the opening one, and with no language tag.
    """
    n = len(lines)
    in_code = [False] * n
    in_math = [False] * n

    fence_char = None
    fence_len = 0
    for i, line in enumerate(lines):
        m = FENCE_RE.match(line)
        if m:
            marker = m.group(1)
            if fence_char is None:
                fence_char, fence_len = marker[0], len(marker)
                in_code[i] = True
            elif marker[0] == fence_char and len(marker) >= fence_len and not m.group(2):
                fence_char, fence_len = None, 0
                in_code[i] = True
            else:
                in_code[i] = True
            continue
        in_code[i] = fence_char is not None

    # display math, ignoring anything inside code fences
    open_math = False
    for i, line in enumerate(lines):
        if in_code[i]:
            in_math[i] = open_math
            continue
        if DISPLAY_MATH_RE.match(line):
            in_math[i] = open_math
            open_math = not open_math
            continue
        in_math[i] = open_math
    return in_code, in_math


def audit(path):
    problems = []

    with open(path, "rb") as f:
        raw = f.read()

    # --- encoding ---------------------------------------------------------
    if raw.startswith(b"\xef\xbb\xbf"):
        problems.append("has a UTF-8 BOM (renders as a stray character)")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        problems.append(f"is not valid UTF-8: {e}")
        return problems

    crlf = text.count("\r\n")
    lf_only = text.count("\n") - crlf
    if crlf and lf_only:
        problems.append(f"has MIXED line endings ({crlf} CRLF, {lf_only} LF)")
    if not raw:
        problems.append("file is empty")

    lines = text.split("\n")
    # Normalise CRLF for the line-by-line checks. A trailing \r is a line
    # ending, not a defect, and must not be counted as trailing whitespace
    # or as a stray control character.
    lines = [l[:-1] if l.endswith("\r") else l for l in lines]
    in_code, in_math = mark_fences(lines)

    # --- control characters ------------------------------------------------
    for lineno, line in enumerate(lines, 1):
        for ch in line:
            if unicodedata.category(ch) == "Cc" and ch != "\t":
                problems.append(f"line {lineno}: control character {ord(ch)}")
                break

    # --- replacement characters ---------------------------------------------
    # U+FFFD is what a decoder leaves behind when it cannot read a byte.
    # A literal U+FFFD in the file means the damage is already baked in:
    # it will render as a black diamond with a question mark on the page.
    for lineno, line in enumerate(lines, 1):
        if "�" in line:
            problems.append(
                f"line {lineno}: contains U+FFFD (a corrupted character, already damaged)"
            )

    # --- code fences -------------------------------------------------------
    fence_char = None
    fence_len = 0
    fence_line = None
    for lineno, line in enumerate(lines, 1):
        m = FENCE_RE.match(line)
        if not m:
            continue
        marker = m.group(1)
        if fence_char is None:
            fence_char, fence_len, fence_line = marker[0], len(marker), lineno
        elif marker[0] == fence_char and len(marker) >= fence_len and not m.group(2):
            fence_char, fence_len, fence_line = None, 0, None
    if fence_char is not None:
        problems.append(f"line {fence_line}: unclosed code fence")

    # --- display math ------------------------------------------------------
    open_math = False
    math_start = None
    for lineno, line in enumerate(lines, 1):
        if in_code[lineno - 1]:
            continue
        if DISPLAY_MATH_RE.match(line):
            if open_math:
                open_math = False
            else:
                open_math = True
                math_start = lineno
    if open_math:
        problems.append(f"line {math_start}: unclosed $$ display-math block")

    # --- tables ------------------------------------------------------------
    header_cells = None
    table_start = None
    for lineno, line in enumerate(lines, 1):
        if in_code[lineno - 1]:
            header_cells = None
            table_start = None
            continue

        if not TABLE_ROW_RE.match(line):
            header_cells = None
            table_start = None
            continue

        cells = split_row(line)
        if TABLE_SEP_RE.match(line):
            if header_cells is None:
                problems.append(f"line {lineno}: table separator with no header row")
            elif len(cells) != len(header_cells):
                problems.append(
                    f"line {lineno}: separator has {len(cells)} cells, "
                    f"header has {len(header_cells)}"
                )
            continue

        if header_cells is None:
            header_cells = cells
            table_start = lineno
        else:
            if len(cells) != len(header_cells):
                problems.append(
                    f"line {lineno}: table row has {len(cells)} cells, "
                    f"header (line {table_start}) has {len(header_cells)}"
                )
            if table_start is not None and lineno == table_start + 1:
                problems.append(
                    f"line {lineno}: table header (line {table_start}) is not "
                    f"followed by a separator row"
                )

    # --- inline code spans -------------------------------------------------
    for lineno, line in enumerate(lines, 1):
        if in_code[lineno - 1] or in_math[lineno - 1]:
            continue
        # count backticks outside of double-backtick spans
        stripped = re.sub(r"``[^`]*``", "", line)
        if stripped.count("`") % 2 == 1:
            problems.append(f"line {lineno}: odd number of backticks (broken inline code)")

    # --- inline math -------------------------------------------------------
    for lineno, line in enumerate(lines, 1):
        if in_code[lineno - 1] or in_math[lineno - 1]:
            continue
        # GitHub does not render math inside an inline code span, so remove
        # those before counting. A single leftover $ in plain text is a real
        # problem: MathJax may try to open a span that never closes.
        without_code = re.sub(r"`[^`]*`", "", line)
        without_display = without_code.replace("$$", "")
        if without_display.count("$") % 2 == 1:
            problems.append(f"line {lineno}: odd number of '$' (broken inline math)")

    # --- headings ----------------------------------------------------------
    prev_level = 0
    for lineno, line in enumerate(lines, 1):
        if in_code[lineno - 1]:
            continue
        m = HEADING_RE.match(line)
        if not m:
            continue
        level = len(m.group(1))
        if prev_level and level > prev_level + 1:
            problems.append(f"line {lineno}: heading jumps h{prev_level} -> h{level}")
        prev_level = level
        if not m.group(2).strip():
            problems.append(f"line {lineno}: empty heading")

    # --- trailing whitespace ------------------------------------------------
    trailing = [i for i, l in enumerate(lines, 1) if l != l.rstrip() and l.strip()]
    if trailing:
        problems.append(
            f"{len(trailing)} line(s) with trailing whitespace (first: line {trailing[0]})"
        )

    # --- tabs ---------------------------------------------------------------
    tabs = [i for i, l in enumerate(lines, 1) if "\t" in l]
    if tabs:
        problems.append(f"{len(tabs)} line(s) contain a tab (first: line {tabs[0]})")

    return problems


def main():
    files = []
    for root, dirs, names in os.walk(REPO):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in sorted(names):
            if n.endswith(".md"):
                files.append(os.path.join(root, n))

    total = 0
    print("=" * 72)
    print(f"MARKDOWN RENDER AUDIT - {len(files)} files")
    print("=" * 72)

    for path in sorted(files):
        rel = os.path.relpath(path, REPO).replace("\\", "/")
        problems = audit(path)
        if problems:
            total += len(problems)
            print(f"\n  {rel}")
            for p in problems:
                print(f"      - {p}")
        else:
            print(f"  OK   {rel}")

    print()
    print("=" * 72)
    if total:
        print(f"RESULT: {total} issue(s) found")
        print("=" * 72)
        return 1
    print("RESULT: all files clean - every table, fence, heading, code span and")
    print("        math delimiter is well formed, and every file is clean UTF-8.")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    sys.exit(main())
