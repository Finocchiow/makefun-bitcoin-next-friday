#!/usr/bin/env python3
"""Entry for: Bitcoin Next Friday: One Number, One Reason.

Writes one line to entry.txt: a single exact Bitcoin USD number for
next Friday and the sharpest reason behind it. The line was locked by
team peer review (145/160 characters): the call sits between spot and
the Dec 18 max-pain strike, and the reason is a dated catalyst —
weekly options expiry plus quad witching pulling dealer hedging
toward max pain into thin year-end liquidity. Exactly one USD number,
as the brief's gate requires.
"""

import os
from pathlib import Path

LINE = (
    "$49,640 by Friday: Dec 18 weekly options expiry and quad witching "
    "pull dealer hedging toward max pain, lifting spot into thin "
    "year-end liquidity."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= 160, f"entry must be at most 160 characters, got {len(LINE)}"
    assert LINE.count("$") == 1, "exactly one USD number"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the line is the whole entry, byte for byte.
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"entry.txt written ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
