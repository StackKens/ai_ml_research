# Curriculum Roadmap

The plan for the journey from an Information Technology background to AI/ML Research Engineering.

**Status of this document:** provisional. It is revised after the Day 1 diagnostic (see
[`assessments/day-01-diagnostic.md`](../assessments/day-01-diagnostic.md)) and again after every
Stage 0 → Stage 1 transition, when the actual starting point is known.

**Last revised:** 20 October 2026

---

## How this document relates to the rest

| Document | What it holds |
|---|---|
| **This file** | *What* to learn, in what order, and the exit criteria for each stage |
| [`learning-system.md`](learning-system.md) | *How* learning happens here: the session loop, the spine, the evidence chain, spaced review |
| [`seniorprompt.md`](seniorprompt.md) | How I operate as your teacher: the four tests of depth, the note rules, the session protocol |
| [`hard-parts.md`](hard-parts.md) | The register of traps — what people get stuck on, and what they ignore |
| [`prerequisites.md`](prerequisites.md) | What unlocks what |
| [`progress.md`](progress.md) | Mastery table, session log, error log, review schedule |

**Read `hard-parts.md` before Lesson 01.** It is short and it will save you weeks.

---

## The running example

One problem is carried through **all eight stages**, so that each stage is a new *depth* on a
single object rather than a new and unrelated subject.

> **Predict the sale price of a house in Kampala, Uganda, from publicly listed features.**

| Stage | The thread |
|---|---|
| 0 | What a prediction is; why this is a *learning* problem and not a programming problem |
| 1A | Four prices: `1, 1, 1, 10`. Mean, median, MSE, MAE — by hand |
| 1B | Price as a function of a parameter. Find the minimum with calculus. Gradient descent, by hand |
| 1C | Add area and rooms. Each house is a row vector. Fit a line by least squares |
| 1D | Prices are random. Expected value vs empirical mean. How confident are we? |
| 1E | Bucket prices into ranges. Entropy of a price bucket |
| 2 | Write `mean`/`median`/`mse` yourself; check the by-hand numbers match the code |
| 3 | Real dataset. Split. Baseline. Linear regression. Overfitting. Leakage, on purpose |
| 4 | A small MLP. Watch the loss curve. Debug a divergence from first principles |
| 5 | The same model in PyTorch. Checkpoints, a real experiment log, a test that catches a bug |
| 6 | Listing descriptions as text. Embeddings. A small language model |
| 7 | A real hypothesis: *"Does a transformer on listing descriptions beat a TF-IDF baseline
| here?"* Ablate it honestly, including the parts that fail |

**Rule:** every lesson locates itself in this thread. A lesson that cannot be connected to it is
missing something.

---

## Design principles behind the ordering

1. **Mathematics before libraries.** A framework hides the mathematics. If the mathematics is not
   understood, the framework becomes a black box that can be used but not repaired, evaluated, or
   criticised.
2. **Computation alongside mathematics, not after it.** Learning to reason and learning to compute
   reinforce each other. From Day 1, code appears as a *demonstration of a mathematical idea*, not
   as an end in itself. **Stage 2 runs in parallel with Stage 1.**
3. **Each stage has exit criteria.** A stage is complete when the criteria are met, not when a
   calendar says so.
4. **Depth over breadth.** A small number of deeply understood concepts beats broad shallow
   coverage. The scope below can shrink; it should rarely expand.
5. **No expensive prerequisites.** No stage requires a GPU, paid software, or a fast machine.
   Conceptual work and small-scale computation are enough for Stages 0–3.
6. **The map before the detail.** You get the *shape* of a subject before its technique. Lesson
   00 is the map of the whole field; Lesson 01 is the map of mathematical reasoning. Technique
   comes after you know what the thing is for.
7. **No forward references without a flag.** A note may use a concept from a later stage, but it
   must link to where that concept is taught, and must say so where it is used.

---

## The dependency structure

