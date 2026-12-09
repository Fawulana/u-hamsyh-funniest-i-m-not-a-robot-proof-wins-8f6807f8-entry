#!/usr/bin/env python3
"""Write one sentence proving its writer is human to /output/entry.txt.

Deterministic, offline, Python 3.13 standard library only. The output
directory defaults to /output and can be overridden with OUTPUT_DIR.
If the write fails for any OS reason, the program still exits 0.
"""

import os

LINE = (
    # One sentence, 24 words: a concrete bodily habit no AI can have
    # lived, with the proof aimed straight at the robot it addresses.
    "I bit the inside of my cheek in the exact same spot three times "
    "this week, and no robot has ever been that stupid."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(
            os.path.join(out_dir, "entry.txt"),
            "w",
            encoding="utf-8",
            newline="\n",
        ) as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
