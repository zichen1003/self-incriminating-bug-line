#!/usr/bin/env python3
"""Self-Incriminating Bug Lines — make.fun bounty entry.

Writes one funny bug-report subject line (1-200 characters) to
/output/entry.txt. The reporter is obviously the one at fault.
Deterministic: the same line on every run, no network, no input,
no dependencies.
"""

import os
import stat

LINE = (
    "BUG: My 2,000 wedding photos vanished after I tapped "
    "'Permanently Delete,' typed DELETE, and tapped 'Yes, I'm sure'"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
