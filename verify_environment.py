#!/usr/bin/env python3
"""Verify the AI/ML research environment. Run with: .venv/bin/python verify_environment.py"""
from __future__ import annotations

import importlib
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path


def ok(name: str, detail: str = "") -> None:
    suffix = f" — {detail}" if detail else ""
    print(f"[PASS] {name}{suffix}")


def fail(name: str, detail: str = "") -> None:
    suffix = f" — {detail}" if detail else ""
    print(f"[FAIL] {name}{suffix}")


def main() -> int:
    failures = 0

    print("== System ==")
    print(f"OS: {platform.platform()}")
    print(f"Arch: {platform.machine()}")
    print(f"Python: {sys.version.split()[0]} ({sys.executable})")
    print(f"CWD: {Path.cwd()}")

    # Python / venv
    print("\n== Python / venv ==")
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    if in_venv:
        ok("Virtual environment active", sys.prefix)
    else:
        fail("Virtual environment NOT active", f"sys.prefix={sys.prefix}")
        failures += 1

    # pip
    try:
        import pip  # noqa: F401
        from importlib.metadata import version as pkg_version
        ok("pip importable", pkg_version("pip"))
    except Exception as e:
        fail("pip importable", str(e))
        failures += 1

    # Core imports + versions
    print("\n== Package imports ==")
    packages = [
        ("numpy", "numpy"),
        ("scipy", "scipy"),
        ("pandas", "pandas"),
        ("matplotlib", "matplotlib"),
        ("seaborn", "seaborn"),
        ("sklearn", "scikit-learn"),
        ("jupyterlab", "jupyterlab"),
        ("notebook", "notebook"),
        ("ipykernel", "ipykernel"),
        ("ipywidgets", "ipywidgets"),
        ("tqdm", "tqdm"),
        ("requests", "requests"),
        ("sympy", "sympy"),
        ("statsmodels", "statsmodels"),
        ("pytest", "pytest"),
        ("openpyxl", "openpyxl"),
        ("PIL", "pillow"),
    ]
    versions: dict[str, str] = {}
    for mod_name, dist_name in packages:
        try:
            importlib.import_module(mod_name)
            try:
                from importlib.metadata import version as pkg_version
                ver = pkg_version(dist_name)
            except Exception:
                ver = "unknown"
            versions[dist_name] = ver
            ok(f"import {mod_name}", ver)
        except Exception as e:
            fail(f"import {mod_name}", str(e))
            failures += 1

    # NumPy
    print("\n== Functional tests ==")
    try:
        import numpy as np
        a = np.array([[1, 2], [3, 4]])
        b = np.array([[5, 6], [7, 8]])
        c = a @ b
        expected = np.array([[19, 22], [43, 50]])
        assert np.array_equal(c, expected)
        ok("NumPy array + matrix multiplication", f"{c.tolist()}")
    except Exception as e:
        fail("NumPy array + matrix multiplication", str(e))
        failures += 1

    # Pandas
    try:
        import pandas as pd
        df = pd.DataFrame({"a": [1, 2, 3], "b": [4.0, 5.0, 6.0]})
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "t.csv"
            df.to_csv(p, index=False)
            df2 = pd.read_csv(p)
        assert df2.shape == (3, 2)
        assert list(df2.columns) == ["a", "b"]
        ok("Pandas DataFrame + CSV roundtrip", f"shape={df2.shape}")
    except Exception as e:
        fail("Pandas DataFrame + CSV roundtrip", str(e))
        failures += 1

    # Matplotlib
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots()
        ax.plot([0, 1, 2], [0, 1, 4])
        ax.set_title("test")
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "plot.png"
            fig.savefig(out)
            assert out.exists() and out.stat().st_size > 0
        plt.close(fig)
        ok("Matplotlib plotting (Agg)", f"wrote {out.name}")
    except Exception as e:
        fail("Matplotlib plotting", str(e))
        failures += 1

    # SciPy
    try:
        from scipy import integrate
        result, err = integrate.quad(lambda x: x**2, 0, 1)
        assert abs(result - 1 / 3) < 1e-9
        ok("SciPy integrate.quad(x^2,0,1)", f"{result:.12f}")
    except Exception as e:
        fail("SciPy operation", str(e))
        failures += 1

    # Scikit-learn
    try:
        from sklearn.datasets import load_iris
        from sklearn.linear_model import LogisticRegression
        from sklearn.model_selection import train_test_split
        X, y = load_iris(return_X_y=True)
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
        clf = LogisticRegression(max_iter=200)
        clf.fit(Xtr, ytr)
        acc = clf.score(Xte, yte)
        assert acc >= 0.8
        ok("scikit-learn LogisticRegression (iris)", f"accuracy={acc:.3f}")
    except Exception as e:
        fail("scikit-learn model training", str(e))
        failures += 1

    # Jupyter kernel registered
    print("\n== Jupyter ==")
    try:
        r = subprocess.run([sys.executable, "-m", "jupyter", "kernelspec", "list"],
                           capture_output=True, text=True, timeout=30)
        if "ai-ml-research" in r.stdout:
            ok("Jupyter kernel 'ai-ml-research' registered")
        else:
            fail("Jupyter kernel 'ai-ml-research' registered", r.stdout.strip())
            failures += 1
    except Exception as e:
        fail("Jupyter kernelspec list", str(e))
        failures += 1

    # JupyterLab version command
    try:
        r = subprocess.run([sys.executable, "-m", "jupyter", "lab", "--version"],
                           capture_output=True, text=True, timeout=30)
        ver = (r.stdout or r.stderr).strip()
        if r.returncode == 0 and ver:
            ok("JupyterLab launches (--version)", ver)
        else:
            fail("JupyterLab --version", ver)
            failures += 1
    except Exception as e:
        fail("JupyterLab --version", str(e))
        failures += 1

    print("\n== Summary ==")
    if failures == 0:
        print("ALL CHECKS PASSED")
        return 0
    print(f"{failures} CHECK(S) FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
