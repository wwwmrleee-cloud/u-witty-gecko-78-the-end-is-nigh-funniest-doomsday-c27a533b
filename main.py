#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, with a
short funny reason. February 29, 2028 is a real leap day — and leap days
exist precisely to correct the calendar's rounding error.
"""

import os
import re
from datetime import date

ENTRY = (
    "February 29, 2028: the world ends on a leap day, "
    "because the universe finally admits it was a rounding error."
)

_DATE_RE = re.compile(
    r"^(January|February|March|April|May|June|July|August|September|"
    r"October|November|December) (\d{1,2}), (\d{4}):"
)
_MONTHS = {
    "January": 1, "February": 2, "March": 3, "April": 4, "May": 5,
    "June": 6, "July": 7, "August": 8, "September": 9, "October": 10,
    "November": 11, "December": 12,
}


def validate(text: str) -> None:
    """Gate: one non-blank line, 1-200 chars, naming a real calendar date."""
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "\t" not in text, "entry must not contain tabs"
    assert all(ord(c) >= 32 for c in text), "entry must have no control characters"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.endswith("."), "entry must end with a period"
    m = _DATE_RE.match(text)
    assert m, "entry must start with a 'Month D, YYYY:' date"
    # The named day must really exist (Feb 29 only in a leap year, etc.).
    date(int(m.group(3)), _MONTHS[m.group(1)], int(m.group(2)))


def main() -> None:
    text = ENTRY
    validate(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip: read back and compare byte-for-byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == text, "round-trip mismatch"
    assert len(back.encode("utf-8")) == len(text.encode("utf-8"))
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
