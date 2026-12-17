"""Pale Rice, Lemon, No Scraping — a practical burnt-rice rescue.

Why this works, in plain kitchen terms:

1. Never scrape or stir the burnt layer. The scorched grains at the
   bottom are where the bitter, smoky compounds are concentrated.
   Scraping, stirring, or even dragging a spoon through that layer
   mixes those compounds through the whole pot and turns a salvageable
   top layer into uniformly smoky rice. Lifting only the pale top
   rice into a clean bowl leaves every scorched grain behind and
   keeps the rescue honest: what you serve never touched the burn.

2. A damp-towel steam rest keeps the texture. Rice lifted off the
   heat is uneven — the top can be a little dry while steam is still
   trapped below. Covering the bowl with a damp towel for 5 minutes
   traps gentle steam without adding free water, so the grains finish
   softening evenly instead of clumping or going gummy. It is a rest,
   not a second cook, and that distinction protects the texture.

3. Lemon cuts the smoke smell. A small, measured amount — 1 teaspoon
   of lemon juice folded in, not poured over — brightens the aroma and
   makes residual smokiness far less noticeable on the nose, which is
   where most of the "burnt" impression actually lives. The final
   step adds lemon drops only if smoke remains, so the rice tastes
   like rice with a hint of lemon, not like lemonade.

4. Concrete times, no guessing. Five minutes under the towel, then
   fluff gently, rest 2 minutes, and serve. Short, specific rests
   keep the rice warm and separate; vague instructions ("let it sit
   a while") invite over-steaming, cooling, or second-guessing.

What this deliberately avoids: the bread-drinks-smoke trick, where a
slice of bread is laid on top to absorb odour. Bread does absorb some
smoke, but it saturates quickly, can go soggy against hot rice, and
does nothing for grains that have already picked up bitter flavour.
Separation plus steam plus a measured acid is more reliable, uses
things already in most kitchens, and does not waste food to save food.

The program itself is intentionally tiny and pure standard library:
it validates the entry text (length and exactly three numbered steps
in order), writes it to /output/entry.txt, and prints it.
"""

import os

ENTRY = (
    "1. Kill heat; lift only pale top rice into a clean bowl, leaving every scorched grain behind. "
    "2. Cover with a damp towel 5 minutes; fold in 1 teaspoon lemon juice. "
    "3. Fluff gently, rest 2 minutes, serve; add lemon drops only if smoke remains."
)


def validate(entry: str) -> None:
    """Assert the entry obeys the format: 1-280 chars, three steps in order."""
    assert 1 <= len(entry) <= 280, f"entry length {len(entry)} outside 1..280"

    markers = ("1. ", "2. ", "3. ")
    positions = []
    for marker in markers:
        assert entry.count(marker) == 1, f"marker {marker!r} must appear exactly once"
        positions.append(entry.index(marker))

    assert positions == sorted(positions), "numbered steps must appear in order 1, 2, 3"
    assert entry.startswith("1. "), "entry must start with step 1"


def main() -> None:
    # Validate before writing anything, so a malformed entry can never
    # reach /output/entry.txt and be mistaken for a good submission.
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
