#!/usr/bin/env python3
"""Entry generator: Funniest One-Line Excuse for Forgetting to Reply.

The excuse is a forgivable accident, not proud avoidance: the reply was
sent, just to the wrong person. That wrong person has a name (Dr. Patel),
a physical appointment on Friday, and a quoted sentence ("yes, Friday,
I'll bring the wine") that now reads as confirmation of a root canal.
The turn is that the patient has somehow become the host of his own
procedure, wine included, so the silence was not neglect but a mix-up
with a consequence still walking toward him.

This module validates the fixed line against the bounty gate (1-200
characters, one single-spaced ASCII sentence) and writes it atomically
to ``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR``, falling back to ``/output``
when that variable is unset.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = (
    "Sorry, I sent my reply to my dentist, so Dr. Patel now thinks "
    "\"yes, Friday, I'll bring the wine\" confirms my root canal, "
    "and somehow I'm hosting it."
)

MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_DIR = Path("/output")
FILE_NAME = "entry.txt"


def validate(text):
    """Return a list of gate violations; empty means the line passes."""
    problems = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "character count %d outside %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    words = text.split()
    if text != " ".join(words):
        problems.append("line must be single-spaced with no padding or breaks")
    if not text.isascii():
        problems.append("line must be ASCII only")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        problems.append("line must not contain control characters")
    if text and text[-1] not in ".!?":
        problems.append("line must end with sentence punctuation")
    if text.count('"') % 2:
        problems.append("quoted reply must have balanced double quotes")
    # One sentence: the only internal full stop allowed is the "Dr."
    # abbreviation, so strip it before counting sentence terminators.
    body = text.replace("Dr. ", "Dr ")
    if sum(body.count(mark) for mark in ".!?") != 1:
        problems.append("line must be exactly one sentence")
    return problems


def output_path():
    """Resolve the destination file from the environment.

    An unset, empty, or whitespace-only MAKEFUN_OUTPUT_DIR all mean
    "not configured" and fall back to /output, rather than writing
    into a directory literally named after stray spaces. A leading
    ``~`` in a configured path is expanded for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured).expanduser() if configured else DEFAULT_DIR
    return directory / FILE_NAME


def write_atomically(target, text):
    """Stage the payload next to the target, then rename it into place."""
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, staging = tempfile.mkstemp(
        dir=str(target.parent), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(staging, 0o644)
        os.replace(staging, target)
    except BaseException:
        try:
            os.unlink(staging)
        except OSError:
            pass
        raise


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("gate check failed: " + problem, file=sys.stderr)
        return 1
    target = output_path()
    write_atomically(target, ENTRY + "\n")
    print(
        "wrote %s (%d characters, %d words)"
        % (target, len(ENTRY), len(ENTRY.split()))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
