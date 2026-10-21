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
| `markdown_audit.py` | Table cell counts, code fence balance, heading levels, trailing whitespace, tabs, UTF-8 validity, BOM, mixed line endings, **U+FFFD replacement characters** | **A table row with the wrong number of cells stops the whole table rendering as a table.** This is the single most common way a note breaks on GitHub. |
| `find_split_math.py` | Every inline math span (`$...$`) is on one line | GitHub's MathJax needs the opening and closing dollar sign on the same line. A split span renders as **raw dollar signs**, which looks like corruption. |
| `check_latex.py` | Every LaTeX environment used is supported by MathJax | `\tabular` is a LaTeX *text-mode* environment that MathJax cannot render. It shows as an error. |
| `verify_github_rendering.py` | **Asks GitHub itself to render every file** and checks the result | Confirms the real thing, not a local approximation. Needs a network connection. |

### Two groups

`check_all.py` runs the four **local** checks. They are fast, need no network, and should be
run before every commit that touches a `.md` file.

`verify_github_rendering.py` is **separate** on purpose. It sends each file to
`api.github.com/markdown` — GitHub's own renderer — and checks that the output contains a real
`<table>` for every table, a `<pre>` for every code block, an `<h1>`–`<h6>` for every heading,
and no mangled characters. It is the closest thing to looking at the live page.

Two notes on its limits:

- **It does not verify mathematics.** The API renders Markdown only; MathJax runs in the
  browser. So the API output shows the LaTeX source with its dollar signs intact, which is
  expected and not a defect. Mathematics is checked locally by `find_split_math.py` and
  `check_latex.py`.
- **It is rate limited** to 60 requests per hour without a token. A full run uses about 20.
  If it hits the limit it waits and retries, and finally reports the file as SKIPPED rather
  than FAILED — a rate limit is a transient condition, not a broken file.

## Why these are in the repo

The repository's own rules already say things like *"never invent a citation"*
and *"correct in place, and record the correction"*. These scripts are the
mechanical version of the same idea: the kind of defect that is invisible in
the raw file but obvious on the rendered page should be caught by a machine,
not by a reader.

The first real bugs these caught:

1. An inline math span split across two lines in `curriculum/hard-parts.md`. It read perfectly
   in the raw file and rendered as `$0.1 + 0.2 \neq 0.3$` with visible dollar signs on GitHub.
2. A corrupted box-drawing character in `curriculum/learning-system.md` — a `┤` had been
   replaced by U+FFFD, which renders as a black diamond with a question mark. The ASCII diagram
   in the session loop had a visibly broken border.
3. A table in `curriculum/progress.md` that was fine, but was miscounted by the checker because
   a row of empty cells looked like a separator row. The checker was wrong, not the note — and
   the checker was fixed rather than the note.

Two of those three were invisible when reading the raw file. That is the whole argument for
having machines check this.

## Adding a fifth check

If you find another class of defect, add it as a script in this folder and add
it to the `TOOLS` list in `check_all.py`. It must:

1. Exit `0` when clean, non-zero when broken.
2. Print the file and line number of every problem.
3. Explain, in one line, what the problem does to the rendered page.
