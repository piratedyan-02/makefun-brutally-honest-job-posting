#!/usr/bin/env python3
"""Write one line of text to /output/entry.txt.

Entry for the make.fun bounty "The Brutally Honest Job Posting One-Liner"
($2, https://make.fun/bounty/u-hamsyh-the-brutally-honest-job-posting-one-liner-1b2275d8),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It skewers two recognizable posting phrases at once (rockstar, fast-paced environment) and lands the translation in one line.
"""

import os
from pathlib import Path

LINE = (
    'Wanted: rockstar for a fast-paced environment — translation: three jobs, one salary, and the office is on fire.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
