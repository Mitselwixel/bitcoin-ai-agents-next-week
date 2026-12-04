#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes exactly one sentence to /output/entry.txt: a bold, funny
prediction for Bitcoin and AI agents in the week ahead, anchored in
the real crash — Bitcoin fell below $50,000 on 4 Dec 2026, its lowest
since August 2024, down roughly 18% on the week.

Deterministic, no network calls, no input files. The sentence is a
constant in this file, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "Next week Bitcoin rockets back above $60,000 while the AI agents "
    "that panic-sold it under $50,000 spend the entire rally writing "
    "4,000-word postmortems blaming each other for a crash they caused "
    "in 40 milliseconds."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    # The file itself (not /output) is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
