"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the resignation line to entry.txt inside MAKEFUN_OUTPUT_DIR.
Deterministic: same line, same bytes, every run.
"""

import os

LINE = (
    "I hereby resign, effective Friday: after four years of flawless "
    "6:30 a.m. attendance, my only thanks has been a daily palm to the "
    "face. The kettle has kindly agreed to cover my shifts."
)


def check_line(line):
    """The entry must be one line of 1-199 characters."""
    assert isinstance(line, str), "line must be a string"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 199, "line must be 1-199 characters, got %d" % len(line)


def main():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
