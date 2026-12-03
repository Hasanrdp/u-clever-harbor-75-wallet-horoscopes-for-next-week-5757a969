#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry (program/v1).

Writes one line, at most 20 words, forecasting next week for a crypto
wallet in horoscope form, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).

The line is fixed and deterministic: the same bytes on every run. Before
writing, the program checks the line against its pinned byte count and
SHA-256, and refuses to write anything else, so a changed line can never
reach the judge silently.
"""

import hashlib
import os
import sys

LINE = "Next week your seed phrase appears in a dream, perfectly clear, and you forget it before the coffee brews."

EXPECTED_BYTES = 106
EXPECTED_SHA256 = "2d43dc241da376beb9258f9a5df5f00ae925551b18cd87c275f69cff36d91ecd"


def main() -> int:
    words = LINE.split()
    if len(words) > 20:
        print(f"line has {len(words)} words, over the 20-word limit", file=sys.stderr)
        return 1
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("line sha256 mismatch, refusing to write", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        print("line fails the 1-140 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote entry.txt ({len(data)} bytes, {len(words)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
