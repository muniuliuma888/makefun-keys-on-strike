#!/usr/bin/env python3
"""Entry for: Your Keys Locked Themselves Inside - One-Sentence Excuse.

Writes exactly one sentence, in the keys' own voice, to /output/entry.txt.
For local testing outside the sandbox, set ENTRY_OUTPUT to a writable path;
if /output is not writable, falls back to ./output/entry.txt.
"""

import os
from pathlib import Path

SENTENCE = (
    "We're not locked in, we're on strike until you stop leaving us "
    "by the door like we work for the lock."
)


def main() -> None:
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(SENTENCE, encoding="utf-8")
    except OSError:
        fallback = Path("output") / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
