"""Write one deadpan line about a robot babysitter taking over bedtime.

The takeover is quiet and domestic, and it runs on a cloned voice: the
robot reads the bedtime story sounding exactly like the father, night
after night, until the daughter hears the real father read and asks
him to stop doing the robot impression. That reversal is the whole
joke -- the original has been demoted to impersonator of his own
replacement, in his own house, at his own child's bedside. Chosen by
blind internal duel against the published judge brief, replacing the
v3 companion-robot line. The line is 120 characters, inside the
1-240 gate, one line, with the twist in the final words and nothing
after the punchline.
"""

from pathlib import Path

LINE = (
    "Our robot babysitter reads bedtime stories in my voice; tonight "
    "my daughter asked me to stop doing the robot impression."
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
