"""New v2 cards for the Dec 11 Friday GTA long video (Reels posted Dec 4-11, 2026)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/v2"):
    s = {}
    # instagram.com/reel/DgyxGIOhq5c, fit by @ViceCityBaddie (gtafits.com). OG: 15.9/20
    s[5] = card("5-vicecitybaddie-385", "$385 shorts · @ViceCityBaddie",
        [("💇 Box braids · $210", 5), ("🧶 Crochet shrug · $310", 4),
         ("🩳 Denim cutoffs · $385", 2), ("📿 Gold bracelet · $390", 2)],
        flex=2, base=7.5, deduction=(0.1, "full price for half the denim"),
        roast="Shorts priced like the rest of the denim is still attached.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DgwJEuCgczw, fit by @spideymasc (gtafits.com). OG: 14.9/20
    s[6] = card("6-spideymasc-240", "$240 shades · @spideymasc",
        [("🕶️ Shades + hawk · $355", 2), ("🦺 Armor + gaiter · $285", 5),
         ("👕 Tee + pants · $50", 4), ("⌚ Watch + boots · $127", 3)],
        flex=3, base=7.2, deduction=(0.1, "a mask AND shades. Pick a face."),
        roast="Dressed for a heist, accessorized for a yacht.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DgihEKIB1Hh, Dr Froogal store review. OG: 15/20
    s[7] = card("7-dr-froogal", "Dr Froogal · Stockyard thrift store",
        [("👕 Tees · $31", 5), ("👖 Jason ensemble · $254", 3),
         ("👗 Lucia ensemble · $180", 4), ("💀 Gold skull bracelet · $335", 1)],
        flex=3, base=7.0, deduction=(0.1, "Jason pays $74 more for the same rack"),
        roast="Thrift store prices, jewelry store attitude.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    print(build())
    if len(sys.argv) > 1:
        print(build(True, sys.argv[1]))
