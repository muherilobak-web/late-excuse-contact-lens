#!/usr/bin/env python3
"""Write a one-line excuse for being late to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 I sneezed putting my contact lens in, "
    "then spent ten minutes looking for it on my own face."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
