"""The excuse your alarm clock gave, in its own voice.

Written for the make.fun one-line bounty; entry.txt holds the line.
"""

import os
from pathlib import Path

ENTRY = (
    "I did ring at 7 — you hit snooze so hard I filed for workers' "
    "comp, so I took the morning off to recover from being punched "
    "by a professional."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
