# Programming — Stage 2 and beyond

**Purpose:** the code that accompanies the course. Notes live in `foundations/`; code lives here.

**Status:** environment ready. Stage 2 (the first programming session) has not been started.

---

## 1. Why this directory exists

Stage 1 is mathematics. Stage 2 is computation. They run **in parallel**, alternating week by
week, because:

- Mathematics you never compute is theory that floats free of reality.
- Code you write before you understand the mathematics is a demo you cannot debug.

The rule that keeps both honest: **every program in this directory demonstrates a mathematical
idea you have already derived by hand.** There is no "just learn the library" phase.

---

## 2. Layout

```
programming/
├── README.md          # this file
├── requirements.txt   # pinned versions
├── check_env.py       # run this first; it tells you what is installed
├── src/               # your code, versioned
│   └── stage-02/      # one folder per stage
├── exercises/         # scratch space for exercise attempts
├── data/              # datasets — gitignored, never committed
└── .venv/             # the virtual environment — gitignored
```

**Rules:**

| Rule | Why |
|---|---|
| `data/` is gitignored | Datasets are large and versioned elsewhere. See `.gitignore`. |
| `.venv/` is gitignored | It is machine-specific. `requirements.txt` is the portable record. |
| Notebooks are scratch | `.gitignore` excludes `*.ipynb`. A notebook that matters becomes a script in `src/`. |
| Every script says what it demonstrates | A file named `foo.py` is useless in three years. `stage-02/bag_of_words.py` with a header comment explaining the idea it demonstrates is not. |
| One commit per exercise, with the output in the message | The commit history *is* the learning log for Stage 2. |

---

## 3. Setup

The environment is already set up for you: a virtual environment lives at `programming/.venv`
with Python 3.14, NumPy, scikit-learn, matplotlib, pytest, Jupyter, and PyTorch (CPU build).

### Verify it

```bash
cd programming
./.venv/Scripts/python.exe check_env.py      # Windows
./.venv/Scripts/python.exe check_env.py      # Git Bash
```

If that prints `ALL OK`, you are ready. If anything is missing, re-create it:

### Recreate from scratch (Windows, PowerShell)

```powershell
cd programming
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### Recreate from scratch (Git Bash)

```bash
cd programming
python -m venv .venv
./.venv/Scripts/python.exe -m pip install --upgrade pip
./.venv/Scripts/python.exe -m pip install -r requirements.txt
./.venv/Scripts/python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
```

**Always activate it**, so that `python` means the right Python:

```bash
source .venv/Scripts/activate      # Git Bash
.\.venv\Scripts\Activate.ps1       # PowerShell
```

### Why a virtual environment

An environment is an isolated set of packages for one project. Without it, every project on the
machine shares one Python installation, and installing a package for one project can break
another. This is the same reason as "never work on the main branch": **isolation makes failures
recoverable and results reproducible.**

The portable record of the environment is `requirements.txt`, not the environment itself. That
file is what you will read in two years and what you will send to someone reproducing your
result.

---

## 4. The PyTorch note

PyTorch is installed from the **CPU-only** wheel index:

```
--index-url https://download.pytorch.org/whl/cpu
```

The default PyPI wheel for Windows bundles CUDA and is roughly **2.5 GB**. The CPU build is a
few hundred megabytes and is all this course needs until Stage 6. If you ever need GPU support,
that is a deliberate later decision with a real download cost — not a default.

> **A trap worth knowing early** (see `hard-parts.md` §D4): the same code can give different
> results on different hardware, different library versions, and different BLAS builds. That is
> why every result we report carries the environment with it.

---

## 5. How we work in Stage 2

The workflow for every programming task, and the reason it is in this order:

```
  1. PREDICT     Before running anything, write down what you think the output
                 will be. A wrong prediction is more informative than a
                 right one — it shows exactly where the model in your head
                 is wrong.

  2. WRITE IT    Your own implementation. No libraries for the core logic.
                 You are not allowed to use `sum()`, `len()`, or NumPy for
                 Task 1 and Task 2 of the first exercise.

  3. RUN IT      On data small enough to check by eye.

  4. CHECK IT    Against the answer you derived BY HAND. This is the step
                 that is always skipped and always should be done. The
                 hand calculation is the ground truth; the code is a claim
                 about it.

  5. COMPARE     Only now, compare with the library's version. Why is it
                 faster? What does it do that yours does not? What does
                 yours do that it does not?

  6. COMMIT      One logical change. Message says what changed and why.
```

**Step 4 is the lesson.** Every "my model is broken" story you will ever hear starts with
skipping it.

### The first exercise (Stage 2, Task 1–3)

The specification is in Lesson 00 Session B, §B2 — the three-document bag-of-words matrix.

| Task | What to write | Constraint |
|---|---|---|
| 1 | A **tokeniser**: string → list of words | Decide and document how it handles punctuation, capital letters, and empty input |
| 2 | A **counter**: list of documents → the bag-of-words matrix | Build it as a `dict` of `dict`s. **Not NumPy.** You need to see the sparsity before a library hides it. |
| 3 | **The check** | Run it on d1, d2, d3 and compare against the matrix you built by hand. They must match exactly. |

Put your work in `programming/src/stage-02/`. Ask when you are ready to have it reviewed.

---

## 6. Reproducibility rules that apply from day one

These are not Stage 5 material. They are Stage 2 material, because habits formed late are
learned late.

```python
import random
import numpy as np

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
```

1. **Seed every script**, at the top, every time.
2. **Print the environment** with every result: Python version, package versions, and the git
   commit hash. `check_env.py` does this — reuse it.
3. **Never print a result without the seed and the commit that produced it.**
4. **Commit the output**, in the commit message, for every exercise. The number is the evidence;
   without it, the code is just a claim.

---

## 7. The Stage 3 dataset is already on disk

The Stage 3 corpus (20 Newsgroups, 4 categories) was downloaded and cached on 20 October 2026.
**You do not need to download it again.** The cache lives at `~/scikit_learn_data/20news_home/`,
outside the repository, which is correct — datasets do not go in git.

To see what is in it and what baseline you must beat:

```bash
./.venv/Scripts/python.exe ../machine-learning/datasets/load_newsgroups.py
```

**For reference, the first download took 13 minutes 16 seconds** on this connection. If you ever
need to re-fetch it, start it and walk away — a killed download restarts from zero. The full
dataset card is at
[`../machine-learning/datasets/newsgroups-4cat.md`](../machine-learning/datasets/newsgroups-4cat.md).

---

## 8. Related

| Document | What it holds |
|---|---|
| [`../curriculum/roadmap.md`](../curriculum/roadmap.md) | The full stage plan, and where Stage 2 fits |
| [`../curriculum/learning-system.md`](../curriculum/learning-system.md) | How a session runs |
| [`../curriculum/hard-parts.md`](../curriculum/hard-parts.md) | The traps — see §C1 (floating point), §D1 (shapes), §D3 (the seed) |
| [`../references.md`](../references.md) | The Stage 2–3 references, including the scikit-learn text tutorial |
| [`../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md`](../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md) | Session B §B2 — the running example this code implements |
