# Note-Writing and Commit Conventions

These are the working rules for this repository. They exist so that notes stay useful years from
now, and so that the history of the learning — including the corrections — is preserved.

---

## 1. File naming

| Kind of file | Pattern | Example |
|---|---|---|
| Lesson note | `lesson-NN-descriptive-title.md` | `lesson-01-the-nature-of-mathematical-reasoning.md` |
| Assessment | `day-NN-<name>.md` | `day-01-diagnostic.md` |
| Exercise sheet | `exercises/<topic>-ex-NN.md` | `exercises/probability-ex-01.md` |
| Reference list | `references.md` (root) | — |
| Glossary | `glossary.md` (root) | — |

- Lowercase, hyphen-separated, no spaces or dates in filenames.
- The `NN` number is a **permanent** identifier. Lessons are never renumbered. If a lesson is
  superseded, it is edited in place and marked with a `> **Superseded by:**` line at the top.
- Dates belong in the front matter of the file, not the filename, so that files sort by topic.

## 2. Lesson note structure

Substantial lessons follow the structure below. Short notes (a single concept, a worked correction)
may use fewer sections — **never add empty sections to satisfy a template**.

1. Title
2. Learning objectives
3. Prerequisites
4. Why this concept matters
5. Intuitive explanation
6. Formal definition
7. Detailed conceptual explanation
8. Mathematical foundations and derivations
9. Worked examples
10. Diagrams / visual explanations
11. Common misconceptions
12. Assumptions, limitations, edge cases
13. Connections to previous and future concepts
14. Applications to AI/ML research engineering
15. Summary of essential ideas
16. Key terminology
17. Questions for active recall
18. Exercises of increasing difficulty
19. Further reading and references
20. What to understand before moving on

### Rules that apply to every note

- **Define a technical term the first time it appears.** Never assume a term is known because it
  appeared in a syllabus.
- **Use LaTeX for mathematics.** Inline `$x$`, display `$$ ... $$`. Explain every symbol immediately
  after introducing it.
- **Never invent citations.** Every reference must be one you have verified exists.
- **Label epistemic status.** Use the following conventions:
  - *Fact* — established, verifiable.
  - *Model* — a deliberate simplification used for a purpose.
  - *Interpretation* — my reading of the evidence.
  - *Open* — unresolved; the frontier.
- **Show intermediate steps.** A derivation that skips steps is a claim, not a derivation.
- **Cross-link.** Reference prerequisite notes by relative path.
- **State what the concept does *not* cover.** Boundaries prevent misuse.

## 3. Git conventions

### Commit message format

```
<type>: <short summary in imperative mood>

<body: what changed and WHY, wrapped at 72 chars>

<footer: any notes, references, or corrections>
```

Types: `feat` (new note/section), `fix` (correction to an error), `docs` (clarity/structure only),
`refactor` (reorganisation, no content change), `test` (exercises/rubrics), `chore` (repo plumbing).

Example:

```
feat: add lesson 01 on the nature of mathematical reasoning

Introduces the four kinds of mathematical statement (definition, axiom,
theorem, model) and uses the expected value / empirical mean distinction
as the bridge to statistical learning.

Motivation: ML conflates "what we want" with "what we can measure" unless
the student first sees why they are different quantities.
```

### Rules

- **One logical change per commit.** A commit that adds three unrelated notes is hard to review and
  harder to learn from.
- **Never rewrite published history.** If a mistake was already pushed, fix it in a new commit and
  say so in the body: *"Corrects the sign error in the gradient derivation of §4.2. The previous
  statement was wrong because..."* This preserves the intellectual history of the learning.
- **Commit after each meaningful session**, not in one bulk commit at the end of a week.
- Use meaningful messages. `updates` and `fixes` are not commit messages.
- **Run the repository checks before committing any Markdown change:**

  ```bash
  python tools/check_all.py
  ```

  It verifies links, table structure, code fences, heading levels, inline-math line breaks and
  LaTeX environments. It must exit `0`. See [`tools/README.md`](../tools/README.md) for what
  each check prevents.

  This exists because most rendering defects are **invisible in the raw file** and only appear on
  the rendered page — a table row with the wrong number of cells stops the whole table
  rendering, and an inline math span split across a line break shows as raw dollar signs.

## 3a. Line endings

`.gitattributes` sets `* text=auto eol=lf`. Every file in the repository is stored with LF
endings, in the index and on disk.

**Why it matters:** a file whose line endings change produces a diff in which *every line* looks
modified. In a repository of notes meant to be read for years, that is noise that hides the one
line you actually changed.

**The rule:** never let a tool rewrite line endings. If an editor offers to "fix" line endings,
decline — or check `git ls-files --eol` afterwards.

## 4. What does not go in this repository

- Large datasets, model checkpoints, or binaries — link to external storage instead.
- Chat transcripts. The notes are the durable artefact, not the conversation.
- Speculative claims stated as fact.
- Secrets, API keys, or credentials of any kind.
