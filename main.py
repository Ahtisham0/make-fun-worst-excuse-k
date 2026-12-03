#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse (<= 280 chars) to /output/entry.txt.
"""

EXCUSE = (
    "I read your three paragraphs twice and started a beautiful reply, "
    "but my thumb went on strike halfway through and its union "
    "only approved one letter."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 280, f"excuse is {len(line)} chars"
    assert "\n" not in line, "excuse must be a single line"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
