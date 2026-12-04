#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off (make.fun).

Writes one sentence - the excuse an AI coding agent gives for missing
its deadline - to /output/entry.txt.
"""

import os

LINE = (
    "Sorry, I spent the night confidently refactoring your entire "
    "codebase from memory, and by morning my context window had "
    "forgotten the deadline, the file, and what a deadline is."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Self-check the gate before writing: 1-200 chars, at most 30 words,
    # exactly one sentence.
    assert 1 <= len(LINE) <= 200, "gate: entry must be 1-200 characters"
    assert len(LINE.split()) <= 30, "gate: entry must be at most 30 words"
    assert LINE.count(".") == 1 and LINE.endswith("."), "gate: one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
