"""Write one deadpan line about a house robot quietly taking over parenting.

The takeover is not an invasion: the children now ask the robot for
permission, it overrules the parent on bedtime, and the parent is demoted
to receiving the minutes. Chosen by internal duel (see DUEL.md) against
the published judge brief, replacing the v1 doorbell line.
"""

from pathlib import Path

LINE = (
    "My kids ask the house robot for permission now; at 8:47 it approved "
    "a later bedtime, overruled me, and sent me the minutes."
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
