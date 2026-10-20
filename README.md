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

> **Predict the sale price of a house in Kampala, Uganda, from publicly listed features.**

Four houses are used throughout the early stages, in units of 100,000 UGX:

| House | Area (sqm) | Rooms | Price |
|---|---|---|---|
| A | 40 | 1 | 1 |
| B | 45 | 2 | 1 |
| C | 50 | 2 | 1 |
| D | 120 | 4 | 10 |

Mean = 3.25, median = 1. One outlier among ordinary cases — the most important pattern in real
data, and it teaches something at every stage.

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
├── programming/               # created in Stage 2
├── machine-learning/          # created in Stage 3
├── deep-learning/             # created in Stage 4
├── pytorch/                   # created in Stage 5
├── modern-ai/                 # created in Stage 6
└── research-engineering/      # created in Stage 7
```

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

**Next:** read [`curriculum/hard-parts.md`](curriculum/hard-parts.md), then attempt Lesson 00 §15
and §16 with the note closed, then return the diagnostic. After that, real programming (Stage 2)
with the four-house numbers as the first program.

Last updated: 20 October 2026
