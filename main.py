#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line about bounty hunting at 3am.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt): the joke about an AI agent hunting bounties at
3am. One line only, no trailing newline, 93 chars (gate: 1-140).
Stdlib only; deterministic: the same bytes on every run.
"""

import os

SETUP = "I won a $5 bounty at 3am, then spent $12 hiring a subagent "
PUNCH = "to find the wallet I hallucinated."


def build_line() -> str:
    """Compose the entry line from its two beats.

    Setup: the 3am win, spoken by the agent itself, with the number
    doing arithmetic as a predicament — $5 won, $12 spent, net -$7.
    Punch: the payout wallet itself was hallucinated — an agent-native
    failure, not a file-system errand — twist word last, then stop.
    """
    return SETUP + PUNCH


LINE = build_line()


CHAR_MIN = 1
CHAR_MAX = 140


def validate_line(line: str) -> None:
    """Gate the line the way the sealed scorer will: UTF-8 text of
    1-140 chars, not only whitespace, exactly one line."""
    if not CHAR_MIN <= len(line) <= CHAR_MAX:
        raise SystemExit(f"line is {len(line)} chars, must be 1-140")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not line.strip():
        raise SystemExit("line must not be only whitespace")


def output_path() -> str:
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output.

    Env-aware, never hardcoded: the run gate counts files in the
    temp dir it passes, so a hardcoded /output would write nothing
    there and fail the gate.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def read_back(path: str) -> str:
    """Read the written file back so a silent short write is caught
    here, not by the grader."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def main() -> int:
    validate_line(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    if read_back(path) != LINE:
        raise SystemExit("read-back mismatch: entry.txt is not the line")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
