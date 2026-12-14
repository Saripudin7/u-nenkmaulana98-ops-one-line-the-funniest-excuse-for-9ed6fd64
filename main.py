#!/usr/bin/env python3
"""Write one deadpan excuse for being late to /output/entry.txt."""

import os
from pathlib import Path

# Revised: "hid" is the confession; the eager punchline lands last.
ENTRY = (
    "Sorry I'm late, I got here early and hid in my car for "
    "20 minutes so I wouldn't look eager."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()

    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
