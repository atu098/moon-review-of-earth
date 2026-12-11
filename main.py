"""moon-review-of-earth - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# Four billion years of watching, compressed into a reviewer's
# verdict: the Moon's one concrete job is the tides, and the one
# recent change is that the watched species started watching back
# and then showed up in person, briefly, and left footprints.
# The star rating format gives it a review shape without wasting
# characters on setup, and the complaint is pure Moon: it does
# the pulling, Earth takes the credit for the oceans.
# Quietly devastating beats generic poetry, per the brief: one
# concrete grievance, one visit, one silence since.
# Draft notes kept with the entry:
# - The tides are the Moon's day job, so the review opens with
#   the labor nobody thanks it for, in plain reviewer language.
# - Four stars, not five: the missing star is the whole joke,
#   because a perfect score would leave nothing to complain about.
# - Footprints and a flag are the two souvenirs everyone knows,
#   and naming both makes the visit feel brief and slightly rude.
# - "Never called again" turns astronomy into a dating story,
#   which is the angle a judge can repeat to someone else.
# - No mention of wolves, tides tables or phases: one grievance
#   is funnier than a catalogue, and the cap rewards restraint.
# - The line is 123 characters, inside the 140 gate with margin.
LINE = (
    "★★★★☆ Pulled their oceans for four billion years; they finally "
    "visited, left footprints and a flag, and never called again."
)


MAX_CHARS = 140  # the competition gate: entry.txt must be 1..140 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
