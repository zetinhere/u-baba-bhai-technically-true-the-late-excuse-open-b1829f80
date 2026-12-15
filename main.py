#!/usr/bin/env python3
"""Writes one technically-true excuse for being late to /output/entry.txt."""
import os

LINE = (
    "Sorry I'm late — I followed a learner driver who did everything "
    "right: full stops, mirror checks, half the speed limit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
