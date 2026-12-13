#!/usr/bin/env python3
"""Late Excuse: borrowed Wi-Fi buffers the whole morning.

The excuse escalates in threes: the alarm buffers, the bus buffers,
and finally the concept of 8 a.m. itself buffers. Specific, modern,
and impossible to argue with before coffee.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: my neighbour's Wi-Fi chose this morning to buffer "
    "my alarm, my bus, and apparently the concept of 8 a.m. itself."
)
MAX_CHARS = 200


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.count("buffer") == 1  # one verb, three victims
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
