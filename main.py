"""Entry for "The Funniest Excuse You Overslept With" on make.fun.

The competition asks for exactly one line of comedy, at most 120
characters: the funniest excuse for oversleeping. This program writes
that line, and nothing else, to /output/entry.txt as UTF-8.
"""

import os
import sys

MAX_CHARACTERS = 120
OUTPUT_PATH = "/output/entry.txt"

EXCUSE = (
    "I set 14 alarms; the first woke me just enough to professionally "
    "dismiss the other 13, a skill I don't have awake."
)


def validate(text: str) -> str:
    """Return the excuse unchanged, or fail loudly if it breaks the gate."""
    if not text.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"the excuse is {len(text)} characters; the limit is "
            f"{MAX_CHARACTERS}"
        )
    # The gate reads UTF-8; make sure the line survives that encoding.
    text.encode("utf-8")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main() -> int:
    excuse = validate(EXCUSE)
    write_entry(excuse)
    print(excuse)
    return 0


if __name__ == "__main__":
    sys.exit(main())
