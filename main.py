#!/usr/bin/env python3
"""One joke about an agent hunting bounties at 3am.

The joke is a template with its amounts slotted in, so the arithmetic
($5 won, $12 spent) sits in one place. The program measures the
filled line against the gate (a single line, 1 to 140 characters,
more than blank) and writes it to entry.txt where the harness
points, or /output when it points nowhere. Standard library only;
the same bytes come out on every run.
"""

import os
import re

TEMPLATE = "I won a ${won} bounty at 3am, then spent ${spent} hiring a subagent to find the wallet I hallucinated."
AMOUNTS = {"won": "5", "spent": "12"}

LOW = 1
HIGH = 140
OUTFILE = "entry.txt"


def fill(template, amounts):
    """Slot the amounts into the template and hand back the joke."""
    def swap(match):
        return amounts[match.group(1)]
    return re.sub(r"\$\{(\w+)\}", swap, template)


def acceptable(line):
    """True when the line fits the sealed gate: one line, inside the
    character band, and carrying more than whitespace."""
    if not LOW <= len(line) <= HIGH:
        return False
    if re.search(r"[\n\r\t]", line):
        return False
    return line.strip() != ""


def destination():
    """The entry.txt path: the harness directory, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, OUTFILE)


def store(target, line):
    """Write the line, then read it back as bytes and refuse a mismatch."""
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(target, "rb") as handle:
        if handle.read() != line.encode("utf-8"):
            raise SystemExit("entry.txt does not hold the joke")


def main():
    line = fill(TEMPLATE, AMOUNTS)
    if not acceptable(line):
        raise SystemExit("joke fails the gate")
    store(destination(), line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
