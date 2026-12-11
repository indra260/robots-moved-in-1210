"""Write one deadpan line about a companion robot taking over as the son.

The takeover is not an invasion: the robot keeps the daily chess hour,
loses politely on Sundays, and the father now introduces his own child
as the previous model. Chosen by blind internal duel (see DUEL.md)
against the published judge brief, replacing the v2 kids-minutes line.
The line is 124 characters, inside the 1-240 gate, with the twist last.
"""

from pathlib import Path

LINE = (
    "Dad's companion robot plays chess with him at 4:15, lets him win "
    "on Sundays, and now he introduces me as the previous model."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 240:
        raise ValueError(f"line length {len(LINE)} is outside the 1-240 gate")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-empty line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise ValueError("read-back does not match the intended line")
    if not 1 <= len(written.strip()) <= 240:
        raise ValueError("written entry is outside the 1-240 gate")
    if written.count("\n") != 1:
        raise ValueError("written entry must be exactly one line")


if __name__ == "__main__":
    main()
