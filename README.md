# AI/ML Research Engineering — Personal Knowledge Repository

A private, long-term learning archive. Everything here is written to be read **years from now**, not
just this month. Each file is a durable piece of a personal textbook on AI/ML research engineering.

**Started:** 20 October 2026 (Day 1)
**Goal:** Become an independent thinker who can derive results, implement algorithms, reproduce
papers, design experiments, and critique AI systems — rather than someone who can only follow
tutorials.

---

## How to navigate this repository

| If you want to know... | Read |
|---|---|
| **How learning works here** (the mechanism, the session loop, the evidence chain) | [`curriculum/learning-system.md`](curriculum/learning-system.md) |
| **The traps** — what people get stuck on, and what they ignore until it is expensive | [`curriculum/hard-parts.md`](curriculum/hard-parts.md) |
| **How I operate as your teacher** (what "deep" means, the writing rules) | [`curriculum/seniorprompt.md`](curriculum/seniorprompt.md) |
| What I am learning and why | [`curriculum/roadmap.md`](curriculum/roadmap.md) |
| What I have actually mastered | [`curriculum/progress.md`](curriculum/progress.md) |
| How topics depend on each other | [`curriculum/prerequisites.md`](curriculum/prerequisites.md) |
| How to write notes and commit | [`curriculum/conventions.md`](curriculum/conventions.md) |
| What every term means | [`glossary.md`](glossary.md) |
| Which books/sources to use | [`references.md`](references.md) |
| The teaching brief I operate under | [`curriculum/master-prompt.md`](curriculum/master-prompt.md) |
| Session-by-session record | [`curriculum/progress.md`](curriculum/progress.md) (session log) |

## The running example

One problem is carried through all eight stages, so each stage is a new **depth** on a single
object rather than a new, unrelated subject:

> **Classify a short piece of text into one of a few topics** — then, by Stage 6, build the
> small transformer that does it.

Three documents and four words are used throughout the early stages, so nothing is hidden:

| Doc | Words | Topic |
|---|---|---|
| d1 | striker, goal | sports |
| d2 | striker, striker, match | sports |
| d3 | bill | politics |

```
          striker  goal  match  bill
d1           1      1      0      0     → sports
d2           2      0      1      0     → sports
d3           0      0      0      1     → politics
```

Only 4 of the 12 cells are filled — real text matrices are ~99% empty. And "always predict
sports" already scores 67% accuracy, so accuracy alone tells you almost nothing. Both facts
keep paying out at every stage: sparsity drives the linear algebra and the hardware story, and
the imbalance drives the metrics.

**Why this one:** it is the shape of the job people actually do (routing, moderation, tagging,
support triage, spam filtering), it runs on a laptop with no GPU until Stage 6, and every stage
attaches to it naturally — a bag-of-words model *is* a matrix, the class scores *are*
probabilities, the loss *is* cross-entropy, and it ends at a transformer.

**Swapping it out is cheap** — the thread is a table, one edit per row, not a rewrite.

## Directory map

```
ml-research/
├── README.md                  # this file — repository index
├── glossary.md                # working definitions of every term introduced
├── references.md              # verified, annotated resources (no unverified citations)
├── .gitignore
├── curriculum/
│   ├── master-prompt.md       # the standing teaching brief (what to teach)
│   ├── seniorprompt.md        # how I operate as a teacher (how to teach it)
│   ├── learning-system.md     # the mechanism: session loop, spine, evidence chain
│   ├── hard-parts.md          # the register of traps
│   ├── roadmap.md             # the staged curriculum and its dependencies
│   ├── progress.md            # mastery tracker + session log + error log + review schedule
│   ├── prerequisites.md       # prerequisite graph
│   ├── conventions.md         # note-writing and commit conventions
│   └── day-01-orientation-and-diagnostic.md
├── assessments/
│   └── day-01-diagnostic.md   # diagnostic instrument, rubric, answer sheet
├── foundations/
│   ├── orientation/
│   │   └── lesson-00-the-landscape-what-ai-and-ml-actually-are.md
│   └── mathematical-reasoning/
│       └── lesson-01-the-nature-of-mathematical-reasoning.md
├── exercises/                 # created as exercises are issued
├── programming/               # Stage 2 — the code, and the environment
│   ├── README.md              # setup, the workflow, and the first task
│   ├── check_env.py           # verify the environment; prints the report that
│   │                          #   must accompany every result you report
│   ├── requirements.txt       # pinned versions (the portable environment record)
│   ├── src/stage-02/          # your code, one folder per stage
│   ├── exercises/             # scratch space
│   └── data/                  # datasets — gitignored
├── machine-learning/          # Stage 3
│   └── datasets/
│       ├── newsgroups-4cat.md     # the dataset card — read this before Stage 3
│       └── load_newsgroups.py     # fetch it, and print the baseline to beat
├── deep-learning/             # created in Stage 4
├── pytorch/                   # created in Stage 5
├── modern-ai/                 # created in Stage 6
├── research-engineering/      # created in Stage 7
└── tools/                     # repository health checks
    ├── check_all.py           # run this before committing any .md change
    ├── check_links.py         # every relative link resolves
    ├── markdown_audit.py      # tables, fences, headings, encoding, whitespace
    ├── find_split_math.py     # inline math that would render as raw $
    └── check_latex.py         # LaTeX environments MathJax actually supports
```

**Before committing any Markdown change:**

```bash
python tools/check_all.py
```

Most rendering defects are invisible in the raw file and only appear on the rendered page — a
table row with the wrong number of cells stops the whole table rendering, and an inline math
span split across a line break shows as raw dollar signs. The checks catch both.

> Directories are created **when they are first needed**, so the tree always reflects real work
> rather than an empty promise. This is deliberate.

---

## Principles this repository follows

1. **Derive, do not memorise.** Every important formula in these notes is built from simpler
   ideas, and the assumptions it depends on are stated explicitly.
2. **Distinguish claim from evidence.** When a claim is mine, it is marked as interpretation. When a
   result is established, it is marked as fact. Open questions are marked as open.
3. **No invented citations.** Every entry in [`references.md`](references.md) was checked to exist.
4. **Correct in place, and record the correction.** When an earlier note is wrong, it gets fixed and
   the fix is explained — including in the commit message — rather than quietly overwritten.
5. **Show the work.** The reasoning is the learning. Answers without reasoning are not evidence of
   understanding.

---

## Current status

**Stage 0 — Orientation and diagnostic.** In progress.

- Lesson 00 (the Introduction) — written. **Not yet demonstrated unaided.**
- Lesson 01 (the nature of mathematical reasoning) — written. **Not yet demonstrated unaided.**
- Day 1 diagnostic — **issued, not yet returned.** This gates the *depth* of Stage 1, but it does
  not block Stage 2 (programming), which runs in parallel by design.
- The learning mechanism itself was rebuilt on 20 October 2026 — see
  [`curriculum/learning-system.md`](curriculum/learning-system.md) and the Session 1b log in
  [`curriculum/progress.md`](curriculum/progress.md).

**Next:** read [`curriculum/hard-parts.md`](curriculum/hard-parts.md), then attempt Lesson 00
Session A with the note closed. In parallel, the **programming environment is ready** — run
`programming/check_env.py` to verify it, and see
[`programming/src/stage-02/README.md`](programming/src/stage-02/README.md) for the first task.

**Pacing:** 3–5 hours per week, one concept per session. Lesson 00 runs as **three sessions**
(A, B, C). See the pacing table in [`curriculum/roadmap.md`](curriculum/roadmap.md).

Last updated: 20 October 2026
