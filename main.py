"""Pitch a Game in One Line — entry program.

Writes a single 140-characters-or-fewer pitch line to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os

PITCH = (
    "Ember & Breakfast: a retired dragon runs a B&B for the knights sent "
    "to slay him \u2014 feed them, flatter them, and talk them out of it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = PITCH.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"pitch is {len(text)} characters, must be 1-140")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
