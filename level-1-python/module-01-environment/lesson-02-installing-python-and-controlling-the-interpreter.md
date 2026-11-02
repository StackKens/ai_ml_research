# Lesson 02 — Installing Python and Controlling the Interpreter

**Level 1 · Module 1 · Lesson 02**

> Lesson 01 taught you to ask "which Python ran?". This lesson teaches you to *decide* the answer
> in advance, and to make every command state it explicitly.

---

## 1. Topic and learning objectives

**Topic:** installing Python on Windows, understanding what an installation actually places on the
machine, and taking deliberate control of interpreter selection.

By the end of this lesson you must be able to:

1. Explain what "installing Python" means, component by component.
2. Distinguish per-user and all-users installations, and their consequences.
3. Read the python.org Windows installer's options and know which ones matter.
4. Explain how the `py` launcher finds interpreters, and how it differs from `python`.
5. Explain how `PATH` is composed from machine and user values, and how to edit it safely.
6. Identify every Python on a machine and classify it: real interpreter, 32/64-bit, version,
   install source, or store alias.
7. Choose a **canonical interpreter** for a project and justify the choice.
8. Verify an installation, inspect its directories, and locate its `site-packages`.
9. Remove or repair an installation without leaving a broken environment behind.
10. Explain why installation choices become reproducibility choices in research.

**Scope boundary:** this lesson installs and selects interpreters. It does **not** create virtual
environments or install third-party packages. Those are Lessons 03 and 04.

---

## 2. Prerequisite knowledge

- Lesson 01, especially: interpreter vs executable, `PATH` vs `sys.path`, and `sys.executable`.
- Basic terminal use.
- Ability to read a filesystem path and tell which directory it belongs to.

You do not need administrator rights for the practical part of this lesson. Everything here can be
done as a normal user.

---

## 3. Foundational explanation

### 3.1 What "installing Python" actually means

There is no single file called "Python". An installation is a **directory tree plus registration
metadata**. A typical CPython installation contains:

