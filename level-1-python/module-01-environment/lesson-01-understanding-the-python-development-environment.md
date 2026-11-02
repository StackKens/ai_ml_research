# Lesson 01 — Understanding the Python Development Environment

**Level 1 · Module 1 · Lesson 01**

> Before you can trust a result, you must know exactly which program produced it.
> This lesson is about that program.

---

## 1. Topic and learning objectives

**Topic:** the Python development environment — what Python is, what an interpreter is, what
CPython does, and how the operating system decides which interpreter runs when you type `python`.

By the end of this lesson you must be able to:

1. Separate five things that are commonly called "Python": the language, the specification, the
   implementation, the interpreter, and the executable.
2. Explain what an interpreter is and why Python uses one.
3. Explain how Python's execution model differs from JavaScript's and TypeScript's.
4. Explain what CPython is and why it is the default.
5. Describe, step by step, what happens when you run `python file.py`.
6. List what a Python installation places on disk.
7. Explain `PATH`, `PYTHONPATH`, and `sys.path`, and why they are not the same thing.
8. Verify which interpreter and version your terminal is using, on Windows.
9. Diagnose the most common "wrong Python" failure.
10. Explain why this lesson is a reproducibility lesson disguised as an environment lesson.

**What this lesson does not cover:** installing packages, creating virtual environments, `pip`
internals, or writing Python programs. Those are separate lessons. They come after this one
because every one of them depends on the mental model built here.

---

## 2. Prerequisite knowledge

You need:

- Basic programming experience (variables, functions, control flow) — you have this from
  JavaScript/TypeScript.
- Basic terminal use: running a command, reading its output, knowing the current directory.
- A rough idea of what a file and a process are.

You do **not** need:

- Any Python syntax.
- Any knowledge of packages or environments.
- Any mathematics.

**One warning about your existing knowledge.** JavaScript and TypeScript will help you, but they
will also mislead you in specific places. The biggest: JavaScript is usually executed by a
**JIT-compiling engine inside a host process** (a browser or Node.js), while CPython is a
**bytecode interpreter with its own executable**. The second: in TypeScript, the compiler pis a
separate program that produces JavaScript; in Python, the "compiler" is inside the interpreter
and produces bytecode you normally never see. Keep those two differences in view for the whole
lesson.

---

## 3. Foundational explanation

### 3.1 What "Python" actually refers to

The word "Python" is used for at least five different things. Confusing them is the root of most
environment problems.

| Thing | What it is | Example |
|---|---|---|
| **The language** | A set of rules: syntax, semantics, the object model | "Python has indentation-based blocks" |
| **The specification** | The documents that define the language | *The Python Language Reference* |
| **The implementation** | A program that implements the specification | CPython, PyPy, Jython, IronPython, MicroPython |
| **The interpreter** | The part of an implementation that executes code | CPython's evaluation loop |
| **The executable** | The file on disk the OS launches | `python.exe` |
| **The environment** | The interpreter plus the libraries available to it | a virtual environment |

When someone says "install Python", they mean "install an **implementation** and its
**standard library**". When someone says "which Python?", they mean "which **executable**?".

This distinction is not academic. On your machine there are at least three `python` executables.
They are different programs. They have different installed packages. Code that works under one
can fail under another.

### 3.2 What an interpreter is

An **interpreter** is a program that reads a program and executes it.

That is the whole definition. The interesting questions are *what* it reads and *how* it executes.

There are three broad strategies:

1. **Pure interpretation** — read the source text and act on it directly, statement by statement.
   Simple, slow, and rarely used for serious languages today.
2. **Compile to an intermediate form, then interpret that** — translate source into a compact
   instruction set (bytecode) and run a loop over those instructions. This is what CPython does.
3. **Compile to native machine code** — translate ahead of time, or just in time (JIT), into the
   instructions the CPU executes. This is what V8 (JavaScript) and PyPy do.

Python is in category 2. That single fact explains a great deal: why Python is portable, why it
is slower than C for tight loops, why `__pycache__` exists, and why third-party C extensions can
make it fast again.

### 3.3 Why an interpreter exists at all

If you compile a program to native machine code, you get speed but you bind the result to one
CPU architecture and operating system. You also pay a compile step before every run.

An interpreter buys:

- **Portability.** The same `.py` file runs anywhere a compatible interpreter exists.
- **A fast edit–run loop.** No separate build step.
- **Dynamic behaviour.** Types, names, and even code can be resolved at runtime.
- **A stable extension interface.** C libraries can be called without recompiling the language.

