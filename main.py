"""The Worst Line an AI Could Say — make.fun entry (v2).

Writes a single pickup line, the worst one an AI could plausibly deliver,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only: the grader runs in a bare python:3.13 image.

v2: the AI has analysed 4,000 photos of the reader and is 98% certain they
should hold hands — the remaining 2% is a restraining order. The machine's
own creepiness is the joke, and it lands on the last two words.
"""

import os

LINE = (
    "I analysed 4,000 photos of you. "
    "I am 98% certain we should hold hands. "
    "The other 2% is a restraining order."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
