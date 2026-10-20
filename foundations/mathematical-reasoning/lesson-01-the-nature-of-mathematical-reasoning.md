# Lesson 01 — The Nature of Mathematical Reasoning

> **Stage 1 · 1A Algebra and Mathematical Reasoning**
> **Session:** Day 1, 20 October 2026
> **Status:** first pass — will be revised once the diagnostic is returned.

---

## Learning objectives

By the end of this lesson you should be able to:

1. Distinguish the four kinds of mathematical statement — **definition**, **axiom**, **theorem**,
   and **model** — and say what each one is entitled to claim.
2. Explain why a definition is a *choice* rather than a discovery, and what follows from that.
3. State the difference between an **expected value** and an **empirical mean**, and show why the
   difference is the single most important idea in statistical learning.
4. Explain what a **loss function** encodes, and why choosing one is a modelling decision rather
   than a formatting choice.
5. Understand why mathematics gives you *guarantees conditional on assumptions*, while experiments
   give you *evidence about whether the assumptions hold* — and why you need both.

## Prerequisites

None. This is Lesson 01. It assumes only that you can read an equation.

## Why this concept matters

An AI/ML research engineer who cannot do mathematics is limited to copying. That is a real and
useful skill, but it is not the goal.

The failure mode is specific and worth naming. When something breaks — a loss diverges to NaN, a
model scores 99% and is useless, a paper's improvement vanishes when you reproduce it — an engineer
without the underlying mathematics has only two options: guess, or copy a fix from a forum post
that solves a slightly different problem. An engineer with the mathematics can *diagnose*.

This lesson does not start with a formula. It starts with what kind of statement mathematics makes,
because most confusion in ML comes from accepting a claim of the wrong type.

---

## Where this sits in the running example

The running example for this course is a **text topic classifier** — given a headline, a review
or a support ticket, decide which topic it belongs to. See
[`lesson-00-the-landscape-what-ai-and-ml-actually-are.md` §9](../orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md).

**This lesson deliberately does not use it.** The subject here is the *general* idea of what a
loss function is, and house prices give the cleanest possible arithmetic for showing two loss
functions disagreeing about the same data. The running example meets its first loss function in
**Stage 1E**, where cross-entropy appears — and by then you will know enough to see *why* it
looks the way it does.

What this lesson does contribute to the thread:

| Section | What it gives the running example |
|---|---|
| §1 — the four kinds of statement | The vocabulary to tell a **definition** (what a token is) from a **model** (what a bag-of-words classifier is) from a **theorem** (what the law of large numbers guarantees) |
| §2 — expected value vs empirical mean | The idea behind Step 4→5 of the chain: the loss you want (expected loss over all documents) is not the loss you can compute (average loss over your 10,000 documents) |
| §2.5 — the three errors | The diagnosis for "my model is bad": is it the right *family* of functions, not enough *data*, or a broken *optimiser*? |
| §3 — loss as a modelling decision | Why cross-entropy is a *choice* about what a wrong topic prediction costs, and why a different loss would make the model a different model |

---

## 1. The four kinds of mathematical statement

Most of what confuses people about AI is a confusion between these four. Each has different
epistemic status: what it asserts, and what it is allowed to be used for.

### 1.1 Definition

A **definition** fixes the meaning of a term.

> A *prime number* is a natural number greater than 1 whose only positive divisors are 1 and itself.

Notice what this is and is not. It is not a claim about the world that might be true or false. It is
a stipulation: *when we say "prime", we mean exactly this*. There is no fact of the matter about
whether the definition is correct — only questions of whether it is *useful* for the purpose at
hand.

This is worth dwelling on, because it is the counter-intuitive part. **A definition is a choice
made by a person.** Someone decided what "prime" would mean. The *set of numbers satisfying the
definition* is then a fact, discovered by mathematics. The choice was human; the consequences
were not.

> **Interpretation:** When you read a definition in a paper, it is often doing more work than it
> appears. A paper that says "we optimise the *sharpness* of the loss landscape" has made a
> modelling choice, and the results depend on it. Ask: could a different reasonable definition
> change the conclusions? If yes, the definition is a substantive assumption, not a formality.

### 1.2 Axiom

An **axiom** (or postulate) is a statement assumed to be true without proof.

