# HARD PARTS: The Register of Traps

**Purpose:** the list of things that (a) people reliably get stuck on, and (b) people reliably
ignore until it costs them. This file exists so you can **see the trap before you fall in it**.

**How to use it:** each entry links to the lesson that handles it. When a lesson teaches a
concept, it should link back here. When you hit a trap you did not see coming, the failure goes
into [`../progress.md`](progress.md)'s error log, and the trap is sharpened here.

**Last revised:** 20 October 2026

---

## How this register is organised

| Part | The kind of problem |
|---|---|
| **A** | Ignored until it is expensive — the mistakes people make by *not doing* something |
| **B** | Conceptually hard — the ideas that resist understanding no matter how long you read |
| **C** | Math traps — the specific places algebra and probability catch people |
| **D** | Engineering traps — the practical things that break in real work |
| **E** | The traps in learning itself — how learners fool themselves |

Severity is marked **HIGH** / **MEDIUM** / **LOW**.

---

# Part A — Ignored until expensive

## A1. The data and the evaluation matter more than the model — **HIGH**

**What people believe.** The interesting work is the architecture. Better model, better results.

**What is true.** In most applied ML projects, the largest wins come from fixing the data
pipeline and the evaluation harness, not from changing the model. People spend 80% of their
effort on the 20% of the problem that is already roughly right.

**Why it is ignored.** It is invisible. A better architecture is visible, exciting, and easy to
talk about. Cleaning a label set is neither.

**What it looks like when it bites.** A model improves 2% when the class labels are fixed, and
0.1% when the architecture changes. But the 0.1% gets all the attention.

**Fix.** Before any modelling, write down: (1) where the data comes from, (2) what the label
means precisely, (3) what the baseline is, (4) how leakage could occur. Do this *before* you
have a model to be excited about.

**Handled in:** Lesson 00 §C1 (the pipeline), Stage 3 (data leakage, evaluation), Stage 7 (error analysis).

---

## A2. Your test set stops being a test set the first time you look at it — **HIGH**

**What people believe.** The test set is the final judge. I can check it whenever I want.

**What is true.** A test set is only an unbiased estimate of generalisation if it is used
**once, at the end**, and *no decision is made based on it*. The moment you look at the test
score and then change something, that test set has become a **validation set**. You have now
destroyed your only unbiased measurement, and the new "test score" is optimistically biased by
exactly the number of decisions you made.

**Why it is ignored.** It is invisible. Nothing errors. The numbers just get quietly worse over
time — and slowly, so you never notice the moment you lost the ability to measure.

**What it looks like when it bites.** Model A gets 91%, Model B gets 92%, and you ship B. But
the 92% is partly the number of times you looked.

**Fix.** Three sets: **train** (fit parameters), **validation** (choose hyperparameters and
models), **test** (touched once, at the end). If you need to test more than once, you need more
held-out data or a proper cross-validation protocol.

**Handled in:** Stage 3, and reinforced in every experiment design in Stage 7.

---

## A3. Data leakage — **HIGH**

**What people believe.** The train/test split was done, so the evaluation is honest.

**What is true.** A split does not prevent leakage. Leakage is any path by which information
from the future, the test set, or the label itself reaches the model during training.

**The four common leaks:**

| Leak | What it is | Example |
|---|---|---|
| **Target leakage** | The input contains the answer | Predicting survival from a column called `death_date` |
| **Preprocessing leak** | You transform using all the data before splitting | Fitting a scaler on train+test, then splitting |
| **Temporal leak** | Future information is in the past | Using next month's weather to predict this month's sales |
| **Group leak** | The same entity appears in train and test | All photos of one patient in both sets |

**What it looks like when it bites.** 99% test accuracy on a problem that should be hard. A
number too good to be true is a *symptom*, not a triumph.

**Fix.** Split **first**. Then fit every learned preprocessing step on the training data only.
Then check the leaderboard: if your result is dramatically better than a simple baseline,
suspect leakage before you celebrate.

