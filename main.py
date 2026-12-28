#!/usr/bin/env python3
"""Nobody Left to Point — Alarm Strike one-sentence entry.

Writes the single entry sentence to /output/entry.txt (override with
ENTRY_OUTPUT_PATH for local testing).
"""

import os
from pathlib import Path

LINE = (
    "My second hand quit first, the minute hand followed out of solidarity, "
    "and by 6:15 there was nobody left in me to point at your responsibilities."
)


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
