"""Write one entry line to /output/entry.txt.

This script exists for a make.fun one-liner bounty. It keeps a single
line of text, checks the line fits inside the bounty's length limit,
and writes it out as UTF-8 with no trailing newline. It needs nothing
beyond the Python standard library, so it runs wherever python3 is installed.
"""

import os

LINE = "I asked an AI to roast me; it said my personality has great potential — as training data for someone funnier."

MAX_LEN = 280


def main():
    """Check the line, then write it to /output/entry.txt."""
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"LINE must be between 1 and {MAX_LEN} characters, got {len(LINE)}"
        )
    if "\n" in LINE or not LINE.strip():
        raise ValueError("LINE must be exactly one non-blank line")
    if LINE != LINE.strip():
        raise ValueError("LINE must not start or end with whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