**Handled in:** Stage 3, Stage 7.

---

## A4. Reproducibility is a design requirement, not a virtue — **HIGH**

**What people believe.** "I will make it reproducible later, if there is time."

**What is true.** By the time it is "later", you have forgotten what you ran. The number is
already unattributable, so it is not evidence of anything.

**What a reproducible result carries:**

```
result = (code @ commit <sha>)
       + (data @ version <id>)
       + (environment: python, package versions, hardware)
       + (config: every setting and hyperparameter)
       + (seed)
       + (command to rerun)
```

**What it looks like when it bites.** "It gave 94% last Tuesday." No one can reproduce it. Three
weeks are lost finding out whether the change was the fix or the fluctuation.

**Fix.** This repository is the answer for the notes half. For experiments, the same discipline:
seed everything, pin the environment, commit the config with the number.

**Handled in:** Stage 2 (Git, environments), Stage 5 (experiment management), Stage 7.

---

## A5. You cannot debug what you cannot measure — **HIGH**

**What people believe.** The model is not learning. I will try a few learning rates.

**What is true.** Before changing anything, *plot the loss against the step number*. The
**shape** of that curve tells you what is wrong. This takes two minutes and replaces hours of
guessing.

| Curve shape | Usual meaning |
|---|---|
| Flat, high | Learning rate too low, or the data and labels are disconnected, or the output layer is wrong |
| Decreasing, then flat at a high value | Underfitting — the model cannot represent the structure |
| Decreasing to near zero, test loss rising | Overfitting |
| Rises, oscillates, or becomes NaN | Learning rate too high, or numerical blow-up |
| Smooth decrease, good test score | Working. Stop fiddling. |
| Noisy, non-monotone | Usually fine. Normal. Do not panic. |

**What it looks like when it bites.** Two hours of random hyperparameter changes, and the real
cause was a one-character bug in the loss function.

**Fix.** Measure first, always. Loss per step, always. It is the single highest-value habit in
the whole field.

**Handled in:** Stage 2 (plotting), Stage 4 (training dynamics), Stage 5 (debugging).

---

## A6. The metric must match the question — **HIGH**

**What people believe.** 99% accuracy means the model works.

**What is true.** A metric measures what it measures. Accuracy on a dataset where 1% of cases
are positive is satisfied by a model that **always** predicts "negative". It gets 99%. It has
learned nothing.

**The general rule:** never accept a number without asking *what population is this an average
over, and what is the cost of each kind of error?* The metric is a decision about which errors
you care about.

**Handled in:** Stage 3 (metrics), diagnostic A6, Stage 7.

---

## A7. Always have a baseline — **HIGH**

**What people believe.** My model gets 91% accuracy, so it is good.

**What is true.** Good compared to *what*? A baseline is the simplest model that could possibly
work: predict the majority class, or predict the mean, or predict yesterday's value. Without
one, "91%" has no meaning. An impressive-looking model can be worse than a one-line baseline.

**Fix.** Every experiment starts with a baseline number, written down, before the first real
model is trained. The comparison is the *result*; the absolute number is not.

**Handled in:** Stage 3 (baselines), Stage 7 (ablation).

---

## A8. Compute budgeting changes what research is possible — **MEDIUM**

**What people believe.** 3 hours on 1 core is 22.5 minutes on 8 cores. Parallelism is free
speed-up.

**What is true.** That is the *optimistic* estimate and it is only reached if the work splits
perfectly with zero serial part. Real code has serial parts: loading data, writing results,
the main loop's overhead. This is **Amdahl's Law**: with a serial fraction $s$, the maximum
speed-up from infinite cores is $1/s$. If 20% of the work is serial, eight cores give you at
most $1/0.2 = 5\times$, not $8\times$.

