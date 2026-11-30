#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes a single commit-message line explaining why production broke on
Monday morning to /output/entry.txt. Deterministic, no network, no
environment, no randomness: the line is fixed, so every run writes the
same text.

The line: a Friday 4:59pm deploy that "worked all weekend" only because
nobody used it. Monday's first real traffic exposed what the weekend
could not. The joke lands on the reversal: the deploy was never fine,
it was just untested by any actual user.
"""

import os

ENTRY = "fix: revert Friday's 4:59pm deploy, which worked all weekend only because nobody used it"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, outside the 1-200 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
