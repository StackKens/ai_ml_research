# Answer Key — Lesson 01

**Do not read this until you have written your own answers.** A correct answer you did not
struggle for is worth much less than a wrong answer you diagnosed.

Scoring: 13 questions, 1 point each. The practical task is required for mastery but is not part of
the 13. Pass threshold: 11/13 (85%).

---

## Conceptual

**1. Language / implementation / interpreter / executable / environment.**

- *Language*: the rules of syntax and semantics, e.g. "blocks are defined by indentation".
- *Implementation*: a program that implements those rules, e.g. CPython, PyPy, Jython.
- *Interpreter*: the component that executes code, e.g. CPython's bytecode evaluation loop.
- *Executable*: the file the OS launches, e.g. `C:\Program Files\Python314\python.exe`.
- *Environment*: an interpreter together with a specific set of installed libraries, e.g. a
  virtual environment for one project.

**2. Why `python` and `py` can differ.**

Bare `python` is resolved by the shell through `PATH`: the first `python.exe` found wins. The
Windows `py` launcher does not use `PATH` the same way; it consults its registry of installed
Pythons and launches the configured default. They can therefore select different installations.

**3. What CPython does before the first statement.**

It initialises the runtime (builtins, `sys`, site, GIL, allocator), prepares the main module
(`__name__ = "__main__"`, `sys.argv`, `__file__`), reads and decodes the source, tokenizes it,
parses it into an AST, compiles the AST to bytecode in a code object, and then enters the
evaluation loop. The first statement executes as part of that loop.

**4. Why the main script is not cached.**

Bytecode caching exists to avoid recompiling *imported* modules on later runs. The main script is
executed once per process and is not imported under a module name, so there is nothing to cache
it under. Only modules loaded through the import system produce `__pycache__` entries.

---

## Technical

**5. `PATH` vs `PYTHONPATH` vs `sys.path`.**

- `PATH` is an OS-level list of directories searched for **executables**. It decides which
  `python.exe` runs.
- `PYTHONPATH` is a Python-level environment variable whose entries are **prepended to the module
  search path**. It decides which additional `.py` modules are importable.
- `sys.path` is the **live list** Python actually searches on `import`, after the script
  directory, `PYTHONPATH`, the standard library, and `site-packages` have been combined.

**6. `python -m pip` versus bare `pip`.**

`python -m pip` runs the `pip` module using the **same interpreter** that is executing the
command. Bare `pip` runs whatever `pip.exe` the shell finds first, which may belong to a
different installation. The former removes the ambiguity by construction.

**7. `sys.executable`.**

It is the full path of the interpreter binary that is currently running. `python --version` only
reports the version of whatever the shell resolved; two different installations can share a
version, and the version alone does not identify the program or its packages.

**8. Why `where python` order matters.**

The shell uses the **first match**. Directories earlier in `PATH` shadow later ones. That is why
a Store alias or a conda installation can silently capture bare `python`, and why the order is a
deliberate configuration rather than an incidental detail.

---

## Why / why not

**9. GIL and NumPy.**

In the default CPython build, only one thread may execute Python bytecode at a time, so CPU-bound
pure-Python threads do not run in parallel on multiple cores. NumPy performs its heavy loops in C
and releases the GIL for many operations, so multiple threads can execute those C loops
concurrently. The GIL limits Python-level parallelism, not necessarily library-level parallelism.

**10. Why a global install is a reproducibility risk.**

All projects share one mutable package set. Installing or upgrading a package for one project
changes it for every project, so a result can change without any change to your code. There is no
per-project pinning or isolation, and "the same code" no longer means "the same environment".

**11. When PyPy is defensible.**

It is defensible when the workload is **pure-Python and CPU-bound**, profiling shows interpreter
overhead dominates, and the dependency set works under PyPy (C-extension support is incomplete).
It is not defensible when exact reproduction of a CPython scientific stack is required, or when a
core dependency such as PyTorch/NumPy relies on CPython-specific C extensions.

---

## Practical / diagnostic

**12. Four commands, in order.**

1. `where python` — shows which executable the shell resolves, and whether it is the expected one.
2. `python -c "import sys; print(sys.executable)"` — proves which interpreter actually runs.
3. `python -m pip -V` — shows which interpreter pip is bound to, and its site-packages location.
4. `python -m site` — shows the actual `sys.path` and the `site-packages` directory being searched.

Together they establish whether the package was installed into a *different* interpreter or
environment than the one running the code. A fifth command, `python -m pip show numpy`, confirms
whether numpy is installed for that interpreter at all.

**13. Minimum record for a reported accuracy.**

- Operating system and version — binary compatibility and system libraries.
- Python implementation and version — language behaviour, bytecode, wheel compatibility.
- Interpreter path — distinguishes multiple installations.
- Package versions (`python -m pip freeze`) — numerical and API behaviour.
- Git commit hash — the exact source.
- Random seeds — run-to-run determinism.
- Hardware when relevant (CPU/GPU, driver) — floating-point behaviour, GPU nondeterminism, speed.

Each item is an input to the result. Without it, the number cannot be attributed, compared, or
reproduced.

---

## Practical task — what a good `inspect_environment.py` demonstrates

A complete answer prints the implementation, full version string and `version_info`, the executable
path, `sys.prefix` and `sys.base_prefix`, the OS, each `sys.path` entry, and a clear
virtual-environment flag. The explanation should connect each value to the concept it proves:

- `sys.executable` → which interpreter ran.
- `sys.prefix != sys.base_prefix` → a virtual environment is active.
- `sys.path` → where imports will look, and therefore what can shadow what.
- `platform.python_implementation()` → CPython versus another implementation.
