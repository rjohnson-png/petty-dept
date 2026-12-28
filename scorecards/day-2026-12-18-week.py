"""Week of Dec 18 Second Opinion long video: 2 new cards (Reels posted Dec 17-18).
Pieces and prices are as shown on screen in South Side Petty's Reels (sourced there from gtafits.com);
gtafits.com returned Cloudflare 403 to the build container, so they weren't re-checked."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/w18"):
    s = {}
    # instagram.com/reel/DhEUW0KTpEB: @brown1__'s Lucia fit, OG 15.9/20 CLEAN. Reel: sleeveless turtleneck bodysuit (red)
    # $565 Ferruccio Tucci; cat-eye shades (black) $420 Ferruccio Tucci; knee-high leather boots (burgundy) $1,100 Callus;
    # baggy jeans $25; gold bangle set $1,380 Ferruccio Tucci ("one wrist, 38% of the fit"). Fit as posted $3,600.
    s["brown1"] = card("w18-brown1", "Lucia fit · @brown1__",
        [("👚 Red bodysuit · $565", 4), ("🕶️ Cat-eye shades · $420", 4), ("👖 Baggy jeans · $25", 5),
         ("👢 Burgundy boots · $1,100", 2), ("💍 Gold bangles · $1,380", 2)],
        flex=2, base=7.2, deduction=(0.1, "$1,100 boots hiding under $25 jeans"),
        roast="Half the budget is on one wrist. The other half is under denim.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DhEvc75t5TL: @giobiwanx's Jason as Arthur Morgan, OG 14.9/20 CLEAN. Reel: canvas chore jacket (tan) $25;
    # slim-fit pinstripe shirt (baby blue) $135 This/That; Chelsea boots (brown leather) $1,395 Ferruccio Tucci
    # ("84% of a $1,662 fit"). Hat shown, no price.
    s["giobiwanx"] = card("w18-giobiwanx", "Jason fit · @giobiwanx",
        [("🧥 Tan chore jacket · $25", 5), ("👔 Pinstripe shirt · $135", 4),
         ("👢 Chelsea boots · $1,395", 2), ("🤠 Cowboy accuracy", 5)],
        flex=2, base=7.3, deduction=(0.1, "$1,395 boots, parked in the weeds"),
        roast="Arthur Morgan never paid $1,395 for anything.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/w18"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
