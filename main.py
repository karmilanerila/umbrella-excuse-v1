#!/usr/bin/env python3
"""Umbrella excuse V1: write one funny line to /output/entry.txt."""

import os

LINE = (
    'Read my tag: "windproof." Not "you-proof." '
    "You poked a stranger, speared a melon, and fenced the bus stop sign. "
    "I vanished before the lawsuit learned my name."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
