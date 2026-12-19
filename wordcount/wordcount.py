#!/usr/bin/env python3
"""Count lines, words, and characters in a text file or stdin."""

import sys


def count(text: str) -> dict:
    return {
        "lines": text.count("\n") + (1 if text and not text.endswith("\n") else 0),
        "words": len(text.split()),
        "chars": len(text),
    }


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        with open(argv[1], encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()
    stats = count(text)
    for key in ("lines", "words", "chars"):
        print(f"{key}: {stats[key]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