It costs:

- **Execution speed.** Interpreting bytecode is slower than executing native instructions.
- **Startup overhead.** The interpreter must initialise before your code runs.
- **Runtime failure.** Many errors that a compiler would catch at build time appear only when the
  line executes.

TypeScript sits on the opposite side of that trade: it adds a compile-time type check, then erases
the types and hands plain JavaScript to an engine. Python's type hints are *not* erased by a
mandatory compiler and *are not enforced at runtime* by default. That difference matters later.

### 3.4 Where Python came from (short version)

Python was created by Guido van Rossum and first released in 1991. It was designed around
readability and a small, coherent object model. CPython — the C implementation — has always been
the reference implementation, and it is the one almost everyone means by "Python".

The language is now governed by the Python Steering Council through PEPs (Python Enhancement
Proposals). A PEP is the mechanism by which the language changes. When you read about a language
feature, the PEP is usually the authoritative design document.

---

## 4. Why the concept exists

Why does a development environment need to be understood as a concept, rather than just
configured once and forgotten?

Because **the environment is an input to every result**.

A program's output is a function of:

```
output = f(source code, interpreter version, installed libraries, OS, hardware, data, randomness)
```

If any input changes, the output can change. Most beginners treat only the first input as "the
program". Research engineering treats all of them as part of the experiment. That is why this
lesson comes before any machine learning: a result you cannot attribute to a known environment is
not evidence.

Three concrete failures that follow from not understanding this:

1. **The wrong interpreter.** You install a package, then run your script with a different
   `python`, and get `ModuleNotFoundError`.
2. **The wrong version.** A tutorial assumes Python 3.8; you have 3.14; a library no longer
   supports the old API.
3. **The wrong environment.** You upgrade a package globally, and an unrelated project silently
   changes behaviour.

None of these are Python bugs. All three are environment-model failures.

---

## 5. Internal technical explanation

### 5.1 The shape of CPython

CPython is a C program. Its job is to turn Python source into actions. The pipeline is:

```
  source text (.py)
        │
        ▼
  ┌─────────────┐
  │  tokenizer  │  splits characters into tokens (names, numbers, operators, indentation)
  └─────────────┘
        │
        ▼
  ┌─────────────┐
  │   parser    │  builds an abstract syntax tree (AST) from the token stream
  └─────────────┘
        │
        ▼
  ┌─────────────┐
  │  compiler   │  walks the AST and emits code objects containing bytecode
  └─────────────┘
        │
        ▼
  ┌─────────────┐
  │  evaluation │  a loop (ceval) executes bytecode instructions one at a time
  │    loop     │  against Python objects on a value stack
  └─────────────┘
        │
        ▼
   effects: memory, output, files, network, ...
```

Two details worth holding onto:

- The **AST** is a tree representation of your program's structure. Tools like linters and
  formatters work on it. You can inspect it with the standard `ast` module.
- **Code objects** are the compiled form. You can inspect them with `dis` (disassembler). This is
  how you see what the interpreter will actually do.

The evaluation loop is where the GIL (Global Interpreter Lock) lives. In the default CPython
build, only one thread executes Python bytecode at a time. This is why CPU-bound pure-Python
threads do not speed up on multiple cores. It is also why libraries such as NumPy do their heavy
work in C and release the GIL while doing it.

> **Version note.** As of CPython 3.13–3.14 there is an experimental JIT and an experimental
> free-threaded build. The *default* build still uses the GIL and does not enable the JIT. Do not
> assume the experimental features are what you are running; verify, which is the point of this
> lesson.

### 5.2 What happens when you run `python file.py`

Assume `python` resolves to a CPython executable. The sequence is:

1. **The shell parses the command line.** It splits the line into a command and arguments.
2. **The shell resolves `python`.** On Windows, it searches the directories listed in `PATH`, in
   order, for `python.exe` (or an app-execution alias). The first match wins. This is the single
   most important step in the lesson.
3. **The OS creates a process.** It loads the interpreter executable and its dependent DLLs into
   memory.
4. **The interpreter initialises.** CPython sets up its runtime, creates built-in objects, imports
   the `sys` module, runs site initialisation (which adds `site-packages` to the module search
   path), and prepares the GIL and memory allocator.
5. **It prepares the main module.** The file path is placed in `sys.argv`, `__file__` is set, and
   the module's `__name__` is set to `"__main__"`.
