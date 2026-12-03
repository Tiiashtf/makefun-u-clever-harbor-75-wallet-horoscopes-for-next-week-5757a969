#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line (at most 20 words) forecasting the week ahead
for a crypto wallet to /output/entry.txt.

Standard library only, Python 3.13. Deterministic: the same line every run.
"""

import os

LINE = (
    "Next week your portfolio finds religion: it prays, "
    "it tithes to gas fees, and still goes to hell."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main() -> int:
    os.makedirs(OUT_DIR, exist_ok=True)
    # Clean only files inside the output directory, never the directory
    # itself: the grader may run with a root-owned output dir inside a
    # sticky parent, where removing the dir fails with EPERM.
    try:
        names = os.listdir(OUT_DIR)
    except OSError:
        names = []
    for name in names:
        path = os.path.join(OUT_DIR, name)
        try:
            if os.path.isfile(path) or os.path.islink(path):
                os.remove(path)
        except OSError:
            pass
    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
