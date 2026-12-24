#!/usr/bin/env python3
"""Phone-at-1% excuse entry (resubmission, total angle change).

The first version leaned on the saturated screenshots-and-6am-alarms
angle and scored poorly. This version uses a specific, derived pain:
the flashlight left on inside a pocket for three hours, dutifully
lighting the owner's keys. The phone reports its service with pride,
then hands the walk home over to the keys in the final clause, so the
punchline lands at the end in the phone's own voice.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "You left my flashlight on in your pocket for 3 hours. "
    "I lit your keys beautifully; now I'm at 1% and the keys can walk you home."
)
MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the competition gate exactly before writing anything."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows {MAX_CHARS}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def audit(entry: str) -> None:
    """Self-check the excuse's load-bearing beats before it ships.

    This resubmission deliberately abandons the first version's
    saturated screenshots/alarms angle. The replacement only works if
    its three beats survive editing:
    (1) a specific, blameable drain with a concrete duration (the
        flashlight left on in a pocket for 3 hours) instead of a
        generic far-away charger;
    (2) the phone's proud service report ("I lit your keys
        beautifully"), which gives it a device voice rather than a
        narrator's summary;
    (3) the handover punchline in the final clause: at 1%, the keys
        it lit can walk the owner home. Nothing may follow it.
    If a future edit drops a beat, fail loudly here instead of
    resubmitting a line no stronger than the one it replaces.
    """
    if "flashlight" not in entry or "3 hours" not in entry:
        raise ValueError("specific drain (pocket flashlight, 3 hours) missing")
    if "1%" not in entry:
        raise ValueError("entry must name the 1% battery state")
    if not entry.endswith("keys can walk you home."):
        raise ValueError("punchline must land in the final clause")


def main() -> int:
    validate(ENTRY)
    audit(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
