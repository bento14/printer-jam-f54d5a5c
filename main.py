"""Printer jam excuse entry.

Writes exactly one line to /output/entry.txt: the printer's own
first-person excuse for jamming again at the worst possible moment.

Second editing pass (copywriter 5-pass edit, see CANDIDATES.md): the
line is assembled as offence -> demand -> revenge so the punchline
(page 47, the filed complaint) lands in the back half, after the
petty details (shaken cyan cartridge, 48 pages, five minutes).
Cuts of "cyan" and "in five minutes" were tried and reverted: both
carried criterion-2 specificity. Deadpan comma chain kept over an
em-dash variant for machine-voice itemisation.
"""

import os

OFFENCE = "You shook my cyan cartridge, called it fixed"
DEMAND = "and demanded 48 pages in five minutes"
REVENGE = "so page 47 is where I filed my complaint."

LINE = f"{OFFENCE}, {DEMAND}, {REVENGE}"


def check_gate(line: str) -> None:
    """Gate: one English line, 1-160 chars, not only whitespace."""
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert not (line.startswith('"') and line.endswith('"')), (
        "no quotation marks around the whole line"
    )


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
