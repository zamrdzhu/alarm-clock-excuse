"""The funniest excuse an alarm clock gives for letting its owner sleep in.

Prints the line to stdout and writes the exact same line, with no
trailing newline, to /output/entry.txt. Standard library only, no
network access, no files read — the line is a constant in this file.
The 100-character gate is checked on every run so an over-long edit
can never slip through silently.
"""

import os
import sys

# The turn: the clock did its job, the owner snoozed it nine times,
# and then blamed the clock anyway — so the clock answers like a
# wronged employee reporting to HR. The joke is the clock having a
# workplace grievance, not a broken battery or a dead buzzer: it rang,
# the owner chose sleep, and the clock is now filing the complaint.
LINE = (
    "I did ring. You snoozed me nine times, then told HR I never "
    "showed up."
)

MAX_CHARS = 100


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
