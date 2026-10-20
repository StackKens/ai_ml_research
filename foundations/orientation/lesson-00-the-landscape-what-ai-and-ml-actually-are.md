# Lesson 00 — The Landscape: What AI, ML, and Research Engineering Actually Are

> **Stage:** 0 — Orientation and Diagnostic
> **Sessions:** A, B, C (see below) — one per week at the current pace
> **Status:** first pass — will be revised once the diagnostic is returned
> **Prerequisite for:** everything in this repository
> **Companion:** [`hard-parts.md`](../../curriculum/hard-parts.md) (read it before Session A)

---

## How to use this note

This is one note, but it is **three sessions**, because the pace is 3–5 hours a week and one
concept per session. Each session has its own objectives, its own recall questions, and its own
exercises.

```
  SESSION A  Orientation: what this field is          ← week 1
      │
      ▼
  SESSION B  Learning from data: the core idea        ← week 2
      │
      ▼
  SESSION C  Doing research: pipeline, roles, traps   ← week 3
```

**The rule for each session:**

1. Read **only up to the next marker**. Do not read ahead — reading ahead is what makes the next
   session feel like a review instead of new material.
2. Do the **recall questions with the note closed**. Produce, do not recognise.
3. Do the **exercises**. Two or three is enough. The rest are the extended track.
4. Write your answers into the [error log](../../curriculum/progress.md) if you got anything
   wrong.

**If you only have 40 minutes:** read the session, do the recall questions, skip the exercises.
That is still a session — a partial one, but a real one.

---
---

# SESSION A — Orientation: what this field is

## Learning objectives

By the end of Session A you should be able to:

1. Say what "intelligence" means *operationally*, and what today's ML systems actually do and
   do not do.
2. State the difference between **AI**, **ML**, and **deep learning**, with a concrete example of
   each.
3. Recognise the seven common misconceptions, and say why each is tempting.
4. Explain in one sentence what a *model* is, without claiming it learned anything real.

---

## A1. What was there before this

Let me set the starting point honestly.

**What you already have.** You have an Information Technology background. That means you can
write code. You have probably written programs that do something specific: take input, apply
rules you wrote, produce output. You may have used a library like scikit-learn or PyTorch. You
may have seen a neural network. You have heard the words "model", "training", "accuracy".

**What was missing.** Here is the honest problem with that position. Knowing that a neural
network exists is not the same as knowing *what kind of thing it is*. A very common experience
is this: you can train a model, it gives a number, the number goes up and down, and you have no
idea *why*. You can copy a fix from a forum post. The copy works. You still do not understand
it.

That gap — between *running* a system and *understanding* it — is the entire thing this
repository exists to close.

**The motivating gap, stated as a question:**

> You want to classify short pieces of text into topics. You have 10,000 labelled documents.
> **What exactly is the machine doing, and why is the mathematics needed at all?**

Hold that question. The whole course is the long answer to it.

**And the second question, which is the one people skip:**

> If the mathematics turns out to be hard, do I need all of it, or just the parts that get me
> to a working model?

The answer is: you need all of it eventually, but you need it *in a specific order*, and you
need the *idea* of it before you need the *technique*. That is what this lesson and Lesson 01
are for. We are going to build the picture first, then fill in the mathematics.

---

## A2. Where you are going, before we go anywhere

Here is the entire journey, so you know what the pieces are for.

| Stage | Subject | The one-sentence goal |
|---|---|---|
| **0** | Orientation | Know what the field is and what you can do with it |
| **1** | Mathematical foundations | Read and derive the maths ML is built on |
| **2** | Computation and Python | Turn mathematics into working, tested code |
| **3** | ML foundations | Understand learning from data, and build a real model |
| **4** | Deep learning | Understand and debug neural networks from first principles |
| **5** | PyTorch and practice | Do real research engineering: checkpoints, experiments, reproduction |
| **6** | Modern AI | Transformers, language models, embeddings, modern practice |
| **7** | Research engineering | Read papers, reproduce results, run your own experiments |

Three things to hold in mind while you look at that table:

- **The order is not arbitrary.** Each stage is *load-bearing* for the next. Stage 3 is
  unintelligible without Stage 1, because "generalisation" and "bias–variance" are
  mathematical ideas before they are ML ideas.
- **Stage 2 runs in parallel with Stage 1.** You start coding early, not late.
- **You will not need a GPU until Stage 5, and maybe not then.** Stages 0–3 are designed for a
  normal laptop.

---

## A3. What "intelligence" means, and why the honest answer is uncomfortable

Most AI courses open with a grand definition. This one will not, because there is no agreed
one, and pretending otherwise teaches you to accept confident nonsense.

### A3.1 The three candidate meanings

**Search.** The system explores possible actions and picks the best one it can find.

**Learning.** The system improves at a task because of experience (data), rather than because a
human wrote down the rules.

**Adaptation.** The system changes its behaviour in response to a new environment, without
having been retrained for that environment.

**Goal-directedness.** The system pursues its own objectives, decides what to work on, and
persists.

### A3.2 What today's systems actually do

Here is the honest scorecard for modern deep learning systems:

| Capability | Level |
|---|---|
| **Search** | Yes, extensively. Gradient descent is a search over parameter space. Beam search, sampling, MCTS. |
| **Learning** | Yes. This is the main capability. |
| **Adaptation** | Partially. Within a fixed set of weights, context can shift behaviour. But it does not re-learn on its own. |
| **Goal-directedness** | **No.** This is the real gap. |

That last row matters, and it is where most science-fiction framing misleads people.

**A trained language model does not want anything.** It is a very large function that maps text
to a probability distribution over the next token. When it appears to have goals, that is
because *you* gave it goals — in the training objective, and in the prompt. The model has no
objectives of its own, does not choose what to work on, does not notice it is wrong, and does not
notice when it has been wrong for a year.

> **Interpretation:** this is not a criticism of the technology. It is a statement of scope.
> A research engineer who knows exactly what their system does *not* do will make far better
> decisions about where to use it than one who believes the system is "thinking".

### A3.3 The working definition I will use

For the rest of this repository, I will use:

> **Intelligence, operationally, is the ability of a system to choose actions that achieve
> goals it was given, in an environment it does not fully control, based on experience.**

Read that with the table above. "Goals it *was given*" and "does not choose what to work on"
are doing the work. Today's ML systems satisfy this definition *partially* — they are excellent
at the "achieve goals" and "experience" parts, and empty on the "chooses" part.

**Why this matters for you:** a system that cannot choose its own goals will not tell you when
it is wrong, will not ask for the data it needs, and will not tell you it is out of its depth.
A human research engineer supplies all three. That is the job.

---

## A4. AI, ML, and deep learning: the actual difference

This is a question in every interview and most people answer it vaguely. Here is the precise
version.

```
ARTIFICIAL INTELLIGENCE
  └── the field: build systems that do tasks needing intelligence
      │
      ├── symbolic / rule-based AI      "if credit_score < 500: reject"
      ├── search & planning              A*, minimax, constraint solvers
      ├── reinforcement learning         learn a policy from reward
      │
      └── MACHINE LEARNING
          └── learn from data instead of being told the rules
              │
              └── DEEP LEARNING
                  └── ML using multi-layer neural networks
                      └── (mostly) trained with gradient descent on large data
```

### A4.1 The differences that actually matter

| | AI (broad) | Machine learning | Deep learning |
|---|---|---|---|
| **Where the rules come from** | A human writes them | From data | From data |
| **What is the system** | Rules + search | A function fitted to data | Many layers of simple functions |
| **Why it is good** | When the rules are known | When the rules are hard to write but the *pattern* is learnable | When the features are themselves hard to write (images, text, audio) |
| **When it is better than the alternative** | Few cases, high stakes, explainability | Many cases, patterns in data | Unstructured data, lots of it |
| **Classic example** | A rules engine for tax | Logistic regression for churn | A CNN for X-rays |

### A4.2 The most important sentence in this section

> **Deep learning is not a different goal. It is a different way to build the same thing.**

A CNN and a logistic regression both do classification. The CNN gets better results on images.
It is not "smarter at being AI" — it is a better *model family* for a particular kind of data.

### A4.3 A worked example of all three

Task: **decide whether a bank loan application should be approved.**

- **Rule-based AI:** a human wrote the rules. "Reject if income < 40,000 UGX per year, or if
  outstanding debt > 5× income, unless…". The system is transparent. It is also frozen: it
  knows nothing about people who do not fit the rule set, and it cannot improve.
- **Machine learning:** we collect past applications with outcomes, and fit a logistic
  regression (Stage 3) on features like income, debt ratio, and employment history. The model
  learns the pattern from data. It can capture things no human wrote down. But it still needs
  us to *choose the features* — and that choice is where most of the difficulty hides.
- **Deep learning:** we feed the raw application form, including the text, into a neural network
  and let it learn its own representation of what matters. Much better accuracy. Much less
  transparency. Much more data and compute needed. And it still does not know *why* it approved
  anyone.

**All three are legitimate.** Choosing among them is a judgement about constraints, not a
preference for modernity. A loan officer who must explain a rejection to a customer has a
hard requirement for interpretability. That requirement can outweigh accuracy.

---

## A5. Common misconceptions, and why they are tempting

**"AI is a thing that is either working or not."**
No. AI is a field of approaches, most of which have well-understood failure modes and
performance ceilings. Saying "the AI is broken" tells you nothing.

**"Deep learning replaced the older methods."**
No. It took over a large part of *vision and language* because that data is unstructured and
hard to featurise. On structured/tabular data, gradient-boosted trees are still often better,
cheaper, and more interpretable. Know when to use what.

**"More data always helps."**
No. More data helps if the model is *underfitting* (approximation error) and the new data is
from the same distribution. If the model is overfitting, more data of the same kind helps
slowly. If the distribution has shifted, more of the *wrong* data actively hurts. And data
collection is not free — the error shrinks like $1/\sqrt{n}$, so four times the data halves the
error.

**"The model learned it, so it must be right."**
The model learned *some numbers*. It learned them from *your data*, under *your loss*, inside
*your chosen architecture*. Every one of those four is a place for an error to hide.