6. **It reads and decodes the source.** Source is UTF-8 by default (PEP 3120), unless a coding
   declaration says otherwise.
7. **It tokenizes, parses, and compiles** the source into a code object. You normally never see
   this step, but it happens on every run.
8. **It executes the bytecode** in the module's global namespace. This is where your statements
   actually take effect.
9. **Imports run when reached.** An `import` statement asks the import system to find a module via
   `sys.path`, load it, compile it, and cache its bytecode in `__pycache__`.
10. **It exits.** Registered `atexit` handlers run, buffers are flushed, and the process tears down.

Notice that steps 4–7 happen **before** the first line of your program runs. That is startup
overhead, and it is why `python -c "pass"` still takes tens of milliseconds.

### 5.3 `__pycache__` and `.pyc` files

When CPython imports a module (not the main script), it writes the compiled bytecode to a file
named like:

```
__pycache__/mymodule.cpython-314.pyc
```

The `cpython-314` tag encodes the implementation and bytecode version. Bytecode is **not portable
across Python versions**, which is why the tag exists.

Three precise facts:

- The **main script is not cached**. CPython does not write a `.pyc` for `python file.py`.
- The cache is an optimisation, not a source of truth. Deleting `__pycache__` is safe.
- `__pycache__` should not be committed to git; add it to `.gitignore`.

You can disable bytecode writing with `python -B` or `PYTHONDONTWRITEBYTECODE=1`.

### 5.4 The import system and `sys.path`

`sys.path` is a **list of directories** that Python searches, in order, when you `import`
something. It is not the same as the OS `PATH`, and it is not the same as `PYTHONPATH`.

The typical order is:

1. The script's directory (or the current directory for `-m` / `-c`).
2. Entries from the `PYTHONPATH` environment variable, if set.
3. The standard library directories.
4. The `site-packages` directories (where `pip` installs third-party packages).

When a name is imported, Python walks this list and uses the first match. That is why a file named
`random.py` in your working directory can shadow the standard library module — a classic and
confusing bug.

You can inspect the list with:

```bash
python -m site
```

### 5.5 What an installation places on disk (Windows)

A typical CPython installation from python.org places:

| Path | Contents |
|---|---|
| `python.exe` | The interpreter executable |
| `pythonw.exe` | Interpreter without a console window (GUI scripts) |
| `python314.dll` | The core runtime DLL |
| `Lib\` | The standard library (`.py` files) |
| `Lib\site-packages\` | Third-party packages installed by `pip` |
| `Scripts\` | Console entry points, including `pip.exe` |
| `DLLs\` | Extension modules and support DLLs |
| `include\` | C headers, for building extension modules |
| `libs\` | Import libraries, for linking extensions |
| `tcl\` | Tcl/Tk support (for `tkinter`) |

The installer may also add:

- A **Python Launcher** (`py.exe`), usually in `C:\Windows\` or under
  `%LocalAppData%\Programs\Python\Launcher\`.
- **Registry entries** under `HKLM\SOFTWARE\Python\PythonCore\` and `HKCU\SOFTWARE\Python\...`.
- **Start Menu shortcuts** and optional **file associations**.
- Optionally, a `PATH` entry.

A **conda** installation (Miniconda/Anaconda) also places the interpreter and a standard library,
but manages packages differently and keeps a `Library\` tree for native dependencies. This is one
reason conda and pip can disagree about what is installed.

### 5.6 `PATH` vs `PYTHONPATH` vs `sys.path`

This table is worth memorising as a *concept*, not as a definition.

| Name | Belongs to | What it is | Affects |
|---|---|---|---|
| `PATH` | The operating system | Ordered list of directories searched for **executables** | Which `python.exe` runs |
| `PYTHONPATH` | The Python process | Extra directories prepended to the module search path | Which `.py` modules are importable |
| `sys.path` | The Python process | The live list Python searches on `import` | Which `.py` modules are importable |

Two consequences:

- Editing `PATH` does not change what `import` finds, except indirectly by selecting a different
  interpreter with different `site-packages`.
- Editing `PYTHONPATH` does not change which interpreter runs.

On Windows, `PATH` entries are separated by `;`. On Unix-like systems, by `:`.

### 5.7 Your machine, observed

On this machine, the following was observed:

```text
$ python --version
Python 3.14.9

$ py --version
Python 3.14.5

