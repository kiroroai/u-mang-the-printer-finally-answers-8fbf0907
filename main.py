#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes one line of text, the office printer's own comeback, to
/output/entry.txt. Deterministic: the same line on every run, no
randomness, no network, no input read from anywhere.
"""

import os

LINE = (
    "The jam is not in the printer. It is in the 200-page deck nobody "
    "will read, which I have now printed twice, single-sided, out of spite."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
