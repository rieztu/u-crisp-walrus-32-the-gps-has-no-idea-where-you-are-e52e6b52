"""One-line GPS joke for u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.

The GPS speaks, calm and cheerful, to a driver who is genuinely lost: a
confident wrong turn, then a cheerful reroute the moment the exit is missed.
The joke is the situation itself — the voice never doubts itself, even as
the road runs out. The program prints exactly one line and writes it to
entry.txt.
"""

from os import environ
from pathlib import Path

LINE = (
    "In 300 metres, turn right into the river \u2014 recalculating, "
    "in 200 metres, turn right into the same river, faster."
)


def check(line):
    """One line, no trailing newline inside the joke itself."""
    assert "\n" not in line, "entry must stay a single line"
    assert line.strip() == line, "entry must not start or end with space"


def main():
    check(LINE)
    target = Path(environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