**Why it matters to you specifically.** Your learning path is a compute-constrained project. If
each experiment takes 3 hours, you will do a handful. If it takes 20 minutes, you will do
dozens, and *the number of experiments is what produces research*. A smaller, faster
experiment loop is worth more than a bigger model.

**Fix.** Before running, estimate the cost. Keep a baseline model that runs in minutes. Scale up
only when the cheap version tells you the direction is right.

**Handled in:** diagnostic B3, Stage 2 (algorithmic thinking), Stage 5 (profiling).

---

## A9. Reading papers is a skill, and it should start on Day 1 — **MEDIUM**

**What people believe.** I will learn to read papers when I get to Stage 7.

**What is true.** Not reading any real ML work until Stage 7 means arriving at the hardest part
of the field with no habit. Papers are not written for beginners, but they *are* written with a
structure, and that structure is learnable early.

**Fix.** From now, read **one short paper abstract + experimental setup section** per week and
answer three questions: (1) What is the claim? (2) What is the baseline? (3) What would make me
doubt it? Full method in Stage 7, but the *habit* starts now.

**Handled in:** Stage 0 onward; full method in Stage 7.

---

## A10. Write the down — **MEDIUM**

**What people believe.** Understanding lives in your head and gets written up later, if there is
time.

**What is true.** It does not. The half-life of a verbal explanation is days. The half-life of
a written derivation is years. And the act of writing is itself a *test* — you discover the gap
exactly when you try to write the step you "obviously" understood.

**Fix.** The repository is this fix. And it applies to code, too: a comment explaining *why*,
not *what*, is worth more than the code it sits next to.

**Handled in:** the entire repository design.

---

# Part B — Conceptually hard

## B1. Expected value vs empirical mean — **HIGH**

**The idea.** $\mathbb{E}[X]$ is a property of a *distribution*. $\bar{X}$ is a computation on
*the data you have*. They are different objects, connected only by the law of large numbers —
which needs assumptions (i.i.d., independent, finite second moment, fixed distribution) that
real data violates.

**Why it is hard.** Everyone carries a physics intuition that a quantity is determined by what
you measure. In statistics it is not: the distribution is a separate object you only ever
estimate.

**Where it shows up.** Training loss vs test loss. Population risk vs empirical risk. Every
single "my number disagrees with the paper" situation.

**Handled in:** Lesson 01 §2. **This is the highest-value idea in the whole Stage 1.**

---

## B2. Parameter vs hyperparameter — **MEDIUM**

**The idea.** A **parameter** is a number the training procedure adjusts from data (the weights
in a network). A **hyperparameter** is a setting of the *procedure* that is not learned from
data (learning rate, depth, number of trees, batch size).

**Why it is hard.** Both are "numbers you set", and the line between them depends on which
procedure you are looking at. The learning rate is a hyperparameter of gradient descent. But
the learning rate *schedule* has parameters, and if you learn the schedule from data, part of it
becomes a parameter.

**Why it matters.** Hyperparameters are chosen on the **validation set**, not the test set. That
is the whole reason the validation set exists.

**Handled in:** Stage 3.

---

## B3. Probability vs likelihood — **HIGH**

**The idea.** **Probability** is a number attached to a *value* of a random variable: $P(X = 3)$.
**Likelihood** is a number attached to a *parameter*, telling you how plausible that parameter
is given observed data. They look the same and behave completely differently.

**Why it is hard.** They use the same symbol, $p$, and the same formula, so they look identical
on the page. The difference only appears when you ask "what is this a probability *of*?"

**Why it matters.** Confusing them is how people end up unable to do Bayesian inference, and
how they misread the whole framing of maximum likelihood estimation.

**Handled in:** Stage 1D, Stage 3.

---

## B4. The bias of an estimator — **HIGH**

**The idea.** Some estimators are *unbiased* (their long-run average equals the true value); some
are not. But even an unbiased estimator can have a large **variance** — it can be wildly off for
any single sample.