| Component | Purpose |
|---|---|
| `python.exe` | The interpreter executable |
| `pythonw.exe` | Interpreter with no console window, for GUI programs |
| `python314.dll` | The core runtime |
| `Lib\` | The standard library (pure-Python modules) |
| `Lib\site-packages\` | Third-party packages installed by `pip` |
| `DLLs\` | Compiled extension modules and support DLLs |
| `Scripts\` | Console entry points (`pip.exe`, later `jupyter.exe`, ...) |
| `include\`, `libs\` | Headers and import libraries for building C extensions |
| `tcl\` | Tcl/Tk support for `tkinter` |
| `Doc\` | Local documentation (optional) |

Beyond the directory, the installer may also:

- Register the interpreter in the **Windows registry**, which is how the `py` launcher finds it.
- Add a directory to **`PATH`**, which is how the shell finds `python`.
- Create **Start Menu shortcuts** and **file associations** (`.py` opens in Python).
- Install **pip** via the bundled `ensurepip` wheels.
- Precompile the **standard library** to `.pyc` files (optional, faster first import).

That is the whole of "installing Python": files, registration, and optionally `PATH`.

### 3.2 Per-user versus all-users installations

| Aspect | Per-user | All-users |
|---|---|---|
| Default location | `%LocalAppData%\Programs\Python\Python3xx` | `C:\Program Files\Python3xx` |
| Administrator required | No | Yes |
| Visible to other accounts | No | Yes |
| Registry root | `HKCU\Software\Python\PythonCore\...` | `HKLM\Software\Python\PythonCore\...` |
| Uninstall scope | Current user | Whole machine |
| Typical use | Personal development | Shared machines, lab computers |

Both are legitimate. The important part is that you **know which one you have**, because the
registry root, the uninstall behaviour, and sometimes the `PATH` entry differ.

On this machine, `C:\Program Files\Python314` is an **all-users** installation. The conda
installation under `%LocalAppData%\miniconda3` is **per-user**. Both coexist. That is normal.

### 3.3 Why multiple installations exist

They accumulate for boring, ordinary reasons:

- A tutorial said "install Python" and you did, without checking what was already there.
- A course required an older version.
- Conda was installed for a data-science course, python.org for something else.
- A 32-bit build was needed once for an old library.
- The Microsoft Store installed one automatically.

The result is not a broken machine. It is a machine with **more than one answer to the question
"what is Python?"**. The problem is not the multiplicity; it is the ambiguity. This lesson removes
the ambiguity by naming an interpreter explicitly.

### 3.4 Why an installation is a decision, not a step

The naive view: "Install Python, then write code."

The engineering view: "Choose an implementation, a version, an architecture, an install scope, and
a selection mechanism. Record all five, because each one constrains what code will run and what
wheels can be installed."

A concrete example: a 32-bit Python cannot address more than about 2–4 GB of memory and cannot load
64-bit extension modules. A CUDA-enabled PyTorch wheel does not exist for it. Choosing it is not
wrong if it is deliberate; it is wrong if it is accidental.

---

## 4. Why the concept exists

Why does Windows need a launcher, a registry, and two kinds of `PATH` entry at all?

Because "the Python command" is not a fixed thing. On Unix, `/usr/bin/python3` is a conventional
location and a package manager maintains it. Windows has no such convention, so the ecosystem
invented two mechanisms:

1. **`PATH`** — the generic OS mechanism for resolving a command name to an executable.
2. **The `py` launcher** — a Python-specific mechanism that reads the registry and selects a
   registered version, independent of `PATH`.

Each solves a different problem:

- `PATH` answers: *what does the shell run when I type `python`?*
- The launcher answers: *which installed Python do I want, by version?*

Understanding both is what lets you write a command that is unambiguous on any machine.

Without these mechanisms you would have to type the full path every time, and every tutorial would
be wrong on every machine but its author's. With them, you have a choice — and therefore a
responsibility to make it explicit.

---

## 5. Internal technical explanation

### 5.1 What the installer does, step by step

A python.org Windows installer performs roughly this sequence:

1. **Checks prerequisites.** The Universal C Runtime is bundled or assumed present.
2. **Extracts the payload.** It copies the interpreter, DLLs, standard library, `pip` wheels, and
   optional components to the chosen directory.
3. **Registers the installation.** It writes `PythonCore\3.14\InstallPath` (and related keys) under
   `HKCU` or `HKLM`, depending on scope. The `py` launcher reads these keys.
4. **Runs `ensurepip`.** It installs `pip` from bundled wheels into `Lib\site-packages` and
   `Scripts\`.
5. **Optionally modifies `PATH`.** If you tick the box, it appends the install directory and its
   `Scripts` directory to a `PATH` value.
6. **Optionally creates shortcuts and associations.** Start Menu entries, `.py` file association.
7. **Optionally precompiles the standard library.** Writes `.pyc` files, reducing first-import
   time.

The uninstaller reverses 1–6. It does **not** remove packages you installed into `site-packages`
by hand, which is one reason manual deletion is a bad idea.

### 5.2 How the `py` launcher resolves a version

`py.exe` is a small native program. When you run it:

1. It reads the launcher configuration: the `PY_PYTHON` environment variable, then `py.ini`
   (per-user at `%LocalAppData%\py.ini`, or system-wide next to the launcher).
2. It enumerates registered installations from `HKCU` and `HKLM` under
   `Software\Python\PythonCore`.
3. It selects the newest matching version, unless you specified one.
4. It launches that installation's `python.exe` with the remaining arguments.

Useful forms:

| Command | Meaning |
|---|---|
| `py` | Default registered version |
| `py -3` | Newest registered Python 3 |
| `py -3.14` | Newest registered 3.14 (64-bit preferred) |
| `py -3.14-32` | The 32-bit 3.14 specifically |
| `py -0p` | List all registered versions and paths |
| `py -0` | List versions only |
| `py -m pip ...` | Run pip under the selected interpreter |

**Critical point:** the launcher only knows about installations that registered themselves. A conda
environment typically does **not** appear in `py -0p`. That is why "the launcher sees four Pythons"
and "`python` runs conda" are both true at the same time.

### 5.3 How `PATH` is composed

Windows keeps two `PATH` values:

- the **system** `PATH` (machine-wide, `HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment`),
- the **user** `PATH` (per-account, `HKCU\Environment`).

A new process receives an effective `PATH` composed from them; the user value is appended to the
system value by default. The shell searches the resulting list **in order** and stops at the first
match.

Three consequences:

1. The **effective order** is what matters, not where an entry "lives". Always trust
   `where python` over assumptions about the GUI.
2. Editing the user `PATH` does not remove a system entry that shadows it.
3. Changes affect **new** processes only. An open terminal keeps its old environment.

### 5.4 App execution aliases (the Microsoft Store trap)

`%LocalAppData%\Microsoft\WindowsApps` is a directory of **stub executables**. `python.exe` there is
not a Python interpreter; it is an alias that redirects to the Microsoft Store (or to a registered
Store app). When this directory precedes a real installation on `PATH`, typing `python` opens the
Store instead of running your code.

The fix is to disable the alias:

**Settings → Apps → Advanced app settings → App execution aliases → turn off `python.exe` and
`python3.exe`.**

Do **not** "fix" it by deleting `WindowsApps` from `PATH`; it holds other aliases and is managed by
Windows. Disable the specific alias instead.

On this machine, `where python` listed `WindowsApps\python.exe` third. It is not currently first,
so it is not causing a problem — but it is one `PATH` edit away from doing so.

### 5.5 What a command actually reports

Each diagnostic answers a different question, and none of them is redundant:

| Command | Question answered |
|---|---|
| `where python` | Which executables does the shell see, in order? |
| `py -0p` | Which interpreters are registered with the launcher? |
| `python -V` | What version does the resolved executable report? |
| `python -c "import sys; print(sys.executable)"` | Which file is actually running? |
| `python -m pip -V` | Which interpreter is `pip` bound to, and where does it install? |
| `python -c "import sysconfig; print(sysconfig.get_paths())"` | Where are the standard library and site-packages? |
| `python -c "import platform; print(platform.architecture())"` | 32-bit or 64-bit? |

### 5.6 Your machine, observed

The following was observed on this machine:

```text
$ py -0p
 -V:3.14 *        C:\Program Files\Python314\python.exe
 -V:3.14-32       C:\Program Files (x86)\Python314-32\python.exe
 -V:2.7-32        C:\Python27\python.exe

