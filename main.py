#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — a make.fun bounty entry.

Writes a single-sentence roast of overhyped AI agents, at most 160
characters, to /output/entry.txt, per the competition's program contract.
"""

import os

ENTRY = (
    "The agent's demo was flawless, which is how you know "
    "a human did the hard part off camera."
)


def validate_entry(line: str) -> str:
    """Return the line if it satisfies the competition's program contract."""
    line = line.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if not line.isascii():
        raise ValueError("entry must be ASCII")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return line


def write_entry(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


def main() -> None:
    write_entry(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
