# Day 1 Diagnostic — Mathematics, Computation, and Conceptual Reasoning

**Purpose:** locate the true starting point. This is not an examination and is not graded. There
are no wrong answers that damage anything — the point is to find out where the gaps are so that
the curriculum can be built around them.

**Rules**
- Write your reasoning. An answer without working is uninformative — I cannot tell a lucky guess
  from understanding.
- "I don't know" is a legitimate and useful answer. It tells me exactly where to intervene.
- Where you are unsure, say what you are unsure about and why.
- Do not look things up mid-answer. If you remember something, that is a real data point about your
  recall; if you do not, that is also a real data point. Both are useful.

**Time expectation:** roughly 60–90 minutes total across all three parts. They can be completed in
separate sittings.

---

## Part A — Mathematical reasoning

### A1. Arithmetic and algebra

A shop buys 40 pens at 350 UGX each and sells them at 500 UGX each. After a quarter of the pens
are unsold and have to be written off, what is the profit or loss in UGX?

Show every step. Do not use a calculator for the arithmetic — I want to see the structure, not the
number.

### A2. What a function is

(a) In your own words, what makes something a *function*?
(b) Give one example of a relationship that is a function, and one that is not. Justify the second
one — say exactly what breaks the function property.

### A3. Matrices

A matrix $A$ has size $3 \times 4$ and a matrix $B$ has size $4 \times 2$.

(a) Is the product $AB$ defined? If so, what size is it?
(b) Is the product $BA$ defined? Explain what determines the answer.
(c) In one sentence, state the rule that decides whether a product $XY$ is defined and what size the
result has.

### A4. Derivatives

(a) In words, what does the derivative of $f$ at the point $a$ tell you? Try to state it in terms
of "how $f$ behaves near $a$" rather than as a formula.
(b) If a differentiable function has derivative zero at every point, what must the function be? How
do you know?
(c) A function's derivative is positive everywhere on an interval. What does that tell you about
the function's behaviour on that interval?

### A5. Probability

A bag contains 3 red balls and 2 blue balls. Two balls are drawn at random, without replacement.

(a) What is the probability that both are red? Show the reasoning.
(b) What is the probability that both are red *given* that the first ball was red? Is it the same
as in (a)? Explain.
(c) If instead the first ball were drawn, its colour noted, and *replaced* before the second draw,
how would the answer to (a) change?

### A6. Statistics and the real world

A machine-learning model reports "99% accuracy" on a test set.

(a) Give one situation in which 99% accuracy would describe a **useless** model.
(b) Give one situation in which 99% accuracy would describe a **very good** model.
(c) What extra information would you need before trusting either number?

---

## Part B — Computation

### B1. Write a function

Write a Python function that takes a list of numbers and returns their mean (the average).

- Do not use `sum()`, `len()`, or any library.
- Handle the empty list: decide what your function should do and document it.
- State, in one line, what happens if the list contains a `None`.

### B2. Data processing and complexity

Write a Python function that takes a list of strings and returns a dictionary mapping each
distinct word (lowercased) to the number of times it appears.

Then answer: what is the **time complexity** of your function, expressed in terms of the number of
words $n$ and the number of distinct words $k$? Explain your reasoning in plain language — what
makes it faster or slower as the input grows?

### B3. Computational cost and its assumptions

A script takes 3 hours to run on a single CPU core. You have 8 cores available.

(a) Roughly how long would it take on 8 cores?
(b) Name **two** reasons the real answer might be much longer than your estimate.
(c) Why is "how long will this take?" a question a researcher must be able to answer before
starting an experiment, rather than after?

---

## Part C — Concepts, science, and critical thinking

### C1. Programming vs learning

In your own words: what is the difference between a traditional program and a learning system?

Specifically: in each case, what is *specified by a human* and what is *estimated from data*? Give
one concrete example of each.

### C2. What "it works" means

A colleague says: *"I trained a model, it gets 93% accuracy, so it works."*

List three questions you would ask before accepting that claim. For each, say briefly what a bad
answer would reveal.

### C3. Hypothesis and falsification

(a) In the context of building an ML system, what is a **hypothesis**? Give one example of a
hypothesis you could actually test about a model you are training.
(b) What would it mean for that hypothesis to be **falsified**? Describe the measurement that would
falsify it.
(c) Why is "my model got better after I changed three things at once" a scientifically useless
observation? What should have been done instead?

### C4. Limits of computation

Suppose you could not run any code at all — no computer, no phone, only paper, a pencil, and your
reasoning.

(a) Name two things you could still learn or verify in AI/ML in that situation.
(b) Name one thing you could not do, and say what specifically you would lose.

---

## Evaluation rubric

How your answers will be judged (used for my feedback, not for a score):

| Dimension | What is assessed |
|---|---|
| **Correctness** | Is the conclusion right? |
| **Reasoning** | Can the path to the conclusion be followed? Are the steps justified or asserted? |
| **Assumptions** | Are hidden assumptions surfaced, or silently made? |
| **Precision** | Are terms used with their exact technical meaning? |
| **Transfer** | Can the idea be applied to a situation not directly asked about? |
| **Calibration** | Is confidence accurate — no bluffing, no unnecessary hedging? |

**How answers will be used:**
- Correct answers are probed: I will change the problem or ask for justification, to distinguish
  understanding from recall.
- Incorrect answers get a precise diagnosis of where the reasoning broke down, followed by a chance
  to correct it.
- Gaps become prerequisites in the roadmap, not permanent labels.

---

## Answer sheet

Record answers here as you go. All three parts (A, B, C) have been issued; work through them in
any order, in one sitting or several.

**When you write an answer, write the reasoning, not just the result.** A correct answer with
no working is a signal, not evidence — I cannot tell a lucky guess from understanding, and the
whole point of the diagnostic is to tell them apart.

**Suggested order.** Part A first (it is the foundation for B and C), then Part B, then Part C.
If you get stuck, write *"I don't know"* and move on. A gap that is located is a gap that can be
closed; a guess is neither.

> **Note on the order of work.** The diagnostic is *not* the first thing to do if you have not
> read the Introduction. Lesson 00's three sessions give you the vocabulary and the map that
> make the diagnostic's questions answerable, and they deliberately *precede* it. Recommended
> order: Lesson 00 Sessions A–C → this diagnostic → Lesson 01 revisited.
>
> See [`curriculum/day-01-orientation-and-diagnostic.md`](../curriculum/day-01-orientation-and-diagnostic.md).

### A1

> _your working and answer_

### A2

> (a) _your answer_
>
> (b) _your answer_

### A3

> _your answer_

### A4

> _your answer_

### A5

> _your answer_

### A6

> _your answer_
