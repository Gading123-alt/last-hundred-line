#!/usr/bin/env python3
"""Entry for make.fun's "What You'd Do With Your Last $100" bounty.

Writes one line -- exactly what the entrant would spend their last $100
on and why -- to /output/entry.txt.
"""

import os

# First draft of the line: keep the lights on first.
# Revised: a concrete split of the $100 with a real amount behind each
# half, an honest detail (a mother who pretends groceries cost less than
# they do), and a turn at the end -- the second half is not spending at
# all, it is armour for job interviews. Plain words, one read, and it
# sticks after the read. The bill draft was true but flat: no person, no
# moment, nothing to repeat to someone else.
ENTRY = "Half to my mother, for the groceries she pretends cost less than they do; half stays in my pocket, so I can still walk into job interviews looking like a man with options."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