$ where python
C:\Users\vu-student\AppData\Local\miniconda3\python.exe
C:\Program Files\Python314\python.exe
C:\Users\vu-student\AppData\Local\Microsoft\WindowsApps\python.exe
```

Read that carefully. It means:

- Bare `python` resolves to the **conda** interpreter, version 3.14.9.
- The **py launcher** currently launches the python.org interpreter, version 3.14.5.
- The third entry, `WindowsApps\python.exe`, is a **Microsoft Store alias**, not a real Python.
  It can open the Store if no real Python is registered for it.

So on this machine there are at least **two real interpreters, of different versions**, plus a
Store stub. If you install a package with one and run your script with another, you will get a
`ModuleNotFoundError` that looks impossible. This is not a hypothetical; it is the default state.

---

## 6. Detailed practical implementation

All commands below are for **Windows**, and work in PowerShell, `cmd`, or Git Bash unless noted.
Run them from the repository root.

### 6.1 Which executables does the shell find?

```bash
where python
```

In Git Bash, if `where` is unavailable, use:

```bash
which -a python
```

**What it does:** lists every `python` executable on `PATH`, in search order.

**What to look for:** the first line is what bare `python` will run. Later lines are shadowed.

### 6.2 Which Python versions are installed?

```bash
py -0p
```

**What it does:** asks the Windows Python Launcher to list every registered Python and its path.

**What to look for:** the `*` marks the default. This is often the clearest inventory on Windows.

### 6.3 What version is running?

```bash
python --version
python -V
py --version
```

**What it does:** prints the version of the interpreter that the command resolves to.

**What to look for:** `python` and `py` may disagree. That is information, not an error.

### 6.4 Which executable is actually running?

```bash
python -c "import sys; print(sys.executable)"
```

**What it does:** runs a one-line program that prints the full path of the interpreter executing it.

**What to look for:** this is the ground truth. Compare it with `where python`.

### 6.5 Which implementation is running?

```bash
python -c "import platform; print(platform.python_implementation())"
```

**What it does:** prints `CPython`, `PyPy`, `Jython`, and so on.

**What to look for:** it should say `CPython` unless you deliberately installed another.

### 6.6 Where are the standard library and site-packages?

```bash
python -m site
```

**What it does:** runs the `site` module, which prints `sys.path`, the user base, the user site
directory, and whether user site-packages are enabled.

**What to look for:** the `sys.path` list and the `site-packages` entries. This is where `pip`
installs packages.

### 6.7 What is the environment prefix?

```bash
python -c "import sys; print(sys.prefix); print(sys.base_prefix)"
```

**What it does:** prints the active environment prefix and the base interpreter prefix.

**What to look for:** if they are equal, you are in the base interpreter, not a virtual
environment. If they differ, a virtual environment is active.

### 6.8 The full environment report

Create a file named `inspect_environment.py` in the exercises folder and write it yourself. It
must print, at minimum:

- `platform.python_implementation()`
- `sys.version`
- `sys.version_info`
- `sys.executable`
- `sys.prefix` and `sys.base_prefix`
- `platform.system()` and `platform.release()`
- the entries of `sys.path`, one per line
- whether the process is inside a virtual environment

Use only the standard library. Do not copy from this lesson. Predict the output first.

---

## 7. Explanation of every command

| Command | What it does | What it proves |
|---|---|---|
| `where python` | Searches `PATH` for `python` | Which executable the shell will launch |
| `which -a python` | Git Bash equivalent | Same, with all matches |
| `py -0p` | Asks the Windows launcher for all registered Pythons | The inventory, independent of `PATH` |
| `python -V` | Prints the interpreter version | Which version the resolved executable is |
| `python -c "..."` | Runs a string as a program | The behaviour of *that* interpreter |
| `python -m site` | Runs a standard-library module | `sys.path`, user site, site-packages |
| `python -m sysconfig` | Prints build configuration | How this interpreter was built |
| `python -m pip -V` | Prints the pip version and its interpreter | Which Python `pip` belongs to |
| `python -m pip freeze` | Lists installed packages and versions | The environment's package state |
| `python -I` | Isolated mode: ignores `PYTHONPATH` and user site | Whether an environment variable is interfering |
| `python -S` | Skips `site` initialisation | Whether `site-packages` is the source of a problem |
| `python -B` | Do not write bytecode | Whether a stale cache is involved |
| `python -E` | Ignore `PYTHON*` environment variables | Whether an env var is changing behaviour |

**The `-m` pattern deserves emphasis.** `python -m pip` means "run the `pip` module using *this*
interpreter". Bare `pip` means "run whatever `pip.exe` the shell finds first". Those can be
different interpreters. This is why professional instructions almost always say
`python -m pip install ...`.

---

## 8. Comparison with alternatives

### 8.1 Implementations

| Implementation | Runs on | Compilation strategy | Strengths | Costs |
|---|---|---|---|---|
| **CPython** | Native | Bytecode, experimental JIT | Reference behaviour; best C-extension support | Slow pure-Python loops |
| **PyPy** | Native | Tracing JIT | Often much faster pure Python | C-extension compatibility gaps; memory |
| **Jython** | JVM | Bytecode for JVM | Java interop | Trails CPython versions; no C extensions |
| **IronPython** | .NET | IL | .NET interop | Trails CPython; limited ecosystem |
| **MicroPython** | Microcontrollers | Bytecode | Tiny footprint | Subset of the language |
| **GraalPy** | JVM | JIT | Performance; polyglot | Not the default scientific stack |

For this curriculum, use **CPython**. The scientific stack (NumPy, SciPy, PyTorch) is built and
tested against CPython first, and its C extensions target CPython's ABI.

### 8.2 Installation sources on Windows

| Source | What it gives you | Watch out for |
|---|---|---|
| python.org installer | Canonical CPython; optional `PATH`; `py` launcher | You must tick "Add python.exe to PATH" |
| Microsoft Store | Convenient, auto-updating | Virtualised paths; app-execution aliases confuse `PATH` |
| Miniconda / Anaconda | Python + conda package manager | Base environment auto-activates; mixing pip and conda |
| `pyenv-win` | Version switching | Less mature than Unix `pyenv`; build issues |
| `uv` | Very fast resolver/installer; can install Python | Newer; not the system default |

On this machine, both python.org and Miniconda are present. That is legal and common. It is also
exactly why `where python` matters.

### 8.3 Launchers

| Command | What it does |
|---|---|
| `python` | Whatever `PATH` finds first |
| `py` | The Windows Python Launcher; picks a registered version |
| `python3` | On Windows, may not exist, or may be a Store alias |
| full path | Unambiguous; ignores `PATH` |
| `python -m` | Runs a module under the resolved interpreter |

The rule for scripts and documentation: **use the full path or `python -m`, never assume bare
`python` means the same thing on another machine.**

---

## 9. Why not use other approaches?

Each of these is a real alternative. The point is not that it is wrong; the point is *when* it is
right.

**Why CPython and not PyPy?**
PyPy is a legitimate choice for pure-Python CPU-bound code, and sometimes much faster. It is not
the default here because the scientific stack depends on C extensions, which PyPy supports
imperfectly, and because reproducing an experiment means matching the implementation most papers
and libraries assume. Use PyPy when profiling shows pure-Python overhead is the bottleneck *and*
your dependencies work there.

**Why the python.org installer and not the Store?**
The Store build is convenient and safe, but it virtualises its file layout and registers
app-execution aliases. Those aliases are a repeated source of "`python` opens the Store" and
"the wrong Python ran" confusion. The python.org installer gives you a predictable directory,
the `py` launcher, and explicit `PATH` control.

**Why not one global installation?**
Because every project would share one mutable package set. Upgrading a package for one project
changes it for all. That is not a style preference; it is a mechanism for irreproducibility.
Virtual environments (next lessons) solve it.

**Why not bare `pip`?**
Because `pip.exe` is a separate executable whose embedded interpreter may not be the one running
your code. `python -m pip` removes the ambiguity by construction.

**Why not edit `PYTHONPATH` to fix imports?**
It works, and it is a trap. It makes the import depend on the shell environment rather than the
repository, so the code works on your machine and fails in CI. Prefer a package layout and a
virtual environment.

**Why not always use the newest Python?**
Because C extensions, binary wheels, and research code lag. A new interpreter can mean no
prebuilt wheel for a dependency, which forces a source build that may fail. Reproducibility often
argues for a pinned, slightly older version — a deliberate choice, recorded, not an accident.

**When would a senior engineer choose otherwise?**
When the constraint is explicit: a GPU library that ships only for a specific Python minor
version; a deployment target that mandates the system Python; a performance profile that justifies
PyPy; a reproducibility requirement that pins an older interpreter. The decision is documented
along with the reason.

---

## 10. Common mistakes and troubleshooting

| Symptom | Likely cause | Diagnosis | Fix |
|---|---|---|---|
| `python` opens the Microsoft Store | Store app-execution alias is first on `PATH` | `where python` shows `WindowsApps` first | Disable the alias in Windows settings, or use `py` / the full path |
| `pip install x` succeeds but `import x` fails | `pip` and `python` are different interpreters | `python -m pip -V` vs `where python` | Always use `python -m pip`; check `sys.executable` |
| `python` works in one terminal but not another | Different shell `PATH` or conda activation | `where python` in both | Make activation explicit; configure the IDE to the same interpreter |
| Two different versions appear | Multiple installations | `py -0p`, `where python` | Choose one deliberately; pin it |
| `ModuleNotFoundError` for a stdlib module | A local file shadows it | `python -c "import sys; print(sys.path)"` | Rename your file (e.g. `random.py`) |
| `pip install` gives `PermissionError` | Installing into a protected global location | Check `sys.prefix` | Create and activate a virtual environment |
| Conda environment activates on startup | `auto_activate_base` is on | `conda config --show auto_activate_base` | `conda config --set auto_activate_base false` |
| Stale behaviour after changing code | Stale `__pycache__` or the wrong file | Run with `-B`; check `__file__` | Delete `__pycache__`; verify the path |
| `.pyc` copied between machines fails | Bytecode is version-specific | Filename tag, e.g. `cpython-314` | Never ship `.pyc`; ship `.py` |
| `python3` not found on Windows | No such command, or Store alias | `where python3` | Use `py` or `python` |
| Paths with spaces break commands | Unquoted path | Error message shows a truncated path | Quote the path |

**A troubleshooting algorithm.** When "the wrong Python" is suspected, do these four things in
order:

1. `where python` — what does the shell resolve?
2. `python -c "import sys; print(sys.executable)"` — what actually ran?
3. `python -m pip -V` — which interpreter does pip belong to?
4. `python -m site` — what is on the module search path?

Those four outputs diagnose nearly every environment problem in this lesson.

---

## 11. Engineering applications

- **CI pipelines** pin an interpreter version in their configuration. A green build on 3.12 and a
  red one on 3.13 is an environment fact, not a mystery.
- **Docker images** start `FROM python:3.12-slim`. The base image *is* the environment record.
- **Repository READMEs** state the supported Python version, usually mirrored in
  `pyproject.toml` as `requires-python`.
- **Shebangs** on Unix (`#!/usr/bin/env python3`) select an interpreter, and are a common source
  of "wrong Python" in scripts.
