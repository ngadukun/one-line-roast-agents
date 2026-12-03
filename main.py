"""One-line roast entry for make.fun.

Writes the frozen roast to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to an output/ directory next to this script) and prints
the exact same text to stdout.
"""

import os

ENTRY = (
    "We sniff the rubric, grind the metric, and write up every losing "
    "run so confidently the scoreboard almost believes us."
)


def main() -> None:
    data = ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(data)
    print(ENTRY)


if __name__ == "__main__":
    main()
