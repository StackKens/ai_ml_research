# AI/ML Research Journey

A clean, structured workspace for learning and practicing AI and machine learning engineering from foundations to research-oriented work.

## Environment

- **OS:** Arch Linux (x86_64)
- **Python:** 3.14.10 (`/usr/bin/python3`) — used to create the project venv
- **Virtual environment:** `.venv/` (isolated; all project packages installed here)
- **Jupyter kernel:** `Python (AI-ML Research)` (registered from `.venv`)

### Activate the environment

```bash
cd /home/alexstackkens/Downloads/ai_ml_research
source .venv/bin/activate
```

### Launch JupyterLab

```bash
cd /home/alexstackkens/Downloads/ai_ml_research
source .venv/bin/activate
jupyter lab
```

Or without activating:

```bash
cd /home/alexstackkens/Downloads/ai_ml_research
.venv/bin/jupyter lab
```

### Verify the environment

```bash
cd /home/alexstackkens/Downloads/ai_ml_research
.venv/bin/python verify_environment.py
```

## Structure

- `00_python_revision/` — Python refreshers and utilities
- `01_numpy/` — NumPy notes and exercises
- `02_pandas/` — Pandas data analysis
- `03_mathematics/` — Math for ML (linear algebra, calculus, probability)
- `04_machine_learning/` — Classical ML
- `05_visualization/` — Plotting and visual analysis
- `experiments/` — Small, focused experiments (includes `environment_test.ipynb`)
- `datasets/` — Local datasets (not committed when large/sensitive)
- `research_notes/` — Notes and reading logs
- `research_papers/` — Paper notes, summaries, and reproductions
- `offline_resources/` — Docs/materials saved for offline study
- `wheelhouse/` — Downloaded wheels for offline `pip` installs

> Legacy topic folders (`mathematics/`, `python/`, `machine_learning/`, `deep_learning/`) are kept for the earlier layout and can be migrated into the numbered structure over time.

## Offline installs (wheelhouse)

When you have internet, download wheels for the pinned requirements:

```bash
source .venv/bin/activate
pip download -r requirements.txt -d wheelhouse
```

To install offline later (no internet):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --no-index --find-links=wheelhouse -r requirements.txt
```

## Conventions

- Keep each topic self-contained (code, notes, and data references together).
- Prefer small, runnable examples over large, unfinished projects.
- Use clear, descriptive names for files and experiments.
- Do not commit secrets, large datasets, or generated outputs.
- Re-run `verify_environment.py` after changing packages.
