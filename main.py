"""Viral AI One-Line Jokes — bounty entry.

Writes a single viral one-line joke about AI to /output/entry.txt.

The joke is a self-deprecating roast: an AI asked to roast the speaker
can only praise them as training data for someone funnier. The twist
lands on the last word, which is exactly what a viral one-liner needs.
"""

import os
import stat

LINE = "I asked an AI to roast me; it said my personality has great potential — as training data for someone funnier."

MAX_LEN = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Make sure the joke fits the bounty rules: one line, 1-280 chars."""
    if not line:
        raise ValueError("joke must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if line != line.strip():
        raise ValueError("joke must not have leading or trailing whitespace")
    if len(line) > MAX_LEN:
        raise ValueError(f"joke is {len(line)} chars, over the {MAX_LEN} limit")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"Wrote {len(LINE)}-char one-liner to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
