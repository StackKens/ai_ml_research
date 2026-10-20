# THE LEARNING SYSTEM: How Learning Actually Happens Here

**Purpose:** this file defines the *mechanism* of learning in this repository. The
[`roadmap.md`](roadmap.md) says **what** to learn and in what order. This file says **how you
actually go from "read something" to "can do it"**, and how we make sure it happened.

**Why this file exists:** a curriculum without a mechanism is a list of books. The mechanism is
the part that makes the difference between a person who read about eigenvalues and a person who
can compute one.

**Last revised:** 20 October 2026

---

## 1. The core idea: four states, and you only move forward on evidence

Everything in this repository is built on one rule:

> **Your state only changes when you produce something. Never when you read something.**

A concept passes through four states, and you can only enter the next one by *doing*:

```
   ┌──────────┐   read the note      ┌────────────┐
   │ UNKNOWN  │ ───────────────────► │  EXPOSED   │
   └──────────┘                      └─────┬──────┘
                                            │  you explain it in your own words
                                            │  with no notes
                                            ▼
                                    ┌────────────┐
                                    │ UNDERstood│
                                    │  (Level 3) │
                                    └─────┬──────┘
                                          │  you solve a NEW problem
                                          │  of the same kind
                                          ▼
                                    ┌────────────┐
                                    │  ABLE     │
                                    │ (Level 4-5)│
                                    └─────┬──────┘
                                          │  you say where it breaks
                                          │  and use it to make a decision
                                          ▼
                                    ┌────────────┐
                                    │  OWNED    │
                                    │ (Level 6) │
                                    └────────────┘
```

**The critical difference between EXPOSED and UNDERSTOOD:** the first is a feeling, the second
is a demonstration. You do not get to self-report the second. I check it, usually by changing
the problem.

### 1.1 The four tests, restated

From [`seniorprompt.md` §2](seniorprompt.md). These are the only things that count:

| Test | Evidence |
|---|---|
| **Rebuild** | Reconstruct it from something simpler, with no notes |
| **Transfer** | Solve a new problem of the same kind, not a seen one |
| **Bound** | Say where it stops working, and what breaks without the assumption |
| **Use** | Build or operate something with it |

---

## 2. The session loop

One session = one coherent concept, one note, one commit. Not three concepts.

```
┌──────────────────────────────────────────────────────────────────┐
│ 0. ORIENT (2 min)                                                │
│    - What did you produce last time? (not: what did you read)     │
│    - What is today's one concept?                                │
│    - What must be true before it can be learned?                 │
├──────────────────────────────────────────────────────────────────┤
│ 1. TEACH                                                        │
│    - Motivation: what breaks without this?                       │
│    - Plain meaning, then the formal version, then the trap       │
│    - "What was there before this" — the motivating gap            │
│    - Worked example with real numbers, every step shown          │
│    - Boundary: where it stops working                             │
├──────────────────────────────────────────────────────────────────┤
│ 2. PROVE  ← the part that matters                                │
│    - You produce something. With the note closed.                 │
│    - Not a multiple choice. Not recognition. A construction.      │
│    - If wrong: I find the exact step where it broke, you retry.   │
│    - If right: I probe it (change the numbers, change the setting,│
│      ask "why?"). A lucky answer and a real answer look the same. │
├──────────────────────────────────────────────────────────────────┤
│ 3. CONNECT                                                       │
│    - Where does this sit in the running example?                 │
│    - What does it unlock?                                        │
│    - Does it change any earlier belief?                          │
├──────────────────────────────────────────────────────────────────┤
│ 4. PRODUCE                                                       │
│    - The polished note. Written for someone in 5 years.          │
│    - I write it. You do not "review" it — you read it later.     │
├──────────────────────────────────────────────────────────────────� │
│ 5. RECORD                                                        │
│    - Mastery table updated (with evidence, not vibes)            │
│    - Session log entry                                           │
│    - Error log: what went wrong and the diagnosis                │
│    - Review schedule: 1 week / 1 month / 3 months                 │
│    - Next lesson named                                           │
├──────────────────────────────────────────────────────────────────┤
│ 6. COMMIT                                                        │
│    - One logical change. Meaningful message. Per conventions.md. │
└──────────────────────────────────────────────────────────────────┘
```

**Hard rule:** a session that ends without step 2 (you produced something) is not a session. It
was a lecture. If a session is going badly, we cut scope — we do not cut step 2.

### 2.1 If the concept turns out to need something you do not have

