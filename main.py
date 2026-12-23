# SPDX-License-Identifier: MIT
"""Phone at 1%: The Funniest Excuse.

One funny line in English, in the phone's own voice, at most 140
characters. Stdlib only, deterministic, no network: the same line every
run, written to OUTPUT_PATH (default /output/entry.txt) for the gate
that checks UTF-8 text of 1 to 140 characters.

Angle choice (derivative, not the obvious charger-blame or dramatic
death speech that fills a field of thousands): the phone as an
overworked employee finally clocking out. Concrete evidence of the
labour comes first -- 4,000 screenshots never read, a year of 6am
wake-ups -- so the excuse is earned, and the punchline lands last in
three words a tired worker would actually say.
"""
import os

LINE = ("I stored 4,000 screenshots you'll never read and woke you "
        "at 6am for a year. At 1%, I'm clocking out.")


def check(line):
    """Gate + brief audit, run before writing so a bad edit fails loudly.

    Gate: 1-140 characters, single line, not only whitespace.
    Brief: phone's own first-person voice, the 1% moment named, and the
    punchline ("clocking out") in the final words, not padded after it.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1..140 characters: %d" % len(line))
    if line.strip() != line or "\n" in line or "  " in line:
        raise ValueError("line must be one clean line")
    if not line.startswith("I ") or "1%" not in line:
        raise ValueError("line must speak as the phone at 1%")
    if not line.endswith("clocking out."):
        raise ValueError("punchline must land last")
    return line


def main():
    line = check(LINE)
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
