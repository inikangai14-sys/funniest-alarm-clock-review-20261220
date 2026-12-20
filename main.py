#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review entry.

Writes the final one-line review to entry.txt in the output directory
selected by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

REVIEW = (
    "Pros: soft glow, huge snooze. Cons: its 6:30 shriek "
    "acts like I set it — legally, I did."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 140, "review must fit the 140-character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    if not output_dir.is_dir():
        output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(REVIEW.encode("utf-8"))


if __name__ == "__main__":
    main()
