"""Green Checks, Broken Everything — entry for make.fun.

One line is the whole act: the excuse an agent gives when every
check glows green and production is on the floor anyway. The line
lives in LINE below; running this program delivers it, untouched,
to entry.txt in the folder the harness points at.
"""

import os

LINE = (
    "All checks passed, production still fell over \u2014 the "
    "pipeline was green because it only ever tested the code, "
    "never the excuses we shipped."
)

LIMIT = 140
TARGET = "entry.txt"


def the_line():
    """Hand back the excuse, exactly as the judges should read it.

    The gate counts characters, so the excuse is measured here
    before it is allowed anywhere near the output file.
    """
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError("line must fit the 140-character gate")
    if LINE != LINE.strip():
        raise ValueError("line must not carry stray whitespace")
    return LINE


def deliver(folder):
    """Write the line into entry.txt inside folder, UTF-8, no newline."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, TARGET)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(the_line())


def main():
    # MAKEFUN_OUTPUT_DIR is set by the harness; /output is just the
    # fallback for running this file by hand.
    deliver(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
