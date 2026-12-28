"""Dec 19 daily Shorts: 2 new cards from South Side Petty Reels.
Prices are as shown on screen in the Reels (sourced there from gtafits.com item pages);
gtafits.com returns Cloudflare 403 to the build container, so they weren't re-checked."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card, card_multi

def build(transparent=False, outdir="scorecards/out/d19"):
    s = {}
    # instagram.com/reel/DhEHTgDM-Of: all 5 grillz, cheapest to priciest, each "at 10 tattoo parlors".
    # #5 partial grill (gold canine panels) $1,260, "most-worn grill" (66 on gtafits); #4 full set (gold window frame) $4,000;
    # #3 full set (gold panels) $5,040; #2 full set (gold & pink bejeweled) $18,640; #1 full set (gold & diamond bejeweled) $22,000.
    # Jason fit by @_vinicin: $22,362 total, $22,000 of it the grill.
    s["grillz"] = card("d19-grillz", "GTA 6 grillz · all 5 sets",
        [("🦷 Canine panels · $1,260", 5), ("🪟 Window frame · $4,000", 3),
         ("🟨 Gold panels · $5,040", 3), ("💗 Pink jewels · $18,640", 2),
         ("💎 Diamonds · $22,000", 2)],
        flex=2, base=7.0, deduction=(0.1, "$22,000 of a $22,362 fit is teeth"),
        roast="The cheapest grill is the most-worn one. Y'all already knew.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DhGQoKbp61l: 3 couple fits. Round 1 "Midnight Duo" (701 likes, @Byneneeeh3232): Lucia's croc boots
    # $3,599 at NOLA, Jason's whole fit $2,008 ("boots cost more"). Round 2 "Date Night" (539 likes, @Sergio9690): Lucia $3,307
    # ($1,720 Callus boots, $700 Tucci blouse), Jason $729. Round 3 (@Mic): Lucia $8,904 ($5,150 De'Luge chain, $2,149 NOLA heels),
    # Jason $367 total in $70 dog print slip-ons.
    s["couples"] = card_multi("d19-couples", "Lucia vs Jason · 3 couple fits",
        [("🖤 Midnight Duo · Jason $2,008", 7.4, None),
         ("🤍 Date Night · $3,307 vs $729", 7.2, None),
         ("🐶 $8,904 vs $70 dog print slip-ons", 6.4, None)],
        deduction=(0.1, "$8,904 holding hands with $367"),
        roast="Lucia dressed for the club. Jason dressed for the dog park.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d19"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
