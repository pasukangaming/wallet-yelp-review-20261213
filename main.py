#!/usr/bin/env python3
"""Wallet's Yelp review emitter.

Reads the one-line review stored next to this file, sanity-checks it
against the gate (single line, at most 199 characters, star rating
present), and drops it into the grader's output folder as entry.txt.
"""

import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
LIMIT = 199
STARS = ("★", "☆")


def review_line():
    with open(os.path.join(ROOT, "review.txt"), encoding="utf-8") as fh:
        return fh.read().rstrip("\n")


def gate(line):
    problems = []
    if not line.strip():
        problems.append("blank review")
    if "\n" in line or "\r" in line:
        problems.append("review spans more than one line")
    if len(line) > LIMIT:
        problems.append("review is %d chars; cap is %d" % (len(line), LIMIT))
    filled = line.count(STARS[0])
    hollow = line.count(STARS[1])
    if filled + hollow != 5 or filled == 0:
        problems.append("rating must show 1-5 filled stars out of five")
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))


def emit(line):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(destination, encoding="utf-8") as fh:
        if fh.read() != line:
            raise SystemExit("entry.txt differs from review.txt after writing")
    return destination


if __name__ == "__main__":
    text = review_line()
    gate(text)
    where = emit(text)
    print("entry.txt -> %s | %d chars | %d bytes" % (where, len(text), len(text.encode())))
    print(text)
    sys.exit(0)
