#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes the chosen sentence to /output/entry.txt.
"""

import os

SENTENCE = "A Lombok fisherman pulled me aboard at sunrise — no shared language, just a grin and a hand on my shoulder. Indonesia does not welcome you. It adopts you."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