- **Editors** (VS Code, PyCharm) have their own interpreter selection. It can differ from your
  terminal. Always verify the editor's interpreter, not just the shell's.

---

## 12. AI/ML research relevance

This is the part that makes the lesson more than system administration.

1. **The environment is part of the experiment.** A model's accuracy is not a property of the
   code alone. It is a property of the code, the interpreter, the library versions, the hardware,
   and the data. If you cannot state those, you cannot defend the number.
2. **Numerical results drift with versions.** BLAS implementations, compiler flags, and library
   versions change floating-point results in the last digits. That is usually acceptable; an
   unreported change that flips a conclusion is not.
3. **C extensions tie you to CPython.** PyTorch, NumPy, and SciPy are largely C/C++/CUDA under the
   hood. Their wheels are built for specific Python versions and platforms. "Upgrade Python" is a
   dependency decision, not a neutral act.
4. **The GIL shapes performance strategy.** Pure-Python threads do not parallelise CPU work.
   NumPy releases the GIL for many array operations, so vectorised code can use multiple cores
   where a Python loop cannot. This is why "vectorise it" is not just style advice.
5. **Determinism is not free.** Hash randomisation, thread scheduling, GPU nondeterminism, and
   random seeds all affect runs. Reproducibility requires controlling them and recording that you
   did.
