#!/usr/bin/env python3
"""Sorry I'm Late: the one-line excuse contest.

Writes a single late-reply excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output). The sealed gate wants
UTF-8 text of 1 to 160 characters; the judge wants the biggest laugh
that still reads like an excuse a person would really send.
"""

import os
import sys

# The excuse: self-deprecating and specific, no dead phone, no lost
# signal, punchline saved for the tail so it snaps off in one breath.
# It admits the delay was a choice, which is what makes it stealable:
# anyone can fire it back at the next friend who goes quiet for hours.
EXCUSE = (
    "Sorry, your message deserved better than a rushed 'haha', "
    "so I lovingly hand-crafted three hours of delay instead."
)

MAX_CHARS = 160
FORBIDDEN_MARKERS = ("http://", "https://", "www.", "@")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("excuse must not be only white space")
    if line != line.strip():
        raise ValueError("excuse must not carry padding at either end")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("excuse must be exactly one line")
    line.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, cap is {MAX_CHARS}")
    lowered = line.lower()
    for marker in FORBIDDEN_MARKERS:
        if marker in lowered:
            raise ValueError(f"excuse must not contain {marker!r}")
    return line


def output_dir() -> str:
    """Where the grader expects entry.txt; never inside the repo."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    line = validate(EXCUSE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
