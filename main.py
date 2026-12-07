#!/usr/bin/env python3
"""Vibe Check entry: write the one line naming this codebase's vibe.

The line is the scored artifact. It is self-referential on purpose: the
only thing this repo does is emit the sentence that describes it, and the
README dresses that up with three make.fun badges, which is the joke.
"""

import os

LINE = (
    "One Python file whose entire job is to print this sentence, "
    "and a README with three badges pretending it is a real project."
)

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
