"""SAMPLE tunnel-fit card: made-up player, placeholder prices. Shows the layout only."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mkcard_v2 import card

print(card("sample-tunnel-fit", "SAMPLE · Player Name · NBA Tunnel",
    [("🧥 Leather bomber · $2,400*", 5), ("👖 Flared denim · $650*", 4),
     ("👟 Rare sneakers · $1,100*", 5), ("⛓️ Chain + rings · price ?", 3)],
    flex=3, base=8.6, deduction=(0.1, "sunglasses indoors. In a tunnel."),
    roast="Dressed for a red carpet, walked into a parking garage. *Sample prices",
    outdir="scorecards/out/tunnel"))
