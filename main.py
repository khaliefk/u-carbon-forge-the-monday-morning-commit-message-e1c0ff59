#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes a single commit-message line explaining why production broke on
Monday morning to /output/entry.txt. Deterministic, no network, no
environment, no randomness: the line is fixed, so every run writes the
same text.
"""

import os

ENTRY = "fix: revert Friday's 4:59pm deploy, which worked all weekend only because nobody used it"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