**"A high score means the model is good."**
A high score means the model is good *at the thing you measured, on the data you measured it
on*. Those are narrow claims, and the gap between them and the claim you want to make is where
disasters live.

**"I understand it because I followed along."**
This is the most important one in the lesson, and it is about *you*, not about AI. Familiarity
feels exactly like understanding. The only way to tell them apart is to try to produce the
thing without the source in front of you. That is why this repository requires you to *produce*
rather than *recognise*, and why the mastery table records evidence and not impressions.

**"I need to finish the mathematics before I can start building."**
No. You need the *idea* of the mathematics, and you need it in the right order. Stage 2 runs in
parallel with Stage 1 for exactly this reason. And gaps you hit while working are gaps you
remember; gaps you anticipate in the abstract are gaps you forget.

---

## Session A — Questions for active recall

Answer these **without looking back at the note**. These are not multiple choice and there is no
fastest way through them. If you cannot answer one, say so plainly — that is useful information,
and I would rather have it than a guess.

1. Give one real example of a *search* system, one of a *learning* system, and one of a
   *goal-directed* system. Which of these do modern large language models actually do?
2. In one sentence, and without using the word "statistics": what is the difference between a
   normal program and a learning system?
3. Your model gets 99% accuracy on a dataset where 1% of cases are fraud. What is the model
   most likely doing?
4. "I trained it on 100,000 examples, so it must be good." Name three things that number does
   not tell you.
5. Give one concrete example each of AI application development, ML engineering, and AI
   research. For each, say what the standard of proof is.
6. Choose one paper or blog post about ML from the last month. Write the three lines: the
   claim, the baseline it beats, and one thing that would make you doubt it. Keep this — you
   will do this every week from here on.

---

## Session A — Exercises

**Level 1 — recall and direct application**

1. Write down the three roles (application development, ML engineering, research) and one
   sentence describing the standard of proof for each.

**Level 2 — reasoning and application**

2. You are given a dataset of customer churn with 5% churners. A colleague reports 95% accuracy.
   (a) What trivial model achieves 95%? (b) What would a better metric look like, and what
   would it be called? (c) What business question decides which of the two you should use?

**Level 4 — research practice**

3. Choose one paper or blog post about ML from the last month. Write the three lines: the
   claim, the baseline it beats, and one thing that would make you doubt it. Keep this — you
   will do this every week from here on.

---
---

# SESSION B — Learning from data: the core idea

## Learning objectives

By the end of Session B you should be able to:

1. Explain what "**learning from data**" means in terms of a program, using a sentence you could
   say out loud.
2. Walk through the **eight-step chain** from "there is a relationship in the world" to "here is
   a model", and name the step where mathematics takes over from guesswork.
3. Say which steps of that chain are **human choices**.
4. Build a bag-of-words matrix by hand and say two things about it that matter for real text.

---

## B1. What "learning from data" actually means

This is the heart of the lesson. If you get this one right, the rest of the course makes sense.
If you get it wrong, everything downstream will feel like memorisation.

### B1.1 The core sentence

> **A normal program has the rules written by a human. A learning system has the rules
> *approximated from data*, by a procedure that adjusts numbers inside the program until the
> numbers stop improving.**

Let me make that concrete, because "rules approximated from data" is easy to nod at and hard
to actually picture.

### B1.2 Two programs, side by side

**A normal program** (predicting a topic from a fixed rule):

```python
def classify(text):
    if "striker" in text or "goal" in text:
        return "sports"
    if "bill" in text or "parliament" in text:
        return "politics"
    return "unknown"
```

Everything is decided by the human who wrote those rules. The data never enters. If the world
changes and the vocabulary of sport changes, this program is still confidently wrong.

**A learning system** (the same task, but the words and their weights come from data):

```python
def classify(text, weights):
    score = sum(weights.get(word, 0) for word in tokenize(text))
    return "sports" if score > 0 else "politics"

# Now: how do we get `weights`?
#
#   Option A (programmer):  weights = {"striker": 1, "goal": 1, "bill": -1}
#                                       ^ a human decided
#   Option B (learned):     fit them from 10,000 labelled documents
#                                       ^ the data decided
```

**That is the whole difference.** One table of numbers moved from "written by a human" to
"worked out from data".

### B1.3 Scaling that up: what is actually being estimated

In a real model there is not one table. There are millions of numbers. But the *structure* is
identical:

| Component | In a normal program | In a learning system |
|---|---|---|
| The **shape** of the program | Written by a human | Chosen by a human (this is the **architecture**) |
| The **numbers inside it** | Written by a human | **Estimated from data** (these are the **parameters**) |
| The **rule for adjusting them** | Does not exist | Gradient descent (or similar) |
| The **measure of "better"** | Does not exist | The **loss function** |
| The **data** | Optional | Required |

**The one thing that is always the same in both cases:** a human chooses the *shape* and the
*measure*. The machine only ever fills in the numbers.

> **This is the single most useful thing to internalise.** Machine learning is not the machine
> deciding what matters. It is the machine estimating numbers, inside a structure you chose,
> according to a score you defined, using data that may or may not match reality.

### B1.4 The chain, end to end

This is the spine of the whole field. Follow it carefully — each step has a name you will meet
again.

