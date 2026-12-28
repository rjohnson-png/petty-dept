"""Dec 28 (Mon): 2 new Shorts from South Side Petty Reels DhefXfuhjtD (Lucia racer + leg tattoo) and DhdbrtKt_-D (3 free fits).
Prices, item names, locations and OG's 13.9/20 are as shown in the Reels (via gtafits.com / GTA Playbook); not independently verified."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d28"):
    s = {}
    # DhefXfuhjtD: Lucia racer fit by u/Baarus_Sama, 9 pieces, $5,632. Nagasaki racer jacket $152 (Dr Froogal, Stockyard thrift),
    # black glitter swimsuit $355 (De'Luge Swimwear), gold hoops $195, "I'll Bleed After You" leg tattoo $4,220 (Blood Sugar
    # Tattoo, Ambrosia) = 75% of the fit; other 8 pieces $1,412. OG 13.9/20 (MID).
    s["tattoo"] = card("d28-tattoo", "Lucia racer fit · u/Baarus_Sama · $5,632",
        [("🏁 Nagasaki racer jacket · $152 thrift", 5), ("🩱 Glitter swimsuit · $355", 3),
         ("💛 Gold hoops · $195", 4), ("🖋️ Leg tattoo · $4,220", 1)],
        flex=2, base=6.6, deduction=(0.1, "75% of the bill is ink"),
        roast="Thrift jacket. Mortgage leg.", transparent=transparent, outdir=outdir)
    # DhdbrtKt_-D: 3 free collectibles no store sells. #3 Lucia's paint-stained half respirator mask (workbench behind the
    # painted house, Vela Rota Drive); #2 Jason's US flag aviators (bar on stilts in the sea east of Southwind, bring a boat);
    # #1 Verdant shades (scaffolding on the Emerald Bridge in Capri, by the rope on the green beam).
    s["free3"] = card("d28-free3", "3 free fits no store sells · $0",
        [("😷 Lucia's half respirator mask", 3), ("🇺🇸 Jason's US flag aviators · boat ride", 4),
         ("🕶️ Verdant shades · top of a bridge", 5)],
        flex=5, base=7.2, deduction=(0.1, "free shades, but bring a parachute"),
        roast="Free drip. Bring a boat.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d28"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
