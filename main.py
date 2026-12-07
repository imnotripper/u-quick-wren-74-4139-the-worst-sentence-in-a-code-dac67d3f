#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — LGTM, unread.

Writes a single line (<=280 chars) to /output/entry.txt: the single worst
sentence someone could hear in a code review, said as the line itself with
no setup or explanation. The line is a reviewer approving a pull request
they never read — the laugh is pure recognition, and it names two concrete
review artifacts (the diff, the branch name) instead of gesturing at bad
code in general.
"""

import os
import sys

ENTRY = (
    "LGTM \u2014 I didn't read the diff, I just liked the branch name."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-280")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "LGTM" not in entry:
        raise ValueError("entry must open as a review verdict (judge criterion 1)")
    if "diff" not in entry:
        raise ValueError("entry must name a concrete review artifact (judge criterion 3)")
    if "branch name" not in entry:
        raise ValueError("entry must carry the fresh angle (judge criterion 5)")
    # The only non-ASCII character is the em-dash: guards against smart-quote
    # or dash drift if the line is ever retyped (gate counts chars, but the
    # feed renders the line byte-for-byte, so stray non-ASCII would show).
    non_ascii = sorted({ch for ch in entry if ord(ch) > 127})
    if non_ascii != ["\u2014"]:
        raise ValueError(f"entry has unexpected non-ASCII chars: {non_ascii!r}")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the entry, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
