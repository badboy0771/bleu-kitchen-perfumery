#!/usr/bin/env python3
"""Blue Hour at the Kitchen Table: an inspired-by Bleu de Chanel recipe.

Writes one short DIY perfume recipe in grams to /output/entry.txt
(1-800 characters, UTF-8). The batch is 50.00 g at 20% fragrance oils:
10.00 g of oils weighed on a kitchen scale plus 40.00 g of perfumer's
alcohol. Lemon, grapefruit and a whisper of mint open it; ginger warms
the heart; cedarwood, sandalwood and incense anchor the dry-down, the
woody-incense spine people recognise from the blue bottle. The gram
weights are checked in code so the pyramid always adds up.
"""

import os

# Fragrance oils in grams, in mixing order. They must total 10.00 g.
OILS_G = {
    "lemon": 1.20,
    "grapefruit": 1.80,
    "mint": 0.40,
    "ginger": 1.40,
    "cedarwood": 2.20,
    "sandalwood": 2.00,
    "incense": 1.00,
}
ALCOHOL_G = 40.00
BATCH_G = 50.00

ENTRY_TEXT = (
    "Blue Hour at the Kitchen Table - 50 g, inspired-by, not Chanel's formula\n"
    "Weigh into a small glass: lemon 1.20 g, grapefruit 1.80 g, mint 0.40 g, "
    "ginger 1.40 g, cedarwood 2.20 g, sandalwood 2.00 g, incense 1.00 g "
    "(oils = 10.00 g). Stir 1 minute, rest 10 minutes so the mint settles, "
    "then pour in 40.00 g 95% perfumer's alcohol slowly, swirling. Funnel into "
    "a dark spray bottle; label the date.\n"
    "Macerate 14 days in a cool dark cupboard, shaking gently each morning. "
    "Chill overnight on day 14, coffee-filter, rest 2 days, then wear: "
    "citrus-mint over warm ginger on a cedar-sandalwood-incense base.\n"
    "Patch test first: dab one drop on the inner elbow, wait 24 hours, skip "
    "it if skin reddens or itches. Keep from flame, eyes and children; "
    "citrus can sting sunlit skin, so spray clothes or shaded skin.\n"
)


def main() -> None:
    # The grader runs as user 65534, so never use tempfile.mkstemp here
    # (mode 0600 would be unreadable to it). Write the entry directly to
    # its final path and open the permissions up explicitly.
    oils = round(sum(OILS_G.values()), 2)
    assert oils == 10.00, f"oils {oils} g != 10.00 g"
    # Pyramid sanity: bright top, warm heart, heavy woody base.
    top = OILS_G["lemon"] + OILS_G["grapefruit"] + OILS_G["mint"]
    heart = OILS_G["ginger"]
    base = OILS_G["cedarwood"] + OILS_G["sandalwood"] + OILS_G["incense"]
    assert round(top + heart + base, 2) == oils, "pyramid does not add up"
    assert base > top > heart, "base must anchor, mint must not shout"
    assert oils + ALCOHOL_G == BATCH_G, "batch weight mismatch"
    assert oils / BATCH_G == 0.20, "strength is not 20%"
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
