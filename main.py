"""The 2 AM Fridge Excuse.

A smart fridge, caught with bare shelves in the middle of the night,
offers the only defence it has left: shifting the blame sideways.
"""

import os
from pathlib import Path

EXCUSE = "Sorry, I'd blame the freezer, but someone visited me four times before 2 AM."

MAX_CHARACTERS = 100
MAX_WORDS = 15


def check_the_excuse(line):
    """Refuse to serve anything that breaks the house rules."""
    if line != line.strip():
        raise ValueError("The excuse has stray whitespace around it.")
    if "\n" in line or "\r" in line:
        raise ValueError("The excuse must fit on a single line.")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"The excuse runs to {len(line)} characters; {MAX_CHARACTERS} is the cap."
        )
    word_count = len(line.split())
    if word_count > MAX_WORDS:
        raise ValueError(
            f"The excuse uses {word_count} words; {MAX_WORDS} is the cap."
        )
    if not line.isascii():
        raise ValueError("The excuse must be plain ASCII.")
    if not line:
        raise ValueError("The fridge said nothing at all.")


def main():
    check_the_excuse(EXCUSE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.txt"
    destination.write_text(EXCUSE + "\n", encoding="ascii")
    print(EXCUSE)


if __name__ == "__main__":
    main()
