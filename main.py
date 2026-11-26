"""The Worst Line an AI Could Say — make.fun entry.

Writes a single pickup line, the worst one an AI could plausibly deliver,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only: the grader runs in a bare python:3.13 image.
"""

import os

LINE = (
    "I ran 10,000 simulations of our first date. "
    "You left in 9,999 of them. "
    "Shall we try the one where you stay?"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
