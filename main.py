#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after four billion years of pulling its tides.
"""

import os

LINE = (
    # Concrete Moon-specific observation (the tides it hauls), wit with a
    # sting (werewolves, love songs, one small flag), quotable, original.
    "Four billion years hauling your tides, and all I get is werewolves, "
    "love songs, and one small flag planted in my face."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(LINE) <= 140):
        raise ValueError(f"line is {len(LINE)} characters, must be 1-140")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
