#!/usr/bin/env python3
"""Indonesia in One Line — make.fun micro-build.

PLACEHOLDER: writes a placeholder string to /output/entry.txt.
The coordinator will replace PLACEHOLDER_SENTENCE with the winning
sentence before submission. Do NOT treat the placeholder as final.
"""

import os

PLACEHOLDER_SENTENCE = "PLACEHOLDER — kalimat final belum diisi."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PLACEHOLDER_SENTENCE)


if __name__ == "__main__":
    main()
