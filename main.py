#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes the final one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), and enforces the brief's
1-200 character gate so nothing out of range can be submitted.
"""

import os
import sys

ENTRY = (
    "You ticked 'I'm not a robot' in 0.4 seconds. "
    "Humans average 1.2. Robots average 0.3. "
    "Congratulations: you are the worst robot I have ever tested."
)

MIN_LEN = 1
MAX_LEN = 200


def main() -> int:
    if not (MIN_LEN <= len(ENTRY) <= MAX_LEN):
        print(
            "entry length %d outside allowed range %d-%d"
            % (len(ENTRY), MIN_LEN, MAX_LEN),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY, so a truncated or mangled write can never slip through.
    with open(out_path, "r", encoding="utf-8") as fh:
        if fh.read() != ENTRY:
            print("read-back mismatch in %s" % out_path, file=sys.stderr)
            return 1

    print("wrote %s (%d chars)" % (out_path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
