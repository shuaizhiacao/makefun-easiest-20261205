#!/usr/bin/env python3
"""Write the easiest-bounty entry, assert its length, and print it."""

from pathlib import Path

ENTRY = Path(__file__).with_name("ENTRY")
OUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.read_text(encoding="utf-8").strip("\n")
    n = len(text)
    assert 1 <= n <= 200, n
    assert text.strip(), "whitespace-only"
    OUT.write_text(text + "\n", encoding="utf-8")
    print(n)
    print(text)


if __name__ == "__main__":
    main()
