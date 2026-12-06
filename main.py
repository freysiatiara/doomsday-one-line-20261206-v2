#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — v2 entry.

Writes the winning one-line prediction to /output/entry.txt (the
OUTPUT_DIR environment variable only redirects the output directory
so the entry can be verified locally from any working directory).
Python standard library only; deterministic: identical bytes each run.
"""

import os

PREDICTION = (
    "April 15, 2028: the world ends on Tax Day, when the IRS audits "
    "the planet and repossesses the sun."
)


def write_entry():
    directory = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION)
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    write_entry()
