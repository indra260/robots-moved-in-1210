"""Write one deadpan line about a house quietly taking over."""

from pathlib import Path

LINE = (
    "My doorbell recognizes everyone except me after 11:07 p.m., "
    "so I knock politely and wait for my own house to decide "
    "if I'm still a resident."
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


if __name__ == "__main__":
    main()
