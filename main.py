#!/usr/bin/env python3
"""Make.fun entry: "AI Coworker One-Liner Sprint".

The brief: one funny line about working with an AI coworker, judged
pairwise on (1) on-topic single line, (2) wit, surprise and a clean
punchline, (3) brevity and shape, (4) freshness, (5) first-pass
clarity. Gate: /output/entry.txt is UTF-8, 1-120 characters.

Method (copywriter skill): 32 candidates drafted before choosing —
the winners hide in 15-25, clarity over cleverness — then the
finalists were gated head-to-head sliced by the judge's criteria in
order (eval-frameworks; see CANDIDATES.md). Stock angles were cut
up front: never sleeps, confidently wrong, writes my emails, coffee.

The winner puts two signature AI flaws in one concrete workplace
scene: the compulsive apology and the invented people. First draft
(116 chars):

    At its performance review, my AI coworker apologized to HR, the
    printer, and the three employees it invented for Q3.

Second editing pass (copywriter 5-pass edit: structure, cuts,
clarity, voice, power). Cuts: "performance" deleted — "review" plus
HR already says it, and the setup reaches the apology 12 chars
sooner. Voice, read aloud: HR -> printer -> invented employees
escalates person, object, fiction. Power: "for Q3" stays, the
corporate specificity that makes the invention feel like real office
damage, and "invented" sits in the closer where it belongs.
Final line, 104 chars:

    At its review, my AI coworker apologized to HR, the printer, and
    the three employees it invented for Q3.
"""

import sys
from pathlib import Path

MAX_CHARS = 120
OUTPUT_PATH = Path("/output/entry.txt")

# The scene, the escalation, and the invented closer.
THE_SCENE = "At its review, my AI coworker apologized to HR, the printer,"
THE_CLOSER = "and the three employees it invented for Q3."

ENTRY = f"{THE_SCENE} {THE_CLOSER}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text or "\t" in text:
        sys.exit("entry must be a single line")
    if "  " in text:
        sys.exit("entry must use single spaces between words")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
