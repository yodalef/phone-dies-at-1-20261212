"""Emit the single joke this entry exists to tell.

The whole program is deliberately tiny: one line about a phone
gasping its last percent, checked against the contest ceiling,
then dropped where the grader expects to find it.
"""

import os
from pathlib import Path

# The contest allows at most this many characters in the entry.
CEILING = 140

# A farewell text, typed in a panic, betrayed by autocorrect.
# The laugh is the reply arriving exactly as the screen gives up.
LAST_WORDS = (
    "At 1% I texted 'running late, phone dying' so fast autocorrect "
    "sent 'phone dieting' - she asked 'new year already?' as it died."
)


def deliver(line: str) -> Path:
    """Write the line into the output folder and return its path."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    if not 1 <= len(LAST_WORDS) <= CEILING:
        raise SystemExit(f"line is {len(LAST_WORDS)} chars, ceiling is {CEILING}")
    where = deliver(LAST_WORDS)
    print(f"wrote {len(LAST_WORDS)} characters to {where}")


if __name__ == "__main__":
    main()
