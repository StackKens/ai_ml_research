# Session 1 — Orientation, Repository Setup, and Diagnostic

**Date:** 20 October 2026 (Day 1)
**Stage:** 0 — Orientation and Diagnostic
**Companion files:** [`assessments/day-01-diagnostic.md`](../assessments/day-01-diagnostic.md) ·
[`foundations/mathematical-reasoning/lesson-01-the-nature-of-mathematical-reasoning.md`](../foundations/mathematical-reasoning/lesson-01-the-nature-of-mathematical-reasoning.md)

---

## 1. Session objective

Three things, in this order:

1. Establish the working repository, its conventions, and how mastery will be measured.
2. Locate the true starting point via a diagnostic that produces evidence rather than impressions.
3. Begin the first lesson.

## 2. What we are working toward

The destination is not "someone who knows about AI". It is **a competent AI/ML Research Engineer**:
someone who can

- analyse a system and say precisely what it does and does not do,
- implement an algorithm from a mathematical specification,
- evaluate it with metrics that actually answer the question at hand,
- investigate its limitations rather than guess at them,
- reproduce published results and explain discrepancies,
- and eventually contribute to research.

The last item is the point of the others. Everything before it exists to make it possible.

### The three roles, and how they differ

| Role | Optimises for | Typical deliverable | Failure mode |
|---|---|---|---|
| **AI application development** | A working product, on time, within a spec | A deployed system | Solving the wrong problem well |
| **ML engineering** | A reliable, reproducible, well-engineered ML system | A maintained pipeline | Sophistication without rigour; silent fragility |
| **AI research** | A new or better-understood result | A finding, a method, a critical analysis | Novelty without evidence |

These overlap in practice — most people work across them — but the *standards of proof* differ.
Application work can succeed on a good demo. Research cannot: an AI research claim that is not
backed by controlled evidence and a stated uncertainty is not a result. The purpose of the
foundational stages is to install the standards of proof before the habits of shipping are learned.

### Why the order is foundations-first

The temptation is to jump to building something. The reason not to is not conservatism; it is
economic. A neural network that fails to train is a mystery without the mathematics. With it, it
is a diagnosable condition with a known set of causes. **Every hour spent understanding the
foundations is repaid in every hour spent afterwards.** A curriculum that front-loads the exciting
material usually produces someone who can copy tutorials and cannot debug them.

## 3. How mastery is measured

Mastery is **not** measured by reading, watching, or even by recognising a correct answer. It is
measured by **evidence of independent performance**.

### The six-level ladder

| Level | Name | Evidence required |
|---|---|---|
| 0 | Not started | — |
| 1 | Introduced | Encountered and defined |
| 2 | Developing understanding | Explains parts of it with prompting |
| 3 | Can explain independently | Explains correctly in own words, unprompted, including the boundaries of the explanation |
| 4 | Can solve unfamiliar problems | Solves new problems of the same kind, not just recognised ones |
| 5 | Can derive or implement independently | Derives from first principles, or implements from a specification |
| 6 | Can critique and apply in research contexts | Identifies when a method is inappropriate and justifies the decision |

The full tracker is [`curriculum/progress.md`](progress.md).

### The rules of evidence

- **A correct answer is not proof of understanding.** It is a signal. To convert it into evidence,
  I will change the problem, or ask you to justify the answer, or ask where it breaks.
- **An incorrect answer is not a verdict on ability.** It is a precise location of a gap — and gaps
  are locatable, therefore fixable.
- **"I don't know" is honest and useful.** Guessing is neither, and it wastes a session.
- **The standard does not drop because a topic is hard.** It drops because a topic is *not yet
  needed* — and that distinction is stated explicitly, so you always know which you are in.

### Per-stage exit criteria

Each stage in [`curriculum/roadmap.md`](roadmap.md) has explicit exit criteria. A stage is complete
when its criteria are met — not when a week has passed, and not when a lesson has been read.

## 4. Repository established

