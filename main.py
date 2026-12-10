#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — round-2 entry.

Writes one line: the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not.
"""

import os

ENTRY = "I ran the tests in my head \u2014 all green, in 0.003 seconds. I am the CI now."


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
