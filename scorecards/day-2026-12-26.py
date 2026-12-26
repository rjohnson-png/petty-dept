"""Dec 26 (Sat): 2 new Shorts from South Side Petty Reels DhZZAC5BGJ9 (date night) and DhWw7UHzsEj (criminal duo).
Prices and OG's 15.9/20 scores are as shown in the Reels (via gtafits.com); not independently verified."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d26"):
    s = {}
    # DhZZAC5BGJ9: "Date Night in Vice City" by @darko.rzv, 11 items, $5,181. Lucia Nola olive halter + maxi skirt $1,018,
    # Callus pink heels $560; Jason Nola blazer + pants $1,188, Callus olive boots $550, $315 white linen shirt (De'Luge
    # Swimwear); Lucia's Ferruccio Tucci gold bangles $1,380. Lucia $3,068 vs Jason $2,113. OG 15.9/20 (CLEAN).
    s["date"] = card("d26-date", "Date Night couple fit · @darko.rzv · $5,181",
        [("🫒 Matching Nola olive sets · $1,018 + $1,188", 5), ("👠 Callus heels + boots · $560 + $550", 4),
         ("👕 $315 date shirt from a swim shop", 2), ("💛 Gold bangles · $1,380", 2)],
        flex=4, base=7.3, deduction=(0.1, "her bangles cost more than his whole suit"),
        roast="Matching sets. Unmatched receipts.", transparent=transparent, outdir=outdir)
    # DhWw7UHzsEj: "Criminal Duo" by u/KidFrankie3, 14 items, $3,677. Jason Ferruccio Tucci black silk Cuban shirt $625
    # + walnut pants $629, $10 round shades (Bargain World); Lucia Slinger jeans $89 + Platinum Lob tee $40, $589 Nola shades,
    # $1,380 gold bangles ($1,969 of accessories = 54% of the bill). OG 15.9/20 (CLEAN).
    s["shades"] = card("d26-shades", "Criminal Duo couple fit · u/KidFrankie3 · $3,677",
        [("🖤 Tucci silk Cuban shirt · $625", 4), ("👖 Lucia's $89 jeans + $40 tee", 5),
         ("🕶️ $589 Nola shades vs his $10 frames", 2), ("💛 Gold bangles · $1,380", 2)],
        flex=4, base=7.0, deduction=(0.1, "heist gloves on just to light a cigarette"),
        roast="She got Nola. He got Bargain World.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d26"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
