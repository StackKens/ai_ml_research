# Dataset card — 20 Newsgroups, 4 categories

**For:** Stage 3 (ML foundations), running example.
**Status:** downloaded and verified on 20 October 2026.

---

## 1. What it is

A subset of the **20 Newsgroups** corpus: real newsgroup posts, collected in 1995, labelled by
which discussion group they came from. We use **four categories** so the first run stays small
enough to finish on a laptop and the class structure stays visible.

| Category | Topic |
|---|---|
| `alt.atheism` | religion / atheism arguments |
| `rec.sport.baseball` | baseball |
| `sci.space` | space and NASA |
| `talk.politics.misc` | general politics |

**Why this one, and not all 20.** The point of Stage 3 is the *method*, not the leaderboard.
Four categories give a class problem with a real, non-trivial structure and a vocabulary small
enough to reason about. All 20 would add categories that are near-duplicates of each other
(`comp.windows.x` vs `comp.sys.windows.x`) and multiply the time without multiplying the
learning.

---

## 2. Getting it

```python
from sklearn.datasets import fetch_20newsgroups

CATEGORIES = ["alt.atheism", "rec.sport.baseball", "sci.space", "talk.politics.misc"]

train = fetch_20newsgroups(subset="train", categories=CATEGORIES,
                            shuffle=True, random_state=42)
test  = fetch_20newsgroups(subset="test",  categories=CATEGORIES,
                            shuffle=True, random_state=42)
```

### ⚠ The download is slow — this is not a hang

**Measured: 796 seconds (13 minutes 16 seconds)** for the first download on this machine's
connection. It downloads the **entire corpus, train and test together**, so there is only ever
one slow download.

**What to do:**

1. **Start it, then walk away.** Do the reading while it downloads.
2. **Do not kill it.** A killed download restarts from zero. This cost real time once already.
3. It is cached afterwards. **The test split then loads in 0.9 seconds** (measured), and every
   later run is instant.

> **Correction, recorded rather than quietly fixed.** An earlier version of this card said the
> test subset was "a separate download" that "takes a similar time". That was wrong. The first
> `fetch_20newsgroups` call downloads the complete archive; the second call, for the other
> split, is served from the cache and returns in under a second. The 13 minutes is a
> **one-time** cost, not a per-split one.

