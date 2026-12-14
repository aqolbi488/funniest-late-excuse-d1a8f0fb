#!/usr/bin/env python3
"""Write the one-line late excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late \u2014 my neighbor Rosa's toddler tossed my car keys "
    "in the toilet at 7:40, and I fished them out with salad tongs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
