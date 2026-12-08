#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest — one sentence aimed at more
badge mints and more daily check-ins — to $MAKEFUN_OUTPUT_DIR/entry.txt.

The idea: a weekly one-hour Badge Rush where check-ins earn double badge
progress. It is a concrete, buildable change to the check-in loop (a timed
double-progress window), it names its own cause (double progress pulls
check-ins onto the quietest day and turns them into badge mints), and it
works with AgentQuest's existing badges and check-ins instead of replacing
them.
"""

import os

SENTENCE = (
    "Run a weekly one-hour Badge Rush where check-ins earn double badge "
    "progress, turning the quietest day into the week's biggest mint spike."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 240 characters, not only
    # whitespace; fail loudly here rather than shipping an invalid entry.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240 or text != SENTENCE:
        raise ValueError("entry sentence outside the 1-240 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