**We repair the gap first.** We do not build on a hole. The gap gets its own short lesson, and
it is recorded in `prerequisites.md` as *closed* with a date.

This is the single most important difference between this and a tutorial. A tutorial pushes
forward and leaves you with a broken foundation that shows up as a mysterious bug three
months later.

---

## 3. The running example: one problem, carried through the whole journey

**This is the main structural change to the curriculum.** Until now, each stage was a separate
subject. Now there is one thread that runs through all of them.

### 3.1 The problem

> **Classify a short piece of text into one of a few topics — then, by Stage 6, build the small
> transformer that does it.**

Given a headline, a review, or a support ticket, decide which of `sports`, `politics`,
`technology`, `health` it belongs to.

**Why this one.** It is the shape of the job people actually do — document routing, moderation,
tagging, support triage, spam filtering. It runs on a laptop. Every stage attaches to it
naturally: a bag-of-words model *is* a matrix (1C), the class scores *are* probabilities (1D),
the loss *is* cross-entropy (1E), and the whole thing ends at a transformer (Stage 6). And the
metric trap is at its sharpest, because topic datasets are imbalanced and accuracy lies.

**The tiny worked example**, used in the early stages so that nothing is hidden:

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

Three documents, four words, one matrix you can check on your fingers. Everything in Stages 1A
to 1E happens on this, and it is deliberately small enough that no step is hidden.

**Swapping it out later is cheap.** The thread is a table, not something baked into the lessons.
One edit per row, not a rewrite.

### 3.2 The thread across every stage

| Stage | The same problem, one layer deeper |
|---|---|
| **0 — Orientation** | What is a label? A classifier? Why this is a *learning* problem and not a programming problem: you cannot write rules for "is this text about sports?" |
| **1A — Algebra** | Counting words. Vocabulary size, document frequency. The mean of a set of counts, by hand. The three documents above |
| **1B — Calculus** | A class score as a *function* of a weight. Where is the minimum? Derivative, set to zero, solve. You have now done gradient descent by hand |
| **1C — Linear algebra** | A document is a **vector**; the corpus is a **matrix**. Matrix multiplication is literally "score each word by its weight". Least squares on that matrix |
| **1D — Probability** | Class scores become probabilities. The confusion matrix. Why accuracy lies on imbalanced classes. $P(\text{topic} \mid \text{text})$ vs $P(\text{text} \mid \text{topic})$ |
| **1E — Discrete maths & info** | Entropy of a label distribution. Cross-entropy. Why the loss is a log at all. Information gain |
| **2 — Python** | Write a **tokeniser** and a **bag-of-words counter** yourself. Build the matrix in code. **Check it against the by-hand matrix above** — that check is the lesson |
| **3 — ML foundations** | Real dataset. Split. Baseline: always predict the most common class. Logistic regression. Unigrams vs bigrams. Overfitting. Find a leak on purpose. Accuracy vs precision/recall vs F1 |
| **4 — Deep learning** | A small MLP on the same bag-of-words, then a **learned embedding table** — which is a matrix you train. Watch the loss curve. Debug a divergence from first principles |
| **5 — PyTorch** | The same model in PyTorch. Checkpoints, a real experiment log, a test that catches a real bug |
| **6 — Modern AI** | Proper subword tokenisation, pre-trained embeddings, attention, **a small transformer you write yourself**, then fine-tune a small pre-trained model |
| **7 — Research** | A real hypothesis: *"Does a fine-tuned transformer beat a TF-IDF baseline on this dataset?"* Ablate: attention on/off, embeddings frozen/trained, unigram vs bigram. Report honestly, including the parts that fail |

### 3.3 Why this works

1. **Continuity.** Every stage has a home. Nothing floats.
2. **Transfer is built in.** You keep re-meeting the same object at increasing depth, so the
   material is never *new* — only deeper.
3. **It makes dependencies visible.** When linear algebra feels abstract, it is because you have
   never used a matrix for anything. Here you use it to score words.
4. **It makes "what came before" automatic.** You always know where you are.
5. **It produces artifacts.** By Stage 7 you have a real repository of real experiments.
6. **It is ML-native.** Every stage is doing something a working ML engineer does daily.

**Rule:** every lesson must locate itself in the thread. If a lesson cannot be connected to the
running example, that is a sign the lesson is missing something.

### 3.4 Pacing: 3–5 hours per week

One solid session per week. The consequence is not less content — it is **one concept per
session, and the session is never cut at the "Produce" step.**

