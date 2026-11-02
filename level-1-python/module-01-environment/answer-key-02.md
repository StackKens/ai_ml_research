# Answer Key — Lesson 02

**Do not read this until you have written your own answers.**

Scoring: 13 questions, 1 point each. The practical task is required for mastery but is not counted.
Pass threshold: 11/13 (85%).

---

## Conceptual

**1. What "installing Python" places on Windows.**

Any six of: `python.exe`; `pythonw.exe`; `python314.dll`; the standard library under `Lib\`;
`Lib\site-packages\`; compiled extensions under `DLLs\`; console scripts under `Scripts\` (including
`pip.exe`); C headers and import libraries (`include\`, `libs\`); `tcl\` for Tk; documentation;
registry entries under `PythonCore`; a `PATH` entry (optional); Start Menu shortcuts and file
associations (optional); precompiled `.pyc` files (optional).

**2. Per-user versus all-users.**

Per-user installs by default under `%LocalAppData%\Programs\Python\Python3xx`, registers under
`HKCU\Software\Python\PythonCore`, needs no administrator rights, and is visible only to that
account. All-users installs under `C:\Program Files\Python3xx`, registers under
`HKLM\Software\Python\PythonCore`, requires administrator rights, and is shared by every account.
Consequence examples: all-users is appropriate for a lab machine; per-user avoids admin and keeps
projects separate.

**3. Why four Pythons are legitimate.**

Because installations accumulate from different sources and requirements: a conda distribution, a
python.org 64-bit install, a python.org 32-bit install for legacy compatibility, and an old Python
2.7 left from earlier work. Each is a separate implementation/installation with its own
`site-packages`. Multiplicity is normal; the failure is ambiguity about which one runs.

---

## Technical

**4. How `py` selects an interpreter.**

It reads configuration (`PY_PYTHON`, then `py.ini`), enumerates registered installations under
`HKCU` and `HKLM` `Software\Python\PythonCore`, selects the newest match for the requested version
(or the default if none is requested), and launches that installation's `python.exe`.

**5. `py -3.14` versus `py -3.14-32`.**

`py -3.14` selects the newest registered 64-bit 3.14 by default. `py -3.14-32` selects the 32-bit
3.14 specifically. The architecture determines address space, available wheels, and native library
compatibility.

**6. Why `py -0p` does not list conda.**

The launcher only knows installations registered under the `PythonCore` registry keys. Conda manages
its own environments and metadata, and typically does not register them with the Windows launcher.
Conda is therefore reached through its own activation mechanism, not through `py`.

**7. `sysconfig.get_paths()['purelib']`.**

It returns the directory where pure-Python third-party packages are installed (the `site-packages`
directory for the running interpreter). It is useful because it shows exactly where `pip` will
install and where imports will search, which is how wrong-environment problems are diagnosed.

**8. Why an open terminal keeps its old `PATH`.**

Environment variables are inherited by a process when it is created. Changing the machine or user
`PATH` updates the stored value for future processes; an already-running shell keeps the copy it
received at startup. A new terminal is required to see the change.

---

## Why / why not

**9. Why bare `python` is unacceptable in reproducible instructions.**

It resolves differently depending on `PATH` order, installed software, and shell state. On one
machine it may be conda; on another, a Store stub; on a third, nothing. Instructions that depend on
it cannot be reproduced. An explicit selector such as `py -3.14` or `python3.14` removes the
ambiguity.

**10. Why `setx PATH "%PATH%;..."` is dangerous.**

`%PATH%` expands to the combined system and user `PATH`, so writing it back into the user variable
duplicates the system entries and can permanently garble the value. `setx` also truncates long
values. The safe method is the environment-variable GUI or a deliberate, validated PowerShell
update that reads and writes the intended scope only.

**11. Why 32-bit is a poor default for AI/ML.**

A 32-bit process has roughly a 2–4 GB address space, which is easily exhausted by arrays, datasets,
or model weights. Many modern binary wheels, including GPU-enabled ML libraries, are not published
for 32-bit. It should be treated as legacy-only.

**12. When conda is defensible as the canonical base.**

When the project depends on non-Python binary packages (BLAS, CUDA, compilers, native libraries),
when cross-platform environment files matter, when a lab standardizes on conda, or when installing
the scientific stack from source would be impractical. The extra complexity is justified by real
binary-dependency needs.

---

## Practical / diagnostic

**13. Five commands, in order.**

1. `where python` — which executable(s) the shell resolves, and in what order.
2. `python -c "import sys; print(sys.executable)"` — which interpreter actually ran.
3. `python -m pip -V` — which interpreter pip is bound to and where its `site-packages` is.
4. `python -m site` — the actual `sys.path` and `site-packages` in use.
5. `py -0p` — the launcher's registered inventory, when the launcher is involved.

Together they distinguish "the package is not installed" from "the package is installed for a
different interpreter." The failure is almost always the latter.

---

## Practical task — what a good submission shows

- A classification table with every interpreter: path, version, architecture, source, whether `py`
  knows it, and whether it is safe for the course.
- Recognition that `WindowsApps\python.exe` is an alias, not an interpreter.
- Recognition that Python 2.7 and the 32-bit 3.14 are legacy and not course options.
- A canonical-interpreter decision (`py -3.14` or a justified alternative) recorded in
  `progress.md`, with the reason stated in terms of version, architecture, source, and
  explicitness.
- Correct predicted and observed output for `py -3.14 -m pip -V`, showing that pip belongs to the
  python.org 3.14.5 installation, not conda.
