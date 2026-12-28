"""v2 cards for the Dec 15 daily Shorts (South Side Petty Reels posted Dec 14-15, 2026)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d15"):
    s = {}
    # instagram.com/reel/Dg9SArXvCZy: crx's Jason fit, OG 15.9/20. Prices per gtafits.com item pages (Dec 15):
    # bigness-pullover-hoodie-white-and-camo-logo $175, 1-hole-ski-mask-black-rib-knit $115, basketball-shorts-black $40
    # (OG's Reel says $39), eris-origins-leggings-gray-space-dye-melange $57, eris-rook-1-high-origins-white $195. Total $582.
    s["crx582"] = card("d15-crx-582", "Jason fit · crx",
        [("🧥 Bigness hoodie · $175", 4), ("🥷 Ski mask · $115", 3),
         ("🩳 Shorts + leggings · $97", 2), ("👟 Rook 1 High · $195", 4)],
        flex=4, base=7.2, deduction=(0.1, "white hoodie on a heist. Easiest ID ever"),
        roast="Dressed for a heist, leg day and a pickup game. Pick one.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/Dg9LKaLTefV: rimless-metal-specs-black (NPC drop, not sold); flat-top-aviators-tortoiseshell-and-brown $759 (Nola).
    s["frames"] = card("d15-frames", "Rimless specs vs $759 aviators",
        [("👓 Rimless specs · free", 4), ("🕶️ Flat top aviators · $759", 2),
         ("🔎 Effort to get the specs", 2)],
        flex=3, base=6.6, deduction=(0.1, "$759 and they're still tortoiseshell"),
        roast="The best glasses in Leonida aren't for sale. You gotta take 'em.", transparent=transparent, outdir=outdir)
    # instagram.com/reel/Dg79NbGR02Q: eris-rook-5-high-white-black-and-icy-blue $190 (Endzone);
    # classic-tennis-shoes-black-gator-and-white $725 (Callus). Strife 90 left off: Reel says $165, gtafits colorways show $160.
    s["sneakers"] = card("d15-sneakers", "Leonida sneaker check",
        [("👟 Eris Rook 5 High · $190", 4), ("🐊 Black Gator tennis · $725", 2),
         ("🧦 Socks pulled to the shin", 3)],
        flex=3, base=6.9, deduction=(0.1, "$725 on gator and you still wore tube socks"),
        roast="A $725 tennis shoe that's never touched a court.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    print(build())
    if len(sys.argv) > 1:
        print(build(True, sys.argv[1]))
