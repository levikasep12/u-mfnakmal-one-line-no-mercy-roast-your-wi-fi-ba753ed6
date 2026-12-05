#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a one-line, no-mercy roast of the home Wi-Fi to
/output/entry.txt.

The roast gives the router two speeds that are secretly one, then
turns its blinking light into career doubt. Personifying the
router makes the insult land harder than complaining about
buffering alone.

Deterministic: every run writes the same bytes. Standard library
only. The output path is absolute, so the program never depends on
the current working directory.
"""

import os

ROAST = (
    "My Wi-Fi has two speeds: buffering and buffering with "
    "confidence; the router blinks like it's thinking about a different career."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ROAST.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"roast is {len(line)} chars"
    assert "\n" not in line, "roast must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    # Read back: ship exactly the roast reviewed here, nothing else.
    if open(OUTPUT_PATH, encoding="utf-8").read() != line + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(line)


if __name__ == "__main__":
    main()
