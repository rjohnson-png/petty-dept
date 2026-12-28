"""Dec 22 (Tue) daily Shorts: weekly tier list + Me vs OG. Scores are from this week's posted Second Opinion cards
(Dec 17-21). OG's scores are as shown in South Side Petty's Reels."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card_multi

def build(transparent=False, outdir="scorecards/out/d22"):
    s = {}
    s["tier"] = card_multi("d22-tierlist", "This week · 🏆 Drip ✅ Clean 🚔 Jail",
        [("🏆 Tyler Durden · $450", 7.9, None), ("🏆 Tommy Vercetti · $214", 7.6, None),
         ("✅ Cowboy · $1,395 boots", 7.2, None), ("✅ Lucia · $1,100 boots", 7.1, None),
         ("🚔 Punisher · $646", 6.8, None), ("🚔 Tony Montana · $1,797", 6.4, None)],
        deduction=(0.1, "the two cheapest fits won the week"),
        roast="Cheapest fits won. Again.", transparent=transparent, outdir=outdir)
    s["vsog"] = card_multi("d22-vsog", "Me vs OG · same 5 fits",
        [("👢 @brown1__ Lucia", 7.1, "15.9/20"), ("🤠 @giobiwanx Jason", 7.2, "14.9/20"),
         ("🌴 Tommy Vercetti", 7.6, "8/10"), ("🧥 Tyler Durden", 7.9, "9/10"), ("🎬 Tony Montana", 6.4, "6/10")],
        deduction=(0.1, "OG out-scored me 4 times out of 5"),
        roast="OG grades on a curve. I grade on receipts.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d22"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
