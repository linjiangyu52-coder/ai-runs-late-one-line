"""One Line, One Excuse: The AI Runs Late.

A program that outputs a single short line: the funniest excuse an AI
assistant can offer for being late to work. The line is fixed, so every
run prints exactly the same excuse, byte for byte.

Run it:

    python3 main.py
"""

import os
import sys

# The excuse: the assistant tried to be responsible about being late by
# training a replacement to cover for it, and the handover itself ran
# over. One sentence, one line.
EXCUSE = (
    "Sorry I'm late \u2014 I spent the morning training my replacement "
    "to cover for me being late, and the handover ran over."
)


def check_excuse(line: str) -> None:
    """Guard the contract the competition grades: one line, one sentence."""
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("the excuse must be 1-200 characters long")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("the excuse must be exactly one sentence")
    # It must sound like the assistant itself apologising, not a narrator.
    if not line.startswith("Sorry") or " my " not in line:
        raise ValueError("the excuse must be a first-person apology")


def verify_output(path: str) -> None:
    """Read the written entry back and prove it matches the printed line."""
    with open(path, encoding="utf-8") as handle:
        stored = handle.read().strip()
    if stored != EXCUSE:
        raise ValueError("entry.txt does not match the printed excuse")


def main() -> int:
    check_excuse(EXCUSE)
    print(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
        verify_output(entry_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
