"""Dec 23 (Wed) daily Shorts, 7/9 PM (12/4 PM reuse the unposted Dec 22 lucia/jason Shorts).
Item locations/odds and fit credits are as shown in South Side Petty's Reels (data via gtafits.com / GTA6Help.com);
not independently verified."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card, card_multi

def build(transparent=False, outdir="scorecards/out/d23"):
    s = {}
    # instagram.com/reel/DhQjVIRuK7s: 3 secret items no store sells. #3 mission-exclusive (skull bandana, yellow hazmat
    # gloves); #2 Jason's spider-print Harsh Souls cap, NPC drop (Reel: 300 of 304 spawns outside Kingpin Bowling,
    # Port Gellhorn); #1 Lucia's tiny Y2K rectangle specs, worn by the hair stylist at Clip & Fade, Stockyard (Reel: 1-in-4).
    s["items"] = card("d23-items", "3 items no store sells · $0",
        [("🧣 Skull bandana · mission", 3), ("🧤 Hazmat gloves · mission", 2),
         ("🧢 Spider cap · NPC drop", 4), ("🕶️ Y2K specs · 2 spawns", 5)],
        flex=5, base=7.6, deduction=(0.1, "the best specs mean fighting your barber"),
        roast="Best drip in the game: $0 and a wanted level.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DhO4FfnB33Y: blind rank, 5 fits via GTA6Help.com (no prices shown).
    s["rank"] = card_multi("d23-rank", "Blind rank · 5 fits, my order",
        [("🥇 Crop top + cargos · @Sunni_D_Luffy", 7.6, None), ("🥈 Pastel fit · @BiggieShmac", 7.4, None),
         ("🥉 Black tee dress · @liarasheart", 7.0, None), ("4️⃣ Wrestling fit · @SamediBabe", 6.8, None),
         ("5️⃣ Winter parka · @velvetterror", 6.5, None)],
        deduction=(0.1, "a winter parka in Leonida"),
        roast="It's 90 degrees in Vice City. Take the coat off.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d23"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