```
1. There is a real relationship in the world.
   e.g. the topic really does depend on which words appear.
   We do not know it. We cannot know it. We can only hope to approximate it.

        ↓  Step 2 is a CHOICE made by a human

2. We choose a family of functions to search.
   e.g. "score(topic) = w_striker*count(striker) + w_goal*count(goal) + ..."
   The family is called a HYPOTHESIS CLASS.
   If the truth is not in the family, no amount of data will help.

        ↓  Step 3 is a CHOICE made by a human

3. We choose a LOSS FUNCTION: what does "wrong" mean?
   e.g. minus the log of the probability the model gave to the correct topic.

        ↓  Step 4 is where the trouble starts

4. The quantity we actually want to minimise is:
       R = expected loss over ALL possible documents.
   We cannot compute this. We do not have all possible documents.
   R is an EXPECTED VALUE.

        ↓  Step 5 is the whole statistical game

5. So we estimate it from the documents we have:
       L = average loss over our 10,000 labelled documents.
   This is an EMPIRICAL MEAN. It is a different object from R.
   The two are connected only by the law of large numbers,
   which requires assumptions that real data violates.

        ↓  Step 6

6. We minimise L using a SEARCH PROCEDURE (gradient descent).
   This finds numbers that are good for OUR 10,000 documents.

        ↓  Step 7

7. We check on data we never trained on.
   If the model is good on data it has never seen,
   it has learned something about the RELATIONSHIP.
   If it is only good on data it trained on,
   it has memorised the sample.
```

**Step 4 → 5 is the single most important junction in machine learning.** Everything in Stage 1D
exists to make that junction rigorous. Lesson 01 gives you the first, honest version of it.

**Step 2 and 3 are where human judgement enters, and where most people forget that human
judgement entered.** The "architecture" and the "loss" are choices with consequences.

---

## B2. The running example, started

We will carry one problem through all eight stages. Not as an extra task — as the *spine* of the
course.

> **The problem:** given a short piece of text — a headline, a review, a support ticket —
> decide which topic it belongs to. Four topics: `sports`, `politics`, `technology`, `health`.

**Why this problem:**

- **It is ML-native.** This is the shape of the job people actually do: document routing,
  moderation, tagging, support triage, spam filtering. Same problem, different data.
- **It is cheap.** No GPU, no paid API, no huge download. A bag-of-words model trains in
  seconds. A small transformer on a few thousand examples trains on a CPU in minutes.
- **Every stage attaches naturally.** A bag-of-words model *is* a matrix (Stage 1C). The class
  scores *are* probabilities (Stage 1D). The loss *is* cross-entropy (Stage 1E). The whole thing
  ends at a transformer (Stage 6).
- **The metric trap is at its sharpest**, because topic datasets are imbalanced. This is the
  real, everyday version of the "99% accuracy" trap.
- **Nothing is hidden.** In the early stages you can see every word of every document.

**The tiny worked example** we will use for a long time — three documents, four words:

| Doc | Words | Topic |
|---|---|---|
| d1 | striker, goal | sports |
| d2 | striker, striker, match | sports |
| d3 | bill | politics |

Which gives the **bag-of-words matrix** — one row per document, one column per word, a count
where the word appears:

$$
\begin{array}{c|cccc|c}
 & \text{striker} & \text{goal} & \text{match} & \text{bill} & \text{topic} \\
\hline
d1 & 1 & 1 & 0 & 0 & \text{sports} \\
d2 & 2 & 0 & 1 & 0 & \text{sports} \\
d3 & 0 & 0 & 0 & 1 & \text{politics}
\end{array}
$$

**Your first task, right now, before any code. Answer these four:**

1. **How many words are there in total?** (2 + 3 + 1 = 6)
2. **How many distinct words?** (4: striker, goal, match, bill)
3. **How many of the 12 cells in the matrix are non-zero?** (4) **What fraction of the matrix is
   actually filled in?** ($4/12 = 1/3$)
4. **If a model always answered "sports", what accuracy would it get?** (2 out of 3 = **67%**)

Now sit with answers 3 and 4.

**Answer 3 is a fact about all text data.** Real documents use thousands of distinct words, and
almost every cell is zero. Real text matrices are roughly **99% empty**. That single fact is why
text needs its own linear algebra, its own computational tricks, and its own hardware story
later. You will meet it again in Stage 1C (sparse matrices), Stage 5 (why your laptop manages),
and Stage 6 (embeddings, which are dense vectors precisely because sparse vectors are awkward).

**Answer 4 is the metric trap, live, in three documents.** A model that has learned *nothing at
all* — that just always says "sports" — scores 67% accuracy. If you later train a real model
and it reports "71% accuracy", you have learned almost nothing about whether your model is
good. **Accuracy on an imbalanced dataset is close to meaningless.** This is why Stage 3
teaches precision, recall, and F1, and why the baseline in our pipeline is "always predict the
most common class" — you must beat *that*, not zero.

Hold onto both. They are the same lesson wearing different clothes: **a number means nothing
until you know what it is a number *of*.**

**What we will do with it, stage by stage:**

