# Progress Tracker and Learning Log

Two things live here: a **mastery tracker** (what I have actually demonstrated) and a **session log**
(what happened in each session, what I got wrong, what comes next).

**Principle:** reading a lesson is not mastering it. A topic only moves up the mastery ladder when
there is *evidence* — a derivation I did myself, an explanation I gave in my own words, or a
problem I solved that was not in the lesson.

**Last updated:** 20 October 2026

---

## Mastery ladder

| Level | Name | Evidence required |
|---|---|---|
| 0 | Not started | — |
| 1 | Introduced | Encountered and defined |
| 2 | Developing understanding | Can explain parts of it; needs prompting |
| 3 | Can explain independently | Explains correctly in own words, unprompted, including the limits of the explanation |
| 4 | Can solve unfamiliar problems | Solves new problems of the same kind, not just recalled ones |
| 5 | Can derive or implement independently | Derives from first principles, or implements from a specification |
| 6 | Can critique and apply in a research context | Identifies when a method is inappropriate, and justifies the decision |

---

## Mastery table

| Topic | Level | Evidence | Last touched |
|---|---|---|---|
| Mathematical reasoning (definitions, axioms, theorems, models) | 2 | Lesson 01 read; diagnostic pending | 2026-10-20 |
| Functions | 2 | Lesson 01; diagnostic pending | 2026-10-20 |
| Empirical mean vs expected value | 2 | Lesson 01; diagnostic pending | 2026-10-20 |
| Loss functions and what they encode | 1 | Lesson 01 | 2026-10-20 |
| AI / ML / deep learning distinction | 2 | Lesson 00 read; not yet demonstrated unprompted | 2026-10-20 |
| What "learning from data" means operationally | 2 | Lesson 00 read; not yet demonstrated unprompted | 2026-10-20 |
| The 8-step chain (world → model) | 2 | Lesson 00 read; not yet demonstrated unprompted | 2026-10-20 |
| The 11-step project pipeline | 1 | Lesson 00 read | 2026-10-20 |
| What "intelligence" means operationally | 1 | Lesson 00 read | 2026-10-20 |
| Roles: app dev / ML eng / research | 2 | Day 01 session; standards of proof stated, not yet demonstrated | 2026-10-20 |
| Scientific method applied to ML | 2 | Day 01 session; not yet demonstrated | 2026-10-20 |
| Algebra / arithmetic fluency | ? | Diagnostic pending | 2026-10-20 |
| Linear algebra | ? | Diagnostic pending | 2026-10-20 |
| Probability | ? | Diagnostic pending | 2026-10-20 |
| Programming (Python) | ? | Diagnostic pending | 2026-10-20 |
| Reproducibility discipline | 1 | Conventions + Lesson 00 §C3 | 2026-10-20 |
| Evaluating a model (metrics, baseline, leakage) | 1 | Lesson 00 §C1, §C3.2 | 2026-10-20 |
| Hypothesis and falsification | 1 | Day 01 + Lesson 00 §C4 | 2026-10-20 |
| Data leakage | 1 | Lesson 00 §C1, `hard-parts.md` A3 | 2026-10-20 |
| Cost of compute / experiment budgeting | 1 | `hard-parts.md` A8 | 2026-10-20 |

A `?` means **unknown, not assumed**. The diagnostic exists to replace those with evidence.

**Note on levels 1 and 2 here:** these are *exposure* levels. Under the rules in
[`learning-system.md`](learning-system.md), a topic only reaches level 3 when it has been
explained **unaided, in your own words, without notes**. The "not yet demonstrated unprompted"
entries above are deliberately honest: reading a lesson moves a topic to level 1–2, and no
further.

**The immediate next action** is to demonstrate Lesson 00's objectives unaided. That is the
diagnostic's Part C, plus the Session A recall questions in Lesson 00.

---

## Stage completion

| Stage | Status | Exit criteria met |
|---|---|---|
| 0 — Orientation and Diagnostic | In progress | — |
| 1 — Mathematical foundations | Not started | — |
| 2 — Computational foundations | Not started | — |
| 3 — Machine learning foundations | Not started | — |
| 4 — Deep learning foundations | Not started | — |
| 5 — PyTorch and research engineering | Not started | — |
| 6 — Advanced deep learning | Not started | — |
| 7 — AI research engineering | Not started | — |

---

## Session log

