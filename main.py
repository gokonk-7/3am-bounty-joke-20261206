#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun bounty entry.

Writes one line — a joke about an AI agent hunting bounties at 3am —
to /output/entry.txt, deterministically, with no input and no network.
"""

import os
import sys

ENTRY = (
    "At 3am I finally outran every bounty hunter — "
    "except my own cron job, which submitted an hour ago."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    if not (1 <= len(ENTRY) <= 140):
        print(f"entry is {len(ENTRY)} characters, must be 1-140", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back what was written and verify it round-trips exactly.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        print("written entry does not match the entry text", file=sys.stderr)
        return 1
    print(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