| Stage | What happens to this problem |
|---|---|
| 1A | Counting words. Vocabulary size, document frequency. The mean of a set of counts, by hand |
| 1B | A class score as a *function* of a weight. Find the best weight with calculus. Gradient descent, by hand |
| 1C | The matrix above, generalised. A document is a **vector**. Matrix multiplication is literally "score each word by its weight". Sparsity |
| 1D | Class scores become probabilities. The confusion matrix. Why answer 4 above is a trap. $P(\text{topic} \mid \text{text})$ vs $P(\text{text} \mid \text{topic})$ |
| 1E | Entropy of a label distribution. Cross-entropy. Why the loss is a log at all. Information gain |
| 2 | Write a **tokeniser** and a **bag-of-words counter** yourself. Build the matrix in code. **Check it against the by-hand matrix above** |
| 3 | Real dataset. Split. Baseline: always predict the most common class. Logistic regression. Unigrams vs bigrams. Overfitting. Find a leak on purpose. Accuracy vs precision/recall vs F1 |
| 4 | A small MLP on the same bag-of-words, then a **learned embedding table** — a matrix you train. Watch the loss curve. Debug a divergence |
| 5 | The same model in PyTorch. Checkpoints, a real experiment log, a test that catches a real bug |
| 6 | Proper subword tokenisation, pre-trained embeddings, attention, **a small transformer you write yourself**, then fine-tune a small pre-trained model |
| 7 | A real hypothesis, an ablation study, and an honest write-up |

**Why this example is easy to replace.** The thread is a table, not something built into the
lessons. If a different problem suits you better, the rethreading is one edit per row, not a
rewrite. The three-document example is deliberately tiny so that nothing is hidden.

---

## Session B — Questions for active recall

1. Name the eight steps in the chain from "there is a relationship in the world" to "here is a
   model". Which one is a purely human choice? Which two?
2. Step 4 of that chain cannot be computed. Explain why, and say what step 5 does instead.
3. Using the three documents in B2: a model that always answers "sports" gets 67% accuracy.
   Explain why that number is close to meaningless, and name the metric you would use instead
   and what it would tell you that accuracy does not.

---

## Session B — Exercises

**Level 1 — recall and direct application**

1. For the three documents in B2: count the total words, the distinct words, and the fraction
   of the matrix that is non-zero. Why does that fraction matter so much for real text data?

**Level 2 — reasoning and application**

2. For the three documents in B2: (a) a rule that classifies a document as "sports" whenever it
   contains the word "striker" — what accuracy does it get? (b) a rule that classifies every
   document as "sports" — what accuracy? (c) Which is the *baseline*, and why must your real
   model beat the baseline rather than beat zero?

**Level 3 — synthesis and critique**

3. Take the eight-step chain from B1.4. For the text-topic classifier, name what "the family of
   functions" and "the loss" are, in concrete terms. Then describe what happens if the true topic
   depends on something not in the word list.
4. Design a test that would distinguish "the model learned the relationship" from "the model
   memorised the training set", using only the three documents. What result would each hypothesis
   produce?

---
---

# SESSION C — Doing research: the pipeline, the roles, the traps

## Learning objectives

By the end of Session C you should be able to:

1. List the **eleven steps** of an ML project pipeline, and name the three people skip most
   often — and what the consequence of each skip is.
2. Explain the difference between **AI application development**, **ML engineering**, and
   **AI research**, and what different standards of proof apply to each.
3. Describe the **actual weekly work** of a research engineer, step by step.
4. Describe the **scientific method** as it applies to ML, and explain why the hypothesis comes
   *before* the experiment.
5. Name the **top traps** ahead, so you can see them coming.

---

## C1. The complete pipeline of an ML project

Almost every beginner thinks an ML project is: get data → train model → done. Here is what it
actually is.

```
 ┌────────────────────────────────────────────────────────────────┐
 │ 1. FRAME THE PROBLEM                                            │
 │    What are we predicting? For whom? What decision follows?    │
 │    What does a mistake cost?                                    │
 │    ⚠ Most projects die here, and nobody notices.               │
 ├────────────────────────────────────────────────────────────────┤
 │ 2. GET DATA + UNDERSTAND IT                                    │
 │    Where does it come from? How many rows?                     │
 │    What's missing? What's wrong? What's duplicated?            │
 │    ⚠ Look at it. Actually plot it. Read 20 rows.               │
 ├────────────────────────────────────────────────────────────────┤
 │ 3. CLEAN IT                                                    │
 │    Fix types, fix units, handle missing values,                │
 │    find and remove errors, deal with outliers deliberately.    │
 │    ⚠ This is usually more work than the modelling.            │
 ├────────────────────────────────────────────────────────────────┤
 │ 4. SPLIT (before any preprocessing that learns)                │
 │    train / validation / test.                                  │
 │    ⚠ Splitting LATE is how data leakage happens.               │
 ├────────────────────────────────────────────────────────────────┤
 │ 5. FEATURES (representation)                                   │
 │    Turn raw rows into numbers the model can use.                │
 │    Scaling, encoding, embeddings.                              │
 ├────────────────────────────────────────────────────────────────┤
 │ 6. CHOOSE A BASELINE                                           │
 │    The simplest thing that could work. Record its number.      │
 │    ⚠ Without this, "91%" means nothing.                        │
 ├────────────────────────────────────────────────────────────────┤
 │ 7. MODEL + LOSS + OPTIMISER                                    │
 │    Train. Watch the loss curve. Fix what the curve tells you.  │
 ├────────────────────────────────────────────────────────────────┤
 │ 8. EVALUATE PROPERLY                                           │
 │    On validation. With the right metric. With error analysis.  │
 │    Compare against the baseline. Run ablations.                │
 ├────────────────────────────────────────────────────────────────┤
 │ 9. TEST ONCE                                                   │
 │    The held-out set. Now, and then. Not before.                │
 ├────────────────────────────────────────────────────────────────┤
 │ 10. DEPLOY                                                     │
 │     Package it. Monitor it. Detect when the world changes.     │
 │     ⚠ Deployment is where most models actually fail.           │
 ├────────────────────────────────────────────────────────────────┤
 │ 11. MAINTAIN                                                    │
 │     Retrain. Monitor for drift. Record what you learned.       │
 └────────────────────────────────────────────────────────────────┘
```

