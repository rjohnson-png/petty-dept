# Fit Check score cards

1080×1350 cards in the Petty Reviews with OG style.

- `template.html` is the blank card.
- `mkcards.py` fills it in and renders PNGs to `out/`. Run it from the repo root with `python3 scorecards/mkcards.py`. It needs Playwright and the Inter fonts.

## Second-opinion cards (Dec 9, 2026)

These are for the @south_side_petty review Reels. The fits come from gtafits.com and their creators are credited.

| File | Reel | Score |
|---|---|---|
| `out/1-lucia-6712.png` | instagram.com/reel/DgtkJ8yKJRJ ("The Baddest", @notrllysage) | 7/10 |
| `out/2-gemothy-805.png` | instagram.com/reel/Dgu9qKGhbDb (Fit 2, @gemothy) | 7.5/10 |
| `out/3-top-fits.png` | instagram.com/reel/DgloGlCtMxY (OG 6/7/8/10 vs. 7/6/8/9) | average 7.5 |
| `out/4-legends.png` | instagram.com/reel/Dgk7ZYaOEzL (Arthur 7, Niko 6, CJ 9) | average 7.3 |

The matching comment text is in `HANDOFF.md`, under Open items.

## Card v2 (from Dec 9, 2026)

`mkcard_v2.py` makes the v2 card. Changes from v1:

- **💸 Price-to-Flex** row, highlighted, rated 1–5 stars.
- **Petty deduction** (optional): a small, petty point taken off for a tiny flaw, such as "−0.1 · socks with slides".
- **Final score** is the base score minus the deduction.
- **Rank badge**, set by the final score:

| Final score | Badge |
|---|---|
| 8.5+ | CERTIFIED DRIP 💧 |
| 7.0–8.4 | CLEAN ✅ |
| 5.0–6.9 | MID 😐 |
| under 5 | STRAIGHT TO JAIL 🚔 |

Call `card(name, tag, rows, flex, base, deduction, roast)`. Pass `transparent=True` for video overlays. Example: `out/v2-example-gemothy.png`.
