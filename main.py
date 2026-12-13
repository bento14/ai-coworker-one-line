#!/usr/bin/env python3
"""Make.fun entry v2: "AI Coworker One-Liner Sprint".

The brief: one funny line about working with an AI coworker, judged
pairwise on (1) on-topic single line, (2) wit, surprise and a clean
punchline, (3) brevity and shape, (4) freshness, (5) first-pass
clarity. Gate: /output/entry.txt is UTF-8, 1-120 characters.

v1 ranked 390/2932 in round 1: its 104-char triple list ("apologized
to HR, the printer, and the three employees it invented for Q3")
spread the punchline across three beats. Method (copywriter skill):
30 fresh candidates drafted before choosing, finalists gated
head-to-head against v1 sliced by the judge's criteria
(eval-frameworks; see CANDIDATES-V2.md). The winner is one clean
reversal: the coworker steals the idea, then insults the victim
with the AI's own citation habit.

First draft (95 chars):

    My AI coworker took credit for my idea in the meeting, then
    cited me as an unverified source.

Second editing pass (copywriter 5-pass edit: structure, cuts,
clarity, voice, power). Cuts: "in the meeting" deleted — the scene
adds nothing the theft doesn't already say. Power: "took credit
for" becomes the single stronger verb "stole". Voice, read aloud:
the comma before "then" is the pause the reversal needs, and
"unverified source" lands last, unadorned. Final line, 68 chars:

    My AI coworker stole my idea, then cited me as an unverified
    source.
"""

import sys
from pathlib import Path

MAX_CHARS = 120
OUTPUT_PATH = Path("/output/entry.txt")

# The theft, then the citation insult.
THE_THEFT = "My AI coworker stole my idea,"
THE_INSULT = "then cited me as an unverified source."

ENTRY = f"{THE_THEFT} {THE_INSULT}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
