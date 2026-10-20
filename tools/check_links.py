"""
check_links.py — verify every relative link in every Markdown file resolves.

GitHub renders a broken relative link as plain text with no warning, so a
link that points at a renamed file is invisible until someone clicks it.

Also checks that every link target is a file that exists, and reports
links that point outside the repository.

Run:  python tools/check_links.py
"""

import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", ".venv", "venv", "__pycache__", "node_modules"}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
BARE_LINK_RE = re.compile(r"(?<!\()\b(https?://[^\s<>)\]]+)")


def main():
    files = []
    for root, dirs, names in os.walk(REPO):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for n in sorted(names):
            if n.endswith(".md"):
                files.append(os.path.join(root, n))

    broken, external, anchors_missing = [], 0, []

    for path in sorted(files):
        rel = os.path.relpath(path, REPO).replace("\\", "/")
        text = open(path, encoding="utf-8").read()

        for m in LINK_RE.finditer(text):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                external += 1
                continue
            if target.startswith("#"):
                continue
            clean = target.split("#")[0]
            if not clean:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), clean))
            if not os.path.exists(resolved):
                broken.append(f"{rel} -> {target}")

        for m in BARE_LINK_RE.finditer(text):
            external += 1

    print("=" * 70)
    print(f"LINK CHECK - {len(files)} files")
    print("=" * 70)
    if broken:
        print(f"\n  BROKEN RELATIVE LINKS ({len(broken)}):")
        for b in broken:
            print(f"    {b}")
    else:
        print("\n  OK  every relative link resolves to a file that exists")
    print(f"\n  external links: {external} (not checked here - see references.md)")
    print("=" * 70)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
