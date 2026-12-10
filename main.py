#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes the one sentence mom has repeated ten thousand times to
/output/entry.txt: the dinner-table warning about every grain of rice.
"""

import os

# The line, kept as separate spoken clauses so the rhythm of the
# original warning survives: the order, then the threat, then the rule.
_CLAUSES = (
    "Finish your rice",
    "every grain you drop becomes a pimple on your face",
    "and don't leave the last spoonful.",
)


def build_line() -> str:
    """Join mom's clauses into the single line she repeats."""
    first, *rest = _CLAUSES
    return first + " \u2014 " + ", ".join(rest)


def validate(text: str) -> str:
    """Gate-check the line the way the competition gate does."""
    text = text.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert all(ord(ch) >= 32 for ch in text), "no control characters"
    return text


def main() -> None:
    text = validate(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
