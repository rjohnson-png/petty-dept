"""v2 cards for the Thu Dec 17 daily Shorts (South Side Petty Reels posted Dec 15-16, 2026).
Prices are as shown in the Reels (South Side Petty sourced them from gtafits.com). Not re-checked:
gtafits.com blocked this container (Cloudflare 403) on Dec 16, and the user chose to use the Reels' prices, flagged."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mkcard_v2 import card, card_multi

def build(transparent=False, outdir="scorecards/out/d17"):
    s = {}
    # instagram.com/reel/Dg_lw9eIXHG: @Loutfik_'s Lucia fit, OG 14.9/20 (15/20 minus 0.1). Reel prices:
    # Imorol racer jacket $136 (Dr Froogal, thrift), slim metal shades gold & amber $290 (Stock 305),
    # skirt $335, cap $22, hair $69, SN knee high boots black suede $1,720 (Callus). Total $2,572.
    s["loutfik"] = card("d17-loutfik", "Lucia fit · @Loutfik_",
        [("🧥 Racer jacket · $136", 5), ("🕶️ Slim shades · $290", 3),
         ("👗 Skirt + cap · $357", 3), ("👢 Knee boots · $1,720", 3)],
        flex=2, base=7.0, deduction=(0.1, "$1,720 on boots, $22 on the cap"),
        roast="The whole budget went below the knee.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/DhBJdpNS09Q: 4 movie cosplays. Reel: Tony Montana by @dophed $1,797 (rated 6/10 in the Reel),
    # taupe pinstripe blazer $420 (This/That); Punisher by @sampaiobr $646 (camo kneepad cargos $52 Phil's Ammu-Nation,
    # plain black shirt $249 Nola); Tommy Vercetti by @Kratos476tame $214 (teal palms Hawaiian shirt not in a store,
    # Vice City FM random encounter); Tyler Durden by @Redhood $450, 2,905 likes (dark brown bomber $81, Dr Froogal thrift).
    s["cosplay"] = card_multi("d17-cosplay", "Movie cosplays · 4 fits",
        [("Tony · $1,797", 6.4, 6), ("Punisher · $646", 6.8, None),
         ("Tommy · $214", 7.6, None), ("Tyler · $450", 7.9, None)],
        deduction=(0.1, "Tony Montana. In taupe."),
        roast="The $214 Tommy beat the $1,797 Tony. Say hello to my budget.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/Dg-iCgXTfV9: best store for every vibe. Reel: Bargain World (Port Gellhorn, thrift) ensemble $49,
    # jersey tee $22; Alpha Sports (Downtown, Ocean Beach, 6 locations), no price shown; Ferruccio Tucci finery suit $2,899;
    # De'Luge Swimwear gold Cuban chain $5,600, fishbone choker $7,500; Stock 305 (Stockyard, 171 items) 777 hoodie $405, AES bomber $780.
    s["stores"] = card("d17-stores", "Best store for every vibe",
        [("🛒 Bargain World · $49", 4), ("💪 Alpha Sports", 3),
         ("🍷 Tucci suit · $2,899", 3), ("💎 De'Luge chain · $5,600", 2),
         ("🔥 Stock 305 · $405", 4)],
        flex=3, base=6.8, deduction=(0.1, "a swimsuit store selling $7,500 chokers"),
        roast="Leonida's richest store sells bikinis.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    print(build())
    if len(sys.argv) > 1:
        print(build(True, sys.argv[1]))
