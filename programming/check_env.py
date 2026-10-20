"""
check_env.py — verify the programming environment, and print the details that
must accompany every result you report.

Run it from the `programming/` directory:

    ./.venv/Scripts/python.exe check_env.py

Why this exists
---------------
A number without its environment attached is not a result. See
`curriculum/hard-parts.md` §D4 (environment drift) and §A4 (reproducibility).

If anything is reported MISSING, re-create the environment using the
instructions in `programming/README.md` §3.
"""

import importlib
import platform
import subprocess
import sys

# The packages the course uses, and why each one is here.
PACKAGES = [
    ("numpy", "array maths, vectorised computation, Stage 2"),
    ("sklearn", "the text-classification pipeline, Stage 3"),
    ("matplotlib", "plotting the loss curve, Stage 4"),
    ("pytest", "writing tests that catch real bugs, Stage 5"),
    ("torch", "tensors, autograd, training loops, Stage 5"),
]


def git_commit():
    """The commit the code was written at. Returns None if git is unavailable."""
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        return out.stdout.strip() or None
    except Exception:
        return None


def main():
    print("=" * 66)
    print("ENVIRONMENT REPORT")
    print("=" * 66)
    print(f"python           {sys.version.split()[0]}")
    print(f"implementation   {platform.python_implementation()}")
    print(f"platform         {platform.platform()}")
    print(f"machine          {platform.machine()}")
    commit = git_commit()
    print(f"git commit       {commit or '(not a git repo, or git unavailable)'}")
    print("-" * 66)

    missing = []
    for name, why in PACKAGES:
        try:
            mod = importlib.import_module(name)
            version = getattr(mod, "__version__", "unknown")
            print(f"  OK      {name:<12} {version:<14} {why}")
        except ImportError:
            print(f"  MISSING {name:<12} {'-':<14} {why}")
            missing.append(name)

    print("-" * 66)

    # A torch-specific check: CPU wheels are what we install, and a CUDA wheel
    # would mean a ~2.5GB download happened by accident.
    try:
        import torch

        print(f"torch cuda       {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print("  note: a GPU was found. That is fine, but the course does not")
            print("        need one until Stage 6. Do not start using it by default.")
    except ImportError:
        pass

    print("=" * 66)
    if missing:
        print(f"RESULT: MISSING {len(missing)} package(s): {', '.join(missing)}")
        print("See programming/README.md section 3 to rebuild the environment.")
        return 1

    print("RESULT: ALL OK — ready for Stage 2.")
    print("=" * 66)
    return 0


if __name__ == "__main__":
    sys.exit(main())