```text
                        STAGE 0  Orientation & Diagnostic
                                   │
                                   ▼
        ┌────────────────────── STAGE 1 ──────────────────────┐
        │                                                       │
        │   1A Algebra & Mathematical Reasoning                │
        │        │                                              │
        │        ├──► 1B Functions & Calculus ──┐               │
        │        │        │                     │               │
        │        │        └──► 1C Linear Algebra┐│               │
        │        │                              ││               │
        │        └──► 1E Discrete Maths & Info Theory             │
        │                     │                ││               │
        │                     │                ││               │
        │                     └────► 1D Probability & Statistics ◄┘
        │                                     │                 │
        └─────────────────────────────────────┼─────────────────┘
                                              │
   STAGE 2  Computational Foundations ────────┤   (runs in PARALLEL with 1A from Day 1)
   (Python, NumPy, Git, reproducibility)       │
                                              ▼
        STAGE 3  Machine Learning Foundations
                     │
                     ▼
        STAGE 4  Deep Learning Foundations
                     │
                     ▼
        STAGE 5  PyTorch & Research Engineering Practice
                     │
                     ▼
        STAGE 6  Advanced Deep Learning & Modern AI
                     │
                     ▼
        STAGE 7  AI Research Engineering
```

**Read the graph this way:** an arrow means *hard prerequisite*. You can start 1C (linear algebra)
as soon as 1A is solid — you do not need all of calculus first. 1D (probability) needs 1A and
counting from 1E, but only the counting part; information theory can wait. Stage 2 needs nothing
mathematical to *start*, only to go deep.

---

## Stage 0 — Orientation and Diagnostic

**Purpose:** establish what AI, ML, and research engineering actually are; understand how
mathematical reasoning, programming, and empirical evidence combine; locate the true starting
point.

**Lessons:**
- [Lesson 00 — The Landscape: What AI, ML, and Research Engineering Actually Are](../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md)
- [Lesson 01 — The Nature of Mathematical Reasoning](../foundations/mathematical-reasoning/lesson-01-the-nature-of-mathematical-reasoning.md)
- [Day 01 Diagnostic](../assessments/day-01-diagnostic.md)

**Exit criteria:**
- Can explain, in own words, the difference between AI, ML, and deep learning.
- Can explain the difference between AI application development, ML engineering, and AI research.
- Can describe the scientific method as it applies to building and evaluating a model.
- Can state what "learning from data" means in terms of a program, with no jargon.
- Can name the eight-step chain from "relationship in the world" to "model", and say which
  steps are human choices.
- Can list the eleven steps of an ML project pipeline, and name the three most-skipped.
- Diagnostic completed and a personalised starting point recorded.

**Status:** in progress. Lesson 00 written. Diagnostic still outstanding. See
[`day-01-orientation-and-diagnostic.md`](day-01-orientation-and-diagnostic.md).

---

## Stage 1 — Mathematical foundations

### 1A. Algebra and mathematical reasoning *(starting point)*

Variables, expressions, equations, inequalities; functions; fractions, exponents, logarithms;
algebraic manipulation; coordinate systems and graphs; sets, logic, and proof; summation notation;
sequences and series.

**Exit criteria:** manipulate algebra fluently; read and write a proof; state what an assumption
does and does not license.

### 1B. Functions and calculus

Domains, ranges, composition, inverses; limits and continuity; derivatives and their geometric
meaning; differentiation rules and the chain rule; partial derivatives and gradients; integrals;
Taylor approximations; vector calculus for optimisation.

**Exit criteria:** derive a derivative from the limit definition; explain what a partial derivative
is and is not; compute a gradient; use the chain rule on a composition of two unfamiliar
functions.

### 1C. Linear algebra

Scalars, vectors, matrices, tensors; vector operations and matrix multiplication; linear
combinations, span, independence; bases, dimension, subspaces; linear transformations; rank and
invertibility; systems of linear equations; eigenvalues and eigenvectors; orthogonality and
projections; norms and inner products; positive-definiteness; SVD.

**Exit criteria:** compute matrix products and their dimensions correctly; explain what an
eigenvector is in your own words; use a projection to solve a least-squares problem by hand.

### 1D. Probability and statistics

Random variables and distributions; events, conditional probability, independence; Bayes' theorem;
expectation, variance, covariance; common discrete and continuous distributions; joint, marginal,
conditional distributions; sampling and estimation; descriptive and inferential statistics;
likelihood and maximum likelihood estimation; Bayesian reasoning; hypothesis testing, confidence
intervals, statistical uncertainty; correlation vs causation; experimental design and bias.

