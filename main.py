"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os
import sys

LINE = (
    "I didn't miss your stop; I inspected it at 38 km/h, saw you sprinting "
    "with a grocery bag, and respectfully concluded you were training for "
    "something, not waiting for me."
)


def check(line: str) -> None:
    """Refuse anything that is not one sentence of 1-280 characters."""
    if not 1 <= len(line) <= 280:
        sys.exit(f"line is {len(line)} characters, outside 1-280")
    if not line.strip():
        sys.exit("line is blank")
    endings = [mark for mark in ".!?" if mark in line]
    if endings != ["."] or not line.endswith("."):
        sys.exit("line must be exactly one sentence ending in a full stop")
    if "\n" in line:
        sys.exit("line must fit on one line")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
