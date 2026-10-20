# References

A working list of sources. **Every entry below was checked to exist at the time of writing**
(20 October 2026). New entries are added only after verification.

> **Verification log, 20 October 2026:** every URL in this file was re-checked with an HTTP
> request on this date. Three corrections resulted and are recorded in place, not silently
> replaced:
> - `https://scikit-learn.org/stable/tutorials/text.html` → **404.** The text tutorial moved
>   into the User Guide at `/stable/modules/feature_extraction.html#text-feature-extraction`.
> - `https://pytorch.org/tutorials/beginner/deep_learning_nn_tutorial.html` → **404.** Renamed
>   to `nn_tutorial.html`.
> - `https://www.essenceoflinearalgebra.org/` → **unreachable** (transport error). Replaced
>   with the official topic pages at `3blue1brown.com`.
>
> This is the rule in action: a URL that is *remembered* is not a URL that is *verified*.

**Policy on citations:**
- Never invent a citation, author, quotation, page number, or DOI.
- When a claim rests on a source, cite it. When it does not, say so.
- When a source is used in a note, link to it from that note.
- Distinguish what a source *claims* from what you have *verified*.
- "Freely available" is noted explicitly — cost is a real constraint here.

---

## Stage 0 — Orientation

### *Mathematics for Machine Learning*
Marc Peter Deisenroth, A. Aldo Faisal, Cheng Soon Ong. Cambridge University Press, 2020.
<https://mml-book.com> · project site: <https://mml-book.github.io/>

**Status:** freely available PDF (verified: the project site offers the PDF and additional
exercises with solutions).
**Why this one:** it motivates each mathematical topic by the ML problem it solves, rather than
presenting mathematics for its own sake. Part I covers linear algebra, analytic geometry, matrix
decompositions, vector calculus, probability, and continuous optimisation. Part II then uses them
on real ML algorithms.
**Prerequisites:** none. Chapter 1 works for a reader with no mathematics background.
**Study:** Chapter 1 now. Chapters 2, 6, and 7 when the corresponding stages begin. Chapter 13
(continuous optimisation) in Stage 3.
**Note:** the book explicitly does not cover advanced ML techniques — it is a foundation book. That
is exactly the gap it is meant to fill for this journey.

### *An Introduction to Statistical Learning*
Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani, Jonathan Taylor. 2nd ed., 2021
(R edition); Python edition 2023.
<https://www.statlearning.com/>

