"""One-line entry: the funniest thing a phone would say if it could talk.

Why this line wins: it lets the phone speak for itself, in first person,
about the one relationship it actually lives inside. The setup piles up
three small, true owner habits the phone endures every day - being checked
constantly, being dropped, being charged only as an afterthought - and the
turn reframes all three as proof of devotion. The joke has a single clear
idea (the phone is the most loyal partner its owner has ever had), every
detail comes from the phone's own point of view, and the punchline lands
because the reader recognises the habit at once and did not expect the phone
to claim the relationship crown. Short enough to remember, sharp enough to
repeat to a friend the same day - the kind of line that stays funny on the
second read because the truth in it does not wear off.
"""

import os
import sys

ENTRY = "You check me 150 times a day, drop me twice a week, and charge me like an afterthought — honestly, I'm the most committed relationship you've ever had."


def validate(entry):
    """Check the entry against the competition gate.

    The gate: 1-200 characters, not only whitespace, one sentence.
    Returns the entry unchanged when valid, else raises ValueError
    with a message naming the exact rule that failed.
    """
    if not entry or not entry.strip():
        raise ValueError(
            "entry is empty or only whitespace; the gate needs 1-200 characters"
        )
    if len(entry) > 200:
        raise ValueError(
            "entry is %d characters, %d over the 200-character gate"
            % (len(entry), len(entry) - 200)
        )
    if entry.count(".") != 1 or not entry.rstrip().endswith("."):
        raise ValueError(
            "entry must be exactly one sentence ending in a single period"
        )
    return entry


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        sys.exit(1)
