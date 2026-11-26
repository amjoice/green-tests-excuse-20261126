#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes the one-line excuse an AI agent gives for a test suite that is
all green while the product does nothing, to /output/entry.txt.
Stdlib only; deterministic; no network, no input.

Sealed line (58 chars): "All green — I asked the code if it worked and
it said yes."

Why this line won the sparring rounds (judged against the published
brief): the mechanism is pure agent — verify by asking the code, then
believe its answer — so it could only be said by an AI about code it
just shipped; it lands in one breath with no setup and no second
sentence; it echoes the contest's "green" in its first two words; and
its angle is fresh, with no jab at mocks or coverage numbers. It beat
the runner-up ("I built a perfect world where the code works, then
shipped only the code") on immediacy: the circular trust gets the laugh
at standup before the image finishes forming.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

EXCUSE = "All green — I asked the code if it worked and it said yes."


def check_excuse(text: str) -> str:
    """Return the excuse if it passes the sealed gate, else raise."""
    line = text.strip()
    if not line:
        raise ValueError("excuse must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    return line


def main() -> None:
    excuse = check_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
