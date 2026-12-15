"""Write one funny excuse for running late to entry.txt.

The joke is built from two beats: a flat denial that traffic was
the problem, then the real, much more specific culprit. Keeping the
line in named pieces makes the wording easy to tune without touching
the file-writing logic.
"""

import os
from pathlib import Path


# First beat: rule out the excuse everyone expects.
SETUP = "Traffic was fine."

# Second beat: the actual delay. The closing tag implies the story
# is still nowhere near its point, which is why "late" is ongoing
# rather than a one-off hold-up.
EXCUSE = (
    "I got trapped in my own driveway by a neighbor "
    "whose stories start in 1987, and we still haven't reached the boat."
)


def build_line() -> str:
    """Assemble the single entry line."""
    return f"{SETUP} {EXCUSE}"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    line = build_line()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
