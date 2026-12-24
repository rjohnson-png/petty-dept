"""Dec 25 (Fri, 2 Shorts): free fits Short (new) + jason (Dec 22 backlog).
Item names and unlock steps are as shown in South Side Petty's Reel (guides credited to gtafits.com / gtaculture.com); not independently verified."""
import sys
sys.path.insert(0, "scorecards")
from mkcard_v2 import card

def build(transparent=False, outdir="scorecards/out/d25"):
    s = {}
    # instagram.com/reel/DhVtFn6BimY: 4 free fits no store sells. #1 Donnie's Cap (faded red, wardrobe only, after Swamped,
    # Kingfishers' pig pen). #2 Andy's Biker Jacket (Lucia only, missable: lost if spotted). #3 Luchador Mask (Hamlet backyard
    # ring, beat the Gentrifier). #4 red coveralls (Chapter 3, Big House storage).
    s["free"] = card("d25-free", "4 free fits no store sells · $0",
        [("🧢 Donnie's cap · pig pen", 4), ("🧥 Andy's biker jacket · missable", 3),
         ("🤼 Luchador mask · Hamlet ring", 5), ("🔴 Red coveralls · Chapter 3", 3)],
        flex=5, base=7.4, deduction=(0.1, "get spotted and the jacket's gone"),
        roast="Free drip. Paid in missions.", transparent=transparent, outdir=outdir)
    return s

if __name__ == "__main__":
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else "scorecards/out/d25"
    os.makedirs(out, exist_ok=True)
    print(build(transparent=len(sys.argv) > 1, outdir=out))