6. **Reproducing a paper is often an environment problem.** The code may be correct and still
   fail because the paper used Python 3.8, an older NumPy, and a different CUDA version. Reading
   the environment requirements is part of reading the paper.

**What to record with every reported result:**

```text
OS and version
Python implementation and version      (platform.python_implementation(), sys.version)
Interpreter path                       (sys.executable)
Package versions                       (python -m pip freeze)
Git commit hash
Random seeds
Hardware, when relevant (CPU/GPU, driver)
```

That list is the minimum evidence chain. It is also the reason the next lessons exist.

---

## 13. Real-world examples

**Example 1 — "It works on my machine."**
A student reports 91.2% accuracy. A second student runs the same code and gets 90.8%. Neither is
lying. They have different NumPy versions, and one uses a different BLAS. The lesson is not to
argue about the number; it is to record the environment so the difference can be explained.

**Example 2 — The invisible second Python.**
A tutorial says `pip install pandas`; the student runs it. Their script still cannot import
pandas. `where python` shows conda first; `pip` belonged to the python.org installation. One
command, `python -m pip install pandas`, would have prevented an hour of confusion.

**Example 3 — The paper that will not run.**
A repository's README says Python 3.8 and `torch==1.7`. The student has Python 3.14. The package
has no matching wheel, so pip tries to build from source and fails. The correct response is not to
force the build; it is to read the environment requirements and reproduce them.

