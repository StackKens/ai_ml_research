# Scratch space

**Do not commit anything meaningful in here.**

This folder is where you keep working files — drafts, throwaway scripts, output dumps. It is
*not* part of the versioned record.

**The rule:** if a file matters, it moves to `../src/stage-NN/` and gets a proper header
comment, a docstring, and a commit. If it is scratch, it lives here and is never committed.

```
exercises/          ← drafts and attempts (not committed)
src/stage-02/       ← real code (committed)
data/               ← datasets (gitignored, never committed)
```

The repository's own `.gitignore` handles `data/`, `.venv/`, `*.ipynb`, and `__pycache__/`.
Check what is about to be committed with `git status` before every commit — that habit is
Stage 7 material, and starting it now costs nothing.
