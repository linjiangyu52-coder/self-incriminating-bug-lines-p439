#!/usr/bin/env python3
"""Entry for "Self-Incriminating Bug Lines: The Long Comedy Jam".

Writes one bug-report subject line to /output/entry.txt. The reporter blames
the calendar app for inviting the whole office, but the event title they
typed themselves -- "Dentist (definitely not a job interview)" -- is the
confession. One breath, ordinary situation, and the turn lands on the last
few words, which is what the judge brief asks for.

The program is deliberately deterministic: the same line every run, checked
against the gate (UTF-8 text, 1 to 200 characters, a single line) before it
is written, so a bad edit fails loudly here instead of at grading time.
"""

import os
import sys
from pathlib import Path

LINE = 'Calendar app invited my whole office to "Dentist (definitely not a job interview)"'
MAX_CHARS = 200


def check(line: str) -> None:
    """Hold the line to the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over the {MAX_CHARS} cap")
    line.encode("utf-8")  # raises if the text cannot be written as UTF-8


def output_path() -> Path:
    """The grader reads /output/entry.txt; OUTPUT_DIR only helps local runs."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> int:
    check(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write beside the target and rename, so entry.txt is never half-written.
    tmp = path.with_suffix(".tmp")
    tmp.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp, path)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
