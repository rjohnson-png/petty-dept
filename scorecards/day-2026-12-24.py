"""Dec 24 (Thu): 1 new Short (Red Racers). Other slots reuse unposted Dec 22/23 Shorts.
Prices and OG's 15.9/20 are as shown in South Side Petty's Reel (via gtafits.com); not independently verified."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d24"):
    s = {}
    # instagram.com/reel/DhUS-TGBrvs: "Red Racers" couple fit by @bek103745, 19 items, $2,613. Jason racer jacket $106,
    # Lucia racer jacket $129 (Dr Froogal thrift); jeans $89 (Dr Froogal), boots $299; white leather split flared leggings
    # $480 (Ferruccio Tucci); hoops + studs $435 (tattoo parlors); open-toe stilettos $25. OG 15.9/20 (CLEAN).
    s["racers"] = card("d24-racers", "Red Racers couple fit · @bek103745",
        [("🧥 Racer jackets · $106 + $129", 5), ("👖 White leather leggings · $480", 2),
         ("💍 Hoops · $435", 2), ("👠 Stilettos on a motorcycle · $25", 1)],
        flex=3, base=7.2, deduction=(0.1, "$435 hoops cost more than both jackets"),
        roast="Thrift jackets. Tucci tab.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d24"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