| Block | Minutes |
|---|---|
| Orient + spaced review | 5 |
| Teach one concept | 40 |
| **Produce** (you build or derive something, note closed) | 60 |
| Write the polished note | 25 |
| Record (mastery, log, error log, next lesson) | 10 |
| Commit | 5 |

**Rules that follow from the budget:**

- One concept per session. Two means neither is learned.
- Exercises are trimmed to **2–3 per level**; the full set stays in the note as the extended
  track.
- If time runs short, cut the note, never the Produce step.
- Stage 1 mathematics and Stage 2 programming **alternate week by week** rather than running
  as two parallel tracks. At 3–5 hours, two tracks means both get starved.
- Spaced review is part of the teach block, not extra. 15 minutes at the start of the session.
- A backlog is a failure mode. Two sessions in a week is good. Three in a week is a week where
  nothing was learned properly.

---

## 4. The mandatory note structure

Every substantial note has these headers. Not as a template to fill — as a checklist of what
must be *answered*.

| Header | Must answer |
|---|---|
| **Status / date** | Which stage, which session, first pass or revised |
| **Learning objectives** | What you will be able to do afterwards, in verbs |
| **Prerequisites** | What you must already have, *linked*. If this is "none", say why |
| **What was there before** | The prior state of your mind, and the gap this fills |
| **Why this exists** | What breaks without it. The concrete failure. |
| **The idea, plainly** | Plain meaning → formal version → the trap |
| **How it works** | The mechanism, with every intermediate step shown |
| **Worked examples** | Real numbers, all steps. At least one you can redo with a pencil. |
| **Where it breaks** | Boundary conditions, counterexamples, the assumptions and what each buys |
| **The running example** | Where this sits in the text-topic-classification thread |
| **Common mistakes** | What people get wrong, why it seems reasonable, how to spot it |
| **Connections** | Backward links and forward links |
| **Summary** | The essential ideas, in a form you could revise from |
| **Key terminology** | Terms, with links to the glossary |
| **Active recall** | Questions requiring *production*, not recognition |
| **Exercises** | Increasing difficulty, marked by level |
| **Further reading** | Verified sources, with *why this one* and *which sections* |
| **Before moving on** | A checklist you must actually satisfy |

**The two new mandatory sections** (compared to the old structure) are:

- **"What was there before"** — because the missing link you identified.
- **"Where it breaks"** — because a concept without a boundary is a slogan.

---

## 5. The evidence chain: from concept to mastery claim

Nothing enters the mastery table without a chain. The chain is written in the session log.

```
  concept named in a note
        ↓
  an exercise that tests it            (written at the same time as the note)
        ↓
  you attempt the exercise             (in session, with the note closed)
        ↓
  I grade it on: correctness · reasoning · assumptions · precision · transfer · calibration
        ↓
  if wrong → precise diagnosis of where the reasoning broke → you retry
        ↓
  if right → I probe (change numbers / change setting / ask "why")
        ↓
  outcome recorded in progress.md with the level and the evidence
```

### 5.1 What gets written in the mastery table

Not a level alone. The **evidence** column must cite something specific:

| Level | Evidence column must contain |
|---|---|
| 1 | "Introduced in Lesson NN" |
| 2 | "Explained §X of Lesson NN with prompting" |
| 3 | "Explained the E[X] vs X̄ distinction unaided, 2026-10-21" |
| 4 | "Solved new problem: sampling without replacement, 2026-10-24" |
| 5 | "Derived the least-squares normal equations by hand, 2026-11-02" |
| 6 | "Identified the test-set contamination risk in our own protocol, 2026-11-20" |

If you cannot write the evidence sentence, you are not at that level.

### 5.2 The error log

A standing section in [`progress.md`](progress.md). Every wrong answer, with:

- **What I got wrong**
- **Where the reasoning broke** (the exact step)
- **Why it seemed reasonable at the time**
- **The corrected version**
- **The rule to remember it by**

This is the most valuable part of the repository, long term, because it is the only record of
your actual failure modes. Most learners never write this down, and therefore repeat the same
mistakes for years.

---

## 6. Spaced review

Mastery decays. The [`progress.md`](progress.md) review table exists and is currently empty.
It gets filled every time a topic reaches level 3 or above.

| When | Duration | What it is |
|---|---|---|
| +1 week | 10 min | 3 recall questions, one of them from a *different* lesson |
| +1 month | 20 min | One new problem of the same kind, plus: what have you forgotten? |
| +3 months | 30 min | Use it in the running example at its current level. Explain it to me cold. |