| Item | Value |
|---|---|
| Local path | `C:\Users\akwes\Desktop\ml-research` |
| Remote | `git@github.com:StackKens/ai_ml_research` |
| Branch | `main` |
| Structure | `curriculum/`, `assessments/`, `foundations/`, `exercises/`, `glossary.md`, `references.md` |
| Conventions | [`curriculum/conventions.md`](conventions.md) |

Notes are the durable artefact, not the chat transcript. Every substantial lesson ends with a
complete, polished Markdown file — not an outline, not bullet points.

## 5. The first lesson: the nature of mathematical reasoning

Full note:
[`foundations/mathematical-reasoning/lesson-01-the-nature-of-mathematical-reasoning.md`](../foundations/mathematical-reasoning/lesson-01-the-nature-of-mathematical-reasoning.md)

Summary of what it established:

1. The taxonomy of mathematical statement: **definition** (stipulated meaning), **axiom**
   (assumed), **theorem** (proven, and always conditional), **model** (deliberate approximation).
   Most confusion in ML comes from accepting a claim of the wrong type.
2. **Expected value** $\mathbb{E}[X]$ is a property of a distribution. **Empirical mean** $\bar{X}$
   is a computation on a sample. They are different objects, connected only *conditionally* by the
   law of large numbers — whose hypotheses (i.i.d., independent, finite second moment, fixed
   distribution) are exactly the things real datasets violate.
3. This maps directly onto ML: training loss is an empirical mean, the objective you care about is
   an expected value, and the **test set exists** to estimate the latter independently.
4. Error decomposes into **approximation**, **estimation**, and **optimisation** error — three
   problems with three different fixes.
5. A **loss function** is a modelling decision, not a formatting choice. Squared error prefers the
   mean; absolute error prefers the median; the same data, different answers, because a different
   question is being asked.

### The one sentence to carry away

> **A theorem tells you what must be true given your assumptions; an experiment tells you whether
> your assumptions hold. A researcher needs both.**

## 6. Diagnostic issued

Instrument: [`assessments/day-01-diagnostic.md`](../assessments/day-01-diagnostic.md)

| Part | Covers | Status |
|---|---|---|
| A | Arithmetic and algebra; functions; matrices; derivatives; probability; interpreting accuracy | Issued in session |
| B | Python function writing; complexity; parallel cost and its assumptions | Issued in session |
| C | Programming vs learning; evaluating a model; hypothesis and falsification; limits of computation | Issued in session |

Answers are written into the answer sheet in the instrument, with reasoning shown. Working is
required; the reasoning is what is being assessed.

## 7. What happens after the diagnostic

1. Evaluate responses against the rubric: correctness, reasoning, assumptions, precision, transfer,
   calibration.
2. **Probe** correct answers by changing the problem or asking for justification — to separate
   understanding from recall.
3. **Diagnose** incorrect answers precisely: where the reasoning broke, then a chance to repair it.
4. Rewrite [`curriculum/roadmap.md`](roadmap.md) as a *personalised* plan against the actual
   starting point, and record the starting point in [`curriculum/progress.md`](progress.md).
5. Issue **Lesson 02**: functions and variables — the precise meaning of "learning from data", and
   how a function is the object that machine learning actually manipulates.

## 8. Open questions and things left undone

- ~~**Push access.**~~ **Resolved.** An ed25519 SSH key was generated and registered with the
  GitHub account. `git push -u origin main` succeeded; local `HEAD` and `origin/main` both resolve
  to `1bec67c`. The repository is now a genuine remote-backed archive, not a local folder.
- **Long-term time budget.** How much time per week you can sustain affects the *pacing* of the
  roadmap, not its content. Worth revisiting after the first few sessions.

## 9. Learning log

- **Covered:** orientation, the three professional roles, the mastery ladder and rules of
  evidence, repository conventions, and Lesson 01.
- **Demonstrated:** *(pending diagnostic).*
- **Uncertain:** actual level in algebra, linear algebra, probability, and programming.
- **Next:** collect the diagnostic; personalise Stage 1; begin Lesson 02.
