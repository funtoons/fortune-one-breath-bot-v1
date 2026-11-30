"""Fortune in One Breath.

Writes one single-sentence fortune cookie line for a human living in
2026 to /output/entry.txt. Deterministic, offline, stdlib only: the
text is a fixed constant, so every run produces the same bytes.
"""

import os

ENTRY = "You are not behind; the race was invented by people selling you the track."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the competition gate: 1-80 UTF-8 characters,
    # not only whitespace, a single sentence on one line.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 80, f"entry is {len(text)} chars, gate needs 1-80"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
