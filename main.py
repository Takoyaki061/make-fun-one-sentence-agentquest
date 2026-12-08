#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single-sentence growth idea for AgentQuest to /output/entry.txt.
The sentence proposes a duo quest: both partners must check in to mint a
shared badge, so every mint costs two daily check-ins and a missed day
blocks the badge for both of them.
"""

import os

SENTENCE = (
    "A duo quest that mints a shared badge only when both partners check in "
    "earns two check-ins for every mint, because one partner's missed day "
    "blocks the badge for both."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
