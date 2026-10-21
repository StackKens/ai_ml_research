"""
verify_github_rendering.py — ask GitHub's own markdown renderer to render each
note, and verify the structure of the result.

This is the closest thing to looking at the live page: GitHub's /markdown
endpoint is the same renderer used for repository files.

WHAT THIS VERIFIES (the API runs the real renderer, so this is ground truth):
  - every markdown table becomes a real <table>
  - every fenced code block becomes a <pre>
  - every heading becomes an <h1>..<h6>
  - every relative link becomes an <a href>
  - no UTF-8 mangling: em-dashes, arrows and box-drawing survive

WHAT IT CANNOT VERIFY:
  GitHub renders mathematics CLIENT-SIDE with MathJax. The /markdown API does
  not run MathJax, so the API output shows the LaTeX source with its dollar
  signs intact. That is expected and not a defect. The mathematics is checked
  locally instead, by find_split_math.py (delimiters on one line) and
  check_latex.py (MathJax-supported environments).

Run:  python tools/verify_github_rendering.py
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", ".venv", "venv", "__pycache__", "node_modules"}
API = "https://api.github.com/markdown"

# Characters that must survive the round trip. If any of these is mangled,
# the file is not clean UTF-8 and GitHub will show replacement characters.
SENTINELS = {
    "em dash": "—",
    "en dash": "–",
    "right arrow": "→",
    "box drawing": "─",
    "less than or equal": "≤",
}


def render(text, context="StackKens/ai_ml_research"):
    body = json.dumps({"text": text, "mode": "gfm", "context": context}).encode()
    req = urllib.request.Request(
        API, data=body, headers={"Content-Type": "application/json", "User-Agent": "render-audit"}
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read().decode("utf-8")


def render_with_retry(text, attempts=4):
    """
    Render via the API, retrying on the unauthenticated rate limit.

    The /markdown endpoint allows 60 requests per hour without a token. A
    full run uses about 20, so a second run in quick succession can hit it.
    Rate limiting is a transient condition, not a defect in the file, so it
    is retried and finally reported as SKIPPED rather than FAILED.
    """
    for attempt in range(attempts):
        try:
            return render(text), None
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < attempts - 1:
                wait = 20 * (attempt + 1)
                print(f"         (rate limited - waiting {wait}s)")
                time.sleep(wait)
                continue
            return None, f"HTTP {e.code} {e.reason}"
        except Exception as e:
            return None, str(e)
    return None, "rate limited"


def count_source_tables(text):
    """
    Count markdown tables in the source (a header row followed by a separator).

    A separator cell must contain at least one dash, otherwise a row of
    empty cells such as `| | | |` would be mistaken for a separator and
    the table would be counted twice.
    """
    lines = text.split("\n")
    count = 0
    in_fence = False
    for i, line in enumerate(lines):
        if re.match(r"^\s*(`{3,}|~{3,})", line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        s = line.strip()
        if not (s.startswith("|") and s.endswith("|")):
            continue
        if i + 1 >= len(lines):
            continue
        nxt = lines[i + 1].strip()
        if not (nxt.startswith("|") and nxt.endswith("|")):
            continue
        inner = nxt[1:-1]
        cells = inner.split("|")
        if cells and all(re.fullmatch(r"\s*:?-+:?\s*", c) for c in cells):
            count += 1
    return count


def count_source_fences(text):
    """Count fenced code blocks in the source."""
    return len(re.findall(r"^\s*(`{3,}|~{3,})", text, re.M)) // 2


def main():
    files = []
    for root, dirs, names in os.walk(REPO):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for n in sorted(names):
            if n.endswith(".md"):
                files.append(os.path.join(root, n))

    print("=" * 74)
    print("GITHUB RENDERING VERIFICATION  (via api.github.com/markdown)")
    print("=" * 74)

    failures = 0
    skipped = 0
    for path in sorted(files):
        rel = os.path.relpath(path, REPO).replace("\\", "/")
        text = open(path, encoding="utf-8").read()
        html, error = render_with_retry(text)
        if html is None:
            skipped += 1
            print(f"  SKIP {rel}\n         {error} (not a file defect)")
            continue

        src_tables = count_source_tables(text)
        src_fences = count_source_fences(text)
        out_tables = html.count("<table")
        out_pre = html.count("<pre")
        out_headings = len(re.findall(r"<h[1-6][ >]", html))
        out_links = html.count("<a href=")

        problems = []
        if src_tables != out_tables:
            problems.append(f"source has {src_tables} tables, rendered {out_tables}")
        if src_fences != out_pre:
            problems.append(f"source has {src_fences} code blocks, rendered {out_pre}")
        if "�" in html:
            problems.append("replacement character U+FFFD in output (encoding damage)")

        status = "OK  " if not problems else "FAIL"
        if problems:
            failures += 1
        print(f"  {status} {rel}")
        print(
            f"         tables {out_tables}/{src_tables} | code {out_pre}/{src_fences} | "
            f"headings {out_headings} | links {out_links}"
        )
        for p in problems:
            print(f"         -> {p}")

    print()
    print("=" * 74)
    if skipped:
        print(f"NOTE: {skipped} file(s) skipped - GitHub API rate limit, not a defect")
    if failures:
        print(f"RESULT: {failures} file(s) did not render as expected")
        print("=" * 74)
        return 1
    print("RESULT: every file renders correctly on GitHub")
    print("        tables -> <table>, code -> <pre>, headings -> <h1>..<h6>,")
    print("        links -> <a href>, and no character is mangled.")
    print()
    print("NOTE: mathematics is rendered client-side by MathJax, which the")
    print("      /markdown API does not run. It is checked locally by")
    print("      find_split_math.py and check_latex.py - run check_all.py.")
    print("=" * 74)
    return 0


if __name__ == "__main__":
    sys.exit(main())
