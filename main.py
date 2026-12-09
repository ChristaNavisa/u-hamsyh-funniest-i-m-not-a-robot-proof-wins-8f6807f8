#!/usr/bin/env python3
"""The Traffic Light Was a Lamppost.

Funniest "I'm Not a Robot" Proof Wins — one sentence, at most 25 words,
proving its writer is a human and not an AI agent passing a test.

Writes the entry to /output/entry.txt (UTF-8, 1-250 characters).

The line is 11 words / 63 characters: the proof is the failure itself —
an AI passes the robot test, a human mistakes a lamppost for a traffic
light, twice.
"""

import os

ENTRY = "I failed this checkbox twice: the traffic light was a lamppost."


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} outside 1-25"
    assert 1 <= len(ENTRY) <= 250, f"length {len(ENTRY)} outside 1-250"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
