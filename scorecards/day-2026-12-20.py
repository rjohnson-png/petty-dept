"""Dec 20 (Sun) daily Shorts. Prices, locations and OG's ratings are as shown in South Side Petty's Reels
(sourced from gtafits.com); gtafits.com returns Cloudflare 403 to the build container, so they weren't re-checked."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d20"):
    s = {}
    # instagram.com/reel/DhBJdpNS09Q (movie cosplays): Tony Montana by @dophed, whole fit $1,797, Reel rating 6/10.
    # Taupe pinstripe blazer $420 (This/That). Score matches the Dec 17 cosplay card (6.4).
    s["tony"] = card("d20-tony", "Tony Montana cosplay · @dophed",
        [("🧥 Taupe pinstripe blazer · $420", 3), ("💸 Whole fit · $1,797", 2), ("🎬 Scarface accuracy", 3)],
        flex=2, base=6.5, deduction=(0.1, "Tony Montana. In taupe."),
        roast="Say hello to my little accountant.", transparent=transparent, outdir=outdir)
    # Same Reel: Punisher by @sampaiobr, whole fit $646 (no rating shown). Camo kneepad cargos $52 (Phil's Ammu-Nation),
    # plain black shirt $249 (Nola). Score matches the Dec 17 cosplay card (6.8).
    s["punisher"] = card("d20-punisher", "Punisher cosplay · @sampaiobr",
        [("👖 Camo kneepad cargos · $52", 5), ("👕 Plain black shirt · $249", 2), ("💸 Whole fit · $646", 3)],
        flex=3, base=6.9, deduction=(0.1, "$249 for a plain black shirt"),
        roast="The gun store had better prices than the boutique.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DhI1WWJRxu8: 34 free luxury watches. Reel: Ferruccio Tucci watch $1,159; Crowex Octane 'Orca'
    # (steel & black) free pickup at Kingpin Bowling, Port Gellhorn; Crowex Ambassador 'Breakfast' (platinum & icy blue) $0
    # in the Marbelle Hotel ground-floor safe, Crosstown; bonus watch in a sunken yacht safe at Belpoint;
    # 10 watches = cheat to move time forward, 20 = pause time of day.
    s["watches"] = card("d20-watches", "GTA 6 watches · free vs $1,159",
        [("⌚ Crowex Octane 'Orca' · $0", 4), ("🧊 Crowex Ambassador 'Breakfast' · $0", 5),
         ("🛥️ Sunken yacht safe watch · $0", 3), ("🏬 Ferruccio Tucci watch · $1,159", 2)],
        flex=5, base=7.4, deduction=(0.1, "34 free watches and y'all still paid $1,159"),
        roast="Team Loot. The mall can't stop the clock.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d20"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
