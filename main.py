#!/usr/bin/env python3
"""Write the entry line to entry.txt for the make.fun grader."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late: my neighbour's Wi-Fi chose this morning to buffer my alarm, my bus, and apparently the concept of 8 a.m. itself."
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out) if out else (Path("/output") if Path("/output").is_dir() and os.access("/output", os.W_OK) else Path("./output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
