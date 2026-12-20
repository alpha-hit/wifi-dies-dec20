#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence (1-240 characters, no links, no account
names, no personal details, no file references) to entry.txt inside
MAKEFUN_OUTPUT_DIR, falling back to the current directory locally.

Candidate lines drafted in-session (win method: submit only sharpest):

1. "When the Wi-Fi dies, I promote the houseplant to IT manager, give
   it my passwords on a sticky note, and by hour three we're both
   just staring at the router, waiting for it to feel shame."
   Rejected: warm and specific, but the plant-as-staff gag is familiar
   and the ending drifts instead of escalating.

2. "If the Wi-Fi dies, my backup plan is to read the 47 tabs I swore
   I'd read later, out loud to the cat, who has already left the
   room twice."
   Rejected: the 47 tabs detail is relatable, but tabs-and-cat is a
   well-worn pairing and the plan itself is mostly sitting still.

3. CHOSEN: "When the Wi-Fi dies, I'll tap the kitchen pipes in Morse
   code to beg the upstairs neighbor for their password, and if they
   tap back 'no,' a bribe potato goes up the dumbwaiter."
   Why: a concrete physical plan nobody defaults to (plumbing as the
   network), a two-step escalation inside one breath, and a final
   image - the bribe potato rising in the dumbwaiter - that is easy
   to repeat to a friend. No restart-router, go-outside, or
   talk-to-family filler.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, I'll tap the kitchen pipes in Morse code "
    "to beg the upstairs neighbor for their password, and if they "
    "tap back 'no,' a bribe potato goes up the dumbwaiter."
)


def check(sentence: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"entry is {len(sentence)} chars, gate is 1-240")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "http" in sentence or "@" in sentence:
        raise ValueError("entry must carry no links or account names")


def main() -> None:
    check(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
