"""Check that every LaTeX construct used in the repository is one GitHub's
MathJax renderer actually supports."""

import collections
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", ".venv", "venv", "__pycache__"}

# MathJax supports these environments. `tabular` is a LaTeX *text-mode*
# environment and is NOT supported by MathJax - it renders as an error.
SUPPORTED_ENVS = {
    "array", "aligned", "align", "alignat", "gathered", "gather",
    "matrix", "pmatrix", "bmatrix", "Bmatrix", "vmatrix", "Vmatrix",
    "smallmatrix", "cases", "split", "substack", "array*",
}
# Environments MathJax does NOT render.
UNSUPPORTED_ENVS = {
    "tabular", "tabular*", "equation", "equation*", "multline",
    "multline*", "figure", "table", "thebibliography", "list", "verbatim",
}

envs = collections.Counter()
cmds = collections.Counter()
locations = collections.defaultdict(list)

for root, dirs, names in os.walk(REPO):
    dirs[:] = [d for d in dirs if d not in SKIP]
    for name in sorted(names):
        if not name.endswith(".md"):
            continue
        path = os.path.join(root, name)
        rel = os.path.relpath(path, REPO).replace("\\", "/")
        text = open(path, encoding="utf-8").read()
        for lineno, line in enumerate(text.split("\n"), 1):
            # GitHub does not render LaTeX inside an inline code span, so
            # remove those before looking for commands.
            line = re.sub(r"`[^`]*`", lambda mm: " " * len(mm.group(0)), line)
            for m in re.finditer(r"\\(begin|end)\{([^}]*)\}", line):
                envs[m.group(2)] += 1
                if m.group(2) in UNSUPPORTED_ENVS:
                    locations[m.group(2)].append(f"{rel}:{lineno}")
            for m in re.finditer(r"\\([a-zA-Z]+)", line):
                cmds[m.group(1)] += 1

print("=== LaTeX environments used ===")
for k, v in envs.most_common():
    flag = ""
    if k in UNSUPPORTED_ENVS:
        flag = "   <-- NOT SUPPORTED by MathJax"
    print(f"  {k:16} {v}{flag}")

print()
print("=== LaTeX commands used (top 40) ===")
print("  " + ", ".join(f"{k}({v})" for k, v in cmds.most_common(40)))

print()
bad = {k: v for k, v in locations.items()}
if bad:
    print("=== PROBLEMS ===")
    for env, locs in bad.items():
        for loc in locs:
            print(f"  {loc}: \\begin{{{env}}} does not render on GitHub")
else:
    print("RESULT: every LaTeX environment used is supported by GitHub's MathJax.")

print()
print("=== commands MathJax may not know ===")
UNKNOWN = {"cite", "bibliography", "label", "ref", "eqref", "citep", "citet", "printbibliography"}
found = {k: v for k, v in cmds.items() if k in UNKNOWN}
if found:
    for k, v in found.items():
        print(f"  \\{k} used {v} time(s) -- not a MathJax command")
else:
    print("  none")
