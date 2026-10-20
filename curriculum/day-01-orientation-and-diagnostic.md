# Stage 0 — Orientation and Diagnostic

**Purpose:** establish what AI, ML, and research engineering actually are; understand how
mathematical reasoning, programming, and empirical evidence combine; locate the true starting
point.

**Status:** in progress. Two notes written, diagnostic outstanding.

**Last revised:** 20 October 2026

---

## 1. What this stage contains

| Piece | Where | Status |
|---|---|---|
| **The Introduction** — three sessions | [`foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md`](../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md) | written, **not yet demonstrated unaided** |
| **Lesson 01** — the nature of mathematical reasoning | [`foundations/mathematical-reasoning/lesson-01-the-nature-of-mathematical-reasoning.md`](../foundations/mathematical-reasoning/lesson-01-the-nature-of-mathematical-reasoning.md) | written, **not yet demonstrated unaided** |
| **The diagnostic** | [`assessments/day-01-diagnostic.md`](../assessments/day-01-diagnostic.md) | issued, **not yet returned** |
| **The trap register** | [`curriculum/hard-parts.md`](../curriculum/hard-parts.md) | written — **read it before Session A** |
| **The learning mechanism** | [`curriculum/learning-system.md`](../curriculum/learning-system.md) | written |

---

## 2. The three sessions of Lesson 00

Lesson 00 is one note but **three sessions**, because the pace is 3–5 hours a week and one
concept per session. Each session has its own objectives, recall questions, and exercises.

```
  SESSION A  Orientation: what this field is          ← week 1
      │         intelligence · AI/ML/DL · common misconceptions
      ▼
  SESSION B  Learning from data: the core idea        ← week 2
      │         the core sentence · the 8-step chain · the running example
      ▼
  SESSION C  Doing research: pipeline, roles, traps   ← week 3
                the 11-step pipeline · the 3 roles · the researcher's week
                the scientific method · the traps ahead
```

**The rule for each session:** read only up to the next marker → do the recall questions with the
note closed → do the exercises. Production, not recognition.

**Before Session A:** read [`curriculum/hard-parts.md`](../curriculum/hard-parts.md) in full. It
is 20 minutes that will save you weeks.

---

## 3. Why the Introduction was rewritten

The original Session 1 (20 October 2026) established the repository, the mastery ladder, and
Lesson 01. A review of those notes for *depth* found them conceptually strong but structurally
incomplete in one specific, nameable way:

> **The notes had no "before."**

| Finding | Fix |
|---|---|
| Notes used concepts not yet taught, with no flag. Lesson 01 declared *"Prerequisites: None"* while using functions, distributions, gradient descent, and $L$-smoothness. | Mandatory *"What was there before"* section; forward references now flagged inline; new table in [`curriculum/prerequisites.md`](../curriculum/prerequisites.md) |
| Lesson 01 opened with the most abstract possible entry point for someone with an IT background. | Lesson 00 opens with a concrete object instead: a program that computes the answer vs a program that learns it. |
| Each stage was a separate subject. | One running example — a text topic classifier — carried through all eight stages. |
| Depth was conceptual, not procedural. 592 lines read as substantial, but after Lesson 01 you could *understand* a great deal and *do* almost nothing new. | The four tests of depth in [`curriculum/seniorprompt.md`](../curriculum/seniorprompt.md) §2. Every lesson now needs a worked example, a derivation, and a stated boundary. |
| Stage 0 was incomplete: no operational definition of intelligence, no project pipeline, no account of a researcher's actual week. | All four written up in Lesson 00. |
| The hard parts were only discoverable by hitting them. | [`curriculum/hard-parts.md`](../curriculum/hard-parts.md) — 18 traps, in advance, with diagnosis and fix. |

The full account is in the **Session 1b** entry of the session log in
[`curriculum/progress.md`](../curriculum/progress.md).

---

## 4. The diagnostic

**Instrument:** [`assessments/day-01-diagnostic.md`](../assessments/day-01-diagnostic.md)

| Part | Covers | Status |
|---|---|---|
| A | Arithmetic and algebra; functions; matrices; derivatives; probability; interpreting accuracy | Issued |
| B | Python function writing; complexity; parallel cost and its assumptions | Issued |
| C | Programming vs learning; evaluating a model; hypothesis and falsification; limits of computation | Issued |

**What the diagnostic is for.** It locates the starting point so that Stage 1 can be
*personalised* — which branches to enter, which to skip, how deep to go on probability (the
branch most likely to be skipped and the one that matters most).

**What the diagnostic is NOT for.** It is not a grade, and a bad result costs nothing. "I don't
know" is a legitimate and *useful* answer: it tells us exactly where to intervene.

**What it does not block.** Stage 2 (programming) runs in parallel with Stage 1 by design, so the
diagnostic does not block you from starting to code. It only shapes the mathematics.

---

## 5. What happens after the diagnostic

1. **Evaluate** the responses against the rubric — correctness, reasoning, assumptions,
   precision, transfer, calibration.
2. **Probe** correct answers by changing the problem or asking for justification, to separate
   understanding from recall.
3. **Diagnose** incorrect answers precisely — where the reasoning broke — and give a chance to
   repair it.
4. **Rewrite** [`curriculum/roadmap.md`](../curriculum/roadmap.md) as a *personalised* plan
   against the actual starting point, and record the starting point in
   [`curriculum/progress.md`](../curriculum/progress.md).
5. **Issue Lesson 01 revisited** with Lesson 00 in place, then **Stage 2 — real programming**.

---

## 6. Exit criteria for Stage 0

- [ ] Can explain, in own words, the difference between AI, ML, and deep learning.
- [ ] Can explain the difference between AI application development, ML engineering, and AI
      research.
- [ ] Can describe the scientific method as it applies to building and evaluating a model.
- [ ] Can state what "learning from data" means in terms of a program, with no jargon.
- [ ] Can name the eight-step chain from "relationship in the world" to "model", and say which
      steps are human choices.
- [ ] Can list the eleven steps of an ML project pipeline, and name the three most-skipped.
- [ ] Diagnostic completed and a personalised starting point recorded.

**Note the bar.** These are demonstrated, not felt. "Can explain" means you said it, unprompted,
in your own words, and can say where the explanation stops working. See
[`curriculum/learning-system.md`](../curriculum/learning-system.md) §1.

---

## 7. Open questions

- **The diagnostic is still outstanding.** It gates the *depth* of Stage 1, not the start of it.
- **Weekly time budget:** 3–5 hours, one concept per session. Pacing only — the content is
  unchanged.
- **GPU or paid tools:** not needed. Stages 0–3 are designed to run on a normal laptop, and the
  programming environment is set up (see [`programming/README.md`](../programming/README.md)).

---

## 8. Where to go next

1. Read [`curriculum/hard-parts.md`](../curriculum/hard-parts.md) in full.
2. Attempt Lesson 00 **Session A** — §A1 to §A5, then the Session A recall questions and
   exercises, with the note closed.
3. Return the diagnostic, Parts A, B, and C.
4. Meanwhile: set up the programming environment
   ([`programming/README.md`](../programming/README.md)) — this is independent of the
   diagnostic and unblocks Stage 2.

---

**Related:** [`curriculum/roadmap.md`](../curriculum/roadmap.md) ·
[`curriculum/progress.md`](../curriculum/progress.md) ·
[`curriculum/learning-system.md`](../curriculum/learning-system.md) ·
[`curriculum/hard-parts.md`](../curriculum/hard-parts.md) ·
[`curriculum/seniorprompt.md`](../curriculum/seniorprompt.md)
