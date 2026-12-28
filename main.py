"""Alarm Strike entry: one sentence in the alarm clock's own voice.

The clock counted every second of the night shift alone, so at 6:15
it did the only honest thing a tired worker can do: it clocked out.
"""

import os

LINE = (
    "I counted all 29,700 seconds from 10pm to 6:15 while you "
    "slept through every single one, so this morning I finally clocked out."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
