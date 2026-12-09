#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes one line: the review a cat would write about its
human's life choices, in the cat's own voice.

The line was chosen by an internal head-to-head tournament over a pool of
24 candidate lines spanning 10 distinct humour mechanisms (HR performance
review, literal misinterpretation by cat standards, role reversal, absurd
escalation, confession, deadpan understatement, review-aggregator voice,
meta, predator-vs-prey, anachronism), screened for uniqueness against
stock cat memes, with the semi-finals and final re-judged three times each
in shuffled order. The champion is a feline performance review: the human
naps in meetings and chases deadlines it never catches, while the cat
caught the red dot — and demands the promotion.

The program is fully deterministic: it writes exactly one fixed line, no
clock, no network, no randomness, so every run produces the same output.
"""

import os

# Champion line (118 characters, within the 199-character limit).
REVIEW = (
    "Performance review: naps in meetings, chases deadlines, "
    "never catches one. I, however, caught the red dot. Promote me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review is {len(REVIEW)} chars, must be 1-199")
    if not REVIEW.strip():
        raise ValueError("review must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"wrote {len(REVIEW)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
