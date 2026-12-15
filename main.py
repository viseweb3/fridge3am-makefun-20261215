# SPDX-License-Identifier: MIT
"""The text a fridge sends its owner at 3am.

Dry, slightly needy, and observant about the kitchen after midnight: the
fridge has watched every visit, knows about the leftover cake, and knows
the visit was never really about hunger.
"""
import os

MESSAGE = (
    "3:07 a.m. The leftover cake is still here, and so am I. "
    "One of us should stop pretending this visit is about hunger."
)


def check(line: str) -> str:
    """Gate guard: one line, 1-160 characters, stamped with the hour."""
    assert "\n" not in line
    assert 1 <= len(line) <= 160
    assert line.startswith("3:07 a.m.")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    check(MESSAGE)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