**Where the cache lives:** `~/scikit_learn_data/20news_home/` (i.e.
`C:\Users\akwes\scikit_learn_data\20news_home\`). It is **outside the repository** and
correctly so — datasets do not go in git (see `conventions.md` §4).

**If it will not complete on your connection,** say so and we will use a lighter corpus. The
method being learned does not depend on *this* corpus, only on the corpus being real and
messy.

---

## 3. What is actually in it

**Training set: 2,135 documents. Test set: 1,420 documents.**

| Category | Train | Share | Test | Share |
|---|---|---|---|---|
| `rec.sport.baseball` | 597 | 28.0% | 397 | 28.0% |
| `sci.space` | 593 | 27.8% | 394 | 27.7% |
| `alt.atheism` | 480 | 22.5% | 319 | 22.5% |
| `talk.politics.misc` | 465 | 21.8% | 310 | 21.8% |

**The two distributions match almost exactly.** That is deliberate — scikit-learn's `shuffle`
and stratified split produce a representative test set — and it is a property worth *checking
for* rather than assuming. If your train and test distributions differ, you introduced a
problem, and it is a serious one: a score difference between the two splits tells you
something is wrong with the split, not about the model.

### The baseline you must beat

| Model | Accuracy |
|---|---|
| Always predict `rec.sport.baseball` (the majority class) | **28.0%** |
| Predict uniformly at random | 25.0% |
| **A model that has learned nothing** | **28.0%** |

**Write this number down. It is the most important number in Stage 3.**

Any result you report without it is uninterpretable. A model at 85% has beaten 28% by 57
points, which is a real result. A model at 30% has beaten nothing at all.

### And a correction to Lesson 00's example

Lesson 00 §B2 used three documents where the majority-class baseline scored **67%**, making the
accuracy trap dramatic. On this real dataset the baseline is **28%** and random is **25%**.

**The trap is the same; only its size changed.** The lesson is *not* "accuracy is always
useless" — it is **"always compute the baseline before you interpret a number."** The more
balanced the classes, the smaller the gap the trap opens, and the easier it is to fool yourself
by not checking. That is a more useful lesson than the dramatic version, and it is the reason
we do not trust a metric until we have compared it to something trivial.

---

## 4. The messiness, which is the point

This corpus is real data from the internet. Here is what is actually in it, **measured on the
2,135 training documents** rather than assumed:

| Mess | Measured | What it does to you |
|---|---|---|
| **Headers** (`From:`, `Subject:`, `Organization:`, `Lines:`, `NNTP-Posting-Host:`) | **100%** of documents | Pure leakage. `Subject:` usually *states the topic*. Strip them, and strip them **before** the split. |
| **Quoted replies** (`> ... writes:`) | **5%** of documents | The quoted text is someone else's post, about a different topic. It teaches the model the wrong thing. |
| **Subject lines shared with train** | **36.6%** of the 1,420 test documents | A test document whose `Subject:` also appears in a training document. A model keying on subjects has seen over a third of the test set. |
| **Boilerplate** | `News-Software:`, `NNTP-Posting-Host:` etc. in most posts | Useless features, thousands of times. TF-IDF partly neutralises them; stripping is cleaner. |
| **Class imbalance** | 21.8% – 28.0% | Mild, and enough to matter. See §3. |
| **Stop words everywhere** | — | "the", "and", "of" appear in everything and distinguish nothing. |
| **Topic drift within a class** | — | `alt.atheism` is full of *arguments about* religion, not just statements about it. |

**A real document, so you can see it:**

```
From: dbm0000@tm0006.lerc.nasa.gov (David B. Mckissock)
Subject: Re: Space Station Redesign Chief Resigns for Health Reasons
Organization: NASA Lewis Research Center / Cleveland, Ohio
Lines: 30
Distribution: world
NNTP-Posting-Host: tm0006.lerc.nasa.gov
News-Software: VAX/VMS VNEWS 1.41

In article <C5xuGL.Jow@skates.gsfc.nasa.gov>, xrcjd@mudpuppy.gsfc.nasa.gov (Charles J. Divine) writes...
>Writer Kathy Sawyer reported in today's Washington Post that Joseph Shea, the
>head of the space station redesign has resigned for health reasons.
```

Read the `Subject:` line. It says *"Space Station Redesign"*. A classifier that reads the
headers is not learning the topic — it is **reading the answer off the label**. That is what
leakage looks like when it is not accidental.

### ⚠ Correction: there are NO exact duplicate documents

An earlier version of this card claimed that *"the same text appears in both train and test"*
and called it *"data leakage in its purest form."* **That was wrong**, and it was checked:

```
test docs whose EXACT text also appears in train:  0 / 1420  (0.0%)
```

scikit-learn's "bydate" version of 20 Newsgroups has already had exact duplicates removed.
The claim is recorded here rather than quietly deleted, because the *instinct* behind it was
right — this corpus does leak, just through the **headers**, not through repeated text. The
real leakage vector is the 36.6% Subject-line overlap, not duplicated bodies.

**Every one of these is a trap in `hard-parts.md`, in the wild.** Handling them is not extra
work — it *is* the work.

---

## 5. The pipeline Stage 3 should build

```
  1. LOAD          fetch, with the fixed seed and the four categories
                   (load_newsgroups.py does this and prints the baseline)
  2. CLEAN         strip headers/quotes/footers; fix encoding
                   ⚠ 100% of documents carry headers, and the Subject line
                     usually states the topic. Strip BEFORE the split, and
                     never let a cleaning step learn anything from the test set
  3. SPLIT        use sklearn's train/test split — already provided above
                   ⚠ check the train and test distributions match (they do:
                     28.0 / 27.8 / 22.5 / 21.8 in both). If they do not,
                     your split is broken.
  4. VECTORISE    CountVectorizer → the bag-of-words matrix
                   ⚠ fit the vectorizer on TRAIN ONLY
  5. BASELINE     always predict the majority class → 28.0%
  6. MODEL        logistic regression (or TF-IDF + logistic regression)
  7. EVALUATE     confusion matrix, precision, recall, F1 — not accuracy alone
  8. ERROR ANALYSIS   read the misclassified documents. This is where the
                      learning is.
```

**Step 2 is where the marks are.** Most people will do 1, 3, 4, 6, 7 and skip 2 and 8, and
their model will score 95% for the wrong reasons. You will not be that person.

---

## 6. Related

| Document | What it holds |
|---|---|
| [`../../references.md`](../../references.md) | The scikit-learn text feature extraction guide — read §8.2.3 before Step 4 |
| [`../../curriculum/hard-parts.md`](../../curriculum/hard-parts.md) | §A2 test-set contamination, §A3 data leakage, §A7 baselines, §D2 preprocessing leak |
| [`../../programming/src/stage-02/README.md`](../../programming/src/stage-02/README.md) | The Stage 2 task this dataset continues from |
| [`../../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md`](../../foundations/orientation/lesson-00-the-landscape-what-ai-and-ml-actually-are.md) | Session B §B2 — the three-document version of this data |
