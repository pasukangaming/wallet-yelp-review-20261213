#!/usr/bin/env python3
"""Emit the wallet's one-line Yelp review for the make.fun grader.

The review lives in review.txt beside this script. We check it against
the competition gate (one line, 1-199 characters, a 1-5 star rating),
write it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then read
it back to prove the bytes on disk are exactly the review.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_CHARS = 199


def load_review() -> str:
    text = (HERE / "review.txt").read_text(encoding="utf-8")
    if text.endswith("\n"):
        text = text[:-1]
    return text


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("review is empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, limit is {MAX_CHARS}")
    filled, empty = line.count("★"), line.count("☆")
    if filled + empty != 5 or not 1 <= filled <= 5:
        raise ValueError(f"need a 1-5 star rating out of 5, got {filled}★ {empty}☆")


def main() -> int:
    line = load_review()
    check(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError("entry.txt does not match review.txt")
    print(f"wrote {target} ({len(line)} chars, {len(line.encode('utf-8'))} bytes)")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