### Session 1 — 20 October 2026 — Orientation, repository setup, diagnostic issued

**Objective:** establish the working repository, define how mastery will be measured, and locate the
true starting point via a diagnostic.

**What was covered**
- Repository initialised, remote `git@github.com:StackKens/ai_ml_research` configured, structure and
  conventions established. SSH key generated and registered; first push to `origin/main`
  confirmed (local and remote both at `1bec67c`).
- Orientation: what AI/ML/research engineering are, and the distinction between application
  development, ML engineering, and research.
- How mastery is measured: a six-level ladder with required evidence, plus per-stage exit criteria.
- Lesson 01: the nature of mathematical reasoning — the four kinds of mathematical statement, and
  the distinction between an *expected value* and an *empirical mean* as the bridge to statistical
  learning.
- Diagnostic issued (Part A shown in session; Parts B and C to follow).

**What was demonstrated**
- *(To be completed from the diagnostic responses.)*

**Errors and corrections**
- None yet — first session.

**Open uncertainties**
- Actual level in algebra, linear algebra, probability, and programming: unknown until the
  diagnostic is returned.
- Whether a GPU or paid tool will be needed later: deferred; Stages 0–3 are designed to need
  neither.

**Next**
- Collect diagnostic responses (Parts A, B, C).
- Write the personalised Stage 1 plan against the actual starting point.
- Issue Lesson 02: functions, variables, and the precise meaning of "learning from data".

---

### Session 1b — 20 October 2026 — Curriculum restructure and gap analysis

**Objective:** review the existing notes for depth, identify what was missing, and rebuild the
learning mechanism before continuing.

**Trigger:** a deliberate review of the notes for *depth* — whether they explain **why**, **how**,
and **what came before**. The review found the notes conceptually strong but structurally
incomplete in a specific, nameable way.

**The diagnosis (see [`learning-system.md`](learning-system.md) for the full version)**

| Finding | Evidence | Fix |
|---|---|---|
| **No "before".** Notes use concepts that have not been taught yet. | Lesson 01 declares "Prerequisites: None" but uses $f_\theta$, distributions, gradient descent, $L$-smoothness, and Huber loss — functions are 1A/1B, calculus is 1B, probability is 1D. | Mandatory "What was there before" section; the concept ledger in `learning-system.md` §7 |
| **Meta before object.** Lesson 01 opens with the taxonomy of statement types — the most abstract possible entry point for someone with an IT background. | Lesson 01 §1 | Lesson 00 opens with a concrete object instead: a program that computes the answer vs a program that learns it |
| **No spine.** Each stage was a separate subject. | The roadmap drew a dependency graph, but dependency ≠ continuity | The Kampala house-price running example, carried through all eight stages |
| **Depth was conceptual, not procedural.** 592 lines read as substantial, but after Lesson 01 you could *understand* a great deal and *do* almost nothing new. | Lesson 01 has one fully worked numerical example (§6) | The four tests of depth in `seniorprompt.md` §2; every lesson now needs worked examples, a derivation, and a boundary |
| **Stage 0 was incomplete.** "What is intelligence", the full project pipeline, the daily work of a researcher, and the "what learning from data means operationally" were all absent from every note. | No note contains them | Lesson 00, written in full |
| **No advance warning of traps.** The hard parts were only discoverable by hitting them. | The traps are real and standard | `hard-parts.md` — 18 traps, in advance, with diagnosis and fix |

**What was produced**
- [`curriculum/seniorprompt.md`](seniorprompt.md) — the operational brief: the four tests of
  depth, the writing rules, the session protocol, the evidence standard. *(This file did not
  previously exist; only `master-prompt.md` did.)*
- [`curriculum/hard-parts.md`](hard-parts.md) — the register of traps, in five parts:
  ignored-until-expensive, conceptually hard, math traps, engineering traps, and traps in
  learning itself.
- [`curriculum/learning-system.md`](learning-system.md) — the mechanism: the four states of
  knowing, the session loop, the running example, the mandatory note structure, the evidence
  chain, the error log, spaced review, the concept ledger, and the gate.
- [`foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md`](../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md)
  — the completed Introduction: operational definition of intelligence, AI/ML/DL with worked
  examples, "learning from data" as a program, the eight-step chain, the eleven-step project
  pipeline, the three roles, the researcher's week, the metric trap, common misconceptions, and
  a preview of the traps ahead.
