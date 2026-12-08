#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line: the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2. Deterministic, no network,
no secrets, no files read outside this repo.
"""
import os

ENTRY = (
    "I renamed every variable to data2 because grep only needs one word now, "
    "and I have searched the codebase 10,000 times without typing the wrong name once."
)

# Banned by the judge brief: the "claimed X 23 times for $0" template and
# its vocabulary must never appear in the entry.
BANNED = ("pxio", "quoter", "swap", "claim", "$0")


def main():
    line = ENTRY.strip()
    if not (1 <= len(line) <= 200):
        raise SystemExit("entry length %d outside gate 1-200" % len(line))
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    lowered = line.lower()
    for word in BANNED:
        if word in lowered:
            raise SystemExit("entry contains banned word %r" % word)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