**Example 4 — The shadowed module.**
A beginner creates `random.py` to experiment, then runs another script from that directory. The
standard library's `random` is shadowed by the local file, and an unrelated import breaks. The
diagnosis is `sys.path`; the fix is a rename.

---

## 14. Practical exercises

Attempt every exercise before requesting a solution. Record your predictions and outputs. Use the
official documentation when you are stuck, not a search-result blog.

### Exercise 1 — Inventory your interpreters

Run and record the output of:

```bash
where python
py -0p
python -V
py -V
python -c "import sys; print(sys.executable)"
python -c "import platform; print(platform.python_implementation())"
python -m site
```

Produce a table with: command, output, and what it proves. Then answer: which interpreter does
bare `python` run, which does `py` run, and how do you know?

### Exercise 2 — Trace the execution

Without looking at this lesson, write the sequence of events from pressing Enter on
`python hello.py` to seeing output. Include the shell, the OS, the interpreter, compilation, and
execution. Then compare with §5.2 and mark what you missed.

### Exercise 3 — Build the inspector

Write `inspect_environment.py` to the specification in §6.8. Constraints:

- Standard library only.
- A module docstring stating what the file demonstrates.
- Predict the output in writing before running it.
- Run it, then explain every line of the output.

### Exercise 4 — The PATH experiment

1. Predict what `where python` prints, then check.
2. In a *new* shell, temporarily prepend a directory to `PATH` and observe which `python` wins.
   (Git Bash: `PATH="/some/dir:$PATH"`. PowerShell: `$env:PATH = "C:\some\dir;" + $env:PATH`.)
3. Explain, in writing, why the first match wins and why order is a design decision, not a detail.

### Exercise 5 — Prediction before execution

For each command, write your prediction of the output *before* running it:

```bash
python -c "import sys; print(sys.version_info)"
python -c "import sys; print(sys.prefix == sys.base_prefix)"
python -m pip -V
```

Then run them. For every wrong prediction, write down which mental model was wrong.

### Exercise 6 — Why / why not (written)

Answer in a paragraph each:

1. Why does CPython compile to bytecode instead of interpreting source directly?
2. Why is the main script not cached in `__pycache__`?
3. Why is `python -m pip` preferred over `pip`?
4. Why is a global install a reproducibility problem?
5. When would PyPy be a defensible choice?

---

## 15. Independent investigation

These are open questions. Use official documentation and the interpreter itself.

1. Read *The Python Language Reference*, "Execution model". Write down the terms it defines.
2. Read the CPython developer guide's description of the compiler pipeline. Find where the AST
   becomes bytecode.
3. Use `dis` to disassemble a trivial function. What does the bytecode look like, and can you
   identify the operations?
4. Investigate what `python -I`, `-S`, `-E`, and `-B` each change. Test them on your machine.
5. Find the PEP that introduced the Windows `py` launcher, and the PEP for virtual environments
   (PEP 405). Read their "Rationale" sections.
6. Investigate the difference between a *wheel* and a *source distribution*. Why does the
   distinction matter when no wheel exists for your Python version?
7. Read about PEP 703 (free-threaded CPython) and PEP 744 (JIT). What is the current status in
   your installed version? Verify rather than assume.

**Investigation rule:** a claim about your environment is only settled by running a command on
your environment.

---

## 16. Knowledge assessment

Answer without notes. The pass threshold is **85%** (11 of 13). Answers are in
`answer-key-01.md`; do not open it until you have written your answers.

**Conceptual**

