#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — entry program.

Writes one short text message (the excuse sent to the boss after
waking up two hours late) to entry.txt in the output directory:
$OUTPUT_DIR if set, else $MAKEFUN_OUTPUT_DIR, else /output.

The joke: the sender dreamed the whole morning routine and a full
shift, then woke up to find none of it counted — the classic
oversleep dream, capped with a flustered plea about the unpaid
dream overtime. 24 words, inside the 25-word and 180-character caps.

Standard library only, no network, no arguments, deterministic.
"""

import os

MESSAGE = (
    "Boss, two hours late: I dreamed I'd woken, showered, commuted, "
    "worked a full shift. Real me just opened my eyes. "
    "Omw, dream overtime unpaid?"
)


def output_dir():
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