Examples: the field axioms of real numbers ($a + b = b + a$; $a(b+c) = ab + ac$), or the
probability axioms (Kolmogorov's: probabilities are non-negative, sum to 1 over the sample space).

Axioms are the *ground floor*. Every theorem stands on them. An axiom is not more "true" than a
theorem — a theorem is true *given* the axioms. The chain of reasoning from axioms to a result is
called a **derivation**.

A useful habit: when you see a result in ML stated without conditions, ask *"given what?"* Often
the answer is an axiom nobody mentioned.

### 1.3 Theorem (and lemma)

A **theorem** is a statement that has been *proved* to follow from the axioms and previously
established theorems.

> *Fact (a simple one):* If $a$ and $b$ are real numbers with $a < b$, then for any $c > 0$,
> $ca < cb$.

The important thing about a theorem is that it is **conditional**. The theorem does not assert
"$a < b$". It asserts: *if* $a < b$ *and* $c > 0$, *then* $ca < cb$. The "if" is part of the claim,
and it is exactly the part that gets dropped in casual explanation.

A **lemma** is a theorem used as a stepping-stone toward a bigger theorem. It is not a lesser
theorem; it is a lemma in *this* proof. A **corollary** is a consequence of a theorem that is
immediate once the theorem is known.

> **Common failure:** reading a theorem's *conclusion* while dropping its *hypotheses*. This is
> the single most common way people misuse mathematical results, and ML papers are full of it.

### 1.4 Model

A **model** is a deliberately simplified description of a system, adopted because the simplification
makes the system analysable.

A model is not a claim that the world *is* the model. It is a claim that the model is *good enough*
for a stated purpose.

The weather is a "system"; the barometric pressure model says tomorrow's pressure will be roughly
today's. It is wrong in detail every single day, and it is still useful — because the purpose was
"will it rain", not "reconstruct the pressure field".

> **Critical distinction for ML:** a neural network is a **model** in exactly this sense. When
> someone says "the model has learned the relationship", the precise claim is: *the network, with
> these weights, approximates some function well enough to achieve performance $X$ on data drawn
> from distribution $P$.* It does not claim the network has discovered the true causal
> mechanism. It almost certainly has not.

### Summary table

| Kind | Status | Example | Can it be false? |
|---|---|---|---|
| Definition | Stipulated meaning | "Prime numbers are…" | No — it defines |
| Axiom | Assumed true | $a + b = b + a$ | Not within the system |
| Theorem | Proven from axioms | If $a<b$ and $c>0$, then $ca<cb$ | Only if an axiom is false |
| Model | Useful approximation | A neural network, a linear trend | Yes — and it usually is, in detail |

---

## 2. The load-bearing idea: expected value vs empirical mean

This is the bridge from mathematics to machine learning, and it is the concept I most want you to
have after this lesson.

### 2.1 Setup

Let $X$ be a **random variable** — a quantity whose value is not known in advance but is determined
by an uncertain process. (Formal definition: a function from sample outcomes to numbers. We will
make this precise in Stage 1D.)

Suppose $X$ can take values in a finite set, and $P(X = x)$ is the probability that $X$ equals $x$.

The **expected value** of $X$ is

$$
\mathbb{E}[X] = \sum_{x} x \cdot P(X = x)
$$

where the sum runs over every value $X$ can take.

Read it as: *the probability-weighted average of the possible values*. Every possible value is
included, weighted by how likely it is. It is a single number that summarises the distribution.

**Worked example.** A fair die: $P(X = k) = 1/6$ for $k = 1, \dots, 6$.

$$
\mathbb{E}[X] = 1\cdot\tfrac16 + 2\cdot\tfrac16 + 3\cdot\tfrac16 + 4\cdot\tfrac16 + 5\cdot\tfrac16 + 6\cdot\tfrac16 = \tfrac{21}{6} = 3.5
$$

Now suppose you actually roll a die 10 times and get $3, 5, 2, 6, 1, 4, 2, 6, 3, 5$. The
**empirical mean** of what you observed is

$$
\bar{X} = \frac{3 + 5 + 2 + 6 + 1 + 4 + 2 + 6 + 3 + 5}{10} = \frac{37}{10} = 3.7
$$

Note: $3.7 \neq 3.5$. And this is not a mistake in your arithmetic. It is the whole point.

### 2.2 The distinction

| | Expected value $\mathbb{E}[X]$ | Empirical mean $\bar{X}$ |
|---|---|---|
| What it is | A property of the *distribution* | A computation on *the data you have* |
| Needs | The full probability model | Only the observed sample |
| Known exactly? | Usually not | Yes, once the data is fixed |
| Exists when | The distribution exists | Always, for any sample |
| Role in ML | The quantity you actually care about | Your estimate of it |

$\bar{X}$ is an **estimator** of $\mathbb{E}[X]$. The difference between them is **estimation
error** — and it does not go to zero unless you collect more data, under conditions we will make
precise later.

### 2.3 When do they get close?

**The law of large numbers** (informal statement): if you draw independent samples from the same
distribution and average them, the empirical mean converges to the expected value as the number of
samples grows.

Formally — *Fact:* if $X_1, X_2, \dots$ are independent and identically distributed (i.i.d.) with
$\mathbb{E}[X_i] = \mu$ and $\mathbb{E}[X_i^2] < \infty$, then $\bar{X}_n = \frac{1}{n}\sum_{i=1}^n X_i$
converges to $\mu$ in probability: for any $\varepsilon > 0$,

$$
\Pr\big(|\bar{X}_n - \mu| > \varepsilon\big) \to 0 \quad \text{as } n \to \infty
$$

**Read the hypotheses.** Four assumptions are doing the work:

1. **Identically distributed** — every sample comes from the same distribution. (If your data
   drifts, this fails. This is *distribution shift*, and it is why a model that was great on the
   test set can fail in production.)
2. **Independent** — one sample does not affect the next. (If samples are correlated — repeated
   measurements of the same patient, say — this fails and the convergence is slower than the
   formula suggests.)
3. **Finite second moment** — $\mathbb{E}[X^2] < \infty$. (Heavy-tailed data, like income or
   network traffic, can violate this. Then convergence is *slower* and no finite sample size
   guarantees accuracy.)
4. **Fixed distribution** — the distribution does not change during collection.

**None of these are free.** Every dataset you will ever use violates at least one of them, in some
small way. Recognising *which* assumption is shaky is a core research skill.

Note also: the convergence rate is $O(1/\sqrt{n})$ — to halve the error you need *four times* the
data. Data collection is expensive; this is why careful experimental design matters.

### 2.4 The same structure appears in machine learning

Take a model $f_\theta$ (a function with parameters $\theta$), a **loss function**
$\ell(\hat{y}, y)$ that penalises the difference between a prediction $\hat{y}$ and a true label
$y$, and a dataset of $n$ examples $(x_i, y_i)$ drawn from some distribution $P$.

The **training loss** is

$$
L_{\text{train}}(\theta) = \frac{1}{n}\sum_{i=1}^{n} \ell\big(f_\theta(x_i),\, y_i\big)
$$

The **population risk** (also called the expected loss or true objective) is

$$
R(\theta) = \mathbb{E}_{(x, y) \sim P}\big[\ell\big(f_\theta(x),\, y\big)\big]
$$

Read these two carefully. **They have the same structure and they are different objects.**

- $L_{\text{train}}$ is an **empirical mean** — computed from the sample you happen to have.
- $R(\theta)$ is an **expected value** — defined over the entire data distribution $P$, which you
  do not have and cannot fully enumerate.

Training minimises the empirical mean. What you *want* is to minimise the expectation. The law of
large numbers says the first approximates the second — **if the assumptions hold**.

**Why the test set exists.** If you train on the data and also measure on the same data, you are
reading off the empirical mean. A **held-out test set** gives you an *independent* estimate of
$R(\theta)$ — and it is independent, so the number is not inflated by the model having already
adapted to those particular points. This is the entire reason for the train/test split. It is not
ceremony; it is the mechanism that lets you estimate the expectation rather than merely re-measure
the sample.

### 2.5 The three sources of error

The gap between "good on the test set" and "good in the real world" decomposes into three distinct
problems. Confusing them is a major source of wasted research effort.

| Error | What it is | Caused by |
|---|---|---|
| **Approximation error** | The best model *in your hypothesis class* cannot represent the true relationship. | The model family is too simple (or just wrong). |
| **Estimation error** | Your fitted model is worse than the best in your class, because you learned from finite data. | Not enough data; noisy data. |
| **Optimisation error** | Your trained model is worse than the best in your class, because the optimiser did not find it. | Optimiser settings, local minima, numerical issues. |

Fixing the wrong one wastes months. A model that underfits has an **approximation** problem — more
data will not help. A model that overfits has an **estimation** problem — more data, or more
regularisation, might. A model that fails to converge has an **optimisation** problem — neither
more data nor a better architecture will help.

---

## 3. Loss functions are modelling decisions

A loss function looks like a formatting choice. It is not. It encodes what you consider a good
trade-off, and different choices give genuinely different answers.

### 3.1 Setup

Four house prices, measured in units of 100,000 UGX:

$$
\text{Data: } 1,\; 1,\; 1,\; 10
$$

(This is a small, ugly, lopsided dataset on purpose.)

- Arithmetic **mean**: $\bar{x} = \frac{1+1+1+10}{4} = \frac{13}{4} = 3.25$
- **Median**: $1$ (the middle value of the sorted list $1,1,1,10$)

### 3.2 Squared error prefers the mean

**Mean squared error** (MSE): $\text{MSE}(c) = \frac{1}{4}\sum_i (x_i - c)^2$.

At $c = 3.25$: errors are $-2.25, -2.25, -2.25, +6.75$.
Squared: $5.0625, 5.0625, 5.0625, 45.5625$. Sum $= 60.75$. MSE $= 15.1875$.

At $c = 1$: errors are $0, 0, 0, 9$. Squared: $0, 0, 0, 81$. Sum $= 81$. MSE $= 20.25$.

Since $15.1875 < 20.25$, squared error prefers $c = 3.25$ — the **mean**.

### 3.3 Absolute error prefers the median

**Mean absolute error** (MAE): $\text{MAE}(c) = \frac{1}{4}\sum_i |x_i - c|$.

At $c = 3.25$: $2.25 + 2.25 + 2.25 + 6.75 = 13.5$. MAE $= 3.375$.

At $c = 1$: $0 + 0 + 0 + 9 = 9$. MAE $= 2.25$.

Since $2.25 < 3.375$, absolute error prefers $c = 1$ — the **median**.

**The two loss functions disagree about the right answer.** The data has not changed. The question
has changed, because the question was never "what is the average" — it was "what is the average
*according to this loss function*".

### 3.4 Why

- **Squared error** punishes large errors *super-linearly*. One house at 10 makes the squared error
  dominate: $9^2 = 81$ carries the same weight as eighteen houses at 1 would at $1^2$. Hence the
  mean, which is pulled toward the outlier.
- **Absolute error** punishes large errors *linearly*. No single house can dominate. Hence the
  median.

> **Fact (to be proved formally in Stage 3):** the minimiser of $\sum_i |x_i - c|$ over $c$ is any
> median of the data; the minimiser of $\sum_i (x_i - c)^2$ is the mean. You will derive the
> second by completing the square, and the first by a sorting argument.

### 3.5 What this means for ML

Choosing squared error versus absolute error is choosing:

- **How much a single bad example matters.** (Huber loss is a compromise: quadratic for small
  errors, linear for large ones.)
  > ⚠ **Forward reference.** You have not met *Huber loss* yet. It is Stage 3, and the point of
  > mentioning it here is only that *more than two loss functions exist*. Nothing in this lesson
  > depends on understanding it.
- **What the model should be robust to.** Robustness to outliers or to nothing.
- **What the model *is*.** A model trained with squared error is estimating a conditional mean; one
  trained with absolute error is estimating a conditional median. These are genuinely different
  functions of the data.

And the choice is not made in a vacuum. It is a statement about the **loss you actually care
about** in the application. If under-predicting a dose by 10 is far worse than over-predicting it
by 10, then symmetric squared error is the wrong loss — and the fix is not a cleverer
architecture, it is a better-specified objective.

> **Interpretation:** Most real-world loss functions are not "distance between numbers" at all.
> They encode an asymmetric utility: what does an error in one direction cost me relative to an
> error in the other? Getting this wrong produces a model that is optimal on paper and
> commercially or clinically harmful in practice.

---

## 4. Mathematics versus experiment: two different tools

| | Mathematics | Experiment |
|---|---|---|
| Logic | **Deductive**: if the premises are true, the conclusion *must* be | **Inductive**: if the pattern holds in observed cases, it *probably* holds generally |
| Output | Guarantee, conditional on assumptions | Evidence, with uncertainty |
| Weakness | Assumptions may not hold in reality | Data may be unrepresentative, noisy, or biased |
| Question answered | "What *must* be true if…?" | "What *appears* to be true in this case?" |

**Example.** Suppose you believe the loss diverges when the learning rate exceeds $2/L$ for an
$L$-smooth objective.

> ⚠ **Forward reference — two untaught concepts in this example.** *Gradient descent* (the
> procedure that walks downhill on the objective) arrives in **Stage 1B/1C**; the *learning rate*
> $\eta$ is the size of each step. *$L$-smoothness* (a technical property of an objective
> function, meaning its curvature is bounded) arrives in **Stage 1B**. Neither is needed to follow
> the argument below — the argument is about *who is responsible for what*. But if you have not met
> them, the example will feel like it is hiding something, and that is exactly the problem this
> marker is here to solve.

- **Mathematics** can prove that gradient descent with step size $\eta < 2/L$ monotonically decreases
  the objective. It cannot tell you whether *your* loss is $L$-smooth. It cannot tell you whether
  your data is drawn from the distribution you assumed.
- **Experiment** can tell you whether the loss diverges at $\eta = 0.1$ on *your* problem, with
  *your* data. It cannot prove it will always do so.

**You need both.** The theorem tells you what to look for and what would constitute a violation. The
experiment tells you which case you are actually in. A researcher who only does experiments cannot
tell the difference between "this is a surprising result" and "this is a violation of a theorem,
so I have a bug." A researcher who only does mathematics cannot tell whether their assumption
holds for the data in front of them.

---

## 5. Common misconceptions

**"The model learned the true relationship."**
The model learned *parameters* that approximate some function on the data it saw. It has learned
nothing about causes. If the training distribution differs from the deployment distribution, the
approximation may be excellent and useless. See §2.3, assumption 1.

**"Mathematics proves things about the real world."**
Mathematics proves that *if* the assumptions hold, *then* the conclusion holds. The bridge from
"if" to "is" is empirical. This is not a weakness of mathematics; it is an accurate description of
what the guarantee covers.

**"I can derive the formula, so I understand it."**
Deriving a formula you have seen before is recall. Understanding is being able to (a) re-derive it
from something simpler, (b) state the assumptions, (c) say what happens when an assumption is
violated, and (d) use it on a problem it was not designed for. The next question after any
derivation should be: *"under what conditions would this be wrong?"*

**"The loss function just measures error."**
It *defines* what error means and what trade-offs are acceptable. §3 showed two loss functions
disagreeing about the right answer to the same data. Choosing a loss is choosing a goal.

**"A bigger training loss means the model is worse."**
Training loss is an empirical mean; test loss is an estimate of the expectation. Comparing them
across runs with different data or different objectives is comparing different quantities.

**"If the theorem says it converges, it converges."**
Theorems are conditional. Read the hypotheses. In ML the hypotheses are usually about the data, not
about the code — and the data is the part you do not control.

---

## 6. Worked example — putting it together

**Problem.** You build a model to predict house prices from a training set of 10,000 examples
drawn from Kampala listings. You use mean squared error. The training loss is 0.31. A held-out
test set gives 0.34.

1. What is the training loss estimating, and what is the test loss estimating?
2. The 0.03 difference — what is it called, and what is it made of?
3. A colleague suggests switching to mean absolute error because "squared error over-reacts to
   outliers, and our listings have data-entry errors." Is that sound? What is the actual trade-off?
4. Your model is later deployed in a different city. The test loss jumps to 0.55. Which assumption
   from §2.3 has failed?

**Answers.**

1. $L_{\text{train}} = 0.31$ is an empirical mean of per-example squared errors over the 10,000
   training examples. The test loss $0.34$ is an independent estimate of $R(\theta)$ — the
   *expected* squared error over the true data distribution $P$. Neither is "the" loss; the second
   is the better estimate of the quantity you care about.
2. The difference is an estimate of the **generalisation gap**. It is made of **estimation error**
   (finite training sample, so $L_{\text{train}}$ is a noisy and slightly optimistic estimate of
   $R(\theta)$) and **approximation error** (the model family may not be able to represent the
   true relationship at all — in which case *no* amount of data closes the gap).
3. **Partly sound, and the reasoning matters.** It is true that squared error reacts super-linearly
   to outliers, so a handful of data-entry errors (e.g. a price of 1,000,000,000 UGX instead of
   1,000,000) can dominate the gradient. But note the trade-off: absolute error discards the
   information that *large* errors are *much* worse. If over-predicting a price by 10× leads to a
   costly financial decision, squared error is correctly punishing that far more than absolute
   error would. The principled fix is usually not to switch losses but to **fix the data
   validation**, or to use a **Huber loss** which is quadratic for small residuals and linear for
   large ones. Switching loss functions because the data is dirty treats the symptom, and quietly
   changes what the model is estimating.
   > ⚠ **Forward reference.** *Huber loss* is Stage 3. The name does not matter here; the
   > argument is that **fixing the data is better than moving the goalposts**.
4. The **identically-distributed / fixed-distribution** assumption has failed: the deployment data
   comes from a different distribution than the training data. This is **distribution shift**. Note
   the model is not "broken" — it is an accurate estimator of a relationship in Kampala, applied
   to a different city. This is exactly the scenario the law of large numbers' hypotheses
   anticipated, and exactly why "the test set was representative" was worth checking.

---

## 7. Summary of essential ideas

1. Mathematics makes **conditional** claims. The "if" is part of every theorem, and dropping it is
   the most common misuse.
2. A **definition** is a human choice; a **model** is a deliberate approximation; neither is a
   fact about the world, and both must be justified by their usefulness.
3. $\mathbb{E}[X]$ (a property of a distribution) and $\bar{X}$ (a computation on a sample) are
   different objects. The law of large numbers connects them — **conditionally**.
4. Training loss is an empirical mean; the objective you care about is an expected value. The
   test set exists to estimate the latter.
5. Error decomposes into **approximation**, **estimation**, and **optimisation** error. Each has a
   different fix.
6. A **loss function** is a modelling decision that determines what the model estimates and how it
   responds to outliers.
7. Mathematics gives guarantees; experiments give evidence about whether the assumptions hold.
   Research needs both.

---

## 8. Key terminology

- **Random variable** — an uncertain quantity; formally, a function from outcomes to numbers.
- **Expected value** $\mathbb{E}[X]$ — the probability-weighted average of a random variable's
  possible values.
- **Empirical mean** $\bar{X}$ — the arithmetic average of an observed sample; an estimator of
  $\mathbb{E}[X]$.
- **Estimator** — a quantity computed from data used to approximate an unknown population
  quantity.
- **Estimation error** — the difference between an estimate and the true quantity.
- **Law of large numbers** — the result that averages of i.i.d. samples converge to the expected
  value.
- **i.i.d.** — independent and identically distributed.
- **Loss function** $\ell(\hat{y}, y)$ — a function penalising prediction error; determines the
  objective being optimised.
- **Population risk** $R(\theta)$ — the expected loss over the true data distribution.
- **Generalisation gap** — the difference between performance on held-out data and training data.
- **Approximation / Estimation / Optimisation error** — the three components of the gap between
  what you achieved and what is achievable.
- **Distribution shift** — the deployment data distribution differs from the training distribution.
- **Axiom, theorem, lemma, corollary, definition, model** — the taxonomy from §1.
- **Derivation** — the chain of reasoning from axioms to a result.

---

## 9. Questions for active recall

Answer these in your own words, without looking back at the note. These are not multiple choice.
They will be asked again later in different forms, and also asked in unfamiliar clothing.

1. Give the four kinds of mathematical statement and one example of each. For each, state what it is
   entitled to claim and what it is *not* entitled to claim.
2. Why is a definition a *choice* rather than a *discovery*? What would it mean for a definition to
   be wrong?
3. State the difference between $\mathbb{E}[X]$ and $\bar{X}$ in one sentence each. Give a concrete
   case where they differ noticeably, and say which one is closer to "the truth".
4. List the assumptions of the law of large numbers. For each, name a real ML situation where it
   is violated.
5. Why does a test set give a better estimate of $R(\theta)$ than the training set does?
6. Your model's training loss is 0.20 and its test loss is 0.24. Name the three components of that
   gap, and say which one you would investigate first, and why.
7. Squared error and absolute error give different optimal predictions for the same data. Explain
   why in terms of how each treats a single large residual.
8. A theorem says "if the objective is $L$-smooth and $\eta < 2/L$, gradient descent decreases the
   objective." Your loss goes up. Name three different possible explanations, one of which is a
   bug in your code.
   > ⚠ **Forward reference.** This question uses *gradient descent*, *learning rate* $\eta$, and
   > *$L$-smoothness* — all Stage 1B. You are not expected to answer it correctly yet. Read it
   > now so you recognise it when you meet the real thing. The three explanations you should be
   > reaching for are: (a) a bug, (b) the assumptions are violated — the loss is not actually
   > $L$-smooth, (c) the theorem's conditions do not hold on your problem.
9. What is the difference between "the model learned the relationship" and "the model fits the
   training distribution well"? Why does the distinction matter in deployment?

---

## 10. Exercises

**Level 1 — recall and direct application**

1. Compute the expected value of a fair six-sided die. Compute the expected value of a loaded die
   with $P(6) = 0.5$ and $P(k) = 0.1$ for $k = 1,\dots,5$. What does the second answer tell you
   about "the average value of a die"?
2. A dataset is $[2, 2, 2, 2, 2, 2, 2, 2, 2, 100]$. Compute the mean, the median, the MSE at the
   mean, and the MAE at the mean. Which summary would you trust for a *typical* house, and why?
3. Write down the four kinds of mathematical statement. For the theorem "if $a^2 = b^2$ then
   $a = b$ or $a = -b$", state what could make it false.

**Level 2 — derivation and reasoning**

4. Show that $c = \bar{x}$ minimises $\sum_{i=1}^{n} (x_i - c)^2$ over all real $c$. (Hint:
   expand the squares, collect terms, and complete the square. Then argue about when a square is
   smallest.)
5. Show that any median minimises $\sum_{i=1}^{n} |x_i - c|$. (Hint: sort the data; consider
   moving $c$ slightly left or right and counting how many terms increase versus decrease.)
6. For a fair die, roll it 4 times. Enumerate the outcomes whose empirical mean equals the
   expected value of 3.5. What does the proportion of such outcomes tell you about how special
   "exactly the average" is?

**Level 3 — synthesis and critique**

7. You train a model with squared error and evaluate with mean absolute error. Is the training loss
   a valid proxy for the test metric? Under what circumstances might it still be useful, and what
   risk do you take by relying on it?
8. You collect 1,000,000 data points and the training loss still differs from the test loss by a
   wide margin. Using the error decomposition from §2.5, list the possible causes in order of
   how likely they are, and describe the experiment that would distinguish between them.
9. A paper claims: "Our method provably converges to the global optimum." Write down three
   questions you would ask about the assumptions, and explain what each is checking for.

**Level 4 — research practice**

10. Design a small experiment (you may propose the code, but the design is the point) to test
    whether the outliers in a given dataset are data-entry errors or genuine rare cases. How would
    you decide which, and what would each conclusion imply for your loss function?

---

## 11. Further reading

- Deisenroth, Faisal, Ong, *Mathematics for Machine Learning* — Chapter 1 (Introduction and
  Motivation) and Chapter 6 (Probability and Distributions). Free PDF at
  <https://mml-book.com>. Verify at: <https://mml-book.github.io/>.
  *Why:* it motivates each mathematical topic by the ML problem it solves — exactly the framing
  used here. *Prerequisites:* none for Chapter 1.
- Pishro-Nik, *Introduction to Probability, Statistics, and Random Processes* — free, open-access,
  with video lectures. <https://www.probabilitycourse.com>.
  *Why:* a genuinely free first course in probability with worked solutions; excellent when Stage
  1D begins.
- Goodfellow, Bengio, Courville, *Deep Learning*, Chapter 3 (Probability and Information Theory)
  and Chapter 5 (Machine Learning Basics). Free online at <https://www.deeplearningbook.org/>.
  *Why:* the reference treatment of the statistical learning framework; read after Stage 3.

See [`references.md`](../../references.md) for the full annotated list.

---

## 12. What you should understand before moving on

You are ready for Lesson 02 when you can:

- [ ] Explain the difference between $\mathbb{E}[X]$ and $\bar{X}$ without notes, and give an
      example where they differ.
- [ ] State at least three assumptions of the law of large numbers and give an ML situation that
      violates each.
- [ ] Explain why the training loss and the test loss are different quantities, and what the test
      set is for.
- [ ] Explain why choosing a loss function is a modelling decision, with the house-price example.
- [ ] Name the three components of the generalisation gap and say how each is fixed.
- [ ] Correctly compute a mean, a median, and an MSE/MAE by hand.

**Not yet required** (recognise, do not worry): the formal definition of a random variable as a
function on a sample space; the proof of the law of large numbers; the formal minimiser statement
for medians; Jensen's inequality. These are flagged in the note and will be handled when their
stage arrives.
