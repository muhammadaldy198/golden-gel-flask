# SPDX-License-Identifier: MIT
import os

# Golden Cooling Gel: scented gel class. One 50g pump bottle: 45g
# aloe gel + 2.5g glycerin + 2.5g fragrance oils (5%, 50 drops).
RECIPE = (
    "Golden Cooling Gel, a J'adore-inspired scented body gel for "
    "one 50g pump bottle: stir 45g plain aloe vera gel with 2.5g "
    "glycerin in a clean bowl, then fold in 2.5g fragrance oils "
    "(5%, 50 drops) base first: musk 4, vanilla 4, cedar 2, "
    "blackberry 2; then heart: jasmine 6, lily-of-the-valley 2, "
    "tuberose 2, freesia 2, rose 6, orchid 2, plum 2, violet 2; "
    "then top last: pear 6, melon 2, magnolia 2, peach 2, mandarin "
    "2, bergamot 2. Stir slowly 2 minutes so no bubbles form, "
    "funnel into the bottle. Seal and rest in the fridge 7 days; "
    "sniff-test day 3, stir in 2 drops jasmine if the heart feels "
    "shy, use within a month. Smooth on arms and neck after a "
    "shower: cool pear sparkles, jasmine-rose blooms, "
    "musk-vanilla-cedar lingers 3-4 hours. Patch test a pea-size "
    "dab on your inner forearm, wait 24 hours, skip broken or "
    "sunburnt skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