$ py -3.14 -V
Python 3.14.5

$ python -V
Python 3.14.9

$ where python
C:\Users\vu-student\AppData\Local\miniconda3\python.exe
C:\Program Files\Python314\python.exe
C:\Users\vu-student\AppData\Local\Microsoft\WindowsApps\python.exe

$ python -m pip -V
pip 26.2.2 from C:\Users\vu-student\AppData\Local\miniconda3\Lib\site-packages\pip (python 3.14)

$ py -3.14 -m pip -V
pip 26.1.1 from C:\Program Files\Python314\Lib\site-packages\pip (python 3.14)
```

This machine has at least:

1. **conda CPython 3.14.9** (64-bit), first on `PATH`, not registered with `py`.
2. **python.org CPython 3.14.5** (64-bit), registered and marked default by `py`.
3. **python.org CPython 3.14** (32-bit), registered as `3.14-32`.
4. **CPython 2.7** (32-bit), registered — end-of-life software that must not be used for new work.
5. A **Store alias** at `WindowsApps\python.exe`.

Two of these are *the same version series but different builds*, with **different pip versions and
different `site-packages` directories**. Installing a package with one and importing it with the
other is the canonical wrong-Python failure. This is not a contrived example; it is your laptop.

---

## 6. Detailed practical implementation

### 6.1 Inventory every interpreter

```bash
where python
py -0p
py -0
python -V
py -V
py -3.14 -V
```

**What each does:**

- `where python` — shell resolution order.
- `py -0p` — launcher inventory with paths. The `*` marks the default.
- `py -0` — launcher inventory without paths.
- The version commands — the version of each selected interpreter.

**What to look for:** how many *real* interpreters exist, which are 32-bit, and which are
end-of-life.

### 6.2 Identify the architecture

```bash
python -c "import platform; print(platform.architecture())"
py -3.14 -c "import platform; print(platform.architecture())"
py -3.14-32 -c "import platform; print(platform.architecture())"
```

**What it does:** prints `('64bit', 'WindowsPE')` or `('32bit', 'WindowsPE')`.

**Why it matters:** wheels, memory limits, and native libraries are architecture-specific.

### 6.3 Confirm the actual executable and its packages

```bash
python -c "import sys, sysconfig; print(sys.executable); print(sysconfig.get_paths()['purelib'])"
py -3.14 -c "import sys, sysconfig; print(sys.executable); print(sysconfig.get_paths()['purelib'])"
```

**What it does:** prints the running interpreter's path and its `site-packages` directory.

**What to look for:** two different paths. That is the whole problem, in one line each.

### 6.4 Choose a canonical interpreter for this course

A **canonical interpreter** is the one you name explicitly in every command and record in the
project. For this course, declare:

```text
py -3.14
```

**Why this choice:**

- It selects the python.org 64-bit build explicitly, by version.
- It bypasses `PATH` order, the conda base environment, and the Store alias.
- It matches the reference installer and the `py` launcher already present.
- It is easy to write in documentation: `py -3.14 -m pip ...`, `py -3.14 -m venv ...`.

**Why not bare `python`:** it currently means conda 3.14.9 on this machine, and will mean something
else on another machine. A command that depends on `PATH` order is not a reproducible command.

**Why not the full path:** `C:\Program Files\Python314\python.exe` is unambiguous but verbose and
not portable to another machine. `py -3.14` is a stable, human-readable selector on Windows.

**Record the choice.** Write it in the project README and in `progress.md`. A decision that is not
recorded is a decision someone will accidentally reverse.

> **Portability note.** `py` is Windows-only. On Linux/macOS the equivalent explicit selector is
> `python3.14`. The principle is the same: name the version, do not trust the bare command.

### 6.5 Verify the canonical interpreter

```bash
py -3.14 -V
py -3.14 -c "import sys; print(sys.executable)"
py -3.14 -m pip -V
py -3.14 -m ensurepip --version
```

**What it does:** proves the version, the executable, the pip binding, and that `ensurepip` is
available for repairing pip if needed.

**Expected on this machine:** Python 3.14.5, `C:\Program Files\Python314\python.exe`, pip 26.1.1
from `C:\Program Files\Python314\Lib\site-packages`.

### 6.6 Inspect the installation tree

```bash
ls "C:\Program Files\Python314"
ls "C:\Program Files\Python314\Scripts"
```

In Git Bash, quote the path or use forward slashes:

```bash
ls "/c/Program Files/Python314"
```

**What to look for:** `python.exe`, `Lib\`, `DLLs\`, `Scripts\`, `include\`, `libs\`. If `Scripts\`
contains `pip.exe`, pip is installed. If `Lib\site-packages` exists, third-party packages have a
home.

### 6.7 If you ever need to install from python.org

1. Download from the official site only: <https://www.python.org/downloads/windows/>.
2. Verify the file is signed and the hash matches the published value.
3. Run the installer.
4. On the first screen, choose:
   - **Install launcher for all users** — recommended; makes `py` available.
   - **Add python.exe to PATH** — optional. Choose it only if you want bare `python` to work; the
     course does not depend on it because it uses `py -3.14`.
5. Choose **Customize installation** only if you need to change the location, add debugging
   binaries, or install for all users.
6. Ensure **pip** is included.
7. If offered, **Disable path length limit** — useful for deep project trees; a machine-wide change.
8. Finish, then verify with §6.5.

**Do not** download Python from a search-result site, a mirror, or a "portable" bundle. The
interpreter is the thing that runs your code; its provenance matters.

### 6.8 Editing `PATH` safely

Prefer the GUI:

1. Start menu → "Edit environment variables for your account" (user) or "Edit the system
   environment variables" (system).
2. Select `Path`, click **Edit**.
3. Use **Move Up / Move Down** to change order; use **New** to add a directory.

**Do not** run `setx PATH "%PATH%;C:\..."` in a shell. `%PATH%` expands to the *combined* system and
user values, so this writes the combined list into the user variable, duplicating entries and
risking truncation. `setx` also truncates very long values.

`PATH` changes affect new processes only. Close and reopen the terminal, or start a new one.

### 6.9 Disable the Store alias

Settings → Apps → Advanced app settings → App execution aliases → turn off `python.exe` and
`python3.exe`.

**Why:** the alias is a stub, not an interpreter. Disabling it removes a class of "wrong Python"
failures without touching real installations.

### 6.10 Repair or remove an installation

- **Repair:** run the python.org installer again and choose **Repair** (or **Modify**).
- **Uninstall:** Settings → Apps → Installed apps → select the Python version → Uninstall.
- If a launcher remains, remove the python.org launcher separately if you no longer want it.
- Never delete the install directory by hand: registry entries, shortcuts, and `PATH` entries will
  be left behind.
- Uninstalling does not remove a virtual environment you created; the environment contains a copy
  of the interpreter and becomes orphaned. Delete the environment directory separately.

---

## 7. Explanation of every command

| Command | What it does | What it proves |
|---|---|---|
| `where python` | Searches the effective `PATH` | Which executable the shell will run |
| `where py` | Searches `PATH` for the launcher | Whether the `py` launcher is available |
| `py -0p` | Lists registered interpreters with paths | The launcher's inventory; `*` is default |
| `py -3.14` | Selects the newest registered 3.14 | Explicit version selection |
| `py -3.14-32` | Selects the 32-bit 3.14 | Architecture-specific selection |
| `py -3.14 -V` | Version of the selected interpreter | Confirms the selector works |
| `py -3.14 -c "..."` | Runs a program under that interpreter | Behaviour of *that* interpreter |
| `py -3.14 -m pip -V` | pip version and its interpreter | Which Python pip belongs to |
| `py -3.14 -m ensurepip --version` | Checks the bundled pip installer | Whether pip can be repaired offline |
| `python -c "import sysconfig; print(sysconfig.get_paths())"` | Prints install paths | Standard library and site-packages locations |
| `platform.architecture()` | Prints word size | 32-bit vs 64-bit |
| `PATH` (GUI) | Edits executable search order | Which `python` wins for new processes |
| App execution aliases | Enables/disables Store stubs | Whether `python` is a real interpreter |

---

## 8. Comparison with alternatives

### 8.1 Installation sources

| Source | Registration | Scope | Strengths | Costs |
|---|---|---|---|---|
| **python.org installer** | Registry + optional `PATH` | Per-user or all-users | Canonical; predictable; `py` integration | Manual updates |
| **Microsoft Store** | Store app model | Per-user | Convenient; sandboxed | Virtualised paths; aliases confuse `PATH` |
| **Miniconda** | Conda metadata; usually not `py` | Per-user | Binary scientific packages; env manager | Base auto-activation; mixing conda/pip |
| **Anaconda** | Conda metadata | Per-user/all-users | Bundled scientific stack | Large; licensing for some channels |
| **`uv`** | Its own managed installs | Per-user | Very fast; lockfiles; can install Python | Newer; separate workflow |
| **`pyenv-win`** | Shims on `PATH` | Per-user | Easy version switching | Windows maturity; build issues |

### 8.2 Selection mechanisms

| Mechanism | Deterministic? | Machine-independent? | Best for |
|---|---|---|---|
| Bare `python` | No — depends on `PATH` | No | Interactive convenience only |
| `py -3.14` | Yes | Windows only | Course and project commands on Windows |
| `python3.14` | Yes | Unix-like | Course and project commands on Unix |
| Full path | Yes | No | Debugging, CI configuration |
| Activated virtual environment | Yes, within a shell | No | Project work (next lesson) |
| `conda run -n env ...` | Yes | Needs conda | Conda-managed projects |

### 8.3 Architecture choices

| Choice | Strengths | Costs |
|---|---|---|
| **64-bit** | Large memory; full wheel ecosystem; required by modern ML libraries | None for typical work |
| **32-bit** | Legacy compatibility | ~2–4 GB address space; missing wheels; no CUDA ML stack |

For AI/ML, 64-bit is the only sensible default. The 32-bit installations on this machine should be
treated as legacy and left alone.

---

## 9. Why not use other approaches?

**Why not just use bare `python`?**
Because it is not a decision; it is the result of whatever `PATH` happens to contain. On this
machine it means conda 3.14.9. On another it may mean a Store stub. Commands in notes, scripts, and
CI must not depend on that accident.

**Why not uninstall everything and keep one Python?**
That is a valid simplification, and sometimes the right one. But multiple interpreters are common
and often necessary in research: one project pins an older version, another needs a newer one. The
skill is not "have one Python"; it is "select one deliberately." Also, uninstalling conda may break
other work on this machine. Do not remove software you did not install without a reason.

**Why not use the Microsoft Store build?**
It is safe and convenient, but its virtualised file layout and app-execution aliases make the
environment harder to reason about, which is precisely what this module is teaching. It is a
reasonable choice for a user who wants zero configuration; it is a poor teaching choice for someone
who needs to understand configuration.

**Why not use conda as the canonical interpreter?**
You can, and for a scientific workflow it is defensible. The costs are: conda is not registered with
`py`, base auto-activation changes the shell environment, and conda/pip mixing creates dependency
confusion. For *this* course, `py -3.14` gives a cleaner, explicit baseline. Conda remains available
for later work and will be discussed when environment managers are compared.

**Why not install the newest 3.x immediately?**
Because binary wheel availability lags. A new minor version can mean no prebuilt wheel for a core
dependency, forcing a source build that may fail on Windows without a compiler. Choose a version
that is supported and has wheels for your stack, then record it. "Newest" is not a requirement;
"known and recorded" is.

**When would a senior engineer choose otherwise?**
When a project mandates a specific interpreter, when a GPU library supports only certain minor
versions, when a shared lab machine requires all-users scope, or when a reproducibility constraint
pins an older version. Each is documented with the reason, and the environment record follows.

---

## 10. Common mistakes and troubleshooting

| Symptom | Likely cause | Diagnosis | Fix |
|---|---|---|---|
| `python` opens the Store | Store alias first on `PATH` | `where python` | Disable the app execution alias |
| `py` not found | Launcher not installed | `where py` | Reinstall with "Install launcher" |
| `py` ignores a conda env | Launcher reads registry, not conda | `py -0p` | Use `python` inside the activated env, or `conda run` |
| `pip` installs into the wrong place | Bare `pip.exe` from another install | `pip -V` vs `python -m pip -V` | Use `py -3.14 -m pip` |
| `python -V` and `py -V` differ | Different interpreters | `where python`, `py -0p` | Choose one explicitly |
| 32-bit interpreter used by accident | Registered 32-bit build selected | `py -0p`, `platform.architecture()` | `py -3.14-32` vs `py -3.14`; select deliberately |
| New `PATH` entry has no effect | Terminal not restarted | `where python` in the old shell | Open a new terminal |
| `PATH` duplicated/garbled | `setx PATH "%PATH%;..."` | Inspect the GUI value | Rebuild the value in the GUI |
| Permissions error during install | All-users install without admin | Installer log | Run as administrator or choose per-user |
| Old version still runs after uninstall | `PATH` entry or launcher remains | `where python`, `py -0p` | Remove the stale `PATH` entry |
| Python 2.7 runs | Old install registered as default | `py -0p`, `py -V` | Select `-3.14` explicitly; do not use 2.7 |
| `python` works, `python3` does not | Windows convention differs | `where python3` | Use `py`/`python` on Windows |

**The four-command diagnostic, repeated because it is the core skill:**

```bash
where python
python -c "import sys; print(sys.executable)"
python -m pip -V
python -m site
```

Add `py -0p` on Windows when the launcher is involved. These five outputs resolve almost every
interpreter-selection problem.

---

## 11. Engineering applications

- **Project READMEs** state the exact interpreter selector and version: "requires Python 3.14;
  commands use `py -3.14` on Windows and `python3.14` elsewhere."
- **`pyproject.toml`** declares `requires-python = ">=3.14,<3.15"`, so a mismatch is caught by
  tooling rather than by a runtime error.
- **CI matrices** install a specific minor version, not "latest".
- **Dockerfiles** pin a base image tag such as `python:3.14-slim`.
- **Onboarding** a new machine starts with an interpreter inventory, not an install.
- **Lab machines** often use all-users installs so every account sees the same base.

The professional habit: **the interpreter is configuration, and configuration is reviewed.**

---

## 12. AI/ML research relevance

1. **Wheels are version- and architecture-specific.** `numpy`, `scipy`, and `torch` ship prebuilt
   wheels per Python minor version, OS, and CPU architecture. The right interpreter determines
   whether installation is a download or a failed source build.
2. **The 32-bit limit is fatal for ML.** Large arrays, model weights, and datasets exceed a 32-bit
   address space. Use 64-bit, always, for this field.
3. **Reproducing a paper often means matching its interpreter.** A published environment may pin
   Python 3.9 and an old NumPy. Reproducing it may require installing that version, not upgrading.
4. **Conda and pip solve different problems.** Conda resolves binary packages and native
   dependencies; pip resolves Python packages. Mixing them without understanding can produce a
   working-looking environment that cannot be rebuilt.
5. **The environment record starts here.** "Which interpreter installed this package?" is the first
   question in any reproducibility report. The answer is a path and a version, not "Python 3".
6. **Python 2.7 is not a viable research interpreter.** It has been end-of-life since January 2020
   and receives no security fixes. Its presence on this machine is a historical artifact, not an
   option.
7. **Selection is part of experimental control.** If two runs use different interpreters, they are
   different experiments. Record the selector; make it part of the protocol.

---

## 13. Real-world examples

**Example 1 — The four-interpreter laptop.**
This machine has conda 3.14.9, python.org 3.14.5 (64-bit), python.org 3.14 (32-bit), and Python 2.7.
A command in a tutorial says `pip install numpy`. Depending on the shell and the activated
environment, that can succeed in one `site-packages` and be invisible to the interpreter that runs
the script. The fix is a policy, not a trick: always write `py -3.14 -m pip`.

**Example 2 — The missing 32-bit wheel.**
A student on a 32-bit interpreter tries to install a modern ML library. There is no 32-bit wheel, so
pip attempts a source build and fails with a compiler error. The error looks like a library problem;
it is actually an architecture choice made years earlier.

**Example 3 — The paper's Python.**
A paper's repository says "Python 3.8". The current machine has 3.14. The code uses a library that
dropped 3.8 support, and the pinned version does not build on 3.14. The correct move is to install
the required Python (or use a container), not to rewrite the paper's code.

**Example 4 — The shortcut that lied.**
A `.py` file is associated with an old Python 2.7. Double-clicking runs Python 2.7, while the
terminal runs 3.14. The code "works in the terminal" and fails on double-click. File associations
are another selection mechanism, and they must be part of the inventory.

---

## 14. Practical exercises

Attempt every exercise before asking for help. Record predictions and outputs.

### Exercise 1 — Full inventory and classification

Run:

```bash
where python
where py
py -0p
python -V
py -V
py -3.14 -V
```

Produce a table with one row per interpreter:

| Path | Version | 32/64-bit | Source (python.org / conda / Store / other) | Registered with `py`? | Safe for this course? |
|---|---|---|---|---|---|

Then state how many **real** interpreters the machine has, and how many are aliases.

### Exercise 2 — Prove the ambiguity

Run these three commands and record the full output:

```bash
python -c "import sys, sysconfig; print(sys.executable); print(sysconfig.get_paths()['purelib'])"
py -3.14 -c "import sys, sysconfig; print(sys.executable); print(sysconfig.get_paths()['purelib'])"
py -3.14-32 -c "import sys, sysconfig; print(sys.executable); print(sysconfig.get_paths()['purelib'])"
```

Then explain, in writing, why installing a package with one of these does not make it available to
the others.

### Exercise 3 — Choose and record a canonical interpreter

1. Choose the interpreter this course will use.
2. Write a one-paragraph justification covering: version, architecture, install source, and why it
   beats bare `python`.
3. Add the decision to `progress.md` and to the repository `README.md`.
4. Predict what `py -3.14 -m pip -V` will print, then run it.

### Exercise 4 — Inspect an installation

List the contents of the canonical interpreter's install directory and its `Scripts` directory.
Identify, by name, where each of these lives:

- the interpreter executable,
- the standard library,
- `site-packages`,
- `pip.exe`,
- the C headers.

### Exercise 5 — Architecture

Run `platform.architecture()` under `py -3.14`, `py -3.14-32`, and `python`. Explain the difference
and one concrete consequence for machine learning.

### Exercise 6 — Why / why not (written)

1. Why does the `py` launcher not see the conda interpreter?
2. Why is bare `python` unacceptable in reproducible documentation?
3. Why is `setx PATH "%PATH%;..."` dangerous?
4. Why is a 32-bit interpreter a poor choice for ML?
5. When is conda a better base than the python.org installer?

### Exercise 7 — Prediction before execution

Before running each, write the expected output:

```bash
py -3.14 -c "import sys; print(sys.prefix == sys.base_prefix)"
py -3.14 -c "import sysconfig; print(sysconfig.get_paths()['purelib'])"
py -3.14 -m pip -V
```

For every wrong prediction, write which model was wrong.

---

## 15. Independent investigation

1. Read the official "Using Python on Windows" documentation, especially the launcher section.
   Compare it with `py -0p` on this machine.
2. Read about `PY_PYTHON` and `py.ini`. Set `PY_PYTHON=3.14` in a **new** shell and observe the
   effect on `py -V`. Do not make a machine-wide change.
3. Investigate the registry keys under `HKCU\Software\Python\PythonCore` and
   `HKLM\Software\Python\PythonCore`. Which installations appear, and under which root?
4. Find the last two PEPs that affected Windows installation or the launcher. Summarize their
   rationale in your own words.
5. Investigate how `uv` manages Python versions. What problem does it solve that `py` does not?
6. Research what "PEP 425 compatibility tags" are and how they decide which wheel pip downloads.
   Connect this to the 32-bit/64-bit question.
7. Determine whether any of your installed interpreters is receiving security updates. Do not
   assume; check the official release status.

**Investigation rule:** every claim about the machine is settled by a command on the machine.

---

## 16. Knowledge assessment

Answer without notes. Pass threshold: **85%** (11 of 13). Answers are in `answer-key-02.md`.

**Conceptual**

1. What does "installing Python" place on a Windows machine? Name at least six components.
2. Explain per-user versus all-users installation, including the registry root and one consequence
   of each.
3. Why can a machine legitimately have four different Pythons?

**Technical**

4. How does `py` decide which interpreter to launch? Where does it get its list?
5. What is the difference between `py -3.14` and `py -3.14-32`?
6. Why does `py -0p` not list a conda interpreter?
7. What does `sysconfig.get_paths()['purelib']` return, and why is it useful?
8. Why does a `PATH` change not affect an already-open terminal?

**Why / why not**

9. Why is bare `python` unacceptable in reproducible project instructions?
10. Why is `setx PATH "%PATH%;..."` a dangerous way to edit `PATH`?
11. Why is a 32-bit interpreter a poor default for AI/ML work?
12. When is conda a defensible canonical base, despite its extra complexity?

**Practical / diagnostic**

13. A colleague's script works in one terminal and fails with `ModuleNotFoundError` in another.
    Give the five commands you would run, in order, and state what each proves.

**Practical task (required for mastery, not counted in the 13):**

Perform Exercise 1 and Exercise 3. Submit the classification table, the canonical-interpreter
decision, and the recorded change to `progress.md`.

---

## 17. Personal notes summary

**Must memorise**

- An installation = files + registry registration + optional `PATH` entry.
- `py` reads the registry; `python` reads `PATH`. They can disagree.
- Per-user installs live under `%LocalAppData%\Programs\Python`; all-users under
  `C:\Program Files`.
- `py -0p` is the Windows interpreter inventory.
- `py -3.14` is an explicit selector; bare `python` is not.
- 64-bit for AI/ML; 32-bit is legacy.
- Never edit `PATH` with `setx PATH "%PATH%;..."`.

**Must understand**

- Why multiple interpreters are normal and how ambiguity causes wrong-package failures.
- Why the launcher ignores conda.
- How `PATH` order determines which `python` runs.
- Why the canonical interpreter must be recorded.
- Why installation choices constrain wheel availability and reproducibility.

**Should know how to find**

- The official Windows installation documentation and the `py` launcher options.
- `PY_PYTHON` and `py.ini` configuration.
- PEP 425 compatibility tags and wheel selection.
- The release and support status of each installed Python.

**Questions you should be able to answer independently**

- Which interpreter does this project use, and how do I prove it?
- Why is a package installed but not importable?
- Which of my interpreters is safe to use, and which are legacy?
- What would I record so another engineer can reproduce my interpreter choice?

---

## 18. Mastery criteria

You have mastered this lesson when, **without notes**, you can:

- [ ] Explain what an installation places on disk and in the registry.
- [ ] Classify every interpreter on the machine as real/alias, 32/64-bit, version, and source.
- [ ] Explain how `py` and `PATH` select interpreters, and why they can disagree.
- [ ] Choose a canonical interpreter and justify it in writing.
- [ ] Verify version, executable, architecture, and pip binding with explicit commands.
- [ ] Inspect an install tree and locate the standard library and `site-packages`.
- [ ] Explain why `setx PATH "%PATH%;..."` is unsafe and give the safe alternative.
- [ ] Diagnose a wrong-interpreter failure using five commands.
- [ ] State why 32-bit and Python 2.7 are unacceptable for this field.
- [ ] Answer the assessment at 85% or higher.
- [ ] Record the canonical-interpreter decision in the repository.

**Evidence to submit:** the classification table, the ambiguity proof, the canonical-interpreter
decision recorded in `progress.md`, and your written assessment answers.

**If you score below 85%:** the weak areas are re-taught with different examples. The lesson is not
advanced automatically.

---

## References

- Using Python on Windows (installer, launcher, `PATH`):
  <https://docs.python.org/3/using/windows.html>
- Python on Windows — launcher:
  <https://docs.python.org/3/using/windows.html#python-launcher-for-windows>
- `sysconfig` module: <https://docs.python.org/3/library/sysconfig.html>
- `platform` module: <https://docs.python.org/3/library/platform.html>
- `ensurepip` module: <https://docs.python.org/3/library/ensurepip.html>
- Python downloads (official): <https://www.python.org/downloads/windows/>
- PEP 425 — compatibility tags: <https://peps.python.org/pep-0425/>
- PEP 397 — Windows launcher: <https://peps.python.org/pep-0397/>
- Conda documentation: <https://docs.conda.io/>
