# Glossary

Working definitions. Every term is defined the first time it is introduced in a lesson, and
recorded here for retrieval. Definitions are precise but written for reading, not for citation.

**Convention:** when a term has a common informal meaning and a precise technical meaning, both are
given. The confusion between them is usually the actual source of the error.

---

## Mathematical reasoning

**Definition (mathematical)** — a stipulation that fixes the meaning of a term. Not a claim about
the world; a choice made by a person. *Contrast:* a theorem.

**Axiom** — a statement assumed true without proof; the ground floor from which theorems are
derived.

**Theorem** — a statement proved to follow from axioms and previously established theorems. Always
**conditional**: the hypotheses are part of the claim.

**Lemma** — a theorem used as a step toward a larger theorem.

**Corollary** — an immediate consequence of a theorem.

**Model** — a deliberately simplified description of a system, adopted because the simplification
makes it analysable. A model is not a claim that the world *is* the model.

**Derivation** — the chain of reasoning from axioms to a result.

**Proof** — a rigorous argument that a statement follows from accepted premises.

**Assumption** — a statement taken as true for the sake of an argument. Theorems are conditional on
assumptions; experiments are tests of assumptions.

---

## Probability and statistics

**Random variable** — a quantity whose value is not known in advance but is determined by an
uncertain process. Formally, a function from sample outcomes to real numbers.

**Distribution** — a specification of how likely each possible value of a random variable is.

**Expected value** $\mathbb{E}[X]$ — the probability-weighted average of a random variable's
possible values; a property of the *distribution*. For discrete $X$: $\sum_x x\,P(X=x)$.

**Empirical mean** $\bar{X}$ — the arithmetic average of an observed sample; a computation on *the
data you have*. An estimator of $\mathbb{E}[X]$.

**Estimator** — a quantity computed from data used to approximate an unknown population quantity.

**Estimation error** — the difference between an estimate and the true quantity it estimates.

**Law of large numbers** — the result that averages of i.i.d. samples converge to the expected value
as the sample size grows. Requires: identical distribution, independence, finite second moment,
and a fixed distribution.

**i.i.d.** — independent and identically distributed.

**Variance** — the expected squared deviation of a random variable from its mean; a measure of
spread.

**Population risk** $R(\theta)$ — the expected loss of a model over the true data distribution.
The quantity you actually care about.

**Training loss** $L_{\text{train}}(\theta)$ — the empirical mean of per-example losses over a
finite training set. An estimate of the population risk.

**Generalisation gap** — the difference between performance on held-out data and on training data.

**Approximation error** — the best model in your hypothesis class cannot represent the true
relationship.

**Estimation error** — your fitted model is worse than the best in your class, because the data
was finite.

**Optimisation error** — your trained model is worse than the best in your class, because the
optimiser did not find it.

**Distribution shift** — the deployment data distribution differs from the training distribution.
A violation of the law of large numbers' hypotheses.

**Data leakage** — information about the test set reaching the model during training, inflating
apparent performance.

---

## Machine learning

**Model** — a function with adjustable parameters, together with a procedure for choosing the
parameters. Also: a *hypothesis class*, when referring to the family of functions being searched.

**Parameter** — a number the learning procedure adjusts. Learned by data, not set by hand.

**Hyperparameter** — a setting of the learning procedure itself (learning rate, depth, number of
trees). Not learned from the data directly; chosen by validation.

**Loss function** $\ell(\hat{y}, y)$ — a function penalising the difference between a prediction
and a true label. It *defines* what error means, and therefore what the model optimises for.

**Objective function** — the quantity the training procedure actually maximises or minimises.
Often a regularised version of the loss.

**Training set / validation set / test set** — data used to fit parameters / to select
hyperparameters and models / used once, at the end, to estimate generalisation.

**Empirical risk minimisation (ERM)** — the principle of choosing the parameters that minimise the
average loss over the training sample. The standard learning principle.

**Overfitting** — the model fits the training data closely, including its noise, and therefore
performs poorly on new data.

**Underfitting** — the model fails to capture the structure even in the training data; the model
family is too simple.

**Bias–variance tradeoff** — the tension between a model's inability to capture the true
relationship (bias) and its sensitivity to the particular training sample (variance).

**Gradient descent** — an iterative procedure that moves parameters in the direction that most
decreases the objective, using its gradient.

**Gradient** — the vector of partial derivatives of a scalar function; points in the direction of
steepest increase.

**Backpropagation** — the chain rule applied to a computational graph, computing gradients
efficiently by reusing intermediate results.

**Epoch** — one complete pass over the training data.

**Baseline** — a simple reference model that a proposed method must beat to justify its complexity.

**Ablation study** — an experiment that removes or replaces one component at a time to determine
which component is responsible for an observed effect.

**Hypothesis** — a testable claim about the world (or about a model) that could be refuted by
observation.

**Falsification** — the demonstration that a hypothesis is wrong. The observation that would
falsify it should be specified *before* the experiment is run.

---

## Text, classification, and the deep-learning stack

These terms belong to the running example (a text topic classifier) and to Stage 3 and Stage 6.

**Label** — the answer you are trying to predict for each example. In a supervised task every
training example comes with one. *Also called:* the target, the response, $y$.

**Classification** — predicting a *discrete* label (a category) from an example. The opposite of
**regression**, which predicts a continuous number.

**Classifier** — a model that performs classification. A function that maps an input to a
label, or to a distribution over labels.

**Token** — an atomic unit of text. Usually a word, but also possibly a subword piece or a
character. **Tokenisation** is the act of splitting raw text into tokens, and it is a *design
decision*, not a fact: "don't" is one token or two depending on the scheme.

