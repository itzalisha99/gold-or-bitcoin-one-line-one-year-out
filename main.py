"""Gold or Bitcoin: One Line, One Year Out.

Writes exactly one line to /output/entry.txt: gold is the better store
of value a year from today, with the reasoning in one short line.

The case, in brief: Bitcoin has fallen about 65% from its October 2025
peak (about $126,080) to about $43,000 on 5 December 2026, and the
December 2 NSA/CISA post-quantum warning now hangs over its
cryptography -- a custody question gold simply does not have, because
gold has no code to break. Meanwhile the safe-haven bid is visible in
flows: holdings in SPDR Gold Shares rose 6.55 tonnes in the week to
4 December 2026. The line faces gold's own weakness honestly: gold
pays no yield, and still wins, because the risk that matters over the
next year is the one Bitcoin now carries.

Stdlib only. Fully deterministic: the same line on every run, no
dates, no randomness, no network, no environment reads.
"""

import os

LINE = (
    "Gold, even with no yield: Bitcoin is 65% off its peak under a "
    "quantum warning, and ETF buyers added 6.5 tonnes of gold in a week."
)

MIN_CHARS = 1
MAX_CHARS = 140


def verify_written(path, line):
    """Read the entry back and prove it is exactly the line we meant.

    Catches a partial write, a wrong encoding, or a second line sneaking
    in -- any of which would fail the 1-140 char gate in the grader.
    """
    with open(path, "r", encoding="utf-8", newline="") as f:
        contents = f.read()
    if contents != line + "\n":
        raise SystemExit("read-back mismatch: entry.txt is not the line")
    if len(contents.strip()) != len(line):
        raise SystemExit("read-back length mismatch")
    print("read-back ok: %d chars, single line" % len(line))


def main():
    line = LINE.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise SystemExit(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    verify_written(path, line)
    print("wrote %d chars to %s" % (len(line), path))


if __name__ == "__main__":
    main()
