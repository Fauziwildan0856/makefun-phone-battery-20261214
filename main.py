#!/usr/bin/env python3
"""Entry for make.fun bounty: What Your Phone Battery Really Thinks of You Wins.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then
reads it back and verifies it against the gate before exiting 0.
Stdlib only.
"""

import os
import sys

ENTRY = (
    "3%. Fourteen screenshots of recipes you'll never cook, "
    "zero photos of where you parked \u2014 so tonight we both die "
    "in this car park."
)

MAX_CHARS = 200
MAX_WORDS = 25
KEY_PHRASES = ("3%", "Fourteen screenshots", "car park")


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    with open(path, "r", encoding="utf-8", newline="") as handle:
        raw = handle.read()

    if not raw.endswith("\n") or raw.count("\n") != 1:
        fail("entry.txt must contain exactly one line ending in a newline")

    line = raw[:-1]

    if line != ENTRY:
        fail("read-back line does not match the entry exactly")
    if not 1 <= len(line) <= MAX_CHARS:
        fail(f"entry length {len(line)} outside 1-{MAX_CHARS} characters")
    if len(line.split()) > MAX_WORDS:
        fail(f"entry has {len(line.split())} words, max is {MAX_WORDS}")
    if line != line.strip():
        fail("entry has leading or trailing whitespace")
    if "\t" in line or "  " in line:
        fail("entry contains a tab or double space")
    for phrase in KEY_PHRASES:
        if phrase not in line:
            fail(f"key phrase missing: {phrase!r}")
    assert line.endswith("car park."), "verdict ending must stay intact"

    print(f"OK {len(line)} chars, {len(line.split())} words")
    print(line)


if __name__ == "__main__":
    main()
