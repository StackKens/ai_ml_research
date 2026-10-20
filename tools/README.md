# Tools — repository health checks

Four scripts that verify the notes are still readable. They exist because these
notes are meant to last years, and a note that renders badly in year three has
quietly become useless.

**Run everything:**

```bash
python tools/check_all.py
```

Exit code `0` means clean. Run it before every commit that changes a `.md` file.

---

## What each one checks, and what breaks without it

| Tool | Checks | What it prevents |
|---|---|---|
| `check_links.py` | Every relative link resolves to a file that exists | GitHub renders a broken relative link as plain text with **no warning**. You find out when someone clicks it. |
| `markdown_audit.py` | Table cell counts, code fence balance, heading levels, trailing whitespace, tabs, UTF-8 validity, BOM, mixed line endings | **A table row with the wrong number of cells stops the whole table rendering as a table.** This is the single most common way a note breaks on GitHub. |
| `find_split_math.py` | Every inline math span (`$...$`) is on one line | GitHub's MathJax needs the opening and closing dollar sign on the same line. A split span renders as **raw dollar signs**, which looks like corruption. |
| `check_latex.py` | Every LaTeX environment used is supported by MathJax | `\tabular` is a LaTeX *text-mode* environment that MathJax cannot render. It shows as an error. |

## Why these are in the repo

The repository's own rules already say things like *"never invent a citation"*
and *"correct in place, and record the correction"*. These scripts are the
mechanical version of the same idea: the kind of defect that is invisible in
the raw file but obvious on the rendered page should be caught by a machine,
not by a reader.

The first real bug these caught: an inline math span split across two lines in
`curriculum/hard-parts.md`. It read perfectly in the raw file and rendered as
`$0.1 + 0.2 \neq 0.3$` with visible dollar signs on GitHub.

## Adding a fifth check

If you find another class of defect, add it as a script in this folder and add
it to the `TOOLS` list in `check_all.py`. It must:

1. Exit `0` when clean, non-zero when broken.
2. Print the file and line number of every problem.
3. Explain, in one line, what the problem does to the rendered page.
