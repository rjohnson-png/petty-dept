"""v2 cards for the Dec 12 daily Shorts (South Side Petty Reels posted Dec 10-11, 2026)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d12"):
    s = {}
    # instagram.com/reel/Dg0Ojgzh5bB: free NPC drip (items per gtafits.com game-data decode; grandma glasses reported by players via IGN/EGamers)
    s["free"] = card("d12-free-npc-drip", "Free NPC drip · no store sells it",
        [("🎩 Stars & Stripes hat · free", 2), ("🧢 Police cap · free", 5),
         ("👓 Clear glasses · free", 4)],
        flex=5, base=6.8, deduction=(0.1, "you took plain specs off a grandma"),
        roast="Free drip. Felony energy.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DgxpuOYCnUh: 3 slept-on stores (prices per gtafits.com item pages)
    s["stores"] = card("d12-three-stores", "Drip Drops · Nifty Threads · Dr Froogal",
        [("👕 Grillz tee · $140", 2), ("🧥 Leather biker · $47", 5),
         ("🏁 Nagasaki racer · $152", 4)],
        flex=4, base=7.3, deduction=(0.1, "$140 for a crop tee with teeth on it"),
        roast="The best jacket in Leonida costs less than a tee with teeth.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    print(build())
    if len(sys.argv) > 1:
        print(build(True, sys.argv[1]))
