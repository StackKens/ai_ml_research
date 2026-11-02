# AI/ML Research Engineering — Python Track

A personal, long-term curriculum for moving from software engineering (JavaScript/TypeScript,
React, application development) to **AI/ML research engineering**.

This repository is a working archive, not a tutorial collection. Every lesson is written to be
read years from now, and every exercise produces evidence of understanding.

**Starting point:** experienced programmer, new to Python's scientific computing ecosystem,
numerical computing, and the mathematical foundations of machine learning.

**Pace:** slow and deliberate. 4–5 hours per day available. One concept at a time. No topic is
"finished" because a lesson was read; it is finished when it is demonstrated.

---

## Level 1 — Python for AI/ML Research Engineering

The current level. Five modules, in order:

| Module | Subject | Status |
|---|---|---|
| 1 | Python development environment | **In progress** |
| 2 | Python language for scientific programming | Not started |
| 3 | Scientific Python ecosystem (NumPy, Pandas, Matplotlib) | Not started |
| 4 | Computational and engineering foundations | Not started |
| 5 | Professional research engineering practices | Not started |

Advanced machine learning is deliberately out of scope until Level 1 is mastered.

---

## Repository layout

```
.
├── README.md                  # this file
├── progress.md                # what is completed, mastered, or needs revision
├── level-1-python/
│   ├── README.md              # module map, session protocol, mastery policy
│   └── module-01-environment/
│       ├── lesson-01-understanding-the-python-development-environment.md
│       ├── answer-key-01.md
│       ├── lesson-02-installing-python-and-controlling-the-interpreter.md
│       └── answer-key-02.md
├── notes/                     # your own notes (one file per lesson)
├── exercises/                 # independent exercise attempts
└── src/                       # reusable code that outlives an exercise
```

**Rules of the repository**

1. Lessons live beside the exercises they generate.
2. An exercise is attempted before a solution is requested.
3. Every result is recorded with the interpreter, package versions, and git commit that produced it.
4. Notes are written in your own words. Copying a lesson into notes is not a note.
5. Nothing is committed until it is understood.

---

## How a session runs

1. **Recall** — answer the previous lesson's assessment without notes.
2. **Read** — one lesson, one concept.
3. **Predict** — before running anything, write down what you expect.
4. **Attempt** — write the code yourself.
5. **Compare** — check against the specification and, later, the library equivalent.
6. **Review** — submit the work for senior-engineer review.
7. **Record** — update `progress.md` and write your notes.
8. **Commit** — one logical change.

---

## Status

- Level 1, Module 1, Lesson 01: **written, not yet demonstrated**.
- Level 1, Module 1, Lesson 02: **written, not yet demonstrated**.
- No environment has been created yet. That is deliberate: environments come after you can
  explain interpreters, `pip`, and `PATH`.
- The canonical interpreter is decided in Lesson 02, Exercise 3 and recorded in `progress.md`.
  Until then, every command must name its interpreter explicitly (`py -3.14`, not `python`).
