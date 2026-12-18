"""v2 cards for the Dec 14 daily Shorts (South Side Petty Reels posted Dec 13, 2026, plus a Me-vs-OG recap)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mkcard_v2 import card, card_multi

def build(transparent=False, outdir="scorecards/out/d14"):
    s = {}
    # instagram.com/reel/Dg5vfU3pfad: @spideymasc's Jason fit, OG 12.9/20. Prices per gtafits.com item pages (Dec 14):
    # rope-chain-silver $2,100 (De'Luge Swimwear), rib-knit-buttoned-shirt-ivory $145, loose-linen-pants-khaki $25
    s["chain2100"] = card("d14-chain2100", "Jason fit · @spideymasc",
        [("👕 Ivory knit shirt · $145", 4), ("👖 Linen pants · $25", 3),
         ("💇 Cut + stubble", 3), ("⛓️ Rope chain · $2,100", 2)],
        flex=1, base=6.8, deduction=(0.1, "jewelry from a swimsuit store"),
        roast="$2,100 on a chain the camera can't even find.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/Dg59H9XB7Ix: renamed brands. Prices per gtafits.com: bigness-pullover-hoodie-black-and-white-text $175,
    # bigness-slouch-beanie-cinnamon $37, adorn-52-t-shirt-burgundy $159, crome-t-shirt-lime-green $310.
    # Real-brand comparisons are players' readings; Rockstar hasn't confirmed them.
    s["brands"] = card("d14-renamed-brands", "Bigness · Adorn · Crome",
        [("🧥 Bigness hoodie · $175", 4), ("🧢 Bigness beanie · $37", 4),
         ("👕 Adorn 52 tee · $159", 3), ("🟢 Crome tee · $310", 2)],
        flex=3, base=7.0, deduction=(0.1, "$310 for a tee you can see from space"),
        roast="The $37 beanie outdressed the $310 tee.", transparent=transparent, outdir=outdir)
    # Me vs OG: my v2 finals vs OG's /20 scores from his Reels (Dec 9-13)
    s["vsog"] = card_multi("d14-me-vs-og", "Me vs OG · same 5 fits",
        [("🩳 $385 · @ViceCityBaddie", 7.4, "15.9/20"), ("🕶️ $240 · @spideymasc", 7.1, "14.9/20"),
         ("⛓️ $6,712 · @notrllysage", 6.9, "14/20"), ("💎 $805 · @gemothy", 7.4, "13/20"),
         ("🐚 $2,100 · @spideymasc", 6.7, "12.9/20")],
        deduction=None, roast="We agree on one thing: chains are a scam.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    print(build())
    if len(sys.argv) > 1:
        print(build(True, sys.argv[1]))
