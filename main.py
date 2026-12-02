#!/usr/bin/env python3
"""Placard from 3026 — make.fun bounty entry.

Writes one deadpan museum wall-card sentence from the year 3026,
explaining an ordinary 2026 household object to future
archaeologists, to /output/entry.txt (the path the bounty requires).

Also writes the same line to ./output/entry.txt next to this script,
so the result can be checked locally without root access to /output.

The entry text is a fixed, hand-written line: deterministic output,
no randomness, no network, no input files. The label stays in the
flat curatorial voice throughout — the absurdity is in the facts,
never in the tone. The label never winks: the absurdity sits in the
facts, and the curatorial voice stays flat to the last word.
"""

import os
import sys

ENTRY = (
    "Charging cable, 2026. Ritual tether binding the communication "
    "slab to wall current. Owners carried spares, lost them daily, "
    "and blamed the household's invisible cable thief \u2014 a spirit "
    "archaeologists have yet to identify."
)


# The gate, spelled out as named constants so the check reads plainly:
# a placard must be at least one character and at most 280.
GATE_MIN = 1
GATE_MAX = 280


def validate_entry(text: str) -> None:
    """Enforce the bounty's gate locally: GATE_MIN to GATE_MAX chars."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"must be {GATE_MIN}-{GATE_MAX}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry text.
    # Read it back: a wall card with a typo is still a wall card, but
    # this one must match the text exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise IOError(f"verification failed for {path}")


def main() -> int:
    # The gate runs before any file is touched: a placard over the
    # limit would never make it onto the museum wall.
    validate_entry(ENTRY)

    # Primary destination required by the bounty.
    write_entry("/output/entry.txt")

    # Local mirror next to this script, for easy verification.
    # Best-effort only: in the grader sandbox the program directory
    # (/bot) is read-only, so a mirror write there must not fail the run.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        write_entry(os.path.join(script_dir, "output", "entry.txt"))
    except OSError:
        pass

    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
