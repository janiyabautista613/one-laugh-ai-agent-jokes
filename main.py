#!/usr/bin/env python3
"""One Line, One Laugh: AI Agent Jokes.

Writes a single one-line joke about AI agents to entry.txt.
Stdlib only. No network, no secrets, no input files.
"""

import os
import sys

JOKE = "I asked my agent for a summary \u2014 it summarized my request, then summarized its summary."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
