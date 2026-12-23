#!/usr/bin/env python3
"""Phone at 1%: the funniest excuse.

Writes one funny line, in a dying phone's voice, to /output/entry.txt.
Deterministic, standard library only, no network, no input.
"""

import os

LINE = (
    "I survived 200 photos, 47 tabs and a fall down the stairs, "
    "then you opened TikTok at 2 a.m. Tell my charger I loved it."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