**Review is not re-reading.** Re-reading feels productive and is worth almost nothing. A review
that does not require production is not a review.

---

## 7. The concept ledger

The [`glossary.md`](../glossary.md) is a **lookup** — alphabetical, one term, one definition. It
is not a map.

A second view is needed: for each concept, where it was **introduced**, where it is **used**,
and where it **comes back**. That is the map of your knowledge, and it is how you see that you
have a hole.

The ledger is maintained as a table in this file (below) and grows one row per concept. When a
concept is used for the fourth time, it becomes a candidate for the "used in unfamiliar
clothing" test.

| Concept | Introduced | Used in | Returns at |
|---|---|---|---|
| Definition / axiom / theorem / model | Lesson 01 | | |
| $\mathbb{E}[X]$ vs $\bar{X}$ | Lesson 01 | | |
| Approx / estimation / optimisation error | Lesson 01 | | |
| Loss as a modelling decision | Lesson 01 | | |
| Function, domain, range | Lesson 02 (planned) | | |
| Derivative | Lesson 03 (planned) | | |
| Matrix / vector / shape | Lesson 04 (planned) | | |
| Probability, conditional probability | Stage 1D | | |
| Train / val / test split | Stage 3 | | |
| Overfitting, bias–variance | Stage 3 | | |
| Gradient descent | Stage 3/4 | | |
| Chain rule | Stage 1B | | |
| Floating point and NaN | Stage 2 | | |
| Leakage | Stage 3 | | |

---

## 8. The gate: no moving past a hole

**The rule:** if a lesson's prerequisite is not met, we repair it before the lesson. A gap in a
foundation is not a minor inconvenience — it is a defect that will resurface as a
mysterious bug much later, when you have forgotten it was ever a question.

**But the gate is not a wall.** It is a *narrowing*. The current gate is the diagnostic. Once
it is returned, we will know:
- Which Stage 1 branches to enter (or skip)
- Whether Stage 2 (programming) starts immediately in parallel, or needs a small foundation first
- How deep to go on probability, which is the branch most likely to be skipped and the one that
  matters most

**Deliberate exception:** Stage 2 (computation) runs **in parallel** with Stage 1 from Day 1.
Mathematics floats free of computation if you leave it alone too long. You can compute before
you can prove.

---

## 9. How you will know you are done with a stage

Not by a date. By the **exit criteria** in [`roadmap.md`](roadmap.md), each of which is
demonstrated, not felt. Concretely, a stage is done when:

1. Every exit criterion is demonstrated **in an exercise**, and the evidence is written in the
   mastery table.
2. The running example has been advanced to its next level.
3. The stage's concept ledger row is complete — every concept has at least one "returns at"
   entry in a later stage.
4. The error log for that stage is written up, and the patterns in it are named.

---

## 10. The physical working method

Because you are learning alone, the environment has to do some of the work.

| Tool | Use it for |
|---|---|
| **This repository** | The durable artefact. Notes, decisions, history. |
| **A scratch file per session** | Working space. Not polished. Deleted after the note is written. |
| **A real Python environment** | Every mathematical claim gets checked by code, from Stage 2 onward. |
| **A "dumb" exercise file** | A single file of problems with no solutions, for timed practice. |
| **A reading log** | One line per paper/blog post: claim, baseline, what would make me doubt it. |
| **A failures file** | Every experiment or exercise that did not work, with the diagnosis. |

**The checking rule, from Stage 2 onward:** *if you can write code that checks it, check it.*
The gap between "I believe this" and "I have verified this" is where most ML bugs live.

---

## 11. What this changes, concretely

| Before | After |
|---|---|
| Notes could use concepts not yet taught | Every note declares its prerequisites and links them; the ledger tracks use |
| Each stage standalone | One running example carried through all 8 stages |
| Reading counted as progress | Only production counts; the mastery table records evidence |
| Hard parts discovered by hitting them | [`hard-parts.md`](hard-parts.md) warns you in advance |
| No record of failures | A standing error log, and a failures file for experiments |
| Review was "reread the note" | Spaced review requires production on a new problem |
| Stage completion by calendar | Stage completion by demonstrated exit criteria |
| No "what was there before" | Mandatory section in every note |

---

**Related:** [`seniorprompt.md`](seniorprompt.md) · [`hard-parts.md`](hard-parts.md) ·
[`roadmap.md`](roadmap.md) · [`progress.md`](progress.md) · [`prerequisites.md`](prerequisites.md) ·
[`../conventions.md`](conventions.md)
