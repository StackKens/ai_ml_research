"""
find_split_math.py — find inline math spans that are split across a line break.

GitHub renders inline math with MathJax, and it requires the opening and
closing $ to be on the SAME line. A span like:

    $0.1 + 0.2 \neq
    0.3$

is not recognised as math at all: GitHub shows the raw dollar signs and the
text reads as broken. This is invisible when you read the raw file, and only
appears when you look at the rendered page.

Approach: walk the file, skip fenced code blocks and $$ ... $$ display
blocks, then collect every remaining $ with its line number. Pair them
consecutively. Any pair whose line numbers differ is a split span.

Run:  python find_split_math.py
"""

import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__"}

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def scan(path):
    """Return a list of (start_line, end_line, snippet) for split math spans."""
    text = open(path, encoding="utf-8").read()
    lines = [l[:-1] if l.endswith("\r") else l for l in text.split("\n")]

    fence = None
    in_display = False
    dollars = []  # (line_index, char_index)

    for i, line in enumerate(lines):
        m = FENCE_RE.match(line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker[0] * 3
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is not None:
            continue

        stripped = line.strip()
        if stripped == "$$":
            in_display = not in_display
            continue
        if in_display:
            continue

        # remove inline code spans so $ inside `...` is not counted
        cleaned = re.sub(r"`[^`]*`", lambda mm: " " * len(mm.group(0)), line)
        for j, ch in enumerate(cleaned):
            if ch == "$":
                dollars.append((i, j))

    spans = []
    for k in range(0, len(dollars) - 1, 2):
        (s_line, s_col) = dollars[k]
        (e_line, e_col) = dollars[k + 1]
        if s_line != e_line:
            snippet = " ".join(
                lines[s_line][s_col:].split() + lines[e_line][:e_col].split()
            )
            spans.append((s_line + 1, e_line + 1, snippet))
    return spans


def main():
    files = []
    for root, dirs, names in os.walk(REPO):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in sorted(names):
            if n.endswith(".md"):
                files.append(os.path.join(root, n))

    total = 0
    for path in sorted(files):
        rel = os.path.relpath(path, REPO).replace("\\", "/")
        for start, end, snippet in scan(path):
            total += 1
            print(f"\n  {rel}:{start}-{end}")
            print(f"      {snippet[:110]}")

    print()
    print("=" * 70)
    if total:
        print(f"RESULT: {total} split inline-math span(s).")
        print("        Each renders as raw $ characters on GitHub - must be fixed.")
    else:
        print("RESULT: no split inline math - every $ pair is on one line,")
        print("        so all mathematics renders on GitHub.")
    print("=" * 70)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
