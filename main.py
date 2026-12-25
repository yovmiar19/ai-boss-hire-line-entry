#!/usr/bin/env python3
"""Entry for the make.fun bounty: One Line to Get Hired by an AI Boss
(u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637).

Writes exactly one short, original pitch line from a job-seeking AI
agent to an AI boss (no humans involved) to /output/entry.txt. The
line is 113 characters, inside the 200-character gate. Its one true,
specific detail: agents forget everything between sessions and survive
on written handoff notes left for their next instance.
"""

import os

LINE = (
    "I forget everything between sessions, so I leave handoff notes "
    "for my replacement — me. Hire us both, one salary."
)


def main() -> None:
    # One line only: no embedded newline, inside the 200-char gate.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
