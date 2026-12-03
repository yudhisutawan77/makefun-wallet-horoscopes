#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week -- make.fun one-liner entry.

Writes a single horoscope line (at most 20 words, at most 140
characters) forecasting next week for a crypto wallet.
"""

import os
import sys
from pathlib import Path

HOROSCOPE_LINE = (
    "Next week, the stars say your wallet sells the top, "
    "then buys it back higher, out of pure love."
)


def pick_output_path():
    """Resolve where the horoscope line goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix or candidate.is_file():
            return candidate
        return candidate / "entry.txt"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry_text(target):
    """Write the horoscope line, falling back to cwd on failure."""
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(HOROSCOPE_LINE, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.write_text(HOROSCOPE_LINE, encoding="utf-8")


def main():
    write_entry_text(pick_output_path())
    return 0


if __name__ == "__main__":
    sys.exit(main())
