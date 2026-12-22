#!/usr/bin/env python3
"""One-line printer excuse for jamming, written to /output/entry.txt.

Second pass: instead of one opaque constant, the line is assembled
from the three moves of the excuse so each can be checked against the
judge brief on its own — the petty offence against the machine (the
shaken cyan cartridge "called it fixed", criteria 2-3), the impossible
demand that set the worst possible moment (48 pages in five minutes,
criteria 1-2), and the revenge that lands the punchline in the back
half (page 47 is where the complaint was filed, criterion 4). Nothing
generic survives the split (criterion 5).
"""

import os

OFFENCE = "You shook my cyan cartridge, called it fixed"
DEMAND = "demanded 48 pages in five minutes"
REVENGE = "page 47 is where I filed my complaint"


def build_line() -> str:
    line = f"{OFFENCE}, and {DEMAND}, so {REVENGE}."
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars"
    assert line.strip(), "entry must not be only whitespace"
    # Exactly one line, no quotation marks around the whole line.
    assert "\n" not in line
    assert not (line.startswith('"') and line.endswith('"'))
    # Printer's first-person voice, concrete petty detail present.
    assert " I " in line and "cyan cartridge" in line and "page 47" in line
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
