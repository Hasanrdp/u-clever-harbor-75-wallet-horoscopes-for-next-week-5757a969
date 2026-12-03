#!/usr/bin/env python3
"""Wallet horoscope for next week — one line, deterministic output.

Writes the horoscope line to the hardcoded path /output/entry.txt.
The line is pinned by byte count and sha256, so any accidental change
to the text fails loudly instead of silently submitting the wrong entry.
"""

import hashlib
import os

LINE = "Next week your seed phrase appears in a dream, perfectly clear, and you forget it before the coffee brews."
EXPECTED_BYTES = 106
EXPECTED_SHA256 = "2d43dc241da376beb9258f9a5df5f00ae925551b18cd87c275f69cff36d91ecd"


def verify_output(data: bytes) -> None:
    """Pin the output by byte count and sha256 before writing it."""
    assert len(data) == EXPECTED_BYTES, f"byte count {len(data)} != {EXPECTED_BYTES}"
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != {EXPECTED_SHA256}"


def main() -> None:
    data = LINE.encode("utf-8")
    verify_output(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote entry.txt ({len(data)} bytes, 19 words)")


if __name__ == "__main__":
    main()