**Corpus** — a collection of documents, used as the dataset.

**Vocabulary** — the set of distinct tokens appearing in a corpus. The number of distinct
tokens is the vocabulary size, and it is the number of columns in a bag-of-words matrix.

**Bag-of-words (BoW)** — a representation of a document as a vector of token counts, with word
order discarded. "The striker scored" and "Scored the striker" become the same vector.

**Unigram / n-gram / bigram** — a unigram is a single token; an n-gram is a run of $n$ adjacent
tokens; a bigram is a 2-gram. N-grams recover *some* word order, at the cost of a much larger
vocabulary.

**Stop word** — a very common token ("the", "is", "and") that carries little signal and is
often removed. *Caution:* the choice of stop-word list is a modelling decision, and a list that
is harmless for one task can destroy another.

**Document frequency (df)** — the number of documents in a corpus that contain a given token. A
token in every document has high df and low information.

**TF-IDF** — a weighting scheme: term frequency in the document, multiplied by inverse document
frequency, $\text{tf-idf}(t,d) = \text{tf}(t,d)\times\text{idf}(t)$ where
$\text{idf}(t) = \log\frac{n}{1+\text{df}(t)} + 1$. The effect: a word appearing often in *one*
document is informative; a word appearing in *every* document is not.

**Sparsity** — the property that most entries of a matrix are zero. A text matrix is roughly
99% zeros. Sparse matrices are stored specially (e.g. SciPy's CSR format) and have their own
multiplication algorithms, because storing the zeros would waste both memory and time.

**Confusion matrix** — a table of predicted labels against true labels. It shows which errors a
model makes, not just how many. A model can have high accuracy and a pathological confusion
matrix.

**Precision** — of the cases the model flagged positive, the fraction that were truly positive.
$\text{precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}$. High precision means "when I say
yes, I am usually right."

**Recall** — of the cases that were truly positive, the fraction the model found.
$\text{recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$. High recall means "I rarely miss
one."

**F1 score** — the harmonic mean of precision and recall, $F1 = 2\frac{P\cdot R}{P+R}$. It is
used when you want a single number that punishes both a high-precision/low-recall model and
vice versa. *Note:* it ignores true negatives, so it is not the right metric when false
positives are very cheap.

**Logistic regression** — a classifier that computes a weighted sum of the features and
squashes it through the logistic function into a probability. Despite the name, it is a
*classification* method. The "regression" is in the model of the log-odds.

**Softmax** — the function that turns a vector of raw scores into a probability distribution
over classes: $\text{softmax}(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$. It generalises the logistic
function from two classes to many.

**Cross-entropy** — the standard loss for classification. For a single example with true label
$y$ and predicted probability $p_y$, it is $-\log p_y$: the negative log-likelihood of the
correct answer. The log makes the loss grow without bound as the model becomes confidently
wrong, which is what you want.

**Embedding** — a learned dense vector representing an item (a word, a document, an image).
Unlike a bag-of-words vector, it is dense, low-dimensional, and *learned*, so similar items
end up near each other.

**Attention** — a mechanism for weighting different parts of the input differently depending
on the query. It replaces recurrence by letting every position look at every other position
directly.

**Transformer** — an architecture built around attention, layer normalisation, and feed-forward
layers, with no recurrence. Introduced in *Attention Is All You Need* (Vaswani et al., 2017).

---

## Computing

**Algorithm** — a finite, unambiguous sequence of steps that transforms input into output.

**Complexity** — a measure of how an algorithm's resource use grows with input size, independent
of specific hardware. *Time complexity:* operations. *Space complexity:* memory.

**Big-O notation** — an upper bound on how a quantity grows asymptotically, e.g. $O(n \log n)$.

**Vectorisation** — performing operations on whole arrays at once rather than element by element,
using compiled inner loops.

**Tensor** — a generalisation of scalar, vector, and matrix to arbitrary dimensionality. The
data structure of modern ML frameworks.

**Automatic differentiation** — a framework computing exact derivatives of a computation by
tracking operations and applying the chain rule, rather than by hand or by numerical approximation.

**Reproducibility** — the ability to regenerate a result from a specified code version, data
version, environment specification, and random seed.

**Checkpoint** — a saved snapshot of model parameters (and often optimiser state) at a point in
training.

**Seed** — a value that initialises a random number generator so that randomness is reproducible.

---

## Domains

**Artificial intelligence** — the field concerned with building systems that perform tasks
requiring intelligence. Broader than machine learning; includes symbolic approaches, search,
planning, and reasoning.

**Machine learning** — the subfield concerned with systems that improve their performance on a
task through experience (data) rather than through explicit programming of the rules.

**Deep learning** — machine learning using multi-layered neural networks whose representations are
learned from data. A subset of machine learning, distinguished by architecture and training
approach rather than by goal.

**AI/ML research engineering** — the practice of designing, implementing, evaluating, and
critically analysing ML systems with the standards of evidence expected of scientific work:
controlled comparisons, stated assumptions, quantified uncertainty, and honest reporting of
limitations and negative results.

**Scientific method** — the loop of forming a testable hypothesis, designing a controlled
experiment, observing, and updating. Applied to ML: hypothesis about a method, baseline
comparison, controlled ablation, honest analysis.

**Baselining** — establishing the performance of a simple reference before evaluating a complex
proposed method, so that the improvement can be attributed.

**Controlled experiment** — an experiment in which all but the factor under study are held fixed,
so that the effect of that factor can be isolated.

**Peer review** — evaluation of research by other researchers in the field, for correctness,
significance, and clarity. The main quality-control mechanism of published science.
