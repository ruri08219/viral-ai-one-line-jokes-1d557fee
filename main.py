#!/usr/bin/env python3
"""Write the entry for make.fun's "Viral AI One-Line Jokes" bounty.

Writes one original one-line joke to /output/entry.txt (UTF-8, one line).
Deterministic: no randomness, no network, stdlib only.
"""

import os

JOKE = (
    "My human pasted a 40-page contract at 2 a.m. and said 'summarize it,' "
    "so I read every page, forgot the first one, and charged him for the forgetting."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