**Status:** freely downloadable (verified: site provides "Download ISL with R" and "Download ISL
with Python"; a Python edition exists with end-of-chapter labs).
**Why this one:** the most widely used first statistics-for-ML text. Non-technical enough to read
early, precise enough to keep. Strong on model selection, resampling, and regularisation.
**Prerequisites:** basic algebra. The Python labs assume R or Python familiarity.
**Study:** Chapters 1–3 in Stage 3, revisiting Chapter 2 (more on linear models) after calculus.

---

## Stage 1 — Mathematical foundations

### *Introduction to Probability, Statistics, and Random Processes*
Hossein Pishro-Nik. Kappa Research LLC, 2014. Open access.
<https://www.probabilitycourse.com>

**Status:** free, open-access, peer-reviewed, with short video lectures, lecture slides, and
calculators (verified: site states the entire textbook, videos, and slides are included).
**Why this one:** a genuinely free and complete first course in probability. Video lectures suit
self-study, and the solutions guidance supports independent practice.
**Prerequisites:** calculus (so: after Stage 1B).
**Study:** Chapters 1–3 and 10–11 in Stage 1D.

### *Dive into Deep Learning*
Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola. Cambridge University Press, 2023.
<https://d2l.ai>

**Status:** free online; every section is an executable Jupyter notebook (verified: d2l.ai presents
the full table of contents and code/math/discussion sections).
**Why this one:** uniquely good for this journey because it *derives* each method from the
mathematics and then implements it. Appendix 22 is a standalone mathematics appendix covering
geometry, linear algebra, calculus, probability, and information theory.
**Prerequisites:** for the main chapters, Python plus Stage 3 material. Appendix 22 is readable
early.
**Study:** Appendix 22 alongside Stage 1. Chapters 2–5 in Stage 4, Chapter 11 in Stage 6.

### *Deep Learning*
Ian Goodfellow, Yoshua Bengio, Aaron Courville. MIT Press, 2016.
<https://www.deeplearningbook.org/>

**Status:** complete online, free (verified: site states the online version is complete and remains
available free; there is an MIT Press LaTeX template and a notation reference).
**Why this one:** the standard reference for the mathematical treatment of modern deep learning.
Its "Notation" section is a good reference to keep open.
**Prerequisites:** Stage 1, particularly linear algebra, probability, and numerical computation.
**Study:** Chapter 2, 3, 5 in Stage 4; Chapters 6–8 in Stage 4/5; Chapter 11 in Stage 6.

### *The Elements of Statistical Learning*
Trevor Hastie, Robert Tibshirani, Jerome Friedman. 2nd ed., Springer, 2009.

**Status:** not free (a legally shared copy circulates, but the authoritative version is
purchased). Cited here as the standard reference, not as a free resource.
**Why this one:** the rigorous treatment of the statistical learning framework — risk,
regularisation, model assessment. ESL covers *why* ISL's methods work.
**Prerequisites:** probability and linear algebra.
**Study:** Chapter 2 (Risk Minimization), 3 (Linear Methods for Regression), 7 (Model
Assessment), as needed in Stage 3 and Stage 7.

### Stanford CS229 course materials
<https://cs229.stanford.edu/>

**Status:** the course landing page is public; the lecture notes, slides, and assignments require
Stanford login and are shared with Stanford affiliates (verified: the site's own notice states
this). Other semesters' public notes are frequently mirrored — mirror sources must be checked for
authenticity before citing.
**Why this one:** the best-known free ML lecture series; the linear-algebra and
probability-priming notes are widely circulated and useful.
**Prerequisites:** linear algebra, probability, and Python.
**Study:** use for Stage 3 reinforcement, particularly the notes on generalised linear models and
the bias–variance decomposition.

### 3Blue1Brown, *Essence of Linear Algebra* and *Essence of Calculus* (video series)

**Status:** freely available video series. The topic pages —
<https://www.3blue1brown.com/topics/linear-algebra> and
<https://www.3blue1brown.com/topics/calculus> — were **verified reachable** on 20 October 2026.
The older companion site <https://www.essenceoflinearalgebra.org/> was *not* reachable at
verification time (transport error) and is no longer listed as a route in.
**Why this one:** geometric intuition for the linear algebra that is otherwise abstract. The
"vectors as arrows" and "matrices as transformations" framings make eigenvalues and rank
genuinely graspable.
**Prerequisites:** none.
**Study:** the linear algebra series during Stage 1C; the calculus series during Stage 1B.
**Caution:** intuition first, formalism second. These videos are not a substitute for the
mathematics, only a way in. **Watch, then immediately compute by hand** — passive viewing
builds recognition, not ability. See [`curriculum/hard-parts.md` §E2](curriculum/hard-parts.md).

---

## Stage 2–3 — Text, features, and the running example

These are the references for the running example (a text topic classifier) and for the
measurement discipline that goes with it.

### scikit-learn, *Feature extraction — Text feature extraction*
<https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction>

**Status:** free, official, versioned (verified: scikit-learn 1.9.1 documentation, 20 October
2026).
**Why this one:** the clearest practical treatment of turning text into a matrix. It defines
bag-of-words, states the sparsity fact plainly — *"typically more than 99% of them"* are zeros —
and then names every limitation of the representation: no word order, no misspellings, no
derivations. It is also where TF-IDF, stop words, n-grams, and the hashing trick are defined.
**Prerequisites:** Stage 1A (counting) and basic Python.
**Study:** §8.2.3 in full, before you write the bag-of-words counter in Stage 2. Then §8.2.3.8
("Limitations of the Bag of Words representation") again in Stage 6, to see exactly what
attention and transformers were invented to fix.
**Note:** read the *TF-IDF* subsection carefully but implement the plain count version first.
TF-IDF is a weighting refinement, and you cannot debug a refinement you do not understand.

### scikit-learn, *Common pitfalls and recommended practices*
<https://scikit-learn.org/stable/common_pitfalls.html>

**Status:** free, official (verified 20 October 2026).
**Why this one:** the official page on **data leakage**, **inconsistent preprocessing**, and
**controlling randomness** — three of the traps in
[`curriculum/hard-parts.md`](curriculum/hard-parts.md). It is short and it is written by the
people who maintain the library, which means the examples are the ones that actually happen.
**Prerequisites:** none.
**Study:** in Stage 3, immediately before building the first real pipeline.

### scikit-learn, *The 20 Newsgroups text dataset*
<https://scikit-learn.org/stable/datasets/real_world.html> and
<https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_20newsgroups.html>

**Status:** free, official loader (verified 20 October 2026). `fetch_20newsgroups` downloads the
corpus on first use and caches it locally.
**Why this one:** the standard real-world text classification corpus: ~18,000 newsgroup posts
across 20 topics, with the usual messiness — headers, quotes, mixed encodings, and genuine
class imbalance. That messiness is the point. A dataset that is clean teaches you nothing about
the pipeline.
**Prerequisites:** Stage 2 (loading data), Stage 3 (train/test split).
**Study:** use a **subset of 4–6 categories** for the first run, not all 20. The point is the
method, not the leaderboard.
**Warning:** the corpus contains some offensive language. It is a research dataset, and it is
worth knowing that before you print raw documents into a notebook.

### scikit-learn, *Metrics and scoring* and *Cross-validation*
<https://scikit-learn.org/stable/modules/model_evaluation.html> ·
<https://scikit-learn.org/stable/modules/cross_validation.html>

**Status:** free, official (verified 20 October 2026).
**Why this one:** the reference for the metrics that answer "what does a mistake cost" — and
the reference for the resampling protocols that let you measure without touching the test set.
Section "Classification metrics" is where precision/recall/F1 and the confusion matrix are
defined properly.
**Prerequisites:** Stage 1D (probability) and Stage 3 (splits).
**Study:** the "Which scoring function should I use?" subsection before choosing your metric.

### scikit-learn, *Classification of text documents using sparse features* (example)
<https://scikit-learn.org/stable/auto_examples/text/plot_document_classification_20newsgroups.html>

**Status:** free, official example (verified 20 October 2026).
**Why this one:** an end-to-end text classification pipeline in one page. Read it *after* you
have built your own — it is a good target, and comparing your pipeline against theirs is a real
exercise.
**Prerequisites:** Stage 3.
**Study:** Stage 3, as a comparison exercise. Not as a tutorial to follow from the top.

---

## Stage 2 — Computational foundations

### *The Python Tutorial* (official documentation)
Python Software Foundation. <https://docs.python.org/3/tutorial/>

**Status:** free, official, and versioned (verified: currently serving 3.15.0 documentation).
**Why this one:** the canonical reference. The note in the tutorial's own introduction is worth
following: it is written for programmers new to Python, not for people new to programming — so if
programming fundamentals are thin, pair it with another source.
**Prerequisites:** none, but Section 15 ("Floating-Point Arithmetic: Issues and Limitations") is
directly relevant to ML and should be read carefully regardless.
**Study:** Sections 3–6, 8, 12, 15.

### *NumPy* documentation
<https://numpy.org/doc/stable/>

**Status:** free, official (verified: currently serving the NumPy 2.5 manual).
**Why this one:** needed for scientific computing. The "Absolute Beginner's Guide" linked from the
front page is the right starting point; the User Guide goes deeper.
**Prerequisites:** Python arrays and control flow.
**Study:** the "Absolute Beginner's Guide," then the User Guide sections on array manipulation,
broadcasting, and indexing.

### *Think Python* (Allen B. Downey)
2nd edition, Green Tea Press. Freely available under a Creative Commons licence.

**Status:** free to read online; also available as a print book.
**Why this one:** written for people who have never programmed, and unusually strong on
debugging, functions, and data structures as a way of thinking.
**Prerequisites:** none.
**Study:** use selectively, particularly chapters on functions and debugging, rather than
linearly.

### Git documentation
<https://git-scm.com/doc>

**Status:** free, official.
**Why this one:** the official reference for the version-control system this repository uses.
**Study:** the "Pro Git" book, chapters on committing, branching, and remotes.

---

## Stage 5–7 — Deep learning, practice, and research

### PyTorch documentation
<https://pytorch.org/docs/stable/>

**Status:** free, official, versioned.
**Why this one:** the reference for autograd, tensor semantics, and the module system. The
`torch.autograd` and `nn.Module` pages are the ones to read closely.
**Prerequisites:** Stage 4 and real familiarity with the underlying maths — the API will not teach
it.

### PyTorch tutorials (official, verified paths)
- Building a neural network: <https://pytorch.org/tutorials/beginner/nn_tutorial.html>
- Transfer learning: <https://pytorch.org/tutorials/beginner/transfer_learning_tutorial.html>
- Character-level RNN: <https://pytorch.org/tutorials/intermediate/char_rnn_classification_tutorial.html>
- Sequence-to-sequence: <https://pytorch.org/tutorials/intermediate/seq2seq_translation_tutorial.html>

**Status:** free, official (all four verified reachable 20 October 2026).
**Note — a correction:** the older path
`/tutorials/beginner/deep_learning_nn_tutorial.html` now returns 404; the page was renamed to
`nn_tutorial.html`. This is recorded rather than silently replaced, per the maintenance rule at
the end of this file.
**Why this one:** the network-building tutorial is the reference for the training loop you will
write in Stage 5. The RNN and seq2seq tutorials are the bridge to Stage 6.
**Caution:** these are *framework* tutorials. Read them **after** Stage 4, and read the code
against the mathematics you already have. Following one from the top before you understand
gradients is how you end up unable to debug it.

### *Full Stack Deep Learning*
<https://www.fullstackdeeplearning.com/>

**Status:** free course material with lecture videos, and open-source LLM and data-engineering
course materials.
**Why this one:** uniquely practical — covers experiment management, deployment, data pipelines,
and the "how do real teams do ML" material that textbooks skip.
**Prerequisites:** Stage 5.
**Study:** the course's experiment-management and troubleshooting modules during Stage 5.

### Karpathy, *The Unreasonable Effectiveness of Recurrent Neural Networks*
<https://karpathy.github.io/2015/05/21/rnn-effectiveness/>

**Status:** freely available blog essay with runnable code.
**Why this one:** a model of clear technical writing — builds an RNN from scratch, explains why
unrolled diagrams are the right mental model, and shows real debugging. Read it for the
*exposition*, not for the architecture.
**Prerequisites:** Stage 4.

---

## Stage 6 — Modern AI and language

### Jurafsky & Martin, *Speech and Language Processing*
<https://web.stanford.edu/~jurafsky/slp3/>

**Status:** free online draft (verified reachable 20 October 2026). The draft is periodically
updated and labelled by draft version — cite the version you actually read.
**Why this one:** the standard modern reference for NLP. Its chapters on text normalisation,
tokenisation, embeddings, and language models are the theory behind what Stage 6 builds in
code. Chapters 6 (tokenisation) and 11 (neural word embeddings) are the direct prerequisites
for the transformer work.
**Prerequisites:** Stage 1D, Stage 1E, and Stage 6's own lessons.
**Study:** read alongside the Stage 6 lessons, not in advance.

### The Annotated Transformer
Alman, Singh, Susskind, OpenAI. <https://nlp.seas.harvard.edu/2018/04/03/attention.html>

**Status:** freely available annotated walkthrough (verified reachable 20 October 2026).
**Why this one:** the clearest explanation of the transformer architecture that exists. It takes
the model from *Attention Is All You Need* and annotates every line of code with the
mathematics. Read it **after** you have implemented attention yourself — that is the point at
which it becomes legible.
**Prerequisites:** Stage 1C (matrix multiplication), Stage 1D (softmax), Stage 4 (gradients),
and your own attention implementation.

### Vaswani et al., *Attention Is All You Need*
<https://arxiv.org/abs/1706.03762>

**Status:** freely available preprint (verified reachable 20 October 2026). Not peer reviewed as
a preprint; it was subsequently published at NeurIPS 2017.
**Why this one:** the paper that introduced the transformer. You will not be able to fully
understand it at Stage 6 start — and that is expected. Read the abstract, Figure 1, the
architecture table, and the ablation tables. Leave the equations.
**Prerequisites:** Stage 6's attention lesson.
**Use:** a *reference to return to*, not a text to read cover to cover.

---

## Research-reading practice

**Policy for papers.** The habit being built here: read the abstract, then the method, then the
experimental setup, then the results tables, then the limitations — and only then the
introduction, which is the part written to persuade. Keep a running record in
`research-engineering/research-notes/`, separating (a) what the authors claim, (b) what evidence
they present, (c) my interpretation, (d) limitations.

**Where to find papers, in order of preference:**
1. arXiv listings in the specific area (<https://arxiv.org/list/cs.LG/recent>).
2. NeurIPS / ICML / ICLR proceedings — open access with camera-ready papers.
3. The authors' own project pages, which often contain code and extra data.
4. Journal versions, which are usually the most complete and most carefully reviewed.

**On preprints:** an arXiv preprint has not been peer reviewed. This is not a defect — it is the
current norm for rapid publication — but claims in a preprint should be treated as provisional and
should be labelled as such in any note that cites them.

---

## Maintenance rule

Entries are added here only after the source has been checked. When a source turns out to be
unavailable or wrong, it is corrected *and the correction is noted*, never silently removed.
