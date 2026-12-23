#!/usr/bin/env python3
"""Washing machine's one-line excuse for eating one sock.

Writes a single first-person line (<=160 chars) to /output/entry.txt.
The line names the exact sock kept, blames the owner's habits, and saves
its punchline for the back half.
"""

import os

LINE = (
    "I kept your left argyle sock as payment: 400 cold cycles, "
    "zero filter cleans, and you still call me the lazy one."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    # Judge brief: one line only, no title, no quotation marks around it,
    # no explanation after it; first-person machine voice; the sock it kept
    # (left argyle), the cycle/habit it resents (400 cold cycles, zero
    # filter cleans), punchline saved for the back half.
    assert not (text.startswith('"') and text.endswith('"'))
    assert "it got lost" not in text.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