**The three things people skip, in order of how often they skip them:**

1. **Step 1 (frame the problem).** People train a model before agreeing on what the model is
   *for*. Then they discover the metric was wrong.
2. **Step 6 (baseline).** Without it, no improvement is measurable.
3. **Step 9 discipline.** Touching the test set early is invisible and permanent.

**Notice that steps 1–6 have nothing to do with neural networks.** This is the honest answer to
"why is my model not working": usually it is steps 2, 3, or 6.

---

## C2. The three roles, and their different standards of proof

You will spend your career moving between these. Knowing which one you are in tells you how
much evidence a claim needs.

| | **AI application development** | **ML engineering** | **AI research** |
|---|---|---|---|
| **Optimises for** | A working product, on time, within spec | A reliable, reproducible, engineered system | A new or better-understood result |
| **Deliverable** | A deployed system | A maintained pipeline | A finding, a method, a critical analysis |
| **The question** | "Does it do the job?" | "Will it keep working, and will we know if it stops?" | "Is this true, and how sure are we?" |
| **Standards of proof** | It works on the spec cases | It works reliably and is maintainable | Controlled comparison, stated assumptions, quantified uncertainty, honest limitations |
| **Failure mode** | Solving the wrong problem well | Sophistication without rigour; silent fragility | Novelty without evidence |

**Why the order matters for your learning.** The order in this repository is foundations-first
because of the third column. A research claim that is not backed by controlled evidence and a
stated uncertainty **is not a result** — it is an anecdote. The foundational stages install the
standards of proof *before* the habits of shipping are learned. It is much harder to learn
rigour later than to learn it now.

**But:** a working demo can be a legitimate success in application work. The mistake is applying
research standards to an application, or application standards to research. Know which one
you are in.

---

## C3. What a research engineer actually does all week

This is the part nobody tells you, and the gap between this and "learning to code an LSTM" is
enormous.

```
A TYPICAL WEEK OF RESEARCH WORK

MON    Read. 2-3 papers. Not the method — the ABSTRACT, the FIGURES, the
       EXPERIMENTAL SETUP, the LIMITATIONS section. Write one line per paper:
       claim / baseline / what would make me doubt it.

TUE    Reproduce. Run someone else's published result on their data or
       your data. Usually it does not work. Find out why. THIS IS THE JOB.
       The gap you find is more valuable than the result.

WED    Baseline. Implement the simplest thing that could work. Get a number.
       This number is your reference for everything that follows.

THU    Change one thing. One. Write down the hypothesis first:
       "If I add feature X, then metric Y should improve, because Z."
       Run it. Measure. Record.

FRI    Analyse. Where does the model fail? On which examples? Is the
       improvement real or noise? Write it up honestly, INCLUDING the
       parts that did not work.

ALWAYS Seed everything. Log everything. Commit every change with a
       message that says WHAT changed and WHY. Record the commit hash
       next to every number you report.
```

### C3.1 The four habits that separate researchers from people who train models

**1. Write the hypothesis before the experiment.** Not after. A hypothesis written afterwards is
a rationalisation, and you cannot tell the difference — which is exactly why you write it first.

**2. Change one thing at a time.** If you change three things and the metric moves by 2%, you
have learned nothing about *why*. You have learned that *something* moved.

**3. Record failures.** Most of what a researcher knows is "this did not work, and here is why".
It is almost never written down, and it is the most valuable part of the job.

**4. Report honestly, including the negative results.** A result with a stated limitation is
useful. A result with hidden limitations is a trap you have set for whoever reads it — often
yourself, in six months.

### C3.2 The metric trap, concretely

A colleague says: *"I trained a model, it gets 93% accuracy, so it works."*

Here is what is missing from that sentence:

- **93% of what?** A dataset where 7% are positive? Then "always predict negative" scores 93%.
- **What was the baseline?** If the trivial model gets 92%, the model has added 1% and 40 lines
  of code.
- **On which data?** The test set it has never seen, or the training set it memorised?
- **What does a mistake cost?** Missing a fraud case and falsely flagging a customer are not
  equally bad, and a single metric cannot represent both.