**Why it is hard.** People believe "the average of many samples is the truth." It is close, but
the error on *your* sample is not zero, and the *shape* of that error matters more than its
average.

**Why it matters.** It is the difference between "my estimate is 400" and "my estimate is 400
± 30, and I know why the ± is 30." The second is a result. The first is a number.

**Handled in:** Stage 1D, Stage 3.

---

## B5. Gradient vs derivative vs direction — **MEDIUM**

**The idea.** The **derivative** is a number: how fast a function changes at a point, in one
direction. The **gradient** is a vector: the list of all partial derivatives, which points in
the direction of *fastest increase*. The **update** moves in the *negative* gradient direction,
because we want to decrease.

**Why it is hard.** Three different objects, and the sign convention is where the confusion
lives. "The gradient points downhill" is wrong and causes real bugs.

**Handled in:** Stage 1B, Stage 4.

---

## B6. The chain rule — **HIGH**

**The idea.** If $z = f(y)$ and $y = g(x)$, then $\frac{dz}{dx} = \frac{dz}{dy}\cdot\frac{dy}{dx}$.
The rate of change *through a chain* is the product of the rates along the chain.

**Why it is hard.** It looks like a formula to apply, so people memorise it instead of
understanding it. The understanding that makes it easy: *each link multiplies the rate at which
it passes information along*.

**Why it matters.** Backpropagation **is** the chain rule, applied layer by layer. If the chain
rule is shaky, backpropagation is unrecoverable.

**Handled in:** Stage 1B, Stage 4.

---

## B7. Overfitting is a symptom, not a cause — **MEDIUM**

**The idea.** "The model memorised the training data" describes the *symptom*. The cause is
that the model has more effective capacity than the information in the data supports, so it
fits the noise as well as the signal.

**Why it is hard.** The memorisation story feels explanatory and is hard to act on. The
capacity story tells you exactly what to do: get more data, regularise, reduce capacity, or
collect better features.

**Handled in:** Stage 3.

---

## B8. Gradient descent "gets stuck" — **MEDIUM**

**The idea.** People say gradient descent gets stuck in local minima. The far more common real
causes are: **learning rate too high** (it overshoots and bounces), **learning rate too low**
(it crawls), **badly scaled inputs** (features with wildly different magnitudes), or **a bug**.
Local minima are real but are usually not the culprit.

**Why it matters.** People who assume "local minima" will spend days tuning the architecture
when the fix is dividing a feature by 1000.

**Handled in:** Stage 3, Stage 4.

---

## B9. What "intelligence" means — **MEDIUM**

**The idea.** There is no agreed definition. Operational candidates: **search** over possible
actions, **learning** from experience, **adaptation** to a new environment, **goal-directed**
behaviour under uncertainty. Modern ML systems are mostly *learning* plus narrow *search*; they
are not generally *goal-directed* in a strong sense.

