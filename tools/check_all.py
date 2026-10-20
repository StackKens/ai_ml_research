"""
check_all.py — run every repository health check in one go.

Run from the repository root:

    python tools/check_all.py

What it checks, and why each one matters:

  1. LINKS        every relative link resolves. GitHub renders a broken link
                  as plain text with no warning, so it is invisible until
                  someone clicks it.
  2. MARKDOWN     every table row has the same number of cells as its
                  header, every code fence is closed, heading levels do not
                  jump, no trailing whitespace, valid UTF-8, no BOM, no
                  mixed line endings. A malformed table stops rendering as
                  a table on GitHub.
  3. MATH         every inline math span is on one line, so MathJax renders
                  it. A span split across a line break shows as raw $.
  4. LATEX        every LaTeX environment used is one GitHub's MathJax
                  supports.

Exit code 0 means everything is clean.

This exists because the notes are meant to last years. A note that renders
badly in year three is a note that has quietly become useless.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = [
    ("LINKS", "check_links.py"),
    ("MARKDOWN", "markdown_audit.py"),
    ("MATH", "find_split_math.py"),
    ("LATEX", "check_latex.py"),
]


def main():
    print()
    print("#" * 72)
    print("#  REPOSITORY HEALTH CHECK")
    print("#" * 72)
    print()

    failures = []
    for label, script in TOOLS:
        print(f">>> {label}  ({script})")
        result = subprocess.run(
            [sys.executable, os.path.join(HERE, script)],
            cwd=os.path.dirname(HERE),
        )
        print()
        if result.returncode != 0:
            failures.append(label)

    print("#" * 72)
    if failures:
        print(f"#  RESULT: FAILED - {', '.join(failures)}")
        print("#" * 72)
        return 1
    print("#  RESULT: ALL CHECKS PASSED")
    print("#" * 72)
    return 0


if __name__ == "__main__":
    sys.exit(main())