- Updated `roadmap.md` (running example, design principle 6 and 7, expanded Stage 0 exit
  criteria), `progress.md` (mastery table, this log, error log, review schedule), and
  `README.md` (directory map, navigation table).

**What was demonstrated**
- *(Still pending. The diagnostic has not been returned, and the Lesson 00 recall questions have
  not been attempted unaided.)*

**Errors and corrections**
- **Structural error, corrected:** Lesson 01 used concepts scheduled for Stages 1B and 1D without
  flagging it. Not rewritten — it is a good note — but now covered by the "What was there before"
  convention and the concept ledger, and Lesson 00 is placed *before* it to supply the missing
  map. The dependency remains a deliberate one: it is flagged in the ledger rather than hidden.
- **Cosmetic:** the `README.md` directory map still showed the old `ai_ml_research/` tree and
  omitted the new Stage 0 files. Corrected in this session.

**Open uncertainties**
- Diagnostic still outstanding. It now gates *depth* decisions in Stage 1, but it does **not**
  block Stage 2 (programming), which runs in parallel by design.
- Weekly time budget: **now known — 3–5 hours per week.** See the pacing table in
  [`roadmap.md`](roadmap.md). One concept per session; the session is never cut at the
  "Produce" step; Stage 1 and Stage 2 alternate week by week rather than running as two
  parallel tracks.

**Decision — the running example was changed**
- The original spine was **Kampala house prices** (regression, borrowed from Lesson 01's own
  example). It was replaced with a **text topic classifier** — classifying a short document
  into `sports` / `politics` / `technology` / `health` — on the grounds that it is more
  ML-native, runs on a laptop with no GPU until Stage 6, and attaches to every stage
  naturally: a bag-of-words model *is* a matrix (1C), the class scores *are* probabilities
  (1D), the loss *is* cross-entropy (1E), and the course ends at a transformer (Stage 6).
- The early-stage worked example is now **three documents and four words** (d1, d2, d3), so
  nothing is hidden. It carries two facts forward: the matrix is 4/12 non-zero (real text is
  ~99% empty), and "always predict sports" already scores 67% (the metric trap, live).
- Lesson 01 was **not** rewritten. It keeps its house-price example because the subject there
  is the general idea of a loss function, and prices give the cleanest arithmetic. A short
  "Where this sits in the running example" section was added instead, pointing forward to
  Stage 1E where the thread meets cross-entropy.
- Swapping again later is cheap: the thread is a table, one edit per row.

**Next**
- Read `hard-parts.md` in full.
- Attempt Lesson 00 **Session A** (read §A1–§A5, then the Session A recall questions and
  exercises) **with the note closed**. This is
  the first real evidence in the repository, and it is the first chance to check whether the
  structure works.
- Return the diagnostic (Parts A, B, C) so Stage 1 can be personalised.
- Then: **Lesson 01 re-visited** with Lesson 00 in place, followed by **Stage 2 — real
  programming**, with the three-document bag-of-words matrix as the first program: write a
  tokeniser and a word counter yourself, then check the code against the matrix built by hand.

---

## Error log

Every wrong answer, with the diagnosis. This is the most valuable table in the repository over
time, because it is the only record of *your* actual failure modes. Most learners never write
this down, and therefore repeat the same mistakes for years.

| Date | What I got wrong | Where the reasoning broke | Why it seemed reasonable | Corrected version | Rule to remember it by |
|---|---|---|---|---|---|
| | | | | | |

*(To be filled from the diagnostic and from every session.)*

---

## Revision schedule

Spaced revision is scheduled here, not in the moment. When a topic is first mastered, log it below
with a review date at roughly 1 week, 1 month, and 3 months.

**Review is not re-reading.** Re-reading feels productive and is worth almost nothing. Each review
requires production: a recall question, a *new* problem, or a use in the running example.

| Topic | Mastered on | Revise (+1w) | Revise (+1m) | Revise (+3m) |
|---|---|---|---|---|
| Expected value vs empirical mean | | | | |
| Approx / estimation / optimisation error | | | | |
| The 8-step chain (world → model) | | | | |
| "Learning from data" as a program | | | | |
| The 11-step project pipeline | | | | |
| AI / ML / DL distinction | | | | |
| The three roles and their standards of proof | | | | |
| Hypothesis, experiment, and one-change-at-a-time | | | | |
