#!/usr/bin/env python3
"""Write the competition artifact: one push notification that should never exist.

The line lives in entry.txt beside this file; LINE mirrors it so the program
still works when run from anywhere. Output is byte-identical on every run:
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when that is unset.
"""

import os
import pathlib

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"
LINE = "A new memory is ready: Milo, 2009–2024. Tap to watch."


def notification() -> str:
    """The lock-screen line: entry.txt if readable, else the mirrored LINE."""
    try:
        text = SOURCE.read_text(encoding="utf-8").strip()
    except OSError:
        return LINE
    return text or LINE


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    line = notification()
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
