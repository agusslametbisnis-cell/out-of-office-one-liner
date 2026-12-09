#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
The line is original, written for this bounty.
"""

from pathlib import Path

LINE = "I'm out chasing sunlight and pretending my inbox doesn't exist. Back soon, slightly tanned and wildly behind."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