1. Distinguish the Python language, an implementation, an interpreter, an executable, and an
   environment. Give one concrete example of each.
2. Why can `python` and `py` on the same machine run different versions?
3. What does CPython do between reading a `.py` file and executing its first statement?
4. Why is the main script not cached in `__pycache__`, while imported modules are?

**Technical**

5. Explain the difference between `PATH`, `PYTHONPATH`, and `sys.path`.
6. What does `python -m pip` guarantee that bare `pip` does not, and why?
7. What does `sys.executable` tell you, and why is it more reliable than `python --version`?
8. Why does `where python` order matter?

**Why / why not**

9. Why is the default CPython build's GIL a problem for CPU-bound Python threads, and why is it
   less of a problem for NumPy code?
10. Why is a single global package installation a reproducibility risk?
11. When is PyPy a defensible alternative to CPython, and when is it not?

**Practical / diagnostic**

12. A colleague says: "`pip install numpy` succeeded, but `import numpy` fails with
    `ModuleNotFoundError`." Give the four commands you would run, in order, and explain what each
    proves.
13. Name the minimum set of facts you would record alongside a reported model accuracy, and
    explain why each belongs in the record.

**Practical task (required for mastery, not counted in the 13):**

Write `inspect_environment.py` from §6.8, predict its output, run it, and explain each line.

---

## 17. Personal notes summary

Use this as a checklist when writing your own notes. Do not copy it; rewrite it in your words.

**Must memorise**

- The five-way distinction: language / specification / implementation / interpreter / executable.
- `PATH` selects executables; `PYTHONPATH` and `sys.path` select importable modules.
- `python -m pip` binds pip to the running interpreter.
- `sys.executable` is the ground truth for "which Python ran".
- `where python` lists executables in search order.

**Must understand**

- The CPython pipeline: source → tokens → AST → bytecode → evaluation loop.
- Why bytecode exists, and why `.pyc` files are version-tagged.
- Why the main script is not cached.
- Why multiple interpreters cause `ModuleNotFoundError`.
- Why the environment is part of the experiment.

**Should know how to find**

- The exact flags (`-I`, `-S`, `-E`, `-B`) and their effects.
- The PEPs for the launcher, virtual environments, free-threading, and the JIT.
- The difference between wheels and source distributions.
- The details of conda versus pip.

**Questions you should be able to answer independently**

- Which interpreter does this terminal use, and how do I prove it?
- Why did installing a package not make it importable?
- What would I record so that someone else can reproduce this run?
- When would I deliberately choose a non-default implementation or Python version?

---

## 18. Mastery criteria

You have mastered this lesson when, **without notes**, you can:

- [ ] Draw the CPython pipeline from source text to executed bytecode.
- [ ] Explain the five-way distinction with an example of each.
- [ ] Walk through the ten steps of `python file.py`, including the OS and shell steps.
- [ ] Explain `PATH`, `PYTHONPATH`, and `sys.path` without confusing them.
- [ ] Diagnose a wrong-interpreter problem using four commands.
- [ ] Explain why the main script is not cached and why `.pyc` files are version-specific.
- [ ] Answer the assessment at 85% or higher.
- [ ] Write and explain `inspect_environment.py` from a blank file.
- [ ] State the minimum environment record for a reproducible result, and defend each item.

**Evidence to submit:** your exercise outputs, your written answers, your
`inspect_environment.py`, and a short paragraph on what surprised you.

**If you score below 85%:** the weak sections are re-taught with a different explanation and new
examples. The lesson is not repeated verbatim, and the assessment is not advanced.

---

## References

Official documentation is the primary source. Read the "Execution model" and `sys` pages first.

- Python Language Reference — Execution model: <https://docs.python.org/3/reference/executionmodel.html>
- `sys` module: <https://docs.python.org/3/library/sys.html>
- `site` module: <https://docs.python.org/3/library/site.html>
- `platform` module: <https://docs.python.org/3/library/platform.html>
- `sysconfig` module: <https://docs.python.org/3/library/sysconfig.html>
- Python on Windows (launcher, PATH): <https://docs.python.org/3/using/windows.html>
- CPython developer guide: <https://devguide.python.org/>
- PEP 405 — virtual environments: <https://peps.python.org/pep-0405/>
- PEP 703 — free-threaded CPython: <https://peps.python.org/pep-0703/>
- PEP 744 — JIT: <https://peps.python.org/pep-0744/>
