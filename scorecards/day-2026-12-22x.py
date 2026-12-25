"""Dec 22 (Tue) extra Shorts for 7/9 PM, from new South Side Petty Reels posted Dec 21. Prices are as listed by
GTA6Help.com and shown in the Reels; not independently verified."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d22x"):
    s = {}
    # instagram.com/reel/DhOcuggh5y7: Lucia matching set by @HxA_RSHA31 via GTA6Help.com. Listed look $2,005; blazer $960.
    s["lucia"] = card("d22-lucia", "Lucia matching set · @HxA_RSHA31",
        [("🧥 Blazer · $960", 2), ("💸 Whole look · $2,005", 3), ("✂️ Matching-set tailoring", 5)],
        flex=3, base=7.0, deduction=(0.1, "half the budget on one blazer"),
        roast="Clean set. Dirty receipt.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DhOIKKziPH6: Jason leopard swim set by @igotaurabro via GTA6Help.com. Cuban shirt $415, swim shorts $360.
    s["jason"] = card("d22-jason", "Jason leopard swim set · @igotaurabro",
        [("👕 Leopard Cuban shirt · $415", 2), ("🩳 Leopard swim shorts · $360", 2), ("🐆 Matching-set commitment", 4)],
        flex=2, base=6.5, deduction=(0.1, "$775 to dress like a couch cushion"),
        roast="Vacation fit. Furniture price.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d22x"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