**Why it is hard.** It is a genuinely open question, and most confident answers are
rhetorical. The useful stance for an engineer: define intelligence *operationally* for the
system at hand ("given this input distribution, produce outputs that maximise this measured
objective"), and then say precisely what your system does and does not do.

**Handled in:** Lesson 00 §A3.

---

# Part C — Math traps

## C1. Floating point is not real arithmetic — **HIGH**

**The idea.** Computers store numbers in binary with a fixed number of bits.
$0.1 + 0.2 \neq 0.3$ because 0.1 is not exactly representable in binary. Some operations
**overflow** to infinity, some underflow to zero.

**Why it matters practically:**

- `exp(1000)` overflows → `inf` → then `inf - inf` → `NaN`. This is the actual cause of most
  "my loss became NaN" incidents.
- **Softmax needs the max-subtraction trick** ($e^{x_i - \max x}$) precisely because of this.
- `log(0)` is $-\infty$, which is why losses use `log(p + ε)`.
- `float32` has ~7 significant digits; `float64` has ~16. Accumulating error in `float32` can
  silently destroy small gradients.

**Handled in:** Stage 2 (numerics), Stage 4 (stability), Stage 5.

---

## C2. Why logs? — **MEDIUM**

**The idea.** Cross-entropy uses logarithms. Why not just use the probability? Two reasons:
(1) products of many small probabilities underflow to zero — logs turn products into sums;
(2) the derivative of a log turns the ugly product-rule chain into a clean sum.

**Why it is hard.** Nobody explains this, so it looks arbitrary.

**Handled in:** Stage 1E, Stage 3.

---

## C3. Sample size scaling is $O(1/\sqrt{n})$ — **MEDIUM**

**The idea.** The error of a sample mean shrinks like $1/\sqrt{n}$. To halve the error, you
need **four times** the data. To get 10× better, you need 100×.

**Why it matters.** It tells you the cost of "just collect more data", and it is a strong
argument for careful experimental design and for variance-reduction techniques.

**Handled in:** Stage 1D, Stage 3.

---

## C4. Matrix dimension bookkeeping — **MEDIUM**

**The idea.** Every matrix product has a dimension rule: $(m \times n)(n \times p) = (m \times p)$.
Every linear-algebra concept has a shape. Most "strange" errors in ML code are shape errors
that were never checked.

**Handled in:** Stage 1C, Stage 5 (tensors).

---

# Part D — Engineering traps

## D1. Shape and dtype errors in tensors — **HIGH** (most common practical error)

Print shapes. Always. A model that "trains" with a wrong shape can still produce a plausible
loss curve. The error is in the *meaning*, not the execution.

## D2. Training on data you also normalised/scaled — **HIGH**

Fit the scaler on training data only, then apply it to validation and test. See A3.

## D3. The seed that was never set — **MEDIUM**

Two runs of "the same" experiment differ. You cannot tell a real improvement from noise. Set
the seed at the top of every script, and record it with the result.

## D4. Environment drift — **MEDIUM**

It worked on my machine. Different NumPy version, different BLAS, different CPU — different
numbers. Pin versions.

## D5. The notebook that cannot be rerun — **MEDIUM**

State ran in order, hidden in the middle, saved out of order. Convert to a script when it
matters. A notebook is a scratchpad, not an artifact.

## D6. Logging nothing — **MEDIUM**

If you did not log the loss per step, you cannot debug, cannot plot, and cannot compare runs.
Log everything. It is cheap.

---

# Part E — Traps in learning itself

## E1. Tutorial hell — the illusion of progress — **HIGH**

**The trap.** Watching, reading, and following feels like learning, because it feels like
effort and produces the sensation of understanding.

**Why it is fatal.** The sensation is produced by *familiarity*, not by *ability*. You can
follow a 3-hour tutorial and be no more able to build anything than before.

**The antidote (this repository's):** the mastery ladder. Evidence required, not exposure.
Reading a lesson moves you to level 1, not level 4.

**Check:** after any session, can you *produce* something you could not produce before? If not,
the session was entertainment.

---

## E2. Passive linear algebra — **HIGH**

**The trap.** Watching *Essence of Linear Algebra* feels like learning linear algebra. It is
excellent for intuition and it builds almost no procedural fluency.

**Why it is fatal.** You end up able to *recognise* an eigenvector and unable to *find* one.

**The antidote.** Watch it, then immediately do the arithmetic by hand. Always both.

---

## E3. Skipping probability because "the algebra is fine" — **HIGH**

**The trap.** Probability feels like a separate subject from the ML you want to build, so it
gets deferred.

**Why it is fatal.** Probability *is* the subject. Uncertainty is the entire reason learning
from data is hard. A model that fits the data but ignores uncertainty is a curve-fit, not a
learner. The hard ideas (B1, B3, B4) all live here.

---

## E4. Both code-too-early and code-too-late — **MEDIUM**

**Code too early** (building a CNN before understanding gradients): you get a working demo and
no ability to fix it when it breaks.

**Code too late** (pure theory for six months): the mathematics floats free of contact with
computation, and you cannot tell which of your beliefs are about reality.

**The balance:** code appears as a *demonstration of a mathematical idea*, as a small program you
write yourself to check a claim you just derived. Not a codebase. Not a tutorial you follow.

---

## E5. "I should learn X first" — **MEDIUM**

**The trap.** Feeling unprepared. Delaying the actual work until the preparation feels
complete. Preparation is never complete, so the work never starts.

**The antidote.** Start with a *small* version of the real thing, and let the gaps announce
themselves. A gap you hit while working is a gap you will remember. A gap you anticipate in
the abstract is a gap you will forget.

**Specifically:** the diagnostic exists so you do not have to guess. Take it, then start.

---

## E6. Measuring progress by time spent — **MEDIUM**

**The trap.** "I studied for 5 hours today." Hours are not capability. You can spend 5 hours
re-reading notes you already understand.

**The antidote.** Measure by the four tests in [`seniorprompt.md` §2](seniorprompt.md): rebuild,
transfer, bound, use.

---

## E7. Chasing frameworks — **MEDIUM**

**The trap.** "Let me learn PyTorch properly first." Frameworks are a *tool*, and the tool
changes every year. The mathematics does not.

**The antidote.** The order in this curriculum is deliberate: mathematics, then computation,
then frameworks. The framework arrives at Stage 5, by which point you can read its source and
know what every line is doing.

---

## E8. Never seeing a failed experiment — **MEDIUM**

**The trap.** The tutorial era, where everything works on the first try, teaches you that
failures are exceptional. In real research, most experiments fail. That is normal and it is
the job.

**The antidote.** Keep a record of failures *and their diagnoses*. This is a large fraction of
what a researcher actually knows, and it is almost never written down.

---

# Part F — The list of hard things, in one place

If you only read one section of this file, read this.

| # | The hard thing | Why it is hard | Fix |
|---|---|---|---|
| 1 | $\mathbb{E}[X]$ vs $\bar{X}$ | Feels like one thing; is two | Lesson 01 §2 |
| 2 | Using a function you have not met | The notes forward-reference | `prerequisites.md` + new lesson headers |
| 3 | Estimator bias and variance | "The average is the truth" | Stage 1D |
| 4 | Chain rule | Looks like a formula to apply | Stage 1B |
| 5 | Probability vs likelihood | Same notation, different meaning | Stage 1D |
| 6 | Shapes and dimensions | Silent, not loud | Stage 1C, Stage 5 |
| 7 | Floating point and NaN | Silent, not loud | Stage 2, Stage 4 |
| 8 | Leakage | Invisible; the score looks great | Stage 3 |
| 9 | Test-set contamination | Invisible; the score drifts upward | Stage 3 |
| 10 | The metric not matching the question | The number looks fine | Stage 3 |
| 11 | Baselines | Without one, "good" has no meaning | Stage 3 |
| 12 | Reproducibility | Invisible until you need it | Stage 2, Stage 5 |
| 13 | Overfitting as a cause | Symptom mistaken for cause | Stage 3 |
| 14 | Optimiser "getting stuck" | Usually not local minima | Stage 3, Stage 4 |
| 15 | Tutorial hell | Feels like learning | Mastery ladder |
| 16 | Passive linear algebra | Familiarity mistaken for ability | Always compute by hand too |
| 17 | Deferring probability | Feels like a different subject | Stage 1D, early |
| 18 | Never seeing failure | Tutorial-era illusion | Keep a failure log |

---

**Related:** [`seniorprompt.md`](seniorprompt.md) · [`learning-system.md`](learning-system.md) ·
[`../progress.md`](progress.md) (error log) · [`roadmap.md`](roadmap.md)