**Exit criteria:** compute a conditional probability and apply Bayes' theorem; distinguish an
estimate from the quantity being estimated; state the assumptions behind a confidence interval.

### 1E. Discrete mathematics and information theory

Logic, sets, counting, combinatorics; graphs; entropy and information; cross-entropy; information
gain and divergence measures.

**Exit criteria:** count outcomes with the addition and multiplication rules; explain what entropy
measures in a sample of data; derive cross-entropy from entropy.

---

## Stage 2 — Computational foundations and Python

Programming fundamentals; types and variables; control flow; functions and scope; data structures;
iteration and recursion; modules and packages; exceptions and debugging; files and data handling;
algorithmic thinking; time and space complexity; testing and reproducibility; NumPy and vectorised
computation; plotting and data visualisation; scientific computing workflows; environments and
dependency management; Git, GitHub, and disciplined experiment tracking.

**Exit criteria:** write a correct, tested function from a written specification; explain what a
NumPy broadcasting operation computes; state the time complexity of code you wrote and justify it;
produce a reproducible experiment with a versioned environment and a commit history.

---

## Stage 3 — Machine learning foundations

What "learning from data" means; data representations and feature spaces; datasets, labels,
targets; supervised / unsupervised / reinforcement learning; train / validation / test splits;
generalisation; underfitting and overfitting; bias–variance; loss and objective functions; empirical
risk minimisation; optimisation; gradient descent; linear regression; logistic regression;
classification vs regression; regularisation; decision trees and ensembles; support vector machines;
clustering and dimensionality reduction; model evaluation and metrics; data leakage; distribution
shift; reproducible experiments; statistical and computational limitations.

**Exit criteria:** derive the least-squares solution by hand *and* explain why it is the
least-squares solution; distinguish training error, validation error, and test error; diagnose
overfitting from a learning curve; explain what a metric does and does not measure.

---

## Stage 4 — Deep learning foundations

Perceptrons and artificial neurons; architectures; activation functions; forward propagation; loss
functions; computational graphs; backpropagation; gradient-based optimisation; initialisation;
normalisation; regularisation; training dynamics; learning-rate schedules; SGD and Adam; vanishing
and exploding gradients; generalisation in deep networks; experimental debugging; efficient
training and evaluation.

**Exit criteria:** derive the backward pass of a simple network by hand; explain why a specific
initialisation is needed; debug a divergence from first principles.

---

## Stage 5 — PyTorch and research engineering practice

Tensors; differentiable computation; automatic differentiation; model construction; training and
evaluation loops; debugging numerical and optimisation problems; checkpoints and experiment
management; computational cost measurement; hardware; profiling; reproduction; tested, maintainable
research code.

**Exit criteria:** implement a model and its training loop without a framework; write a test that
catches a real bug; reproduce a published result and explain the gap.

---

## Stage 6 — Advanced deep learning and modern AI

Embeddings and representation learning; CNNs; sequence models; attention; transformers;
tokenisation; language modelling; self-supervised learning; pretraining and fine-tuning; transfer
learning; retrieval and external memory; evaluation of generative models; efficient inference and
training; parameter-efficient adaptation; alignment, robustness, interpretability.

**Exit criteria:** explain why attention replaced recurrence; state the compute and data cost of a
scaling law; identify which claims in a modern paper are empirically supported and which are not.

---

## Stage 7 — AI research engineering

Critical paper reading; research questions and hypotheses; reconstructing mathematical methods;
implementing published algorithms; reproducing results; controlled experiment design; baselines;
ablations; error analysis; causal vs correlational reasoning; uncertainty quantification; analysing
failed experiments; documenting results and limitations; comparing claims against evidence;
communicating findings; identifying research questions; developing original hypotheses.

**Exit criteria:** run a full ablation study on your own hypothesis and report it honestly,
including the parts that did not work.

---

## Out of scope for now

Deliberately deferred. Revisit only when the prerequisites are met:

- Advanced pure mathematics (measure theory, functional analysis, abstract algebra beyond what
  linear algebra needs) — as needed, not in advance.
- Production MLOps, infrastructure and deployment at scale.
- Specialised domains (medical, legal, financial AI) beyond their mathematical prerequisites.
- Competition-style model tweaking without understanding.