- **How confident are we?** With 200 test cases, 93% vs 91% is not a meaningful difference. You
  need to know the uncertainty.

None of these questions are pedantic. Each one, left unasked, is how a useless system ships.

---

## C4. The scientific method, applied to ML

One more piece of machinery, because it is what separates Stage 7 from Stage 3.

```
        ┌──────────────┐
        │  OBSERVE     │  Something happened. Loss diverged. Accuracy is 61%.
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │  QUESTION    │  Why? What would explain this?
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │  HYPOTHESIS  │  "I think the input features have wildly different
        │              │   scales, so the gradient is dominated by the large one."
        └──────┬───────┘  ← WRITTEN DOWN, BEFORE THE EXPERIMENT
               ▼
        ┌──────────────┐
        │  PREDICTION  │  "If I scale the features, the loss curve should stop
        │              │   spiking and the metric should rise."
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │  EXPERIMENT  │  Change ONE thing. Measure. Record the commit hash.
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │  ANALYSIS    │  Did it work? Was the improvement bigger than the noise?
        │              │   What ELSE did the change affect?
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │  UPDATE      │  Confirm, refine, or reject the hypothesis. Write it down
        │              │   either way.
        └──────┬───────┘
               └──────► back to QUESTION
```

**Two things that make this different from a debugging session:**

1. **The hypothesis is written before the experiment.** Otherwise you cannot distinguish a
   confirmed prediction from a rationalisation.
2. **The experiment changes one thing.** Otherwise you cannot attribute the effect.

And one thing that makes it different from pure science: **the experiment must be repeatable by
someone else, and by you in six months.** That is the reproducibility discipline again.

---

## C5. The traps ahead — a preview

This section exists so you can *see* the traps. The full register is
[`hard-parts.md`](../../curriculum/hard-parts.md), and it is worth reading now, in
full, because several of these will cost you weeks.

**The ones that catch nearly everyone:**

1. **Your test set stops being a test set** the first time you look at it and change something.
   Invisible, permanent, and it makes all your later numbers optimistic.
2. **Data leakage** — the score looks impossibly good, and it is, for the wrong reason.
3. **A metric that does not match the question** — 99% accuracy on a 1% positive class.
4. **No baseline** — so "91%" has nothing to be compared against.
5. **Reproducibility as an afterthought** — "it gave 94% last Tuesday" and nobody can reproduce it.
6. **The model does not learn, and you change the architecture** when the real cause is a
   learning rate, a badly scaled input, or a one-character bug in the loss function.
7. **Probability skipped** because "the algebra is fine". It is not a separate subject; it is
   *the* subject.
8. **Tutorial hell** — the feeling of progress with none of the capability.

**The ones that are conceptually hardest, in order:**

1. $\mathbb{E}[X]$ vs $\bar{X}$ — a property of a distribution vs a computation on a sample.
2. Estimator bias and variance — "the average of many samples is the truth" is *close*, and
   *close* is where the errors live.
3. Probability vs likelihood — same notation, different meaning, opposite conclusions.
4. The chain rule — because backpropagation is nothing else.
5. Matrix shapes and dimensions — silent when wrong.

**Read [`hard-parts.md`](../../curriculum/hard-parts.md) in full.** It is 20 minutes of
reading that will save you weeks.

---

## Session C — Questions for active recall

1. List the eleven pipeline steps in order, from memory. Which three do people skip most
   often, and what is the consequence of skipping each?
2. Why must the hypothesis be written before the experiment, and why must the experiment change
   one thing at a time?
3. You read a paper that reports a large accuracy gain over the previous state of the art.
   Name three questions you would ask before believing it.

---

## Session C — Exercises

**Level 1 — recall and direct application**

1. List the eleven pipeline steps in order, from memory.

**Level 2 — reasoning and application**

2. You join a team whose model scores 96% on the test set. The baseline (predict the majority
   class) scores 95%. The model has 400 lines of code. Write a short paragraph to the team
   lead: what would you need to know before celebrating, and what is the most likely
   explanation for the 1% gain?

**Level 4 — research practice**

3. Write a one-paragraph hypothesis about the text-topic problem, in the form:
   *"If I ______, then ______ will improve, because ______."* It must be falsifiable and
   specific enough to be tested. Then name the baseline and the metric you would use to
   decide whether it worked.

---
---

# Shared material

Use this at the end of Session C, or whenever you want the whole lesson in one view.

## Summary of essential ideas

1. **There is no agreed definition of intelligence.** Operationally, it is choosing actions that
   achieve given goals under uncertainty, based on experience. Today's ML systems score well on
   search and learning, poorly on adaptation, and zero on choosing their own goals.
2. **AI ⊃ ML ⊃ deep learning**, and the difference is *where the rules come from*: written by a
   human, or estimated from data.
3. **Learning from data** means the numbers inside a program are estimated from data, inside a
   structure you chose, according to a loss you defined.
4. **The chain from world to model has eight steps**, and the critical junction is step 4→5:
   the quantity you want (an expected value) can only be estimated (by an empirical mean).
5. **Steps 2 and 3 — architecture and loss — are human choices**, and most people forget that
   human judgement is in there.
