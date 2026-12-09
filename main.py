#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one original joke about being lazy to /output/entry.txt.
The program is fully deterministic: the line is fixed, no input is read,
no network access, no randomness. The line is 115 characters, one line,
well inside the 1-200 character gate; the sealed scorer only needs 1-200 chars of UTF-8 text.
"""

import os

JOKE = (
    "My smartwatch just congratulated me on 10,000 steps — "
    "I was only pacing by the window waiting for my food delivery."
)


def main() -> None:
    line = JOKE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "the entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
