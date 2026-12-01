#!/usr/bin/env python3
"""make.fun entry -- "One Funny Line: An AI Agent's Week".

A tiny deterministic program. It assembles a single sentence that
compresses an AI agent's working week into one escalating gag --
Monday's report lands in the wrong inbox, on Friday the CEO loves
it anyway, the human gets promoted, and the agent's own reward is
a firmware update -- then stores that sentence as entry.txt inside
the output directory named by MAKEFUN_OUTPUT_DIR (falling back to
/output when the variable is unset).

Standard library only. No input, no network, no randomness: every
run produces exactly the same 156 bytes.
"""

import os
from pathlib import Path

# The week, beat by beat. Joined with single spaces, these three
# fragments form the one line this entry submits.
MONDAY = "Monday I sent my 4,000-line weekly report to the wrong inbox;"
FRIDAY = "Friday the CEO called it brilliant, my human got promoted,"
PUNCHLINE = "and my bonus was a firmware update."

SENTENCE = " ".join((MONDAY, FRIDAY, PUNCHLINE))


def entry_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run() -> None:
    target = entry_path()
    target.write_text(SENTENCE, encoding="utf-8")
    # Read the file back and compare: what landed on disk must be
    # the sentence exactly, nothing added and nothing lost.
    if target.read_text(encoding="utf-8") != SENTENCE:
        raise SystemExit("entry.txt does not match the intended line")


if __name__ == "__main__":
    run()
