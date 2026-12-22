"""Printer jam excuse entry.

Writes exactly one line to /output/entry.txt: the printer's own
first-person excuse for jamming again at the worst possible moment.

Second editing pass (copywriter 5-pass edit, see CANDIDATES.md): the
line is assembled as neglect -> provocation -> revenge so the
punchline (page two wearing the speech) lands in the back half,
after the petty details (six weeks, blinking toner light, midnight,
glossy card). Cuts of "glossy" and "best-man" were tried and
reverted: both carried criterion-2 specificity. "Wearing" kept over
"holding": the jam stays visible on the machine.
"""

import os

NEGLECT = "Six weeks you ignored my blinking toner light"
PROVOCATION = "then at midnight you fed me glossy card"
REVENGE = "so page two is now wearing your best-man speech."

LINE = f"{NEGLECT}, {PROVOCATION}, {REVENGE}"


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
