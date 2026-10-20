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
