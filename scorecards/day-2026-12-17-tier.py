"""Dec 17 9 PM Short: weekly tier list, Certified Drip vs Straight to Jail (spec option 4).
My scores from earlier cards: d14 me-vs-og ($385, $805, $240, $6,712, $2,100), d15 crx582, d17 loutfik.
Prices were checked on gtafits.com for those cards, except @Loutfik_'s (Reel prices, gtafits blocked Dec 16)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import mkcard_v2
from mkcard_v2 import card_multi
# 7 rows: tighter rows so the card fits the 1350px canvas
mkcard_v2.MULTI_CSS = mkcard_v2.MULTI_CSS.replace('font-size:40px;padding:14px 0', 'font-size:36px;padding:7px 0').replace('font-size:54px', 'font-size:44px')

def build(transparent=False, outdir="scorecards/out/d17"):
    return card_multi("d17-tierlist", "This week · 🏆 Drip ✅ Clean 🚔 Jail",
        [("🏆 $385 · @ViceCityBaddie", 7.4, None), ("🏆 $805 · @gemothy", 7.4, None),
         ("✅ $582 · crx", 7.1, None), ("✅ $240 · @spideymasc", 7.1, None),
         ("🚔 $2,572 · @Loutfik_", 6.9, None), ("🚔 $6,712 · @notrllysage", 6.9, None),
         ("🚔 $2,100 · @spideymasc", 6.7, None)],
        deduction=(0.1, "every jail fit cost over $2,000"),
        roast="Spending more got you arrested.", transparent=transparent, outdir=outdir)

if __name__ == "__main__":
    print(build())
    if len(sys.argv) > 1:
        print(build(True, sys.argv[1]))
