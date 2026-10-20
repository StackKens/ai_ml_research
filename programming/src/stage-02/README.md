# Stage 02 — Computational Foundations

**Your code for Stage 2 lives here.**

**Status:** not started. The environment is ready — run `../check_env.py` first.

---

## The task

Implement the bag-of-words pipeline from Lesson 00 Session B, §B2.

**The data** (three documents, four words):

| Doc | Text | Topic |
|---|---|---|
| d1 | `striker goal` | sports |
| d2 | `striker striker match` | sports |
| d3 | `bill` | politics |

**The target** — the matrix you built by hand in Lesson 00:

```
          striker  goal  match  bill
d1           1      1      0      0     → sports
d2           2      0      1      0     → sports
d3           0      0      0      1     → politics
```

---

## Task 1 — the tokeniser

A function that takes a string and returns its words, in order.

**You must decide and document:**

| Decision | Your answer |
|---|---|
| What happens to punctuation? | |
| What happens to capital letters? | |
| What happens to an empty string? | |
| What happens to whitespace between words? | |

**Constraint:** no `str.split()`, no `re`, no library. Split the string yourself, character by
character. This is not busywork — it is the first time you will build something and be
responsible for every case it handles.

**File:** `tokenizer.py`

---

## Task 2 — the counter

A function that takes a list of documents and returns the bag-of-words matrix.

**Constraints:**

- Build it as a `dict` of `dict`s. **Not NumPy, not a DataFrame.** You need to *see* the
  sparsity before a library hides it. `scipy.sparse` comes in Stage 3, once you know why it
  exists.
- No `collections.Counter` for the inner counting. Use it only to *compare* your answer
  afterwards.

**File:** `bag_of_words.py`

---

## Task 3 — the check

Run your code on d1, d2, d3 and compare against the hand-built matrix above.

**They must match exactly.** If they do not, your code is wrong — not the hand calculation.

Then answer these three, in writing:

1. **How many cells in the matrix are non-zero?** What fraction is that?
2. **What is the accuracy of a model that always answers "sports"?**
3. **Why does that number make accuracy a nearly useless metric on this data?**

**File:** `check.py` (or a section in `bag_of_words.py`)

---

## Task 4 — make it real (extension, optional)

Take a short paragraph of text you write yourself (100–300 words). Run it through your
pipeline. Then:

- What fraction of the matrix is non-zero?
- Does that fraction match the 4/12 you saw on three documents? Why is it different?
- Which words would you expect to carry the most information, and why?

**File:** `real_text.py`

---

## What "done" looks like

| Requirement | Where |
|---|---|
| All three functions work, with the edge cases documented | your code |
| A test that fails if the output changes | `test_bag_of_words.py` (pytest is installed) |
| The hand-check comparison, with your three answers written down | `check.py` |
| The commit message contains the output | git |

**Constraints that apply to every file:**

- A header comment saying **what mathematical idea this file demonstrates.** Not "does stuff".
- Every function has a docstring stating its input, its output, and what it does with bad
  input.
- The seed is set, even if this task has no randomness. Start the habit now.

---

## One more thing

Write down, in one sentence, the **thing that surprised you** in this task. "Nothing was
surprising" is an acceptable answer, but it is worth noticing that most people's first
program contains a bug they did not expect — and finding it is the point of Task 3.

---

## Related

| Document | What it holds |
|---|---|
| [`../../programming/README.md`](../../README.md) | The workflow: predict → write → run → check → compare → commit |
| [`../../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md`](../../../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md) | Session B §B2 — where this data comes from |
| [`../../curriculum/hard-parts.md`](../../../curriculum/hard-parts.md) | §D1 shapes, §D3 the seed, §C1 floating point |
| [`../../references.md`](../../../references.md) | The scikit-learn text tutorial — read §8.2.3 **after** you finish Task 2 |
