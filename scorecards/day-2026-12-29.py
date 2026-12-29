"""Dec 29 (Tue): 3 new Shorts from South Side Petty Reels DhhEHgaB7RA (thrift Lucia fit + $589 Nola shades),
Dhg20jcFECj (3 free hats) and DhgAEdjAvij (3 free easter-egg fits). Items, prices, locations and OG's 14.9/20 are as
shown in the Reels (gtafits.com / GTA Playbook / Magic Game World); not independently verified."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d29"):
    s = {}
    # Pink thrift Lucia fit by @LostFrisco, 9 pieces, $1,042: magenta headscarf $19 (thrift), wavy ponytail + braids $175
    # (Au Courant), worn leather jeans (Dr Froogal), gold thrift rings $18 (Bargain World), Nola shades $589 = 56%.
    s["nola"] = card("d29-nola", "Pink thrift Lucia fit · @LostFrisco · $1,042",
        [("🧣 Magenta headscarf · $19 thrift", 5), ("💍 Gold thrift rings · $18", 4),
         ("💇 Ponytail + braids · $175", 3), ("🕶️ Nola shades · $589", 2)],
        flex=3, base=7.2, deduction=(0.1, "shades cost more than the other 8 pieces"),
        roast="Thrift fit. Designer face.", transparent=transparent, outdir=outdir)
    # 3 free hats: #3 Dino Golf Cap (Lucia only, on the triceratops at the abandoned dino golf course, Frogswater);
    # #2 taupe Snakeskin Bucket Hat (snake hut on an island, west Grassrivers); #1 Big Bucks Cap (Jason only, tree by a dead man, east of Dawson Dam).
    s["hats"] = card("d29-hats", "3 free hats no store sells · $0",
        [("🦖 Dino Golf Cap · Lucia only", 3), ("🐍 Snakeskin bucket hat · snake island", 4),
         ("🧢 Big Bucks Cap · Jason only", 4)],
        flex=5, base=7.0, deduction=(0.1, "a bucket hat guarded by angry locals"),
        roast="Free hats. Paid in stress.", transparent=transparent, outdir=outdir)
    # 3 free easter-egg fits: #3 Mr Enigma x Peewees cap + tee (scan 4 billboards, see the Belville manager);
    # #2 red tiger-print Hawaiian shirt (motel shootout, convertible trunk on Waxman Island); #1 Circles of Hell top (beat Satan).
    s["hell"] = card("d29-hell", "3 free easter-egg fits · $0",
        [("🍗 Peewees cap + tee", 3), ("🐯 Red tiger Hawaiian shirt", 5),
         ("😈 Circles of Hell top", 4)],
        flex=5, base=7.4, deduction=(0.1, "you have to beat Satan for a shirt"),
        roast="Free shirt. Soul not included.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d29"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
