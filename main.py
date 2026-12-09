#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one joke about being lazy to /output/entry.txt:
a single line, no longer than 200 characters.
Standard library only.
"""

import os

LINE = (
    "I moved my alarm across the room so I\u2019d have to get up. "
    "Now I sleep on the floor next to it \u2014 the system works."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
