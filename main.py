#!/usr/bin/env python3
"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

Writes a single deadpan excuse line to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Stdlib only, no network, no secrets, no file reads.
"""

import os
import stat

LINE = (
    "Sorry I missed standup \u2014 my laptop died at 9:58, my phone at 9:59, "
    "and at 10:00 the meeting voted to replace me with a calendar invite."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