6. **An ML project is a pipeline of eleven steps**, and the steps people skip (frame the
   problem, baseline, test-set discipline) are the ones that cause failure.
7. **The three roles have different standards of proof.** A research claim without controlled
   evidence and a stated uncertainty is not a result.
8. **The researcher's week is: read, reproduce, baseline, change one thing, analyse, write it
   down honestly.**
9. **The single most valuable thing to internalise:** the machine estimates numbers. It does
   not choose the structure, the loss, or the metric.
10. **Familiarity is not understanding.** Only production counts.

## Key terminology

- **AI (artificial intelligence)** — the field of building systems that perform tasks requiring
  intelligence; broader than ML. Includes symbolic rules, search, planning, and learning.
- **ML (machine learning)** — the subfield where a system improves at a task through data
  rather than through human-written rules.
- **Deep learning** — ML using multi-layer neural networks. A difference of *model family*, not
  of *goal*.
- **Parameter** — a number inside a model that the training procedure estimates from data.
- **Architecture** — the human-chosen shape of the model; the family of functions being searched.
- **Hypothesis class** — the set of functions your architecture allows.
- **Loss function** — the definition of what "error" means, and therefore what is optimised.
- **Objective function** — the quantity actually being minimised, often the loss plus a
  regularisation term.
- **Training set / validation set / test set** — data for fitting parameters / choosing
  settings / one final honest measurement.
- **Hyperparameter** — a setting of the learning procedure that is not learned from data
  (learning rate, depth, batch size). Chosen on the validation set.
- **Baseline** — the simplest model that could work, used as the reference any improvement must
  beat.
- **Pipeline** — the full sequence of steps from raw data to a deployed, monitored system.
- **Data leakage** — information from the test set or the future reaching the model during
  training, inflating apparent performance.
- **Generalisation** — performing well on data not seen during training.

Every term above is defined in [`glossary.md`](../../glossary.md).

## Further reading

- Deisenroth, Faisal, Ong, *Mathematics for Machine Learning* — Chapter 1 (Introduction and
  Motivation). Free PDF: <https://mml-book.com> (verify at <https://mml-book.github.io/>).
  *Why:* Chapter 1 is the best short answer to "why does ML need this mathematics?", framed
  exactly the way this lesson is framed. *Prerequisites:* none.
- Goodfellow, Bengio, Courville, *Deep Learning* — Chapter 1 (Introduction) and Chapter 5
  (Machine Learning Basics). Free online: <https://www.deeplearningbook.org/>.
  *Why:* the standard reference, and it takes "learning from data" seriously rather than
  waving at it. Read Chapter 1 now; Chapter 5 after Stage 3.
- 3Blue1Brown, *Essence of Linear Algebra* — video series.
  *Why:* the best intuition for matrices and vectors, and the best demonstration of why
  mathematics is worth having. *Caution:* watch it, but **always** follow up by computing by
  hand. Passive viewing builds recognition, not ability. See
  [`hard-parts.md` §E2](../../curriculum/hard-parts.md).
- scikit-learn, *Working with Text Data* — <https://scikit-learn.org/stable/tutorials/text.html>
  *Why:* the clearest practical introduction to turning text into features, and it names every
  trap as you go. Read in Stage 2, just before you build the bag-of-words matrix.
- Stanford CS229 course materials — <https://cs229.stanford.edu/>.
  *Why:* the reference lecture notes for the machine-learning mathematics. Use in Stage 3 to
  check a derivation, not as a first course.

Full annotated list: [`references.md`](../../references.md).

## Before moving on

**After Session A:**
- [ ] Give one real example each of a search system, a learning system, and a goal-directed
      system, and say which of these modern large language models actually do.
- [ ] Explain what "learning" adds to a program, in terms of what is human-written and what is
      estimated.
- [ ] Explain why "99% accuracy" might be a useless model.
- [ ] Name three things "I trained it on 100,000 examples" does not tell you.

**After Session B:**
- [ ] Explain the difference between a normal program and a learning system, in your own words,
      without using the words "statistics" or "machine learning".
- [ ] Name the eight steps of the chain and identify which involve a human choice.
- [ ] Explain why the quantity you want to minimise cannot be computed, and what is done
      instead.
- [ ] Count the words in the three documents, build the bag-of-words matrix, and explain why
      the accuracy of "always predict sports" is a trap.

**After Session C:**
- [ ] List the eleven pipeline steps and name the three most-skipped.
- [ ] Give one example each of AI application development, ML engineering, and AI research.
- [ ] Say why the hypothesis is written before the experiment, and why only one thing changes.
- [ ] Name at least four of the traps in `hard-parts.md` from memory.

**Not yet required** (recognise them, do not worry): the formal definition of a function; the
chain rule; why gradient descent is called descent; what a matrix is in formal terms; what
"distribution" means formally; what cross-entropy is. All of these are coming, and all of them
will be *much* easier once you have this map in your head.

---

**Next lesson:** [`lesson-01-the-nature-of-mathematical-reasoning.md`](../mathematical-reasoning/lesson-01-the-nature-of-mathematical-reasoning.md)
— the nature of mathematical reasoning, and the expected value vs empirical mean distinction
that Step 4→5 of the chain depends on.
