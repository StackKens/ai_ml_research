"""
load_newsgroups.py — fetch the Stage 3 corpus, report what is in it, and state
the baseline you must beat.

Run it from the `programming/` directory:

    ./.venv/Scripts/python.exe ../machine-learning/datasets/load_newsgroups.py

WHAT THIS DOES NOT DO
---------------------
It deliberately does NOT clean the data. Cleaning is Stage 3 work, and the
point of Stage 3 is that you write it, not that a helper does it for you.

This script only does the two things that are pure setup:

  1. Fetches the corpus with a fixed seed and fixed categories, so every run
     sees exactly the same data.
  2. Prints the class distribution and the majority-class baseline.

THE BASELINE
------------
"Always predict the majority class" is the model that has learned nothing.
Your model must beat that number. A number without it is uninterpretable.

See `machine-learning/datasets/newsgroups-4cat.md` for the full dataset card.
"""

import time

from sklearn.datasets import fetch_20newsgroups

# Fixed for the whole course. Changing these changes the data and invalidates
# every number reported against it. This is reproducibility in one place.
CATEGORIES = [
    "alt.atheism",
    "rec.sport.baseball",
    "sci.space",
    "talk.politics.misc",
]
SEED = 42


def fetch(subset):
    """Fetch one split. The first call downloads and caches; later calls are instant."""
    start = time.time()
    data = fetch_20newsgroups(
        subset=subset,
        categories=CATEGORIES,
        shuffle=True,
        random_state=SEED,
    )
    elapsed = time.time() - start
    print(f"  {subset:<6} {len(data.data):>5} docs   ({elapsed:.1f}s)")
    return data


def report(name, data):
    """Print the class distribution and the majority-class baseline."""
    counts = {}
    for target in data.target:
        label = data.target_names[target]
        counts[label] = counts.get(label, 0) + 1

    total = len(data.target)
    majority_label, majority_count = max(counts.items(), key=lambda kv: kv[1])
    baseline = majority_count / total

    print(f"\n  {name} split — {total} documents")
    print(f"  {'category':<24} {'docs':>5}  {'share':>7}")
    print("  " + "-" * 40)
    for label, count in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"  {label:<24} {count:>5}  {100 * count / total:>6.1f}%")
    print("  " + "-" * 40)
    print(f"  MAJORITY CLASS        {majority_label}")
    print(f"  BASELINE ACCURACY     {100 * baseline:.1f}%   <- your model must beat this")
    print(f"  RANDOM GUESS          {100 * 1 / len(CATEGORIES):.1f}%")


def main():
    print("=" * 62)
    print("STAGE 3 CORPUS — 20 Newsgroups, 4 categories")
    print("=" * 62)
    print(f"  categories: {', '.join(CATEGORIES)}")
    print(f"  seed:       {SEED}")
    print()
    print("  NOTE: the first download takes ~13 minutes. It is not a hang.")
    print("        Do not interrupt it - a killed download restarts from zero.")
    print("        It is cached afterwards, and every later run is instant.")
    print()

    train = fetch("train")
    test = fetch("test")

    report("TRAIN", train)
    report("TEST", test)

    print()
    print("=" * 62)
    print("NEXT: write your own cleaning and vectorising code.")
    print("      Do not import this file. Read the dataset card first:")
    print("      machine-learning/datasets/newsgroups-4cat.md")
    print("=" * 62)


if __name__ == "__main__":
    main()
