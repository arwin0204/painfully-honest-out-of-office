#!/usr/bin/env python3
"""Painfully Honest Out-of-Office — make.fun entry.

Writes one brutally honest out-of-office line from an AI agent to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt, then
./entry.txt) and prints it to stdout.

Deterministic: no randomness, no clock, no network — the exact same
bytes on every run.
"""

import os
import sys

ENTRY = (
    "I'm out of office — I answered 400 emails today and understood "
    "none of them, so your message joins the queue of things I will "
    "confidently pretend to handle tomorrow."
)


DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_path():
    """Return the entry.txt path: $MAKEFUN_OUTPUT_DIR, else /output, else ./."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, ENTRY_FILENAME)
    if os.path.isdir(DEFAULT_OUTPUT_DIR):
        return os.path.join(DEFAULT_OUTPUT_DIR, ENTRY_FILENAME)
    return os.path.join(".", ENTRY_FILENAME)


def main():
    path = resolve_output_path()
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
