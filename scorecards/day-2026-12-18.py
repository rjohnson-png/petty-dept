"""Dec 18 (Fri) daily Shorts: 2 single-fit splits from the movie-cosplay Reel (instagram.com/reel/DhBJdpNS09Q).
Prices and OG's /10 ratings are as shown in South Side Petty's Reel; gtafits.com returned Cloudflare 403 to the
build container, so they weren't re-checked. Scores match the Dec 17 cosplay card (Tommy 7.6, Tyler 7.9)."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d18"):
    s = {}
    # Tommy Vercetti by @Kratos476tame, whole fit $214, Reel rating 8/10. Teal palms Hawaiian shirt not sold in a
    # store: unlocked from a Vice City FM random encounter (per the Reel).
    s["tommy"] = card("d18-tommy", "Tommy Vercetti cosplay · @Kratos476tame",
        [("🌴 Teal palms shirt · no store", 5), ("💸 Whole fit · $214", 5), ("🎬 Vice City accuracy", 4)],
        flex=5, base=7.7, deduction=(0.1, "you can't even buy the best piece"),
        roast="Tommy on a budget. Vice City on a random encounter.", transparent=transparent, outdir=outdir)
    # Tyler Durden by @Redhood, whole fit $450, Reel rating 9/10. Dark brown bomber $81 from Dr Froogal (thrift).
    s["tyler"] = card("d18-tyler", "Tyler Durden cosplay · @Redhood",
        [("🧥 Brown bomber · $81 thrift", 5), ("🕶️ Tinted shades · no price", 4), ("🎬 Movie accuracy", 4)],
        flex=4, base=8.0, deduction=(0.1, "only $81 of this $450 fit is itemized"),
        roast="First rule of this fit: nobody knows where the other $369 went.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d18"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
