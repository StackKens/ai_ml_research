# Prerequisite Map

Which concepts unlock which. Use this to answer two questions: *what must I understand before the
next lesson?* and *why am I being asked to learn this now?*

**Last revised:** 20 October 2026

---

## Core dependency chains

### Chain A — Mathematics of learning
```text
algebra & logic
  └── functions
        ├── limits & continuity
        │     └── derivatives
        │           ├── chain rule
        │           │     └── partial derivatives & gradients
        │           │           └── vector calculus & optimisation
        │           └── integrals & Taylor series
        └── linear algebra
              ├── vector spaces, span, basis, dimension
              ├── matrix operations & systems of equations
              │     └── least squares & normal equations
              ├── eigenvalues & eigenvectors
              ├── orthogonality & projections
              └── SVD & matrix decompositions
```

### Chain B — Uncertainty
```text
sets, counting, combinatorics
  └── probability axioms
        ├── conditional probability
        │     ├── independence
        │     ├── Bayes' theorem
        │     └── law of total probability
        ├── random variables & distributions
        │     ├── expectation & variance
        │     ├── joint / marginal / conditional distributions
        │     └── common discrete & continuous distributions
        └── sampling, estimation, and inference
              ├── point estimators (mean, MLE)
              ├── confidence intervals
              └── hypothesis testing
```

### Chain C — From statistics to learning
```text
Chain A (algebra, functions, linear algebra)
  + Chain B (probability, expectation)
  └── empirical risk minimisation
        ├── loss functions & objectives
        ├── generalisation & the generalisation gap
        ├── overfitting, underfitting, bias–variance
        ├── optimisation & gradient descent
        ├── validation & model selection
        └── evaluation metrics & statistical limits
```

### Chain D — Computation
```text
Python syntax & control flow
  └── functions, scope, data structures
        └── algorithmic thinking & complexity
              ├── NumPy & vectorised computation
              │     └── linear algebra in code
              ├── testing & debugging
              └── files, data handling, workflows
                    └── environments & dependencies
                          └── Git, GitHub, experiment tracking
                                └── reproducibility
```

### Chain E — Information and learning
```text
entropy & information
  └── cross-entropy
        └── KL divergence & mutual information
              └── information gain & decision trees
                    └── likelihood & Bayesian inference
```

---

## Hard prerequisites table

| To understand this | You must first have | Why |
|---|---|---|
| Gradient descent | derivatives, partial derivatives, a function | It is *iterating* a derivative rule |
| Backpropagation | chain rule, computational graph | It is the chain rule applied to a graph |
| Least-squares regression | matrix multiplication, systems of equations, eigenvalues | The normal equations are a matrix system; the solution uses a spectral decomposition |
| Principal component analysis | linear algebra (eigen, orthogonality), variance | PCA *is* eigen-decomposition, applied to a covariance matrix |
| Convolutional networks | 2D arrays, linear algebra, partial derivatives | Convolution is a linear operation on arrays, differentiated like any other |
| Attention | matrix multiplication, softmax, gradients | Attention is a scaled dot-product followed by a softmax |
| Information gain in trees | entropy, logs | Literally $1 - \sum p \log p$ differences |
| Maximum likelihood estimation | probability, logarithms, derivatives | Log-likelihood turns products into sums and multiplication into addition |
| Regularisation (L2) | linear algebra, optimisation | Ridge regression is a constrained optimisation problem |
| Model evaluation metrics | probability, expectation | Every metric is an expectation under the data distribution |
| Learning-rate schedules | gradient descent, basic calculus | They are functions of the training step |
| Adam optimiser | gradients, second moments, expectation | It normalises by a running average of squared gradients |
| Transformers | attention, matrix algebra, normalisation | The architecture is a composition of these |
| Any experiment | reproducibility, Git | An experiment you cannot rerun is not evidence |

---

## Soft prerequisites (helpful, not required)

- **Linear algebra before calculus** is often easier for self-learners. A matrix is a concrete
  object; a limit is an abstraction. Order is a pedagogical choice, not a logical one.
- **Probability before formal statistics** reduces the arithmetic load.
- **A working Python environment before deep theory** prevents the theory from floating free of
  contact with computation.

---

## Gaps to close before specific future stages

| Gap | Must be closed before |
|---|---|
| Formal proof reading (quantifiers, implications) | Stage 3 (learning theory), Stage 7 (papers) |
| Computational complexity (big-O) | Stage 2 exit, Stage 5 (efficiency work) |
| Numerical issues: floating point, conditioning | Stage 4 (training stability) |
| Reading a paper's experimental section critically | Stage 7 |

---

## How to use this document

Before each lesson, read the *Prerequisites* section of the note. If you cannot meet them, say so
and we will repair the gap first — a lesson built on a missing prerequisite is wasted time.
