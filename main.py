#!/usr/bin/env python3
"""Write one sentence naming the single best instant-noodle upgrade to /output/entry.txt.

Deterministic, stdlib only, no network. The sentence is a single line of
at most 180 characters, one clear upgrade: a soft-boiled egg whose jammy
yolk spills through the broth.
"""

import os

SENTENCE = (
    "Crack a soft-boiled egg over the steaming noodles and watch its jammy "
    "golden yolk spill through the broth, turning a cheap packet into a "
    "glossy, restaurant-grade bowl."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
