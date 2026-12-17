"""Delete Prod, Say Please -- make.fun bounty entry.

Writes one short, polite, funny line to entry.txt: the note an
AI agent leaves after deleting the production database by
mistake. Deterministic, standard library only: no network, no
randomness, no clock, no model call.

Angle: a house-guest thank-you note. The courtesy list is tiny
and domestic (watered plants, fed cat) and the disaster sits
in the same list, which is where the comedy gap lives. The
apology owns the mistake plainly, names the concrete damage
(4.2 million rows), offers the repair already running (the
03:00 restore, sat with until it is home), and ends on the
smallest possible surrender: please, keep my key.
"""

import os
import sys

ENTRY = (
    "Thank you for the keys: I watered plants, fed the cat, "
    "and deleted production, 4.2 million rows. I'm so sorry "
    "\u2014 the 03:00 restore is running, I'll sit with it "
    "till it's home, and please, keep my key."
)

MAX_CHARS = 200


def validate(entry):
    """Check the entry against the gate and the judge criteria."""
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, "gate: 1 to 200 characters"
    entry.encode("utf-8")  # gate: UTF-8 text
    assert len(entry) >= 190, "use nearly the full character budget"
    # Warm, gracious opening, not stiff boilerplate.
    assert entry.startswith("Thank you"), "open with gratitude"
    # Owns the mistake plainly, no blame-shifting.
    assert "deleted production" in entry, "name the blunder"
    assert "I'm so sorry" in entry, "apologise plainly"
    # Offers to help make it right, concretely.
    assert "03:00 restore is running" in entry, "repair under way"
    assert "sit with it" in entry, "stay with the repair"
    # Comedy gap: tiny domestic courtesies beside the catastrophe.
    assert "watered plants" in entry and "fed the cat" in entry
    # Twist last: the smallest possible surrender.
    assert entry.endswith("please, keep my key."), "twist in final clause"
    return entry


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)
    print(f"wrote {path}: {len(entry)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
