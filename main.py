#!/usr/bin/env python3
"""Write one funny excuse for running late to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: I got stuck in a revolving door with a mime "
    "trapped in an invisible box, and neither of us could find the exit."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
