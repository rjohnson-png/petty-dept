"""v2 second-opinion cards for the @south_side_petty review Reels (week of Dec 11, 2026)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mkcard_v2 import card, card_multi

def build(transparent=False, outdir="scorecards/out/v2"):
    s = {}
    s[1] = card("1-lucia-6712", '"The Baddest" · @notrllysage',
        [("👙 Top", 4), ("👖 Bottoms", 5), ("💇 Hair + Makeup", 4), ("💎 Extras", 2)],
        flex=1, base=7, deduction=(0.1, "77% of the bill is ONE chain"),
        roast="$20 jeans carrying a $5,150 chain on their back.", transparent=transparent, outdir=outdir)
    s[2] = card("2-gemothy-805", "Fit 2 · @gemothy",
        [("👕 Top", 4), ("👖 Bottoms", 4), ("👟 Shoes", 2), ("💎 Extras", 3)],
        flex=2, base=7.5, deduction=(0.1, "$805 on the ears, $31 on the feet"),
        roast="The shoes walked in from a different fit.", transparent=transparent, outdir=outdir)
    s[3] = card_multi("3-top-fits", "Top Fits · Second Opinion",
        [("🤠 Saddle Stalker", 7, 6), ("🎭 Bank Robber", 6, 7), ("⛓️ Sky High", 8, 8), ("📼 The Notebook", 9, 10)],
        deduction=(0.1, "cowboy brought a rifle to a fit check"),
        roast="10s don't need a co-star.", transparent=transparent, outdir=outdir)
    s[4] = card_multi("4-legends", "Legends Edition",
        [("🤠 Arthur · @Mariano4573", 7, None), ("🧥 Niko · @Kratos476fame", 6, None), ("💚 CJ · @kvviks", 9, None)],
        deduction=(0.1, "Niko's fit is wardrobe-only. Can't even shop it"),
        roast="One store, one trip, all green. Grove Street did that.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    print(build())
    if len(sys.argv) > 1:
        print(build(True, sys.argv[1]))
